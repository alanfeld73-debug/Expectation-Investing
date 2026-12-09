"""Ficha individual con la versión 2: cálculo, Excel editable, JSON y página HTML (usado por cohr.py, asml.py)."""
import contextlib
import io
import json
import os

import excel_v2 as X
import piloto as P
import rates
import v2_datos as V
from ficha import calcular_v2

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def publicar(f, titulo, lede, comp, vig, sec_ticker=None, ventaja=None, nota_ventaja="", fecha="01-12-2026", extra_html=""):
    t = f.ticker
    out = os.path.join(ROOT, "resultados", t.lower())
    rf = rates.rf10()[0]
    with contextlib.redirect_stdout(io.StringIO()):
        m = V.metricas(sec_ticker or t, f.tasa) or {}
    cap, mot = V.cap_regla(m, ventaja)
    r = calcular_v2(f, rf, cap, m.get("k_rd", 0), m.get("k_sga", 0))
    r["v2"].update(roic=m.get("roic_mediano"), motivo_cap=mot, ventaja=nota_ventaja)
    os.makedirs(out, exist_ok=True)
    X.build([f], [r], rf, os.path.join(out, f"{t.lower()}_ficha_v2.xlsx"))
    v2 = r["v2"]
    with open(os.path.join(out, f"{t.lower()}.json"), "w") as fh:
        json.dump(dict(rf=rf, cap=cap, motivo_cap=mot, k_rd=m.get("k_rd"), k_sga=m.get("k_sga"), roic=m.get("roic_mediano"),
                       v1=dict(valor=r["valor_esperado"], upside=r["upside_esperado"], veredicto=r["veredicto"]),
                       v2=dict(valor=v2["valor_esperado"], upside=v2["upside_esperado"], veredicto=v2["veredicto"],
                               mifp=v2["mifp"], escenarios=v2["escenarios"])), fh, indent=1, default=str)
    panel = P.tab(f, r, {}, {t: comp}, {t: vig}, out).replace('hidden', '', 1)
    estilo = open(os.path.join(ROOT, "src", "q1_final.py")).read().split("<style>{P.ESTILO}")[1].split("</style>")[0].replace("{{", "{").replace("}}", "}")
    html = f"""<title>{titulo}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap">
<style>{P.ESTILO}{estilo}.panel.v2 {{ border-color: var(--accent); }}</style>
<div class="wrap">
  <header>
    <div class="eyebrow">Expectations Investing · versión 2 · {fecha}</div>
    <h1>{f.nombre} ({t})</h1>
    <p class="lede">{lede} Rf {P.pct(rf, 2)}.</p>
  </header>
  {panel}
  {extra_html}
</div>
"""
    with open(os.path.join(out, f"{t.lower()}.html"), "w") as fh:
        fh.write(html)
    print("CAP", cap, mot, "k", m.get("k_rd"), m.get("k_sga"))
    print("v1", round(r["valor_esperado"], 1), round(r["upside_esperado"], 3), r["veredicto"], "g_impl", r.get("g_impl"), "mifp", r.get("mifp_base"))
    print("v2", round(v2["valor_esperado"], 1), round(v2["upside_esperado"], 3), v2["veredicto"], "mifp", v2["mifp"])
    for e in v2["escenarios"]:
        print(e)
    return r
