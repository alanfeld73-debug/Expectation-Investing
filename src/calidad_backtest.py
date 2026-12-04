"""Backtest de la estrategia calidad + upside (tercio de mayor brecha R0 dentro de franquicias) contra SPY, RSP y el universo.

Uso: python calidad_backtest.py -> resultados/calidad/backtest.json
- 2014-2026: reglas del pre-registro (6 ejercicios de ROIC como mínimo), de data/backtest/v3_brechas.parquet.
- 2011-2013: extensión exploratoria con 3 ejercicios como mínimo (la base point-in-time arranca en 2009).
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


def main():
    u = pd.read_csv(os.path.join(ROOT, "data", "universo", "universo_bt.csv"))
    px = pd.read_parquet(os.path.join(ROOT, "data", "precios", "mensual.parquet"))
    B = pd.read_parquet(os.path.join(ROOT, "data", "backtest", "v3_brechas.parquet"))
    B = B[B.fecha >= "2014-01-01"]
    V3.MIN_ANIOS = 3
    ext = []
    for t in [f for f in FECHAS if pd.Timestamp("2011-01-01") <= f < pd.Timestamp("2014-01-01")]:
        with contextlib.redirect_stdout(io.StringIO()):
            ext.append(V3.fecha(t, u, px))
        print(t.date(), len(ext[-1]))
    V3.MIN_ANIOS = 6
    B = pd.concat(ext + [B]).reset_index(drop=True)
    V = B[B.valido.fillna(False).astype(bool)].reset_index(drop=True)
    fechas = sorted(V.fecha.unique())
    meses = [pd.Timestamp(f).to_period("M") for f in fechas]
    R = BT.retornos_mensuales(px)

    def armar(filtro):
        return [(m, list(d[filtro(d)].ticker)) for f, m in zip(fechas, meses) for d in [V[V.fecha == f]]]

    C = {"Calidad + upside": BT.cartera(R, armar(lambda d: d.tercio_r0 == 1), "C"),
         "Franquicias (pesos iguales)": BT.cartera(R, armar(lambda d: d.tercio_r0.notna()), "U")}
    ini = C["Calidad + upside"].index.min()
    C["SPY"] = R["SPY"].loc[R.index >= ini]
    C["RSP"] = R["RSP"].loc[R.index >= ini]
    M = pd.DataFrame(C).dropna()
    F = FF.factores()
    cg = lambda x: float((1 + x).prod() ** (12 / len(x)) - 1)
    A = M.apply(BT.anual)
    completos = [y for y in A.index if (M.index.year == y).sum() == 12]

    def reg(y, nombre):
        r = FF.alfa(y, F)
        return dict(nombre=nombre, alfa_anual=float(r.loc["alfa", "coef"] * 12), t=float(r.loc["alfa", "t"]), n=r.attrs["n"],
                    r2=float(r.attrs["r2"]), cargas={k: dict(coef=float(r.loc[k, "coef"]), t=float(r.loc[k, "t"])) for k in r.index if k != "alfa"})

    rf = F["RF"].reindex(M.index)
    tramos = {"2011-2026 (con extensión)": M, "2014-2026 (pre-registro)": M[M.index >= pd.Period("2014-05", "M")]}
    res = dict(desde=str(M.index.min()), hasta=str(M.index.max()), n_por_fecha={str(pd.Timestamp(f).date()): int((V.fecha == f).sum()) for f in fechas},
               n_cartera={str(pd.Timestamp(f).date()): int(((V.fecha == f) & (V.tercio_r0 == 1)).sum()) for f in fechas},
               tramos={})
    for k, Mt in tramos.items():
        rft = rf.reindex(Mt.index)
        res["tramos"][k] = dict(
            desde=str(Mt.index.min()), hasta=str(Mt.index.max()),
            stats={c: BT.stats(Mt[c], F["RF"]) for c in Mt.columns},
            regresiones=[reg(Mt["Calidad + upside"] - Mt["Franquicias (pesos iguales)"], "contra el universo de franquicias"),
                         reg(Mt["Calidad + upside"] - rft, "contra la tasa libre de riesgo (alfa absoluto)"),
                         reg(Mt["Calidad + upside"] - Mt["SPY"], "contra el SPY"),
                         reg(Mt["Franquicias (pesos iguales)"] - rft, "universo de franquicias contra la tasa libre de riesgo")])
    res["anual"] = {str(y): {c: float(A.loc[y, c]) for c in A.columns} for y in A.index}
    res["completos"] = [int(y) for y in completos]
    res["curva"] = {str(i): {c: float(v) for c, v in r.items()} for i, r in (1 + M).cumprod().mul(100).iterrows()}
    res["mensual"] = {str(i): {c: float(v) for c, v in r.items()} for i, r in M.iterrows()}
    os.makedirs(OUT, exist_ok=True)
    json.dump(res, open(os.path.join(OUT, "backtest.json"), "w"), indent=1)
    pd.set_option("display.width", 200)
    print(A.round(3).to_string())
    for k, v in res["tramos"].items():
        print("\n==", k, {c: round(s["cagr"], 4) for c, s in v["stats"].items()})
        for r in v["regresiones"]:
            print(r["nombre"], round(r["alfa_anual"], 4), "t", round(r["t"], 2), {c: round(x["coef"], 2) for c, x in r["cargas"].items()})
    return res


if __name__ == "__main__":
    main()
