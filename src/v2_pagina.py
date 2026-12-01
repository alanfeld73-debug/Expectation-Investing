"""Página y Excel de la versión 2 para las 29 compañías: resultados/v2/v2.html, fichas_v2.xlsx, v2.json.

Uso: python v2_pagina.py
"""
import json
import os

import pandas as pd

import excel_v2 as X
import piloto as P
import q1_final as Q1
import v2_calculo as C
import watchlist as W

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "resultados", "v2")


def main():
    rf, res = C.calcular_todo()
    fx = C.fichas_29()
    filas = []
    for t, r in res.items():
        v2 = r["v2"]
        filas.append(dict(ticker=t, nombre=fx[t].nombre, grupo="Quintil 1" if t in C.Q1_FINAL else "Watchlist",
                          precio=r["precio"], upside_v1=r["upside_esperado"], veredicto_v1=r["veredicto"], cap=v2["cap"],
                          roic=v2.get("roic"), k=(v2["k_rd"] + v2["k_sga"]) if r["modelo"] == "FCF" else None,
                          mifp=v2.get("mifp"), valor_v2=v2["valor_esperado"], upside_v2=v2["upside_esperado"],
                          entrada_v2=v2["precio_entrada"], veredicto_v2=v2["veredicto"]))
    V = pd.DataFrame(filas).sort_values("upside_v2", ascending=False)
    os.makedirs(OUT, exist_ok=True)
    V.to_csv(os.path.join(OUT, "v2.csv"), index=False)
    with open(os.path.join(OUT, "v2.json"), "w") as fh:
        json.dump(dict(rf=rf, filas=V.to_dict("records")), fh, indent=1, default=str, ensure_ascii=False)
    orden = list(V.ticker)
    X.build([fx[t] for t in orden], [res[t] for t in orden], rf, os.path.join(OUT, "fichas_v2.xlsx"))
    pct, num, pill, mt = P.pct, P.num, P.pill, P._mifp_txt
    tabla = "".join(
        f'<tr><td><a class="tk" href="#{r.ticker.lower()}">{r.ticker}</a></td><td>{r.nombre}</td><td>{r.grupo}</td>'
        f'<td class="r num">{num(r.precio)}</td><td class="r num">{pct(r.upside_v1)}</td>'
        f'<td class="r num">{"—" if pd.isna(r.roic) else pct(r.roic)}</td><td class="r num">{"—" if r.k is None or pd.isna(r.k) else pct(r.k, 1)}</td>'
        f'<td class="r num">{mt(None if pd.isna(r.mifp) else r.mifp)}</td><td class="r num"><b>{r.cap}</b></td>'
        f'<td class="r num">{num(r.valor_v2)}</td><td class="r num {"pos" if r.upside_v2 >= 0 else "neg"}"><b>{pct(r.upside_v2)}</b></td>'
        f'<td class="r num">{num(r.entrada_v2)}</td><td>{pill(r.veredicto_v2)}</td></tr>' for r in V.itertuples())
    comp = {**W.COMP, **Q1.COMP}
    vig = {**W.VIG, **Q1.VIG}
    for t in ("T", "ACGL"):
        comp.setdefault(t, P.COMPETENCIA[t])
        vig.setdefault(t, P.VIGILAR[t])
    dirs = {t: (os.path.join(ROOT, "resultados", "watchlist") if t in W.FICHAS else
                os.path.join(ROOT, "resultados", "q1") if t not in ("T", "ACGL") else os.path.join(ROOT, "resultados", "piloto"))
            for t in orden}
    panels = "".join(P.tab(fx[t], res[t], {}, comp, vig, dirs[t]) for t in orden)
    tabs_btn = "".join(f'<a class="tabbtn" href="#{t.lower()}">{t}</a>' for t in orden)
    n1, n2 = int((V.veredicto_v1 == "COMPRA").sum()), int((V.veredicto_v2 == "COMPRA").sum())
    estilo = open(os.path.join(ROOT, "src", "q1_final.py")).read().split("<style>{P.ESTILO}")[1].split("</style>")[0].replace("{{", "{").replace("}}", "}")
    pre = P.md_a_html(open(os.path.join(ROOT, "PREREGISTRO_V2.md"), encoding="utf-8").read())
    html = f"""<title>Versión 2 del modelo</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap">
<style>{P.ESTILO}{estilo}
.panel.v2 {{ border-color: var(--accent); }}
.prereg h3 {{ font-size: 14px; margin: 16px 0 6px; color: var(--accent); }} .prereg ul {{ padding-left: 18px; }}
</style>
<div class="wrap">
  <header>
    <div class="eyebrow">Expectations Investing · versión 2 · 01-12-2026</div>
    <h1>Versión 2 del modelo</h1>
    <p class="lede">Las 29 compañías analizadas (21 de la watchlist y 8 finalistas del quintil 1) con dos cambios del libro: el
      horizonte de proyección pasa a ser el período de ventaja competitiva (CAP) según una regla de ROIC fijada antes de calcular,
      y el residual deja de tratar como gasto permanente la inversión en intangibles para crecer. Rf {pct(rf, 2)}.</p>
  </header>
  <nav class="tabs" aria-label="Compañías"><a class="tabbtn" href="#resumen">Resumen</a>{tabs_btn}</nav>
  <section class="tabpanel" id="resumen">
    <div class="funnel">
      <div><b>29</b><span>Compañías</span></div>
      <div><b>{int((V.cap > 10).sum())}</b><span>Con CAP mayor a 10 años por la regla</span></div>
      <div><b>{n1}</b><span>Compra en la versión 1</span></div>
      <div><b>{n2}</b><span>Compra en la versión 2</span></div>
    </div>
    <div class="panel"><h3>Versión 1 contra versión 2</h3>
      <div class="scroll"><table><thead><tr><th>Ticker</th><th>Compañía</th><th>Grupo</th><th class="r">Precio</th>
        <th class="r">Upside v1</th><th class="r">ROIC mediano</th><th class="r">Intangibles / ventas</th>
        <th class="r">MIFP (exige el precio)</th><th class="r">CAP (regla)</th><th class="r">Valor esperado v2</th>
        <th class="r">Upside v2</th><th class="r">Entrada v2</th><th>Veredicto v2</th></tr></thead><tbody>{tabla}</tbody></table></div>
      <p class="note">MIFP: años de ventaja que exige el precio con la trayectoria base. CAP: años que justifica la regla de ROIC. Si
        el MIFP supera al CAP, el precio pide más ventaja de la que la evidencia respalda. En la v2 todas las compañías suben algo
        porque el escenario alcista usa CAP + 5 años.</p></div>
    <div class="callout"><p><b>Qué cambió.</b> Solo V, BKNG y NVO califican para 15 años de ventaja; ninguna llega a 20 (V tiene ROIC
      mediano de 28%, deprimido por el goodwill de Visa Europe; MELI tiene 38% pero no lo sostuvo en el 80% de los años). Los
      intangibles pesan donde se gasta mucho en marketing o I+D para crecer: UBER, BKNG, MELI. Ni V ni CEG pasan a ser compra: V
      exige 36 años de ventaja y la regla justifica 15; CEG no es un caso de intangibles (su diferencia es la utilidad normal).</p></div>
    <details class="panel prereg"><summary><b>Reglas de la versión 2 (PREREGISTRO_V2.md)</b></summary>{pre}</details>
  </section>
  {panels}
</div>
<script>
(function () {{
  const panels = [...document.querySelectorAll(".tabpanel")], btns = [...document.querySelectorAll(".tabbtn")];
  function show() {{
    const id = (location.hash || "#resumen").slice(1), ok = panels.some(p => p.id === id) ? id : "resumen";
    panels.forEach(p => p.hidden = p.id !== ok);
    btns.forEach(b => b.getAttribute("href") === "#" + ok ? b.setAttribute("aria-current", "page") : b.removeAttribute("aria-current"));
  }}
  window.addEventListener("hashchange", () => {{ show(); window.scrollTo(0, 0); }});
  show();
}})();
</script>
"""
    with open(os.path.join(OUT, "v2.html"), "w") as fh:
        fh.write(html)
    print(V[["ticker", "upside_v1", "cap", "mifp", "upside_v2", "veredicto_v2"]].round(3).to_string(index=False))
    return V


if __name__ == "__main__":
    main()
