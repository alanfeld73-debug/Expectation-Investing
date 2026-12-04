"""Página del backtest de calidad + upside: resultados/calidad/backtest.html (gráfico de evolución, alfa explicado)."""
import json
import os

from pit import ROOT

OUT = os.path.join(ROOT, "resultados", "calidad")
R = json.load(open(os.path.join(OUT, "backtest.json")))
T = R["tramos"]["2011-2026 (con extensión)"]
T14 = R["tramos"]["2014-2026 (pre-registro)"]
reg = {x["nombre"]: x for x in T["regresiones"]}
reg14 = {x["nombre"]: x for x in T14["regresiones"]}
curva = [{"m": "2011-04", "C": 100, "U": 100, "S": 100, "R": 100}] + [
    {"m": k, "C": v["Calidad + upside"], "U": v["Franquicias (pesos iguales)"], "S": v["SPY"], "R": v["RSP"]} for k, v in R["curva"].items()]
anual = [{"y": int(y), "C": v["Calidad + upside"], "U": v["Franquicias (pesos iguales)"], "S": v["SPY"], "R": v["RSP"],
          "completo": int(y) in R["completos"]} for y, v in R["anual"].items()]
D = dict(curva=curva, anual=anual, n=R["n_por_fecha"], nc=R["n_cartera"])
st = T["stats"]
pct = lambda x, d=1: f"{x * 100:.{d}f}%".replace(".", ",")
sg = lambda x, d=1: ("+" if x >= 0 else "−") + pct(abs(x), d)
comp = R["completos"]
gana = {b: sum(R["anual"][str(y)]["Calidad + upside"] > R["anual"][str(y)][b] for y in comp) for b in ("SPY", "RSP", "Franquicias (pesos iguales)")}
ru = reg["contra el universo de franquicias"]
rabs = reg["contra la tasa libre de riesgo (alfa absoluto)"]
runi = reg["universo de franquicias contra la tasa libre de riesgo"]
fin = curva[-1]
V = {
    "__DATA__": json.dumps(D),
    "__CC__": pct(st["Calidad + upside"]["cagr"]), "__CU__": pct(st["Franquicias (pesos iguales)"]["cagr"]),
    "__CS__": pct(st["SPY"]["cagr"]), "__CR__": pct(st["RSP"]["cagr"]),
    "__FC__": f"{fin['C']:,.0f}".replace(",", "."), "__FU__": f"{fin['U']:,.0f}".replace(",", "."),
    "__FS__": f"{fin['S']:,.0f}".replace(",", "."), "__FR__": f"{fin['R']:,.0f}".replace(",", "."),
    "__DDC__": pct(st["Calidad + upside"]["max_dd"]), "__DDS__": pct(st["SPY"]["max_dd"]),
    "__GS__": str(gana["SPY"]), "__GR__": str(gana["RSP"]), "__GU__": str(gana["Franquicias (pesos iguales)"]), "__NY__": str(len(comp)),
    "__AU__": pct(ru["alfa_anual"]), "__TU__": f"{ru['t']:.1f}".replace(".", ","),
    "__AU14__": pct(reg14["contra el universo de franquicias"]["alfa_anual"]), "__TU14__": f"{reg14['contra el universo de franquicias']['t']:.1f}".replace(".", ","),
    "__AABS__": pct(rabs["alfa_anual"]), "__TABS__": f"{rabs['t']:.1f}".replace(".", ","),
    "__AUNI__": pct(runi["alfa_anual"]), "__TUNI__": f"{runi['t']:.1f}".replace(".", ","),
    "__L_MKT__": f"{ru['cargas']['Mkt-RF']['coef']:+.2f}", "__L_SMB__": f"{ru['cargas']['SMB']['coef']:+.2f}",
    "__L_HML__": f"{ru['cargas']['HML']['coef']:+.2f}", "__L_RMW__": f"{ru['cargas']['RMW']['coef']:+.2f}",
    "__L_CMA__": f"{ru['cargas']['CMA']['coef']:+.2f}", "__L_UMD__": f"{ru['cargas']['UMD']['coef']:+.2f}",
    "__U_RMW__": f"{runi['cargas']['RMW']['coef']:+.2f}", "__U_SMB__": f"{runi['cargas']['SMB']['coef']:+.2f}",
    "__CC14__": pct(T14["stats"]["Calidad + upside"]["cagr"]), "__CU14__": pct(T14["stats"]["Franquicias (pesos iguales)"]["cagr"]),
    "__CS14__": pct(T14["stats"]["SPY"]["cagr"]), "__CR14__": pct(T14["stats"]["RSP"]["cagr"]),
    "__DIF__": sg(st["Calidad + upside"]["cagr"] - st["SPY"]["cagr"]),
}
html = open(os.path.join(ROOT, "src", "plantillas", "calidad_backtest.html")).read()
for k, v in V.items():
    html = html.replace(k, v)
open(os.path.join(OUT, "backtest.html"), "w").write(html)
print("ok")
