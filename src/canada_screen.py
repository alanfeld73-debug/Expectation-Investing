"""Screen de Canadá: aproximaciones al S&P/TSX Venture Composite y al S&P/TSX SmallCap con el método del screen.

Uso: python canada_screen.py -> data/canada_screen.csv (y resultados/canada/ con canada_pagina.py)

Universo (S&P no publica la composición; TradingView no informa la pertenencia a índices S&P/TSX):
- "Venture": acciones comunes de la TSX Venture Exchange, capitalización >= C$10 M.
- "SmallCap": acciones comunes de la TSX, capitalización C$100 M - C$1.500 M, precio >= C$1 (rango del índice).
- Fuera: fondos, fideicomisos y REITs en unidades (TradingView los tipifica como "fund") y CDRs.
Filtro del usuario: utilidad neta TTM > 0 y flujo de caja libre TTM > 0 (además ventas y EBIT > 0).
Modelo (igual que screen_sp500): FCF con consenso año 1 (o crecimiento TTM) desacelerando al base rate en 10 años,
margen EBIT TTM, residual NOPAT/WACC; EQUITY para financieras. WACC con Rf UST 10 años (convención) y beta acotada.
Tasa impositiva 26,5% (combinada de Canadá); inversión incremental = default del sector GICS equivalente (SEC).
"""
import datetime as dt
import json
import os
import urllib.request

import numpy as np
import pandas as pd

import defaults_sector as DS
import expectations_screen as E
import rates
import sesgo
from baserates import prob
from pit import ROOT

TAX_CA = 0.265
SPREAD = 0.0125
SECTOR_GICS = {"Electronic Technology": "Information Technology", "Technology Services": "Information Technology",
               "Finance": "Financials", "Energy Minerals": "Energy", "Non-Energy Minerals": "Materials",
               "Process Industries": "Materials", "Producer Manufacturing": "Industrials", "Industrial Services": "Industrials",
               "Transportation": "Industrials", "Commercial Services": "Industrials", "Distribution Services": "Industrials",
               "Health Technology": "Health Care", "Health Services": "Health Care", "Retail Trade": "Consumer Discretionary",
               "Consumer Durables": "Consumer Discretionary", "Consumer Services": "Consumer Discretionary",
               "Consumer Non-Durables": "Consumer Staples", "Utilities": "Utilities", "Communications": "Communication Services"}
COMMODITY = {"Energy Minerals", "Non-Energy Minerals"}


def usdcad():
    try:
        u = "https://query1.finance.yahoo.com/v8/finance/chart/CAD=X?range=5d&interval=1d"
        r = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=30))
        return float(r["chart"]["result"][0]["meta"]["regularMarketPrice"]), "Yahoo CAD=X"
    except Exception:
        return 1.38, "fijo (Yahoo no respondió)"


def universo(fecha):
    d = pd.DataFrame(json.load(open(os.path.join(ROOT, "data", f"tv_canada_{fecha}.json"))))
    d = d[(d.type == "stock") & d.typespecs.apply(lambda x: "preferred" not in (x or []))]
    v = d[(d.exchange == "TSXV") & (d.market_cap_basic >= 10e6)].assign(indice="Venture")
    s = d[(d.exchange == "TSX") & d.market_cap_basic.between(100e6, 1.5e9) & (d.close >= 1)].assign(indice="SmallCap")
    return pd.concat([v, s]).reset_index(drop=True)


