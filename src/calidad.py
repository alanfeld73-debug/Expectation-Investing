"""Estrategia calidad + upside (PREREGISTRO_CALIDAD.md): arma la cartera con datos del día.

Uso: python calidad.py [AAAA-MM-DD]  -> resultados/calidad/cartera_<fecha>.csv, universo_<fecha>.csv, cartera_<fecha>.json
"""
import contextlib
import io
import json
import os
import sys

import pandas as pd

import rates
import screen_sp500 as SP
import v3_backtest as V3
from pit import ROOT

OUT = os.path.join(ROOT, "resultados", "calidad")


def armar(fecha):
    t = pd.Timestamp(fecha)
    rates.rf10()   # refresca DGS10
    s = pd.read_csv(os.path.join(ROOT, "data", "screen_sp500.csv"))
    u = s[["ticker", "sector", "subindustria"]].assign(fecha=t.date().isoformat())
    tv = SP.tv_bulk(list(u.ticker) + ["SPY", "RSP"])
    precios = pd.Series({k: v["close"] for k, v in tv.items() if v.get("close")})
    px = pd.read_parquet(os.path.join(ROOT, "data", "precios", "mensual.parquet"))
    mes_px = px.mes.max()
    with contextlib.redirect_stdout(io.StringIO()):
        df = V3.fecha(t, u, px, precios=precios, mes_px=mes_px)
    df = df.merge(s[["ticker", "nombre"]], on="ticker", how="left").sort_values("brecha_r0", ascending=False)
    cartera = df[(df.tercio_r0 == 1) & df.valido].copy()
    cartera["peso"] = 1 / len(cartera)
    os.makedirs(OUT, exist_ok=True)
    f = t.date().isoformat()
    cols = ["ticker", "nombre", "sector", "precio", "brecha_r0", "roic_med", "cap", "beta", "wacc", "g_r0", "g_term", "margen"]
    df[cols + ["tercio_r0", "valido", "nota"]].to_csv(os.path.join(OUT, f"universo_{f}.csv"), index=False)
    cartera[cols + ["peso"]].to_csv(os.path.join(OUT, f"cartera_{f}.csv"), index=False)
    meta = dict(fecha=f, rf=float(df.wacc.notna().any() and V3.rf_en(t)), mes_betas=str(mes_px), n_universo=int(df.valido.sum()),
                n_cartera=len(cartera), precios_referencia={k: float(precios[k]) for k in ("SPY", "RSP")},
                universo_calidad=list(df[df.valido].ticker), cartera=list(cartera.ticker))
    json.dump(meta, open(os.path.join(OUT, f"cartera_{f}.json"), "w"), indent=1)
    pd.set_option("display.width", 220)
    print(cartera[["ticker", "nombre", "sector", "precio", "brecha_r0", "roic_med", "cap", "g_r0", "margen"]].round(3).to_string(index=False))
    print(f"universo de calidad: {meta['n_universo']}  cartera: {meta['n_cartera']}  betas hasta {mes_px}")
    print(df.groupby("sector").size().to_string())
    return df, cartera, meta


if __name__ == "__main__":
    armar(sys.argv[1] if len(sys.argv) > 1 else "2026-12-03")
