"""Portafolio de Burry con la versión 2: página resultados/burry/burry.html, Excel y JSON.

Uso: python burry_final.py
"""
import io
import contextlib
import json
import os

import pandas as pd

import excel_v2 as X
import piloto as P
import rates
import v2_datos as V
from ficha import calcular_v2
from fichas_burry import FICHAS, GSE, SEC_TICKER, VENTAJA

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "resultados", "burry")
PESO = {"Grande (8-20%)": 14.0, "Normal (3-6%)": 4.5, "Calls largas": 3.0, "Chica (2-3%)": 2.5}  # puntos medios
TESIS_BURRY = {
    "MELI": "Posición más grande junto con TPW y JD; no hay tesis escrita encontrada.",
    "TPW": "La reveló en Substack (sep-2026) como posición 'bastante grande' y la aumentó; tesis completa no publicada.",
    "JD": "'Significant add': rotó desde Alibaba; espera que el desarme de la manía IA en Asia favorezca a Hong Kong. Critica la estructura VIE.",
    "TCEHY": "Agregó tras la caída post-resultados; 'believer' pese al gasto en IA (choca con su tesis de que el capex de IA baja el ROIC).",
    "MOH": "'Ghosts of GEICO Past' (dic-2025): el operador de menor costo de la industria; compró más a US$198.",
    "BIRK": "'Proud Birkie since 87'; la ve como refugio de acción castigada.",
    "HDALF": "Su favorita entre BYD, Haidilao y PDD: caja, dividendo, puntaje 8/10.",
    "ERO": "Cobre para la IA (sep-2026).",
    "FNMA": "Según la investigación, vendió la común en oct-2026 y pasó a preferidas junior (verificar qué lista el posteo).",
    "FMCC": "Ídem Fannie: preferidas junior en lugar de común (verificar).",
}
COMP = {t: ["Ver la investigación completa más abajo."] for t in FICHAS}
COMP.update({
    "JD": ["Logística propia y escala en retail; guerra de precios en delivery de comida.", "Caja neta y participaciones ~US$20 mil M."],
    "TCEHY": ["Efecto de red de WeChat; juegos y publicidad.", "Capex de IA récord en 2026-27."],
    "MOH": ["Operador de Medicaid de bajo costo.", "Riesgo de tarifas y recortes de la OBBBA."],
    "TPW": ["Líder online en muebles en Australia.", "Margen todavía mínimo; meta de 15% de EBITDA."],
    "BIRK": ["Marca premium con capacidad limitada.", "Aranceles y riesgo de moda."],
    "HDALF": ["Cadena de hot pot líder en China.", "Rotación de mesas en baja; dividendo alto."],
    "ERO": ["Cobre en Brasil con costos C1 bajos.", "Tucumã parada por orden ambiental."],
})
VIG = {t: ["Ver la investigación completa más abajo."] for t in FICHAS}