def main(fecha=None):
    fecha = fecha or f"{dt.date.today():%Y-%m-%d}"
    E.RF, E.RF_DATE, _ = rates.rf10()
    fx, fx_src = usdcad()
    _, sec = DS.calcular()
    inv_sec = sec.set_index("sector").inv_default
    U = universo(fecha)
    n_univ = U.groupby("indice").size().to_dict()
    filas = []
    for r in U.itertuples():
        base = dict(ticker=r.name, nombre=r.description, indice=r.indice, sector_tv=r.sector, industria=r.industry,
                    precio=r.close, mcap_m=r.market_cap_basic / 1e6, ventas_m=(r.total_revenue_ttm or 0) / 1e6,
                    utilidad_m=(r.net_income_ttm or 0) / 1e6, fcf_m=(r.free_cash_flow_ttm or 0) / 1e6,
                    roic=(r.return_on_invested_capital or np.nan) / 100, roe_tv=(r.return_on_equity or np.nan) / 100,
                    vol_diario_k=(r.average_volume_30d_calc or 0) * r.close / 1e3, pe=r.price_earnings_ttm,
                    p_fcf=r.market_cap_basic / r.free_cash_flow_ttm if (r.free_cash_flow_ttm or 0) > 0 else None,
                    div=(r.dividends_yield_current or 0) / 100)
        rentable = (r.net_income_ttm or 0) > 0 and (r.free_cash_flow_ttm or 0) > 0
        base["pasa_filtro"] = rentable
        if not rentable:
            filas.append(dict(base, nota="no rentable o FCF TTM <= 0"))
            continue
        flags = []
        gics = SECTOR_GICS.get(r.sector)
        model = "EQUITY" if r.sector == "Finance" else "FCF"
        sales, ebit = r.total_revenue_ttm, r.oper_income_ttm
        beta = min(max(r.beta_5_year if pd.notna(r.beta_5_year) else 1.0, 0.8), 1.8)
        ke = E.RF + beta * E.ERP
        debt = r.total_debt_fq if pd.notna(r.total_debt_fq) else 0
        cash = r.cash_n_short_term_invest_fq if pd.notna(r.cash_n_short_term_invest_fq) else 0
        if model == "EQUITY":
            eq = r.total_equity_fq
            if not eq or eq <= 0:
                filas.append(dict(base, nota="financiera sin patrimonio positivo"))
                continue
            roe = float(np.clip(r.net_income_ttm / eq, 0.05, 0.30))
            wacc, nd = ke, 0.0
        else:
            if not sales or sales <= 0 or ebit is None or ebit <= 0:
                filas.append(dict(base, nota="sin ventas o EBIT <= 0"))
                continue
            kd = (E.RF + SPREAD) * (1 - TAX_CA)
            wd = debt / (debt + r.market_cap_basic)
            wacc, nd, roe = (1 - wd) * ke + wd * kd, debt - cash, 0.15
        fy, fwd = r.total_revenue_fy, r.revenue_forecast_next_fy
        if pd.notna(fwd) and fy:
            g_ref = fwd / fy - 1
        else:
            g_ref = (r.total_revenue_yoy_growth_ttm if pd.notna(r.total_revenue_yoy_growth_ttm) else 5) / 100
            flags.append("sin consenso: g = crecimiento TTM")
        if fy and sales and model == "FCF":
            salto = sales / fy - 1
            if salto > max(g_ref, 0) + 0.15 or salto < min(g_ref, 0) - 0.15:
                flags.append(f"[revisar] TTM {salto:+.0%} vs último FY: posible M&A")
        if g_ref > 0.30:
            flags.append(f"[revisar] crecimiento año 1 {g_ref:+.0%}")
        g_ref = max(min(g_ref, 0.60), -0.10)
        if r.sector in COMMODITY:
            flags.append("commodity: margen a precios actuales")
        c = E.Co(t=r.name, model=model, price=r.close, mcap=r.market_cap_basic, sales0=sales or 0.0,
                 m0=(ebit / sales) if sales and ebit else 0.0, tax=TAX_CA, inv=float(inv_sec.get(gics, inv_sec.median())),
                 wacc=wacc, ke=ke, net_debt=nd, g_ref=g_ref, m_target=(ebit / sales) if sales and ebit else 0.0, ramp=0,
                 ni0=r.net_income_ttm, roe=roe, flags=flags)
        gt = prob(c.sales0 / fx, 0.0, None)[2] if c.sales0 > 0 else None
        c.g_term = float(np.clip(gt, 0.0, 0.15)) if gt is not None else None
        if gt is None:
            flags.append("ventas < US$100 M: base rate 4%")
        v = c.value_per_share(c.fade_path())
        if c.steady_state_share() > 1.5:
            flags.append(f"[revisar] valor sin crecimiento = {c.steady_state_share():.0%} del EV")
        gi = c.implied_g()
        filas.append(dict(base, modelo=model, margen_ebit=c.m0 if model == "FCF" else None, roe=roe if model == "EQUITY" else None,
                          wacc=wacc, beta=beta, g_ref=g_ref, g_term=c.g_term, g_impl=gi, mifp=c.mifp(), ss_share=c.steady_state_share(),
                          valor=v, brecha=v / c.price - 1, brecha_4=v / c.price - 1,
                          ey=(c.ni0 / c.mcap) if model == "EQUITY" else c.sales0 * c.m0 * (1 - c.tax) / c.ev, p_base_rate=None,
                          nota="; ".join(flags)))
    df = pd.DataFrame(filas)
    df["quintil"] = np.nan
    for ind, g in df.groupby("indice"):
        ok = g.brecha.notna() & ~g.nota.fillna("").str.contains("[revisar]", regex=False)
        df.loc[g[ok].index, "quintil"] = sesgo.quintil(g[ok].brecha)
        cal = g[ok & (g.roic >= 0.20)]
        df.loc[cal.index, "calidad"] = True
        df.loc[cal.index, "tercio_calidad"] = pd.qcut(cal.brecha.rank(ascending=False, method="first"), 3, labels=[1, 2, 3]).astype(int) if len(cal) >= 3 else 1
    df["rf"], df["rf_fecha"], df["usdcad"], df["fecha"] = E.RF, str(E.RF_DATE), fx, fecha
    df = df.sort_values(["indice", "brecha"], ascending=[True, False])
    df.to_csv(os.path.join(ROOT, "data", "canada_screen.csv"), index=False)
    meta = dict(fecha=fecha, rf=E.RF, rf_fecha=str(E.RF_DATE), usdcad=fx, usdcad_fuente=fx_src, n_universo=n_univ,
                n_filtro=df[df.pasa_filtro].groupby("indice").size().to_dict(),
                n_valido=df[df.quintil.notna()].groupby("indice").size().to_dict())
    os.makedirs(os.path.join(ROOT, "resultados", "canada"), exist_ok=True)
    json.dump(meta, open(os.path.join(ROOT, "resultados", "canada", "meta.json"), "w"), indent=1)
    print(meta)
    pd.set_option("display.width", 250)
    for ind in ("Venture", "SmallCap"):
        q = df[(df.indice == ind) & (df.quintil == 1)]
        print(f"\n== {ind} Q1 ({len(q)})")
        print(q[["ticker", "nombre", "sector_tv", "precio", "mcap_m", "brecha", "margen_ebit", "roe", "roic", "g_ref", "pe", "p_fcf", "vol_diario_k", "nota"]].round(2).to_string(max_colwidth=28))
    return df


if __name__ == "__main__":
    main()
