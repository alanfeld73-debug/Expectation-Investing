"""Portafolio de Michael Burry (posteo del 2026-12-01) con el método de la versión 2. Etapa 1: filtro sistemático.

Uso: python burry.py -> data/burry_sistematico.csv

Reglas del filtro (como q1_sistematico, más la v2):
- Datos de TradingView (en USD). Historia de margen EBIT de la SEC si la compañía presenta allí (us-gaap o ifrs-full);
  si no, el margen TTM con un rango de ±25% relativo.
- Escenarios: margen p25 / mediana / p75 de los últimos 10 años; crecimiento = consenso ±3 pp con desaceleración al
  base rate; probabilidades 25/50/25.
- Versión 2: CAP por regla de ROIC (PREREGISTRO_V2.md) e intangibles de la SEC en el residual.
- MELI, LULU y ADBE usan sus fichas ya investigadas. Fannie Mae y Freddie Mac quedan fuera del DCF (intervenidas).
"""
import datetime as dt
import io
import contextlib
import json
import os

import numpy as np
import pandas as pd

import rates
import sec
import v2_datos as V
from baserates import prob
from ficha import Escenario, Ficha, calcular_v2
from fichas_q1 import FICHAS as FQ
from fichas_watchlist import FICHAS as FW

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TV = os.path.join(ROOT, "data", "tv_burry_2026-12-01.json")
OUT = os.path.join(ROOT, "data", "burry_sistematico.csv")

POSICIONES = {  # ticker: (símbolo TradingView, grupo de peso, SEC ticker o None, prima riesgo país, tasa, inversión)
    "MELI": ("NASDAQ:MELI", "Grande (8-20%)", "MELI", 0.025, 0.28, 0.11),
    "TPW": ("ASX:TPW", "Grande (8-20%)", None, 0.0, 0.30, 0.20),
    "JD": ("NASDAQ:JD", "Grande (8-20%)", "JD", 0.012, 0.25, 0.20),
    "FISV": ("NASDAQ:FISV", "Normal (3-6%)", "FISV", 0.0, 0.21, 0.15),
    "MOH": ("NYSE:MOH", "Normal (3-6%)", "MOH", 0.0, 0.24, 0.10),
    "LULU": ("NASDAQ:LULU", "Normal (3-6%)", "LULU", 0.0, 0.29, 0.26),
    "ADBE": ("NASDAQ:ADBE", "Normal (3-6%)", "ADBE", 0.0, 0.21, 0.10),
    "PYPL": ("NASDAQ:PYPL", "Normal (3-6%)", "PYPL", 0.0, 0.21, 0.15),
    "HCA": ("NYSE:HCA", "Normal (3-6%)", "HCA", 0.0, 0.23, 0.40),
    "DECK": ("NYSE:DECK", "Normal (3-6%)", "DECK", 0.0, 0.23, 0.20),
    "BIRK": ("NYSE:BIRK", "Normal (3-6%)", "BIRK", 0.0, 0.27, 0.30),
    "VEEV": ("NYSE:VEEV", "Normal (3-6%)", "VEEV", 0.0, 0.21, 0.05),
    "BBW": ("NYSE:BBW", "Normal (3-6%)", "BBW", 0.0, 0.25, 0.25),
    "FNMA": ("OTC:FNMA", "Normal (3-6%)", None, 0.0, 0.21, 0.0),
    "FMCC": ("OTC:FMCC", "Normal (3-6%)", None, 0.0, 0.21, 0.0),
    "QXO": ("NYSE:QXO", "Normal (3-6%)", "QXO", 0.0, 0.25, 0.25),
    "SFM": ("NASDAQ:SFM", "Calls largas", "SFM", 0.0, 0.25, 0.30),
    "ZTS": ("NYSE:ZTS", "Calls largas", "ZTS", 0.0, 0.20, 0.20),
    "BYDDF": ("OTC:BYDDF", "Chica (2-3%)", None, 0.012, 0.15, 0.60),
    "TCEHY": ("OTC:TCEHY", "Chica (2-3%)", None, 0.012, 0.20, 0.20),
    "MPNGY": ("OTC:MPNGY", "Chica (2-3%)", None, 0.012, 0.20, 0.10),
    "HDALF": ("OTC:HDALF", "Chica (2-3%)", None, 0.012, 0.25, 0.30),
    "HRSHF": ("OTC:HRSHF", "Chica (2-3%)", None, 0.012, 0.15, 0.25),
    "ERO": ("NYSE:ERO", "Chica (2-3%)", "ERO", 0.025, 0.30, 0.60),
}
INVESTIGADAS = {"MELI": FW["MELI"], "LULU": FQ["LULU"], "ADBE": FQ["ADBE"]}
AUDUSD = 0.65   # para el precio de TPW (ASX, en AUD); se verifica contra el market cap en USD
VENTAJA = {"MELI": "red"}


