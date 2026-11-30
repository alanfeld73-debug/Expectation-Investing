"""Método completo SISTEMÁTICO sobre el quintil 1 del screen (pasos 1-3 con reglas fijas, sin juicio del analista).

Uso: python q1_sistematico.py  -> data/q1_sistematico.csv

Para cada compañía del Q1 (data/screen_sp500.csv) arma una Ficha con:
- Datos actuales de TradingView (precio, market cap, deuda, caja, beta, ventas TTM, consenso).
- Normalización por historia propia (SEC, últimos 10 ejercicios): margen EBIT normal = mediana; bajista = percentil 25;
  alcista = percentil 75. EBIT sin línea operativa: resultado antes de impuestos + intereses. EQUITY: ROE en vez de margen
  y utilidad normal = patrimonio x ROE mediano.
- Crecimiento: año 1 = consenso (base), consenso - 3 pp (bajista), consenso + 3 pp (alcista); año 10 = mediana del base
  rate de su tamaño y crecimiento previo (base), -1 pp (bajista), +1 pp (alcista).
- Probabilidades 25 / 50 / 25. Margen de seguridad 20%.
Requiere al menos 6 ejercicios con margen. Es un filtro: las que pasen se verifican con investigación.
"""
import io
import contextlib
import json
import glob
import os

import numpy as np
import pandas as pd

import fundamentals as F
import rates
from baserates import prob
from ficha import Escenario, Ficha, calcular

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data", "q1_sistematico.csv")
ANIOS = 10
MIN_ANIOS = 6


def historia():
    p = F.tabla_anual()
    p["ebit_x"] = p.ebit.where(p.ebit.notna(), p.pretax + p.interest.fillna(0))
    p["margen"] = p.ebit_x / p.revenue
    p["roe"] = p.net_income / p.equity
    return p


