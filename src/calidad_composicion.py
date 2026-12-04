"""Composición de la cartera calidad + upside contra el SPY, métricas de valuación y riesgo (tracking error, Sharpe).

Uso: python calidad_composicion.py [fecha cartera] -> resultados/calidad/composicion.json
- Pesos del SPY aproximados por capitalización de mercado (TradingView, 4-dic-2026), a nivel compañía (las clases
  GOOG/GOOGL, FOX/FOXA, NWS/NWSA se unen). El SPY real pondera por capitalización flotante: diferencias chicas.
- Métricas de la cartera y del universo (pesos iguales): múltiplos como inversa del promedio de rendimientos (E/P, FCF/P),
  que es el múltiplo de una cartera de pesos iguales; SPY: agregados ponderados por capitalización (Σ precio / Σ ganancia).
- Riesgo: retornos mensuales del backtest (calidad_backtest.py) y ETFs de calidad (QUAL, SPHQ, MOAT) de Yahoo.
"""
import json
import os
import sys

import numpy as np
import pandas as pd

import backtest as BT
import factores as FF
import precios as PR
from pit import ROOT

OUT = os.path.join(ROOT, "resultados", "calidad")
TV = os.path.join(ROOT, "data", "tv_sp500_metricas_2026-12-04.json")
CLASES = {"GOOG": "GOOGL", "FOX": "FOXA", "NWS": "NWSA"}


def metricas(df, w=None):
    """Pesos iguales (w=None) o agregados por capitalización (w='cap')."""
    d = df.copy()
    if w == "cap":
        S = lambda c: d[c].sum(skipna=True)
        ok = lambda c: d[d[c].notna()]
        agg = lambda num, den: ok(den).market_cap_basic.sum() / ok(den)[den].sum() if num == "mcap" else ok(den)[num].sum() / ok(den)[den].sum()
        wcap = d.market_cap_basic / d.market_cap_basic.sum()
        return dict(pe=agg("mcap", "net_income_ttm"), pe_fwd=float((d.market_cap_basic.sum()) / (d.eps_fwd * d.acciones).sum()),
                    pfcf=agg("mcap", "free_cash_flow_ttm"), div=float((wcap * d.dividends_yield_current.fillna(0)).sum() / 100),
                    margen=float(S("oper_income_ttm") / S("total_revenue_ttm")), ev_ebit=float((d.market_cap_basic + d.total_debt_fq.fillna(0) - d.cash_n_short_term_invest_fq.fillna(0)).sum() / S("oper_income_ttm")),
                    roic=float((wcap * d.return_on_invested_capital).sum() / 100), crec=float((wcap * d.total_revenue_yoy_growth_ttm).sum() / 100),
                    beta=float((wcap * d.beta_5_year).sum()), deuda_ebitda=float((d.total_debt_fq.fillna(0) - d.cash_n_short_term_invest_fq.fillna(0)).sum() / S("ebitda_ttm")),
                    mcap_med=float(d.market_cap_basic.median()), n=len(d))
    inv = lambda x: float(1 / x.mean()) if x.mean() > 0 else None
    return dict(pe=inv(d.net_income_ttm / d.market_cap_basic), pe_fwd=inv(d.eps_fwd / d.close),
                pfcf=inv(d.free_cash_flow_ttm / d.market_cap_basic), div=float(d.dividends_yield_current.fillna(0).mean() / 100),
                margen=float((d.oper_income_ttm / d.total_revenue_ttm).mean()),
                ev_ebit=inv(d.oper_income_ttm / (d.market_cap_basic + d.total_debt_fq.fillna(0) - d.cash_n_short_term_invest_fq.fillna(0))),
                roic=float(d.return_on_invested_capital.median() / 100), crec=float(d.total_revenue_yoy_growth_ttm.median() / 100),
                beta=float(d.beta_5_year.mean()), deuda_ebitda=float(((d.total_debt_fq.fillna(0) - d.cash_n_short_term_invest_fq.fillna(0)) / d.ebitda_ttm).median()),
                mcap_med=float(d.market_cap_basic.median()), n=len(d))


def riesgo(M, F, a, b):
    x = M[[a, b]].dropna()
    rf = F["RF"].reindex(x.index).fillna(0)
    dif = x[a] - x[b]
    cg = lambda s: float((1 + s).prod() ** (12 / len(s)) - 1)
    te = float(dif.std() * np.sqrt(12))
    sh = lambda s: float((s - rf).mean() / s.std() * np.sqrt(12))
    return dict(contra=b, desde=str(x.index.min()), hasta=str(x.index.max()), cagr=cg(x[a]), cagr_ref=cg(x[b]), exceso=cg(x[a]) - cg(x[b]),
                te=te, ir=(cg(x[a]) - cg(x[b])) / te, sharpe=sh(x[a]), sharpe_ref=sh(x[b]),
                beta=float(np.cov(x[a], x[b])[0, 1] / x[b].var()), corr=float(x[a].corr(x[b])))


