"""Backtest de la versión 3 (PREREGISTRO_V3.md): persistencia (R1) contra reversión a la media (R0) en franquicias.

Uso: python v3_backtest.py  -> data/backtest/v3_brechas.parquet, v3_mensual.csv, v3_resultado.json

Mismo universo, precios y datos point-in-time que historico.py; solo cambia la regla de crecimiento.
"""
import contextlib
import io
import json
import os
from types import SimpleNamespace

import numpy as np
import pandas as pd

import backtest as BT
import expectations_screen as E
import factores as FF
import fundamentals as F
import screen_sp500 as SP
from baserates import prob
from ficha import ajuste_intangibles
from historico import ajustar_acciones, betas, rf_en
from pit import ROOT
from universo_bt import FECHAS

DIR = os.path.join(ROOT, "data", "backtest")
MIN_ANIOS = 6   # ejercicios mínimos de ROIC (pre-registro); calidad_backtest.py usa 3 para extender a 2011-2013 (exploratorio)


def roic_hist(g, tasa):
    """ROIC anual (últimos 10 ejercicios) de un panel de un ticker ordenado por cierre."""
    g = g.dropna(subset=["revenue"]).tail(10)
    out = []
    for x in g.itertuples():
        ebit = x.ebit if pd.notna(x.ebit) else (x.pretax + (x.interest if pd.notna(x.interest) else 0) if pd.notna(x.pretax) else None)
        if ebit is None or pd.isna(x.assets) or pd.isna(x.liab_cur):
            continue
        z = lambda v: 0.0 if pd.isna(v) else v
        cap = x.assets - z(x.cash) - z(x.st_invest) - (x.liab_cur - z(x.debt_cur))
        if cap > 0:
            out.append(ebit * (1 - tasa) / cap)
    return np.array(out)


def cagr10(g):
    g = g.dropna(subset=["revenue"])
    g = g[g.revenue > 0].tail(11)
    if len(g) < 7:
        return None
    anios = (g.end.iloc[-1] - g.end.iloc[0]).days / 365.25
    return float((g.revenue.iloc[-1] / g.revenue.iloc[0]) ** (1 / anios) - 1)


def path_r1(g, gt, n):
    p = [g] * 5 + [g + (gt - g) * k / 5 for k in range(1, 6)]
    return (p + [gt] * max(0, n - 10))[:n]