def main():
    rf = rates.rf10()[0]
    sc = pd.read_csv(os.path.join(ROOT, "data", "screen_sp500.csv"))
    q1 = sc[sc.quintil == 1]
    tv = json.load(open(sorted(glob.glob(os.path.join(ROOT, "data", "tv_sp500_*.json")))[-1]))
    co = pd.read_csv(os.path.join(ROOT, "data", "defaults_compania.csv")).set_index("ticker")
    sec = pd.read_csv(os.path.join(ROOT, "data", "defaults_sector.csv")).set_index("sector")
    h = historia()
    filas = []
    for r in q1.itertuples():
        t = r.ticker
        d = tv.get(t, {})
        g = h[h.ticker == t].sort_values("end").tail(ANIOS)
        base = dict(ticker=t, nombre=r.nombre, sector=r.sector, modelo=r.modelo, brecha_screen=r.brecha)
        precio, mcap = d.get("close"), d.get("market_cap_basic")
        if not precio or not mcap:
            filas.append(dict(base, nota="sin precio"))
            continue
        tasa = co.tax_rate.get(t, np.nan)
        tasa = float(np.clip(tasa, 0.10, 0.30)) if pd.notna(tasa) else float(sec.loc[r.sector, "tax_default"])
        inv = co.inv_rate.get(t, np.nan)
        inv_sec = float(sec.loc[r.sector, "inv_default"])
        inv = float(np.clip(inv, 0.0, 1.5)) if pd.notna(inv) and inv > 0 else inv_sec
        g_hist3 = co.cagr3.get(t, np.nan)
        g_hist3 = None if pd.isna(g_hist3) else float(g_hist3)
        fy, fwd = d.get("total_revenue_fy"), d.get("revenue_forecast_next_fy")
        cons = (fwd / fy - 1) if fy and fwd else (d.get("total_revenue_yoy_growth_ttm") or 3) / 100
        cons = float(np.clip(cons, -0.10, 0.30))
        ventas = d.get("total_revenue_ttm") or fy
        gt = prob(ventas, 0.0, g_hist3)[2] if ventas and ventas > 1e8 else 0.04
        gt = float(np.clip(gt if gt is not None else 0.04, 0.0, 0.15))
        if r.modelo == "EQUITY":
            serie = g.roe.dropna()
            serie = serie[(serie > -0.5) & (serie < 1.0)]
            eq = d.get("total_equity_fq")
            if len(serie) < MIN_ANIOS or not eq or eq <= 0:
                filas.append(dict(base, nota=f"historia insuficiente ({len(serie)} años de ROE)"))
                continue
            p25, med, p75 = (float(serie.quantile(q)) for q in (0.25, 0.5, 0.75))
            if med <= 0.02:
                filas.append(dict(base, nota="ROE mediano <= 2%"))
                continue
            ni_norm = eq * med
            f = Ficha(ticker=t, nombre=r.nombre, modelo="EQUITY", precio=precio, acciones=mcap / precio, ventas=0, ebit=0,
                      deuda=0, caja=0, beta=d.get("beta_5_year") or 1.0, tasa=tasa, inv=0, utilidad=ni_norm,
                      roe=med, fecha_datos="2026-11-30",
                      escenarios=[Escenario("Bajista", 0.25, cons - 0.03, max(gt - 0.01, 0), roe=max(p25, 0.04)),
                                  Escenario("Base", 0.50, cons, gt, roe=med),
                                  Escenario("Alcista", 0.25, cons + 0.03, gt + 0.01, roe=p75)])
            extra = dict(roe_p25=p25, roe_med=med, roe_p75=p75, utilidad_ttm=d.get("net_income_ttm"), utilidad_norm=ni_norm)
        else:
            serie = g.margen.dropna()
            serie = serie[(serie > -0.5) & (serie < 0.8)]
            ebit = d.get("oper_income_ttm")
            if len(serie) < MIN_ANIOS or not ventas or ebit is None:
                filas.append(dict(base, nota=f"historia insuficiente ({len(serie)} años de margen)"))
                continue
            p25, med, p75 = (float(serie.quantile(q)) for q in (0.25, 0.5, 0.75))
            if med <= 0:
                filas.append(dict(base, nota="margen mediano <= 0"))
                continue
            debt, cash = d.get("total_debt_fq") or 0, d.get("cash_n_short_term_invest_fq") or 0
            # El año base arranca en el margen TTM y converge al margen del escenario
            f = Ficha(ticker=t, nombre=r.nombre, modelo="FCF", precio=precio, acciones=mcap / precio, ventas=ventas,
                      ebit=ebit, deuda=debt, caja=cash, beta=d.get("beta_5_year") or 1.0, tasa=tasa, inv=inv,
                      g_hist3=g_hist3, fecha_datos="2026-11-30",
                      escenarios=[Escenario("Bajista", 0.25, cons - 0.03, max(gt - 0.01, 0), margen=p25, anios_margen=2),
                                  Escenario("Base", 0.50, cons, gt, margen=med, anios_margen=3),
                                  Escenario("Alcista", 0.25, cons + 0.03, gt + 0.01, margen=p75, anios_margen=3)])
            extra = dict(margen_ttm=ebit / ventas, margen_p25=p25, margen_med=med, margen_p75=p75, inv=inv)
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                res = calcular(f, rf)
        except Exception as e:
            filas.append(dict(base, nota=f"error de cálculo: {e}"))
            continue
        filas.append(dict(base, precio=precio, mcap_bn=mcap / 1e9, tasa=tasa, consenso=cons, g10=gt, anios=len(serie),
                          **extra, valor_bajista=res["escenarios"][0]["valor"], valor_base=res["escenarios"][1]["valor"],
                          valor_alcista=res["escenarios"][2]["valor"], valor_esperado=res["valor_esperado"],
                          upside_esperado=res["upside_esperado"], precio_entrada=res["precio_entrada"],
                          g_impl=res.get("g_impl"), p_base_rate=res.get("p_base_rate"), veredicto=res["veredicto"], nota=""))
    df = pd.DataFrame(filas).sort_values("upside_esperado", ascending=False)
    df.to_csv(OUT, index=False)
    ok = df.upside_esperado.notna()
    print(f"Q1: {len(df)} | analizadas {ok.sum()} | upside esperado > 25%: {(df.upside_esperado > 0.25).sum()} | "
          f"> 20% (compra): {(df.upside_esperado >= 0.20).sum()}")
    print(df[~ok][["ticker", "nota"]].to_string(index=False))
    return df


if __name__ == "__main__":
    main()
