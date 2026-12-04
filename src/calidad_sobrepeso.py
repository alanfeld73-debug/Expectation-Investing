"""Exploratorio (no pre-registrado): dentro del tercio superior, sobreponderar las de brecha >= 20%.

Uso: python calidad_sobrepeso.py -> resultados/calidad/sobrepeso.json
- "Doble relativo": las de brecha >= 20% pesan el doble que las demás (con 28 y 9: 5,4% y 2,7%).
- "Doble del peso igual" (propuesta del usuario): cada una de brecha >= 20% pesa 2/N (con 28: 7,1%) y el resto se reparte
  en partes iguales entre las demás. Si 2/N x cantidad supera 100%, quedan solo esas con pesos iguales.
- Rebalanceo anual (abril), 20 pb por lado, mismo universo y tramo que calidad_umbral.py.
"""
import json
import os

import numpy as np
import pandas as pd

import backtest as BT
import factores as FF
from calidad_umbral import brechas
from pit import ROOT

OUT = os.path.join(ROOT, "resultados", "calidad")


def cartera_w(R, fechas_pesos, nombre):
    """Como backtest.cartera pero con pesos dados: lista de (mes, Serie de pesos)."""
    out, w_prev = {}, pd.Series(dtype=float)
    for i, (m0, w) in enumerate(fechas_pesos):
        m1 = fechas_pesos[i + 1][0] if i + 1 < len(fechas_pesos) else R.index.max()
        meses = R.index[(R.index > m0) & (R.index <= m1)]
        w = w[w.index.isin(R.columns)]
        w = w / w.sum()
        todos = w.index.union(w_prev.index)
        costo = BT.COSTO * (w.reindex(todos, fill_value=0) - w_prev.reindex(todos, fill_value=0)).abs().sum()
        v = w.copy()
        for j, mes in enumerate(meses):
            r = R.loc[mes, w.index].fillna(0.0)
            rp = float((v * r).sum() / v.sum())
            out[mes] = (1 - costo) * (1 + rp) - 1 if j == 0 else rp
            v = v * (1 + r)
        w_prev = v / v.sum()
    return pd.Series(out, name=nombre).sort_index()


def pesos(d, modo):
    d = d.drop_duplicates("ticker")
    alto = d.brecha_r0 >= 0.20
    n, k = len(d), int(alto.sum())
    if modo == "igual" or k in (0, n):
        return pd.Series(1 / n, index=d.ticker)
    if modo == "doble_relativo":
        w = np.where(alto, 2.0, 1.0)
        return pd.Series(w / w.sum(), index=d.ticker.values)
    wa = min(2 / n, 1 / k)
    w = np.where(alto, wa, (1 - wa * k) / (n - k))
    return pd.Series(w, index=d.ticker.values)


def main():
    V, px = brechas()
    F = FF.factores()
    R = BT.retornos_mensuales(px)
    fechas = sorted(V.fecha.unique())
    T = V[V.tercio_r0 == 1]
    C = {}
    for modo, nom in (("igual", "Tercio, pesos iguales (regla actual)"), ("doble_relativo", "Tercio, doble relativo (>=20% pesa 2x)"),
                      ("doble_igual", "Tercio, >=20% a 2/N y resto parejo (propuesta)")):
        C[nom] = cartera_w(R, [(pd.Timestamp(f).to_period("M"), pesos(T[T.fecha == f], modo)) for f in fechas], nom)
    U = V.groupby("fecha")
    C["Franquicias (pesos iguales)"] = cartera_w(R, [(pd.Timestamp(f).to_period("M"), pesos(V[V.fecha == f], "igual")) for f in fechas], "U")
    ini = C["Tercio, pesos iguales (regla actual)"].index.min()
    C["SPY"] = R["SPY"].loc[R.index >= ini]
    M = pd.DataFrame(C).dropna()
    A = M.apply(BT.anual)
    filas = []
    for desde in ("2011-05", "2014-05"):
        Mt = M[M.index >= pd.Period(desde, "M")]
        At = Mt.apply(BT.anual)
        for c in Mt.columns:
            s = BT.stats(Mt[c], F["RF"])
            r = FF.alfa(Mt[c] - Mt["Franquicias (pesos iguales)"], F) if c.startswith("Tercio") else None
            filas.append(dict(tramo=desde[:4] + "-2026", variante=c, cagr=float(s["cagr"]), vol=float(s["vol"]), sharpe=float(s["sharpe"]),
                              max_dd=float(s["max_dd"]), te_spy=float((Mt[c] - Mt["SPY"]).std() * np.sqrt(12)),
                              gana_spy=int((At[c] > At["SPY"]).sum()), anios=len(At),
                              alfa=None if r is None else float(r.loc["alfa", "coef"] * 12), t=None if r is None else float(r.loc["alfa", "t"])))
    # Peso en las de brecha >= 20% por fecha con cada regla
    pk = {str(pd.Timestamp(f).date()): dict(n=int((T.fecha == f).sum()), k=int(((T.fecha == f) & (T.brecha_r0 >= .2)).sum()),
          peso_alto_propuesta=float(pesos(T[T.fecha == f], "doble_igual")[T[(T.fecha == f)].drop_duplicates("ticker").brecha_r0.values >= .2].sum()))
          for f in fechas}
    json.dump(dict(tabla=filas, por_fecha=pk, anual={str(y): {c: float(A.loc[y, c]) for c in A.columns} for y in A.index}),
              open(os.path.join(OUT, "sobrepeso.json"), "w"), indent=1)
    pd.set_option("display.width", 220)
    print(pd.DataFrame(filas).round(3).to_string())
    print(pd.DataFrame(pk).T.round(2).to_string())
    print(A.round(3).T.to_string())


if __name__ == "__main__":
    main()