def margenes_sec(t):
    """Márgenes EBIT anuales (últimos 10) de la SEC, o lista vacía."""
    c = sec.cik(t)
    if c is None:
        return []
    try:
        facts = sec.companyfacts(c)["facts"]
    except Exception:
        return []
    mon = V._moneda(facts)
    rev, ebit = V._serie(facts, "revenue", mon), V._serie(facts, "ebit", mon)
    pre, intr = V._serie(facts, "pretax", mon), V._serie(facts, "interest", mon)
    out = []
    for y in sorted(rev)[-10:]:
        e = ebit.get(y) if y in ebit else (pre[y] + (intr.get(y) or 0) if y in pre else None)
        if e is not None and rev[y] > 0:
            out.append(e / rev[y])
    return [m for m in out if -0.5 < m < 0.8]


def main():
    rf = rates.rf10()[0]
    tv = json.load(open(TV))
    filas = []
    for t, (sym, grupo, sec_t, crp, tasa, inv) in POSICIONES.items():
        d = tv.get(sym, {})
        base = dict(ticker=t, grupo=grupo)
        if t in ("FNMA", "FMCC"):
            filas.append(dict(base, nota="intervenida por el gobierno: valor según salida de la intervención, no DCF"))
            continue
        precio = d["close"] * (AUDUSD if t == "TPW" else 1)
        mcap = d["market_cap_basic"]
        with contextlib.redirect_stdout(io.StringIO()):
            m2 = V.metricas(sec_t, tasa) if sec_t else None
        cap, motivo = V.cap_regla(m2, VENTAJA.get(t))
        k_rd = (m2 or {}).get("k_rd", 0.0)
        k_sga = (m2 or {}).get("k_sga", 0.0)
        if t in INVESTIGADAS:
            f = INVESTIGADAS[t]
            origen = "ficha investigada"
        else:
            ventas, ebit = d.get("total_revenue_ttm"), d.get("oper_income_ttm")
            hist = margenes_sec(sec_t) if sec_t else []
            m_ttm = ebit / ventas if ventas and ebit is not None else None
            if len(hist) >= 6:
                p25, med, p75 = (float(np.quantile(hist, q)) for q in (0.25, 0.5, 0.75))
                origen = f"historia SEC ({len(hist)} años)"
            elif m_ttm is not None:
                p25, med, p75 = m_ttm * 0.75, m_ttm, m_ttm * 1.25
                origen = "margen TTM ±25% (sin historia en la SEC)"
            else:
                filas.append(dict(base, nota="sin ventas o EBIT"))
                continue
            if med <= 0:
                med, p25, p75 = max(med, 0.02), max(p25, 0.0), max(p75, 0.05)
                origen += "; margen mediano no positivo: se usa 2% base"
            fy, fwd = d.get("total_revenue_fy"), d.get("revenue_forecast_next_fy")
            cons = float(np.clip((fwd / fy - 1) if fy and fwd else 0.03, -0.10, 0.30))
            gt = prob(ventas, 0.0, None)[2] if ventas and ventas > 1e8 else 0.04
            gt = float(np.clip(gt if gt is not None else 0.04, 0.0, 0.15))
            f = Ficha(ticker=t, nombre=t, modelo="FCF", precio=precio, acciones=mcap / precio, ventas=ventas, ebit=ebit,
                      deuda=d.get("total_debt_fq") or 0, caja=d.get("cash_n_short_term_invest_fq") or 0,
                      beta=d.get("beta_5_year") or 1.0, tasa=tasa, inv=inv, crp=crp, fecha_datos="2026-12-01",
                      escenarios=[Escenario("Bajista", 0.25, cons - 0.03, max(gt - 0.01, 0), margen=p25, anios_margen=2),
                                  Escenario("Base", 0.50, cons, gt, margen=med, anios_margen=3),
                                  Escenario("Alcista", 0.25, cons + 0.03, gt + 0.01, margen=p75, anios_margen=3)])
        with contextlib.redirect_stdout(io.StringIO()):
            r = calcular_v2(f, rf, cap, k_rd, k_sga)
        v2 = r["v2"]
        filas.append(dict(base, precio=round(precio, 2), origen=origen, cap=cap, motivo_cap=motivo, k=k_rd + k_sga,
                          upside_v1=r["upside_esperado"], valor_v2=v2["valor_esperado"], upside_v2=v2["upside_esperado"],
                          mifp=v2["mifp"], veredicto_v2=v2["veredicto"], nota=""))
    df = pd.DataFrame(filas).sort_values("upside_v2", ascending=False)
    df.to_csv(OUT, index=False)
    pd.set_option("display.width", 220)
    print(df[["ticker", "grupo", "precio", "upside_v1", "upside_v2", "cap", "mifp", "veredicto_v2", "origen"]].round(3).to_string(index=False))
    return df


if __name__ == "__main__":
    main()
