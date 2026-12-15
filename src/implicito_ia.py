"""Qué descuenta el precio (DCF inverso) para la cadena de valor de la IA de la lámina de Equity Taste (consenso al 15-dic-2026).

Convenciones del proyecto: NOPAT = EBIT GAAP x (1 - tasa), inversión = tasa x ΔVentas, 10 años y residual NOPAT/WACC sin
crecimiento, WACC = Rf + beta 5 años acotada 0,8-1,8 x 5%. Lecturas:
  - g_impl: crecimiento anual de ventas por 10 años que justifica el precio con el margen EBIT de los últimos 12 meses.
  - g_norm: lo mismo con el margen mediano de 10 años en la SEC (ciclo), si es menor al actual.
  - p_base: fracción histórica de compañías de tamaño parecido que crecieron eso por 10 años (base rates SEC).
Datos: TradingView (15-dic-2026), tasas impositivas y de inversión de data/defaults_compania.csv.
Salida: data/implicito_ia.csv. Uso: python implicito_ia.py
"""
import json
import os
import urllib.request

import pandas as pd

import rates
from baserates import prob
from cadena_ia import margen_ciclo
from pit import ROOT
from reverse_dcf import Inputs, implied_growth

# ticker TradingView, capa, nota. Los EPS ajustados de consenso son los de la lámina (Koyfin, 15-dic-2026).
LAMINA = {
    "CRM": ("NYSE:CRM", "Aplicación", 16.10, 3.1), "CEG": ("NASDAQ:CEG", "Energía", 13.38, 15.5),
    "ORCL": ("NYSE:ORCL", "Nube", 8.15, 20.3), "VST": ("NYSE:VST", "Energía", 9.78, 13.1),
    "AMZN": ("NASDAQ:AMZN", "Nube", 10.93, 20.9), "MSFT": ("NASDAQ:MSFT", "Nube", 20.08, 18.5),
    "DELL": ("NYSE:DELL", "Servidores", 34.98, 14.4), "GOOGL": ("NASDAQ:GOOGL", "Nube", 15.41, 20.7),
    "META": ("NASDAQ:META", "Nube", 35.56, 20.2), "VRT": ("NYSE:VRT", "Equipo eléctrico", 9.91, 32.0),
    "ANET": ("NYSE:ANET", "Redes", 6.04, 30.1), "PLTR": ("NASDAQ:PLTR", "Aplicación", 2.57, 47.7),
    "AMAT": ("NASDAQ:AMAT", "Fabricación y equipos", 19.40, 39.0), "BE": ("NYSE:BE", "Equipo eléctrico", 5.38, 58.6),
    "GEV": ("NYSE:GEV", "Equipo eléctrico", 26.43, 55.4), "MRVL": ("NASDAQ:MRVL", "Aceleradores", 8.67, 80.1),
    "AMD": ("NASDAQ:AMD", "Aceleradores", 17.64, 77.4), "CRWV": ("NASDAQ:CRWV", "Neocloud", -1.61, None),
}
# Margen supuesto cuando el EBIT GAAP de los últimos 12 meses no sirve (y por qué)
MARGEN_MANUAL = {"CRWV": (0.20, "pérdidas: margen de madurez de neocloud (NBIS base 22%)")}
COLS = ["close", "total_shares_outstanding", "market_cap_basic", "total_revenue_ttm", "oper_income_ttm", "total_debt",
        "cash_n_short_term_invest_fq", "beta_5_year", "revenue_forecast_next_fy", "total_revenue_fy", "Perf.3M"]


def tv(tickers):
    body = {"symbols": {"tickers": tickers}, "columns": COLS}
    req = urllib.request.Request("https://scanner.tradingview.com/america/scan", data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    return {d["s"]: dict(zip(COLS, d["d"])) for d in json.load(urllib.request.urlopen(req))["data"]}


def acciones(d):
    """Acciones de todas las clases. TradingView da en total_shares_outstanding solo una clase en compañías con varias
    (GOOGL A, DELL C, META A, PLTR A, CRWV A): se usan las implícitas en la capitalización (market_cap_basic / precio)."""
    return max(d["total_shares_outstanding"], (d["market_cap_basic"] or 0) / d["close"])


def g_impl(t, p, d, margen, tax, inv, w):
    inp = Inputs(t, p, acciones(d) / 1e6, d["total_revenue_ttm"] / 1e6, margen, tax, inv, w,
                 d["cash_n_short_term_invest_fq"] / 1e6, d["total_debt"] / 1e6)
    try:
        return implied_growth(inp)
    except Exception:
        return float("nan")


def main():
    rf = rates.rf10()[0]
    dc = pd.read_csv(os.path.join(ROOT, "data", "defaults_compania.csv")).set_index("ticker")
    data = tv([v[0] for v in LAMINA.values()])
    filas = []
    for t, (tvt, capa, eps27, cagr) in LAMINA.items():
        d = data[tvt]
        p = d["close"]
        tax = float(dc.loc[t, "tax_rate"]) if t in dc.index and pd.notna(dc.loc[t, "tax_rate"]) else 0.18
        tax = min(max(tax, 0.10), 0.25)
        inv = float(dc.loc[t, "inv_rate"]) if t in dc.index and pd.notna(dc.loc[t, "inv_rate"]) else 0.217
        inv = min(max(inv, 0.0), 1.0)
        beta = min(max(d["beta_5_year"] or 1.0, 0.8), 1.8)
        w = rf + beta * 0.05
        m_ttm = d["oper_income_ttm"] / d["total_revenue_ttm"]
        nota = ""
        if t in MARGEN_MANUAL:
            m_ttm, nota = MARGEN_MANUAL[t]
        m_ciclo = margen_ciclo(t)
        g = g_impl(t, p, d, m_ttm, tax, inv, w)
        gn = g_impl(t, p, d, m_ciclo, tax, inv, w) if m_ciclo and m_ciclo < m_ttm - 0.02 else float("nan")
        pb = prob(d["total_revenue_ttm"], g)[0] if g == g else float("nan")
        filas.append(dict(ticker=t, capa=capa, precio=p, acciones_m=acciones(d) / 1e6, cae_3m=d["Perf.3M"] / 100, ventas_bn=d["total_revenue_ttm"] / 1e9,
                          margen_ttm=m_ttm, margen_10a=m_ciclo, wacc=w, tasa=tax, inv=inv, g_impl=g, p_base=pb, g_norm=gn,
                          fwd=d["revenue_forecast_next_fy"] / d["total_revenue_fy"] - 1 if d["revenue_forecast_next_fy"] else None,
                          pe27=p / eps27 if eps27 > 0 else None, cagr_eps=cagr, nota=nota))
    df = pd.DataFrame(filas)
    df.to_csv(os.path.join(ROOT, "data", "implicito_ia.csv"), index=False)
    return df


if __name__ == "__main__":
    pd.set_option("display.width", 250)
    df = main()
    print(df.drop(columns=["nota"]).round(3).to_string())