def fecha(t, u, px, precios=None, mes_px=None):
    """precios (ticker -> precio) y mes_px: para armar una cartera en vivo con precios del día y betas/splits hasta mes_px."""
    mes = mes_px if mes_px is not None else t.to_period("M")
    E.RF = rf_en(t)
    miembros = u[(u.fecha == t.date().isoformat()) & u.ticker.notna()]
    met = F.metricas_compania(as_of=t).set_index("ticker")
    met = met[met.index.isin(miembros.ticker)]
    panel = F.tabla_anual(as_of=t)
    panel = panel[panel.ticker.isin(miembros.ticker)]
    m2 = miembros.merge(met, left_on="ticker", right_index=True, how="left")
    sec = m2.groupby("sector").agg(tax_default=("tax_rate", "median"), inv_default=("inv_rate", "median"))
    sec = sec.fillna({"tax_default": m2.tax_rate.median(), "inv_default": m2.inv_rate.median()})
    saldos = {c: F.ultimo_saldo(c, t) for c in ("debt_cur", "debt_lt", "cash", "st_invest", "equity")}
    acc_bal = F.ultimo_saldo("shares_out", t, con_fecha=True)
    fs = px.pivot(index="mes", columns="ticker", values="factor_split").sort_index()
    p_mes = px[px.mes == mes].set_index("ticker")
    b = betas(px, mes)
    b_sector = miembros.assign(beta=miembros.ticker.map(b)).groupby("sector").beta.median()
    paneles = dict(tuple(panel.groupby("ticker")))
    filas = []
    for r in miembros.itertuples():
        tiene_px = (r.ticker in precios.index) if precios is not None else (r.ticker in p_mes.index)
        if not tiene_px or r.ticker not in met.index or r.ticker not in paneles:
            continue
        if r.subindustria in SP.EQUITY_SUBIND or r.sector in SP.EQUITY_SECTOR:
            continue
        m = met.loc[r.ticker]
        pt = paneles[r.ticker].sort_values("end")
        tasa = m.tax_rate if pd.notna(m.get("tax_rate")) else float(sec.loc[r.sector, "tax_default"])
        ro = roic_hist(pt, tasa)
        if len(ro) < MIN_ANIOS:
            continue
        rmed, f12, f15 = float(np.median(ro)), float((ro >= 0.12).mean()), float((ro >= 0.15).mean())
        if not (rmed >= 0.20 and f12 >= 0.8):
            continue
        cap = 20 if (rmed >= 0.30 and f15 >= 0.9) else 15
        precio = float(precios[r.ticker]) if precios is not None else float(p_mes.loc[r.ticker, "close"] * p_mes.loc[r.ticker, "factor_split"])
        acc = None
        if r.ticker in acc_bal.index:
            acc = ajustar_acciones(acc_bal.loc[r.ticker, "val"], acc_bal.loc[r.ticker, "end"], mes, fs, r.ticker)
        acc_fy = ajustar_acciones(m.acciones_fy, m.fy_end, mes, fs, r.ticker) if pd.notna(m.get("acciones_fy")) else None
        if not acc or (acc_fy and not 0.5 <= acc / acc_fy <= 2):
            acc = acc_fy
        if not acc or pd.isna(m.ventas_fy) or pd.isna(m.get("g_fy")) or pd.isna(m.ebit_fy) or m.ebit_fy <= 0:
            continue
        beta = float(b_sector.get(r.sector)) if cap == 20 and pd.notna(b_sector.get(r.sector)) else b.get(r.ticker)
        g = lambda c: float(saldos[c].get(r.ticker, 0) or 0)
        d = dict(close=precio, market_cap_basic=precio * acc, total_revenue_ttm=m.ventas_fy, oper_income_ttm=m.ebit_fy,
                 net_income_ttm=m.ni_fy, total_debt_fq=g("debt_cur") + g("debt_lt"), cash_n_short_term_invest_fq=g("cash") + g("st_invest"),
                 beta_5_year=beta, total_equity_fq=g("equity") or None,
                 total_revenue_fy=m.ventas_fy / (1 + m.g_fy), revenue_forecast_next_fy=m.ventas_fy)
        rr = SimpleNamespace(ticker=r.ticker, sector=r.sector, subindustria=r.subindustria if isinstance(r.subindustria, str) else "")
        sd = SimpleNamespace(tax_default=float(sec.loc[r.sector, "tax_default"]), inv_default=float(sec.loc[r.sector, "inv_default"]))
        c, flags = SP.construir(rr, d, sd, dict(ventas_fy=m.ventas_fy, cagr3=m.get("cagr3")))
        if c is None or c.model != "FCF":
            continue
        gt = prob(c.sales0, 0.0, c.g_hist)[2] if c.sales0 > 0 else None
        c.g_term = float(np.clip(gt, *SP.G_TERM_CLIP)) if gt is not None else None
        last = pt.dropna(subset=["revenue"]).iloc[-1]
        k_rd = (last.rd / last.revenue) if pd.notna(last.rd) and last.revenue > 0 else 0.0
        k_sga = 0.30 * (last.sga / last.revenue) if pd.notna(last.sga) and last.revenue > 0 else 0.0
        g10 = cagr10(pt)
        if g10 is None:
            if MIN_ANIOS >= 6:
                continue
            g10 = c.g_ref   # extensión exploratoria: R1 no se evalúa, solo hace falta para no descartar a la compañía
        g1 = float(np.clip(g10, 0.0, 0.25))
        gterm = E.G_TERMINAL if c.g_term is None else c.g_term
        try:
            p0, p1 = c.fade_path(cap), path_r1(g1, gterm, cap)
            v0 = (c.op_value(p0) + ajuste_intangibles(c, p0, k_rd, k_sga) - c.net_debt) / c.mcap * c.price
            v1 = (c.op_value(p1) + ajuste_intangibles(c, p1, k_rd, k_sga) - c.net_debt) / c.mcap * c.price
        except (ZeroDivisionError, OverflowError, ValueError):
            continue
        filas.append(dict(fecha=t, ticker=r.ticker, sector=r.sector, precio=precio, roic_med=rmed, cap=cap, beta=beta,
                          wacc=c.wacc, g_r0=c.g_ref, g_r1=g1, g_term=gterm, margen=c.m0, brecha_r0=v0 / precio - 1,
                          brecha_r1=v1 / precio - 1, nota="; ".join(flags)))
    df = pd.DataFrame(filas)
    if not df.empty:
        ok = ~df.nota.str.contains("[revisar]", regex=False)
        for k in ("r0", "r1"):
            df[f"tercio_{k}"] = np.nan
            df.loc[ok, f"tercio_{k}"] = pd.qcut(df.loc[ok, f"brecha_{k}"].rank(method="first", ascending=False), 3, labels=[1, 2, 3]).astype(float)
        df["valido"] = ok
    return df