def main(fecha):
    tv = pd.DataFrame(json.load(open(TV)).values()).rename(columns={"name": "ticker"})
    tv["ticker"] = tv.ticker.str.replace(".", "-", regex=False)
    tv["acciones"] = tv.market_cap_basic / tv.close
    tv["eps_fwd"] = tv.earnings_per_share_forecast_next_fy
    s = pd.read_csv(os.path.join(ROOT, "data", "screen_sp500.csv"))[["ticker", "nombre", "sector"]]
    sp = s.merge(tv, on="ticker", how="left", suffixes=("", "_tv"))
    sp["empresa"] = sp.ticker.replace(CLASES)
    emp = sp.drop_duplicates("empresa").copy()    # TradingView informa la capitalización total de la compañía en cada clase
    emp["w_spy"] = emp.market_cap_basic / emp.market_cap_basic.sum()
    C = pd.read_csv(os.path.join(OUT, f"cartera_{fecha}.csv"))
    U = pd.read_csv(os.path.join(OUT, f"universo_{fecha}.csv"))
    C["empresa"] = C.ticker.replace(CLASES)
    wp = C.groupby("empresa").peso.sum()
    emp["w_cart"] = emp.empresa.map(wp).fillna(0)
    activo = float(0.5 * (emp.w_cart - emp.w_spy).abs().sum())
    cart = emp[emp.w_cart > 0].sort_values("w_cart", ascending=False)
    top_spy = emp.sort_values("w_spy", ascending=False).head(15)
    sect = emp.groupby("sector").agg(spy=("w_spy", "sum"), cartera=("w_cart", "sum")).sort_values("spy", ascending=False)
    univ = emp[emp.empresa.isin(U[U.valido].ticker.replace(CLASES))]
    m = dict(cartera=metricas(emp[emp.empresa.isin(C.empresa)]), universo=metricas(univ), spy=metricas(emp.dropna(subset=["market_cap_basic"]), "cap"))
    # Riesgo histórico
    bt = json.load(open(os.path.join(OUT, "backtest.json")))
    M = pd.DataFrame(bt["mensual"]).T
    M.index = pd.PeriodIndex(M.index, freq="M")
    for etf in ("QUAL", "SPHQ", "MOAT"):
        t = PR.a_tabla(etf, PR.bajar(etf)).set_index("mes")["adjclose"].pct_change()
        M[etf] = t.reindex(M.index)
    F = FF.factores()
    rsk = {}
    for tramo, desde in (("2011-2026", "2011-05"), ("2014-2026", "2014-05")):
        Mt = M[M.index >= pd.Period(desde, "M")]
        rsk[tramo] = [riesgo(Mt, F, "Calidad + upside", b) for b in ("SPY", "RSP", "Franquicias (pesos iguales)", "MOAT", "QUAL", "SPHQ")]
        rsk[tramo] += [dict(riesgo(Mt, F, e, "SPY"), serie=e) for e in ("Franquicias (pesos iguales)", "MOAT", "QUAL", "SPHQ")]
    # Tracking error ex ante aproximado de la cartera de hoy vs SPY: con 60 meses de retornos mensuales (Yahoo)
    px = pd.read_parquet(os.path.join(ROOT, "data", "precios", "mensual.parquet"))
    R = px.pivot(index="mes", columns="ticker", values="adjclose").sort_index().pct_change(fill_method=None).tail(60)
    w = C.set_index("ticker").peso
    w = w[w.index.isin(R.columns)]
    w = w / w.sum()
    rc = (R[w.index].fillna(0) * w).sum(axis=1)
    te_ex = float((rc - R["SPY"]).std() * np.sqrt(12))
    res = dict(fecha=fecha, active_share=activo, te_ex_ante=te_ex, te_ex_ante_n=int(len(w)),
               cartera=[dict(ticker=r.ticker if r.empresa not in ("GOOGL",) else "GOOGL+GOOG", nombre=r.nombre, sector=r.sector,
                             w_cart=float(r.w_cart), w_spy=float(r.w_spy)) for r in cart.itertuples()],
               top_spy=[dict(ticker=r.empresa, nombre=r.nombre, w_spy=float(r.w_spy), w_cart=float(r.w_cart)) for r in top_spy.itertuples()],
               sectores=[dict(sector=k, spy=float(v.spy), cartera=float(v.cartera)) for k, v in sect.iterrows()],
               metricas=m, riesgo=rsk, peso_spy_en_cartera=float(cart.w_spy.sum()))
    json.dump(res, open(os.path.join(OUT, "composicion.json"), "w"), indent=1, default=float)
    pd.set_option("display.width", 200)
    print("active share", round(activo, 3), "TE ex ante", round(te_ex, 4), "peso SPY de los nombres", round(cart.w_spy.sum(), 4))
    print(sect.round(3).to_string())
    print(pd.DataFrame(m).round(3).to_string())
    for k, v in rsk.items():
        print("==", k)
        print(pd.DataFrame(v)[["serie", "contra", "desde", "cagr", "cagr_ref", "te", "ir", "sharpe", "sharpe_ref", "beta"]].round(3).to_string())
    return res


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "2026-12-03")
