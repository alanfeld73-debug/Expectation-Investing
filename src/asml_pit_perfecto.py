"""ASML point-in-time con previsión perfecta: ventas y márgenes realizados (2026: guía; 2027+: escenario base de la investigación).
Separa error de pronóstico de error de la maquinaria de valuación. Uso: python asml_pit_perfecto.py (después de asml_pit.py)."""
import pandas as pd, json
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import sec, v2_datos as V, asml_pit as AP, ficha as FI
from ficha import Escenario as S, Ficha
D = pd.read_csv(ROOT + "/resultados/asml/asml_pit.csv").set_index("fecha")
v = {2014: 5.86, 2015: 6.29, 2016: 6.88, 2017: 8.96, 2018: 10.94, 2019: 11.82, 2020: 13.98, 2021: 18.61, 2022: 21.17, 2023: 27.56, 2024: 28.26, 2025: 32.67, 2026: 44.5}
g = {y: v[y] / v[y - 1] - 1 for y in range(2015, 2027)}
g.update({2027: 0.18, 2028: 0.08, 2029: -0.05, 2030: 0.05, 2031: 0.07})
mg = {2016: .256, 2017: .272, 2018: .271, 2019: .236, 2020: .29, 2021: .363, 2022: .307, 2023: .328, 2024: .319, 2025: .346, 2026: .417}
mg.update({y: .42 for y in range(2027, 2032)})
fx = AP._serie_fred("DEXUSEU")
facts = sec.companyfacts(sec.cik("ASML"))["facts"]
out = {}
for fecha, y0 in [("2016-03", 2015), ("2018-12", 2017), ("2019-03", 2018), ("2022-09", 2021)]:
    row = D.loc[fecha]; X = float(fx[pd.Period(fecha, "M")])
    path = [g[y] for y in range(y0 + 1, y0 + 11)]; marg = sum(mg[y] for y in range(y0 + 1, y0 + 11)) / 10
    as_of = str(pd.Period(fecha, "M").end_time.date())
    s = {k: V._serie(facts, k, "EUR", as_of) for k in ("revenue", "ebit", "cash", "st_invest", "debt_cur")}
    fy = sorted(s["revenue"])[-1]
    deuda = (AP._tag(facts, ["LongTermDebt"], "EUR", as_of, False).get(fy) or (AP._tag(facts, ["LongTermDebtNoncurrent"], "EUR", as_of, False).get(fy, 0) + (s["debt_cur"].get(fy) or 0)))
    caja = (s["cash"].get(fy) or 0) + (s["st_invest"].get(fy) or 0)
    acc = AP._tag(facts, ["WeightedAverageNumberOfDilutedSharesOutstanding"], "shares", as_of, True)[fy]
    res = []
    for cap, beta in ((10, row.beta_propia), (20, row.beta_ind), (25, row.beta_ind), (20, 0.8)):
        e = S("Base", 1.0, path[0], 0.04, margen=marg, anios_margen=3, trayectoria=path)
        f = Ficha(ticker="ASML", nombre="ASML", modelo="FCF", precio=row.precio, acciones=acc, ventas=s["revenue"][fy] * X, ebit=s["ebit"][fy] * X,
                  deuda=deuda * X, caja=caja * X, beta=beta, tasa=0.15, inv=0.26, escenarios=[e])
        c = FI.co_escenario(FI.construir_co(f, row.rf), e)
        val = FI.valor_v2(c, e, cap, 0.13, 0.012)
        res.append(dict(cap=cap, beta=round(float(beta), 2), wacc=round(c.wacc, 4), valor=round(val), upside=round(val / row.precio - 1, 2)))
    out[fecha] = dict(precio=round(row.precio), margen=round(marg, 3), cagr=round(float((1 + pd.Series(path)).prod() ** 0.1 - 1), 3), res=res, exceso36=row.exceso_36m)
    print(fecha, out[fecha])
json.dump(out, open(ROOT + "/resultados/asml/asml_pit_perfecto.json", "w"), indent=1)