def main():
    rf = rates.rf10()[0]
    sist = pd.read_csv(os.path.join(ROOT, "data", "burry_sistematico.csv")).set_index("ticker")
    res = {}
    for t, f in FICHAS.items():
        st = SEC_TICKER.get(t, t)
        with contextlib.redirect_stdout(io.StringIO()):
            m = V.metricas(st, f.tasa) if st else None
        cap, mot = V.cap_regla(m, VENTAJA.get(t))
        r = calcular_v2(f, rf, cap, (m or {}).get("k_rd", 0), (m or {}).get("k_sga", 0))
        r["v2"].update(roic=(m or {}).get("roic_mediano"), motivo_cap=mot, ventaja="")
        res[t] = r
    filas = []
    for t, row in sist.iterrows():
        g = row["grupo"]
        if t in res:
            v2 = res[t]["v2"]
            filas.append(dict(ticker=t, grupo=g, origen="Investigada", precio=res[t]["precio"], valor=v2["valor_esperado"],
                              upside=v2["upside_esperado"], cap=v2["cap"], mifp=v2["mifp"], veredicto=v2["veredicto"],
                              upside_filtro=row.get("upside_v2")))
        elif t in GSE:
            gs = GSE[t]
            ve = sum(p * v for _, p, v in gs["escenarios"])
            filas.append(dict(ticker=t, grupo=g, origen="Escenarios de salida de la intervención", precio=gs["precio"], valor=ve,
                              upside=ve / gs["precio"] - 1, cap=None, mifp=None,
                              veredicto="COMPRA" if ve / gs["precio"] - 1 >= 0.2 else "SEGUIMIENTO", upside_filtro=None))
        else:
            filas.append(dict(ticker=t, grupo=g, origen="Filtro sistemático", precio=row["precio"], valor=row["valor_v2"],
                              upside=row["upside_v2"], cap=row["cap"], mifp=row["mifp"], veredicto=row["veredicto_v2"],
                              upside_filtro=row["upside_v2"]))
    D = pd.DataFrame(filas)
    D["peso"] = D.grupo.map(PESO)
    D["peso"] = D.peso / D.peso.sum()
    D = D.sort_values(["peso", "upside"], ascending=[False, False])
    port_up = float((D.peso * D.upside.clip(lower=-1)).sum())
    os.makedirs(OUT, exist_ok=True)
    D.to_csv(os.path.join(OUT, "burry.csv"), index=False)
    with open(os.path.join(OUT, "burry.json"), "w") as fh:
        json.dump(dict(rf=rf, upside_cartera=port_up, filas=D.to_dict("records")), fh, indent=1, default=str, ensure_ascii=False)
    orden = [t for t in D.ticker if t in res]
    X.build([FICHAS[t] for t in orden], [res[t] for t in orden], rf, os.path.join(OUT, "burry_fichas_v2.xlsx"))
    pct, num, pill, mt = P.pct, P.num, P.pill, P._mifp_txt
    tabla = "".join(
        f'<tr><td>{"<a class=tk href=#" + r.ticker.lower() + ">" + r.ticker + "</a>" if r.ticker in res else r.ticker}</td>'
        f'<td>{r.grupo}</td><td class="r num">{pct(r.peso, 1)}</td><td>{r.origen}</td><td class="r num">{num(r.precio)}</td>'
        f'<td class="r num">{num(r.valor)}</td><td class="r num {"pos" if r.upside >= 0 else "neg"}"><b>{pct(r.upside)}</b></td>'
        f'<td class="r num">{"—" if pd.isna(r.mifp) else mt(r.mifp)}</td><td class="r num">{"—" if pd.isna(r.cap) else int(r.cap)}</td>'
        f'<td>{pill(r.veredicto)}</td><td class="note" style="margin:0;white-space:normal;min-width:240px">{TESIS_BURRY.get(r.ticker, "")}</td></tr>'
        for r in D.itertuples())
    gse = "".join(
        f'<tr><td>{t}</td>' + "".join(f'<td>{n}: <b>{pct(p)}</b> → US${num(v)}</td>' for n, p, v in g["escenarios"]) +
        f'<td class="r num">{num(sum(p * v for _, p, v in g["escenarios"]))}</td><td class="r num">{num(g["precio"])}</td></tr>'
        for t, g in GSE.items())
    panels = "".join(P.tab(FICHAS[t], res[t], {}, COMP, VIG, OUT) for t in orden)
    tabs_btn = "".join(f'<a class="tabbtn" href="#{t.lower()}">{t}</a>' for t in orden)
    n_c = int((D.veredicto == "COMPRA").sum())
    estilo = open(os.path.join(ROOT, "src", "q1_final.py")).read().split("<style>{P.ESTILO}")[1].split("</style>")[0].replace("{{", "{").replace("}}", "}")
    html = f"""<title>Portafolio Burry v2</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap">
<style>{P.ESTILO}{estilo}.panel.v2 {{ border-color: var(--accent); }}</style>
<div class="wrap">
  <header>
    <div class="eyebrow">Expectations Investing · versión 2 · 01-12-2026</div>
    <h1>Portafolio Burry v2</h1>
    <p class="lede">Las 25 posiciones del posteo "Michael Burry's updated holdings" (1-12-2026) con la versión 2 del método. Las
      grandes y las que superaron 15% en el filtro se investigaron; el resto queda con el filtro sistemático. Pesos: punto medio de
      cada rango del posteo, normalizado. Las calls largas (SFM, ZTS) se analizan sobre la acción. Rf {pct(rf, 2)}.</p>
  </header>
  <nav class="tabs" aria-label="Compañías"><a class="tabbtn" href="#resumen">Resumen</a>{tabs_btn}</nav>
  <section class="tabpanel" id="resumen">
    <div class="funnel">
      <div><b>25</b><span>Posiciones</span></div>
      <div><b>{int((D.origen == "Investigada").sum())}</b><span>Investigadas (fichas completas)</span></div>
      <div><b>{n_c}</b><span>Pasan el margen de seguridad de 20%</span></div>
      <div><b>{pct(port_up)}</b><span>Upside esperado de la cartera (ponderado, aproximado)</span></div>
    </div>
    <div class="panel"><h3>Las 25 posiciones</h3>
      <div class="scroll"><table><thead><tr><th>Ticker</th><th>Grupo</th><th class="r">Peso aprox.</th><th>Análisis</th>
        <th class="r">Precio</th><th class="r">Valor esperado</th><th class="r">Upside</th><th class="r">MIFP</th><th class="r">CAP</th>
        <th>Veredicto</th><th>Tesis de Burry (pública)</th></tr></thead><tbody>{tabla}</tbody></table></div>
      <p class="note">"Filtro sistemático": margen histórico de la SEC (o TTM ±25% sin SEC), consenso ±3 pp, 25/50/25; menos
        confiable que las investigadas. MIFP: años de ventaja que exige el precio; CAP: los que justifica la regla v2.</p></div>
    <div class="panel"><h3>Fannie Mae y Freddie Mac: escenarios de la intervención</h3>
      <div class="scroll"><table><thead><tr><th>Ticker</th><th>Escenario 1</th><th>Escenario 2</th><th>Escenario 3</th>
        <th class="r">Valor esperado</th><th class="r">Precio</th></tr></thead><tbody>{gse}</tbody></table></div>
      <p class="note">Apuesta binaria: en el escenario más probable (55%) se pierde ~65%. Faltante de capital regulatorio de
        US$173 mil M (Fannie) y US$127 mil M (Freddie); el Tesoro posterga la salida a 2027-28. La investigación indica que Burry
        pasó de la común a preferidas junior en oct-2026.</p></div>
    <div class="callout"><p><b>Lectura.</b> Pasan el margen JD, Molina y Tencent, más Fannie y Freddie como opciones binarias. Las
      posiciones grandes divergen: JD sale muy barata (caja y participaciones pesan casi tanto como el precio), MELI cerca del valor
      justo y Temple &amp; Webster cara (el precio exige recuperar márgenes que hoy son de ~1%). Ero no pasa con cobre de ciclo medio
      y su mina principal está parada. El filtro sistemático sobreestimó a ERO, Haidilao y Birkenstock y subestimó a JD.</p></div>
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
    with open(os.path.join(OUT, "burry.html"), "w") as fh:
        fh.write(html)
    print(D[["ticker", "grupo", "peso", "origen", "upside", "veredicto"]].round(3).to_string(index=False))
    print("upside cartera", round(port_up, 3))
    return D


if __name__ == "__main__":
    main()
