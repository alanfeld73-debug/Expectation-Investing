"""Exploratorio (no pre-registrado): calidad + upside con umbral absoluto de brecha y rebalanceo cada dos años.

Uso: python calidad_umbral.py -> resultados/calidad/umbral.json
Variantes dentro del mismo universo de franquicias del backtest (2011-2026, abril):
- tercio superior (la regla actual), anual y bienal;
- brecha >= 20% (y >= 0% como referencia), anual y bienal. Si ninguna pasa el umbral, la cartera queda en caja (RF).
El rebalanceo bienal se prueba con dos arranques (2011 y 2012) para no depender de la fase.
"""
import contextlib
import io
import json
import os

import numpy as np
import pandas as pd

import backtest as BT
import factores as FF
import v3_backtest as V3
from pit import ROOT
from universo_bt import FECHAS

OUT = os.path.join(ROOT, "resultados", "calidad")


def brechas():
    u = pd.read_csv(os.path.join(ROOT, "data", "universo", "universo_bt.csv"))
    px = pd.read_parquet(os.path.join(ROOT, "data", "precios", "mensual.parquet"))
    B = pd.read_parquet(os.path.join(ROOT, "data", "backtest", "v3_brechas.parquet"))
    B = B[B.fecha >= "2014-01-01"]
    V3.MIN_ANIOS = 3
    ext = []
    for t in [f for f in FECHAS if pd.Timestamp("2011-01-01") <= f < pd.Timestamp("2014-01-01")]:
        with contextlib.redirect_stdout(io.StringIO()):
            ext.append(V3.fecha(t, u, px))
    V3.MIN_ANIOS = 6
    B = pd.concat(ext + [B]).reset_index(drop=True)
    return B[B.valido.fillna(False).astype(bool)].reset_index(drop=True), px


def main():
    V, px = brechas()
    F = FF.factores()
    R = BT.retornos_mensuales(px)
    R["CAJA"] = F["RF"].reindex(R.index).fillna(0)
    fechas = sorted(V.fecha.unique())
    meses = [pd.Timestamp(f).to_period("M") for f in fechas]

    def armar(filtro, paso=1, inicio=0):
        out = []
        for i, (f, m) in enumerate(zip(fechas, meses)):
            if i < inicio or (i - inicio) % paso:
                continue
            d = V[V.fecha == f]
            t = list(d[filtro(d)].ticker)
            out.append((m, t or ["CAJA"]))
        return out

    terc = lambda d: d.tercio_r0 == 1
    u20 = lambda d: d.brecha_r0 >= 0.20
    u0 = lambda d: d.brecha_r0 >= 0
    todo = lambda d: d.tercio_r0.notna()
    var = {"Tercio superior, anual (regla actual)": armar(terc),
           "Tercio superior, cada 2 años (desde 2011)": armar(terc, 2, 0),
           "Tercio superior, cada 2 años (desde 2012)": armar(terc, 2, 1),
           "Brecha >= 20%, anual": armar(u20),
           "Brecha >= 20%, cada 2 años (desde 2011)": armar(u20, 2, 0),
           "Brecha >= 20%, cada 2 años (desde 2012)": armar(u20, 2, 1),
           "Brecha >= 0%, anual": armar(u0),
           "Brecha >= 0%, cada 2 años (desde 2011)": armar(u0, 2, 0),
           "Franquicias (pesos iguales)": armar(todo)}
    C = {k: BT.cartera(R, v, k) for k, v in var.items()}
    ini = C["Tercio superior, anual (regla actual)"].index.min()
    C["SPY"] = R["SPY"].loc[R.index >= ini]
    C["RSP"] = R["RSP"].loc[R.index >= ini]
    M = pd.DataFrame(C)
    M = M[M.index >= pd.Period("2012-05", "M")].dropna()   # desde que existen todas (arranque 2012 de las bienales)
    rf = F["RF"].reindex(M.index).fillna(0)
    A = M.apply(BT.anual)
    filas = []
    for c in M.columns:
        s = BT.stats(M[c], F["RF"])
        d = M[c] - M["SPY"]
        r = FF.alfa(M[c] - M["Franquicias (pesos iguales)"], F) if c not in ("SPY", "RSP", "Franquicias (pesos iguales)") else None
        filas.append(dict(variante=c, cagr=float(s["cagr"]), vol=float(s["vol"]), sharpe=float(s["sharpe"]), max_dd=float(s["max_dd"]),
                          te_spy=float(d.std() * np.sqrt(12)), anios_gana_spy=int((A[c] > A["SPY"]).sum()), anios=len(A),
                          alfa_vs_franq=None if r is None else float(r.loc["alfa", "coef"] * 12), t=None if r is None else float(r.loc["alfa", "t"])))
    n = pd.DataFrame({str(pd.Timestamp(f).date()): dict(
        franquicias=int((V.fecha == f).sum()), tercio=int(((V.fecha == f) & (V.tercio_r0 == 1)).sum()),
        brecha20=int(((V.fecha == f) & (V.brecha_r0 >= 0.2)).sum()), brecha0=int(((V.fecha == f) & (V.brecha_r0 >= 0)).sum()),
        brecha_min_tercio=float(V[(V.fecha == f) & (V.tercio_r0 == 1)].brecha_r0.min()),
        brecha_med_tercio=float(V[(V.fecha == f) & (V.tercio_r0 == 1)].brecha_r0.median())) for f in fechas}).T
    res = dict(desde=str(M.index.min()), hasta=str(M.index.max()), tabla=filas, conteos=n.to_dict(orient="index"),
               anual={str(y): {c: float(A.loc[y, c]) for c in A.columns} for y in A.index},
               curva={str(i): {c: float(v) for c, v in r.items()} for i, r in (1 + M).cumprod().mul(100).iterrows()})
    json.dump(res, open(os.path.join(OUT, "umbral.json"), "w"), indent=1)
    pd.set_option("display.width", 220)
    print(M.index.min(), M.index.max())
    print(pd.DataFrame(filas).round(3).to_string())
    print(n.round(2).to_string())
    print(A.round(3).T.to_string())
    return res


if __name__ == "__main__":
    main()