def main():
    u = pd.read_csv(os.path.join(ROOT, "data", "universo", "universo_bt.csv"))
    px = pd.read_parquet(os.path.join(ROOT, "data", "precios", "mensual.parquet"))
    partes = []
    for t in FECHAS:
        with contextlib.redirect_stdout(io.StringIO()):
            df = fecha(t, u, px)
        partes.append(df)
        print(f"[v3] {t.date()}: {len(df)} franquicias", flush=True)
    B = pd.concat(partes)
    B.to_parquet(os.path.join(DIR, "v3_brechas.parquet"), index=False)
    return evaluar(B, px)


def evaluar(B, px):
    R = BT.retornos_mensuales(px)
    B = B.reset_index(drop=True)
    V = B[B.valido.fillna(False).astype(bool)].reset_index(drop=True)
    fechas = sorted(V.fecha.unique())
    meses = [pd.Timestamp(f).to_period("M") for f in fechas]

    def armar(filtro):
        return [(m, list(d[filtro(d)].ticker)) for f, m in zip(fechas, meses) for d in [V[V.fecha == f]]]
    C = {"R1 tercio 1": BT.cartera(R, armar(lambda d: d.tercio_r1 == 1), "R1"),
         "R0 tercio 1": BT.cartera(R, armar(lambda d: d.tercio_r0 == 1), "R0"),
         "R1 tercio 3": BT.cartera(R, armar(lambda d: d.tercio_r1 == 3), "R1t3"),
         "Franquicias (pesos iguales)": BT.cartera(R, armar(lambda d: d.tercio_r1.notna()), "U")}
    ini = C["R1 tercio 1"].index.min()
    C["SPY"] = R["SPY"].loc[R.index >= ini]
    C["RSP"] = R["RSP"].loc[R.index >= ini]
    M = pd.DataFrame(C).dropna(subset=["R1 tercio 1", "SPY"])
    M.to_csv(os.path.join(DIR, "v3_mensual.csv"))
    A = M.apply(BT.anual)
    completos = [y for y in A.index if (M.index.year == y).sum() == 12]
    Ac = A.loc[completos]
    cg = lambda x: float((1 + x).prod() ** (12 / len(x)) - 1)
    Fct = FF.factores()
    reg = FF.alfa(M["R1 tercio 1"] - M["Franquicias (pesos iguales)"], Fct)
    reg0 = FF.alfa(M["R0 tercio 1"] - M["Franquicias (pesos iguales)"], Fct)
    gana_u = int((Ac["R1 tercio 1"] > Ac["Franquicias (pesos iguales)"]).sum())
    c1 = bool(gana_u >= 0.6 * len(completos) and cg(M["R1 tercio 1"]) > cg(M["Franquicias (pesos iguales)"]))
    c2 = bool(cg(M["R1 tercio 1"]) > cg(M["R0 tercio 1"]))
    c3 = bool(reg.loc["alfa", "coef"] > 0 and reg.loc["alfa", "t"] >= 1.5)
    # Tasa de acierto a 3 años: brecha >= 0 y luego le gana al SPY
    adj = px.pivot(index="mes", columns="ticker", values="adjclose").sort_index()
    acierto = {}
    for k in ("r0", "r1"):
        hits = []
        for f, m in zip(fechas, meses):
            q = m + 36
            if q not in adj.index:
                continue
            d = V[(V.fecha == f) & (V[f"brecha_{k}"] >= 0)]
            spy = adj.loc[q, "SPY"] / adj.loc[m, "SPY"] - 1
            for tk in d.ticker:
                if tk in adj.columns and pd.notna(adj.loc[m, tk]) and pd.notna(adj.loc[q, tk]):
                    hits.append(adj.loc[q, tk] / adj.loc[m, tk] - 1 > spy)
        acierto[k] = dict(n=len(hits), tasa=float(np.mean(hits)) if hits else None)
    base3 = []
    for f, m in zip(fechas, meses):
        q = m + 36
        if q not in adj.index:
            continue
        spy = adj.loc[q, "SPY"] / adj.loc[m, "SPY"] - 1
        for tk in V[V.fecha == f].ticker:
            if tk in adj.columns and pd.notna(adj.loc[m, tk]) and pd.notna(adj.loc[q, tk]):
                base3.append(adj.loc[q, tk] / adj.loc[m, tk] - 1 > spy)
    por_fecha = V.groupby("fecha").agg(n=("ticker", "size"), med_r0=("brecha_r0", "median"), med_r1=("brecha_r1", "median"),
                                       baratas_r0=("brecha_r0", lambda x: int((x >= 0.2).sum())),
                                       baratas_r1=("brecha_r1", lambda x: int((x >= 0.2).sum())))
    res = dict(desde=str(M.index.min()), hasta=str(M.index.max()), anios_completos=len(completos),
               criterio1=dict(gana_universo=gana_u, de=len(completos), cumple=c1),
               criterio2=dict(cagr_r1=cg(M["R1 tercio 1"]), cagr_r0=cg(M["R0 tercio 1"]), cumple=c2),
               criterio3=dict(alfa_anual=float(reg.loc["alfa", "coef"] * 12), t=float(reg.loc["alfa", "t"]), cumple=c3,
                              cargas={k: float(reg.loc[k, "coef"]) for k in reg.index if k != "alfa"},
                              r0_alfa_anual=float(reg0.loc["alfa", "coef"] * 12), r0_t=float(reg0.loc["alfa", "t"])),
               aprobado=bool(c1 and c2 and c3),
               gana_spy_r1=int((Ac["R1 tercio 1"] > Ac["SPY"]).sum()),
               cagr={c: cg(M[c]) for c in M.columns},
               stats={c: BT.stats(M[c], Fct["RF"]) for c in M.columns},
               acierto_3a=acierto, acierto_base_3a=dict(n=len(base3), tasa=float(np.mean(base3)) if base3 else None),
               anual=Ac.round(5).to_dict(), por_fecha=por_fecha.reset_index().astype({"fecha": str}).to_dict("records"))
    with open(os.path.join(DIR, "v3_resultado.json"), "w") as fh:
        json.dump(res, fh, indent=1, default=str)
    pd.set_option("display.width", 200)
    print(Ac.round(3).to_string())
    print(por_fecha.round(3).to_string())
    print(json.dumps({k: res[k] for k in ("criterio1", "criterio2", "criterio3", "aprobado", "gana_spy_r1", "cagr", "acierto_3a",
                                          "acierto_base_3a")}, indent=1, default=str))
    return res


if __name__ == "__main__":
    import sys
    if "--evaluar" in sys.argv:
        evaluar(pd.read_parquet(os.path.join(DIR, "v3_brechas.parquet")),
                pd.read_parquet(os.path.join(ROOT, "data", "precios", "mensual.parquet")))
    else:
        main()
