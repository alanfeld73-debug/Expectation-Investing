"""Genera el piloto: resultados/piloto/piloto.json, resultados/piloto/fichas_piloto.xlsx y resultados/piloto/piloto.html.

Uso: python piloto.py
"""
import json
import os

import pandas as pd

import excel_fichas as X
import rates
from exportar_html import PLANTILLA, md_a_html
from ficha import MARGEN_SEGURIDAD, calcular
from fichas_piloto import FECHA, FICHAS, ORDEN

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "resultados", "piloto")
ESTILO = PLANTILLA.split("<style>")[1].split("</style>")[0]

COMPETENCIA = {
    "ACGL": ["Suscriptor disciplinado: combined ratio de ~82% en los últimos 12 meses, de los mejores entre pares.",
             "Tres motores: seguros (~96% combined), reaseguro (~77%) e hipotecario (~21%), este último en normalización.",
             "El ciclo juega en contra: reaseguro de property cat −12-16% en 2026 y más bajas esperadas en 2027.",
             "Asigna bien el capital: recompras de USD 4,2 mil M en 12 meses (110% de la utilidad operativa)."],
    "LYB": ["Ventaja de costo en EE.UU. por etano barato frente a la nafta europea y asiática.",
            "Industria de commodities: los márgenes los fija el ciclo de oferta (ola china de PE en 2027, cierres europeos).",
            "El TTM está inflado por el corte de oferta de Medio Oriente desde marzo de 2026.",
            "Balance más tenso: dividendo recortado 50%, deuda neta ~9,1 mil M, rating BBB en revisión negativa."],
    "T": ["Escala en móvil y fibra; Advanced Connectivity es ~90% de las ventas y crece ~7%.",
          "Competencia intensa: Verizon recupera altas, T-Mobile agresivo, el cable suma móvil y pierde banda ancha.",
          "Apalancamiento alto tras EchoStar y Lumen (3,1x); meta de 2,5x recién en 2029.",
          "Flujo predecible: guía de FCF de 18, 19 y 21 mil M en 2026-2028 y USD 45 mil M de retorno al accionista."],
    "LUV": ["Perdió buena parte de su ventaja de costo histórica frente a Delta, United y las low-cost.",
            "Transformación en curso (asientos asignados, equipaje, premium): USD 1.000-1.500 M de aporte según la compañía.",
            "Muy expuesta al combustible sin coberturas y a costos laborales que subieron de forma estructural.",
            "Retrasos de Boeing (MAX 7 en servicio recién en marzo de 2027) limitan el crecimiento y la eficiencia."],
    "HPQ": ["Líder en impresión con márgenes altos (~19%) pero en declive estructural de suministros.",
            "En PCs cede participación a Lenovo a propósito: sacrifica volumen por margen ante la memoria cara.",
            "Plan de ahorro de USD 1.000 M al FY28 y nueva CEO desde enero de 2027 (posible cambio de estrategia).",
            "Capital de trabajo muy negativo (días de pago de 155): crecer casi no consume capital."],
}

VIGILAR = {
    "ACGL": ["Renovaciones de reaseguro del 1-ene-2027", "Combined ratio sin catástrofes ni reservas (hoy 81-82,5%)",
             "Liberación de reservas (306 → 249 → 208 M)", "Mora del negocio hipotecario", "Precio de las recompras vs valor"],
    "LYB": ["Duración del corte de oferta de Medio Oriente", "Arranques de capacidad de PE en China (2027)",
            "Spread etano-nafta", "Avance del Value Enhancement Program (meta 1.500 M de EBITDA)", "Rating y dividendo"],
    "T": ["Guía 2027 en el 4T26", "Churn y promociones en móvil", "ARPU y penetración de fibra",
          "Aprobaciones para apagar el cobre", "Evolución del apalancamiento hacia 2,5x"],
    "LUV": ["Capital Markets Day del 2-mar-2027 (guía 2027)", "Precio del combustible", "RASM vs CASM-ex por trimestre",
            "Aporte real de asientos asignados y equipaje", "Entregas de Boeing y entrada del MAX 7"],
    "HPQ": ["Estrategia de la nueva CEO (enero 2027)", "Margen de Personal Systems en el 1T FY27",
            "Precios de DRAM y NAND", "Participación de mercado (IDC/Gartner)", "Suministros de impresión sin ayuda de aranceles"],
}


def pct(x, d=0):
    return "—" if x is None or (isinstance(x, float) and pd.isna(x)) else f"{x * 100:.{d}f}%".replace(".", ",")


def mm(x, d=2):
    """Monto en miles de millones o, si es menor a mil millones, en millones."""
    return f"{num(x / 1e9, d)} mil M" if abs(x) >= 1e9 else f"{num(x / 1e6, 1)} M"


def num(x, d=2):
    return "—" if x is None else f"{x:,.{d}f}".replace(",", "X").replace(".", ",").replace("X", ".")


def pill(v):
    return f'<span class="pill {"c-COMPRA" if v == "COMPRA" else "c-MANTENER"}">{"Compra" if v == "COMPRA" else "Seguimiento"}</span>'


def barras_escenarios(r):
    vals = [(e["nombre"], e["valor"], e["prob"]) for e in r["escenarios"]] + [("Esperado", r["valor_esperado"], None)]
    hi = max(max(v for _, v, _ in vals), r["precio"]) * 1.15
    W, L, R, rowH = 520, 90, 90, 34
    H = rowH * len(vals) + 24
    x = lambda v: L + max(v, 0) / hi * (W - L - R)
    s = f'<svg viewBox="0 0 {W} {H}" width="100%" role="img" aria-label="Valor por escenario contra precio">'
    for i, (n, v, p) in enumerate(vals):
        y = 8 + i * rowH
        col = "var(--accent)" if n == "Esperado" else ("var(--buy)" if v >= r["precio"] else "var(--sell)")
        etiqueta = f"{n} · {pct(p)}" if p is not None else n
        s += (f'<text class="lbl" x="{L - 8}" y="{y + 17}" text-anchor="end">{etiqueta}</text>'
              f'<rect x="{L}" y="{y + 4}" width="{x(v) - L:.1f}" height="20" rx="3" fill="{col}" opacity=".85"/>'
              f'<text x="{x(v) + 6:.1f}" y="{y + 18}" style="fill:var(--ink)">{num(v)}</text>')
    xp = x(r["precio"])
    xe = x(r["precio_entrada"])
    s += (f'<line x1="{xp:.1f}" x2="{xp:.1f}" y1="2" y2="{H - 16}" stroke="var(--ink)" stroke-dasharray="4 3"/>'
          f'<text x="{xp:.1f}" y="{H - 3}" text-anchor="middle" style="fill:var(--ink)">precio {num(r["precio"])}</text>'
          f'<line x1="{xe:.1f}" x2="{xe:.1f}" y1="2" y2="{H - 16}" stroke="var(--hold)" stroke-dasharray="2 3"/>')
    return s + "</svg>"


def barras_turbina(t):
    items = sorted(t.items(), key=lambda kv: -abs(kv[1]))
    hi = max(abs(v) for _, v in items) * 1.7 or 1
    W, L, rowH = 520, 210, 30
    H = rowH * len(items) + 8
    cx = L + (W - L) / 2
    s = f'<svg viewBox="0 0 {W} {H}" width="100%" role="img" aria-label="Turbina de value triggers">'
    s += f'<line x1="{cx}" x2="{cx}" y1="0" y2="{H}" stroke="var(--muted)"/>'
    for i, (n, v) in enumerate(items):
        y = 4 + i * rowH
        w = abs(v) / hi * (W - L) / 2
        x0 = cx if v >= 0 else cx - w
        s += (f'<text class="lbl" x="{L - 10}" y="{y + 16}" text-anchor="end">{n}</text>'
              f'<rect x="{x0:.1f}" y="{y + 4}" width="{max(w, 1):.1f}" height="18" rx="3" fill="{"var(--buy)" if v >= 0 else "var(--sell)"}" opacity=".8"/>'
              f'<text x="{cx + w + 6 if v >= 0 else cx - w - 6:.1f}" y="{y + 17}" text-anchor="{"start" if v >= 0 else "end"}" style="fill:var(--ink)">{"+" if v >= 0 else ""}{pct(v, 1)}</text>')
    return s + "</svg>"


def _mifp_txt(m):
    if m is None:
        return "—"
    return "más de 40 años" if m == float("inf") or m > 40 else f"{m:.0f} años".replace(".", ",")


def panel_v2(r):
    v2 = r.get("v2")
    if not v2:
        return ""
    filas = "".join(
        f'<tr><td>{e1["nombre"]}</td><td class="r num">{num(e1["valor"])}</td><td class="r num">{e2["cap"]}</td>'
        f'<td class="r num">{num(e2["valor"])}</td><td class="r num {"pos" if e2["upside"] >= 0 else "neg"}">{pct(e2["upside"])}</td></tr>'
        for e1, e2 in zip(r["escenarios"], v2["escenarios"]))
    roic = "sin datos" if v2.get("roic") is None else pct(v2["roic"])
    intang = ("no aplica (modelo de equity)" if r["modelo"] == "EQUITY" else
              f'I+D {pct(v2["k_rd"], 1)} y SG&amp;A capitalizable {pct(v2["k_sga"], 1)} de las ventas')
    vent = f' Ventaja documentada: {v2["ventaja"]}' if v2.get("ventaja") else ""
    return f"""
    <div class="panel v2"><h3>Versión 2 · período de ventaja e intangibles</h3>
      <div class="kpis" style="margin-bottom:12px">
        <div><span>Años que exige el precio (MIFP)</span><b class="num">{_mifp_txt(v2.get("mifp"))}</b></div>
        <div><span>Años que justifica la regla (CAP)</span><b class="num">{v2["cap"]}</b></div>
        <div><span>Valor esperado v2</span><b class="num">{num(v2["valor_esperado"])}</b></div>
        <div><span>Upside v1 → v2</span><b class="num">{pct(r["upside_esperado"])} → {pct(v2["upside_esperado"])}</b></div>
        <div><span>Veredicto v2</span>{pill(v2["veredicto"])}</div>
      </div>
      <div class="scroll"><table><thead><tr><th>Escenario</th><th class="r">Valor v1 (10 años)</th><th class="r">Años v2</th>
        <th class="r">Valor v2</th><th class="r">vs precio</th></tr></thead><tbody>{filas}</tbody></table></div>
      <p class="note">CAP: {v2.get("motivo_cap", "")}.{vent} Intangibles: {intang}. Reglas en
        PREREGISTRO_V2.md: bajista 10 años, base CAP, alcista CAP + 5.</p></div>"""


def tab(f, r, screen, competencia=None, vigilar=None, research_dir=None):
    competencia = competencia or COMPETENCIA
    vigilar = vigilar or VIGILAR
    research_dir = research_dir or OUT
    t = f.ticker
    eq = f.modelo == "EQUITY"
    esc_rows = "".join(
        f'<tr><td><b>{e["nombre"]}</b></td><td class="r num">{pct(e["prob"])}</td><td class="r num">{pct(e["g1"], 1)}</td>'
        f'<td class="r num">{pct(e["g10"], 1)}</td>'
        + (f'<td class="r num">{pct(e["roe"], 1)}</td>' if eq else f'<td class="r num">{pct(e["margen"], 1)} en {e["anios_margen"]} años</td>')
        + f'<td class="r num">{num(e["valor"])}</td><td class="r num {"pos" if e["upside"] >= 0 else "neg"}">{pct(e["upside"])}</td>'
          f'<td class="tesis">{e["tesis"]}</td></tr>' for e in r["escenarios"])
    aj_rows = "".join(f'<tr><td class="r num">{a / 1e6:+,.0f}</td><td class="tesis">{m}</td></tr>'.replace(",", ".")
                      for a, m in f.ajustes)
    base_ebit = (f"Utilidad TTM {mm(f.utilidad)} → normalizada {mm(f.utilidad_norm)}" if eq else
                 f"EBIT TTM GAAP {mm(f.ebit)} → normalizado {mm(f.ebit_norm)} "
                 f"(margen {pct(r['m0'], 1)} sobre ventas de {mm(f.ventas, 1)})")
    gi = r.get("g_impl")
    lectura = []
    if gi is not None:
        lectura.append(f"Con datos normalizados, el precio descuenta un crecimiento {'de utilidad' if eq else 'de ventas'} de "
                       f"<b>{pct(gi, 1)}</b> anual por 10 años" + ("" if eq else " con margen constante") + ".")
    else:
        lectura.append("Con el margen actual, ningún crecimiento justifica el precio: el mercado está pagando una "
                       "<b>recuperación de margen</b>, no crecimiento.")
    lectura.append(f"Con la trayectoria del escenario base, el precio exige <b>{_mifp_txt(r.get('mifp_base'))}</b> de ventaja "
                   f"competitiva (MIFP: años de crecimiento con retornos sobre el costo de capital).")
    lectura.append(f"El valor sin crecimiento explica el <b>{pct(r['ss_share'])}</b> del precio" +
                   (" (más de 100%: el precio descuenta deterioro)." if r["ss_share"] > 1 else "."))
    if r.get("p_base_rate") is not None:
        lectura.append(f"Históricamente, el <b>{pct(r['p_base_rate'])}</b> de las compañías de tamaño y crecimiento previo "
                       f"similares lograron al menos ese crecimiento (base rate, n = {r['base_rate_n']}).")
    lista = lambda xs: "<ul>" + "".join(f"<li>{x}</li>" for x in xs) + "</ul>"
    md_path = os.path.join(research_dir, f"research_{t}.md")
    research = md_a_html(open(md_path, encoding="utf-8").read()) if os.path.exists(md_path) else ""
    return f"""
  <section class="tabpanel" id="{t.lower()}" data-tab="{t}" hidden>
    <header class="tabhead">
      <div><div class="eyebrow">{f.modelo} · {"utilidad y ROE" if eq else "flujo libre"} · datos al {f.fecha_datos}</div>
        <h2 class="co">{f.nombre} <span class="tk">{t}</span></h2></div>
      <div class="kpis">
        <div><span>Precio</span><b class="num">{num(f.precio)}</b></div>
        <div><span>Valor esperado</span><b class="num">{num(r["valor_esperado"])}</b></div>
        <div><span>Upside esperado</span><b class="num {"pos" if r["upside_esperado"] >= 0 else "neg"}">{pct(r["upside_esperado"])}</b></div>
        <div><span>Precio de entrada</span><b class="num">{num(r["precio_entrada"])}</b></div>
        <div><span>Veredicto</span>{pill(r["veredicto"])}</div>
      </div>
    </header>
    <div class="two">
      <div class="panel"><h3>1 · Qué descuenta el precio</h3>{lista(lectura)}
        <p class="note">{"Ke" if eq else "WACC"} {pct(r["ke"] if eq else r["wacc"], 1)}. {("En el screen automático tenía una brecha de " + pct(screen.get("brecha")) + "; con datos normalizados y escenarios el upside esperado es " + pct(r["upside_esperado"]) + ".") if screen.get("brecha") is not None else ""}</p></div>
      <div class="panel"><h3>Normalización</h3><p class="note" style="margin-top:0">{base_ebit}</p>
        <div class="scroll"><table><thead><tr><th class="r">USD M</th><th>Ajuste</th></tr></thead><tbody>{aj_rows}</tbody></table></div>
        <p class="note">{f.notas}</p></div>
    </div>
    {panel_v2(r)}
    <div class="panel"><h3>3 · Escenarios (borrador para el analista)</h3>
      <div class="scroll"><table class="esc"><thead><tr><th>Escenario</th><th class="r">Prob.</th><th class="r">g año 1</th>
        <th class="r">g año 10</th><th class="r">{"ROE incremental" if eq else "Margen EBIT objetivo"}</th><th class="r">Valor</th>
        <th class="r">vs precio</th><th>Tesis</th></tr></thead><tbody>{esc_rows}</tbody></table></div>
      <div class="chart-esc">{barras_escenarios(r)}</div>
      <p class="note">Línea negra: precio actual. Línea punteada amarilla: precio de entrada con margen de seguridad de
        {pct(MARGEN_SEGURIDAD)}. Los supuestos se editan en la hoja {t} del Excel.</p></div>
    <div class="two">
      <div class="panel"><h3>2 · Turbina de value triggers</h3>{barras_turbina(r["turbina"])}
        <p class="note">Cambio del valor por acción del escenario base ante cada shock. Muestra qué variable importa.</p></div>
      <div class="panel"><h3>2 · Análisis competitivo (borrador)</h3>{lista(competencia[t])}
        <h3 style="margin-top:14px">Qué vigilar</h3>{lista(vigilar[t])}</div>
    </div>
    <details class="panel research"><summary>Investigación completa con fuentes (research_{t}.md)</summary>{research}</details>
  </section>"""


def main():
    rf, rf_fecha, _ = rates.rf10()
    fichas = [FICHAS[t] for t in ORDEN]
    res = [calcular(f, rf) for f in fichas]
    sc = pd.read_csv(os.path.join(ROOT, "data", "screen_sp500.csv")).set_index("ticker")
    screen = {t: sc.loc[t].to_dict() if t in sc.index else {} for t in ORDEN}
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "piloto.json"), "w") as fh:
        json.dump(dict(fecha=FECHA, rf=rf, rf_fecha=rf_fecha, fichas=res), fh, indent=1, default=str, ensure_ascii=False)
    X.build(fichas, res, rf, os.path.join(OUT, "fichas_piloto.xlsx"))
    filas = "".join(
        f'<tr><td><a href="#{f.ticker.lower()}" class="tk">{f.ticker}</a></td><td>{f.nombre}</td><td>{f.modelo}</td>'
        f'<td class="r num">{pct(screen[f.ticker].get("brecha"))}</td><td class="r num">{num(f.precio)}</td>'
        f'<td class="r num">{num(r["valor_esperado"])}</td><td class="r num {"pos" if r["upside_esperado"] >= 0 else "neg"}">{pct(r["upside_esperado"])}</td>'
        f'<td class="r num">{num(r["precio_entrada"])}</td><td>{pill(r["veredicto"])}</td></tr>' for f, r in zip(fichas, res))
    tabs_btn = "".join(f'<a class="tabbtn" href="#{t.lower()}">{t}</a>' for t in ORDEN)
    panels = "".join(tab(f, r, screen[f.ticker]) for f, r in zip(fichas, res))
    n_compra = sum(r["veredicto"] == "COMPRA" for r in res)
    html = f"""<title>Piloto de fichas</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap">
<style>{ESTILO}
nav.tabs {{ display: flex; flex-wrap: wrap; gap: 6px; position: sticky; top: env(safe-area-inset-top, 0px); z-index: 5;
  background: var(--bg); padding-block: 8px; border-bottom: 1px solid var(--line); }}
.tabbtn {{ font-family: var(--f-num); font-size: 13px; padding: 6px 12px; border: 1px solid var(--line); border-radius: 8px;
  color: var(--ink); text-decoration: none; background: var(--surface); }}
.tabbtn[aria-current="page"] {{ background: var(--accent); color: var(--surface); border-color: var(--accent); }}
.tabpanel {{ display: grid; gap: 20px; }}
.tabpanel[hidden] {{ display: none !important; }}
.chart-esc {{ max-width: 680px; }}
.tabhead {{ display: flex; flex-wrap: wrap; justify-content: space-between; gap: 16px; align-items: end; }}
.co {{ font-size: 26px; margin: 2px 0 0; }} .co .tk {{ color: var(--muted); font-size: 18px; }}
.kpis {{ display: flex; flex-wrap: wrap; gap: 18px; }}
.kpis div {{ display: grid; gap: 2px; }} .kpis span {{ font-size: 11px; color: var(--muted); text-transform: uppercase; letter-spacing: .05em; }}
.kpis b {{ font-size: 20px; font-weight: 500; }}
.panel h3 {{ font-size: 15px; margin: 0 0 10px; }}
.panel ul {{ padding-left: 18px; margin: 0; display: grid; gap: 6px; }}
td.tesis {{ white-space: normal; min-width: 260px; color: var(--muted); font-size: 12.5px; }}
details.research summary {{ cursor: pointer; font-weight: 600; }}
details.research h3 {{ font-size: 14px; margin: 16px 0 6px; color: var(--accent); }}
details.research h4 {{ font-size: 13px; margin: 12px 0 4px; }}
details.research p, details.research li {{ max-width: 95ch; font-size: 13px; }}
details.research code {{ font-family: var(--f-num); font-size: 12px; }}
.callout {{ border-left: 4px solid var(--hold); background: var(--hold-bg); border-radius: 10px; padding: 12px 16px; }}
.callout p {{ margin: 0; max-width: 90ch; }}
a.tk {{ color: var(--accent); }}
</style>
<div class="wrap">
  <header>
    <div class="eyebrow">Expectations Investing · piloto del método completo · {FECHA}</div>
    <h1>Piloto de fichas</h1>
    <p class="lede">Cinco compañías sorteadas del quintil 1 del screen (una por sector, semilla 20261130), analizadas con los
      tres pasos del método: qué descuenta el precio, turbina y análisis competitivo, y escenarios con valor esperado y
      margen de seguridad de {pct(MARGEN_SEGURIDAD)}. Rf {pct(rf, 2)} (FRED, {rf_fecha}).</p>
  </header>
  <nav class="tabs" aria-label="Compañías"><a class="tabbtn" href="#resumen">Resumen</a>{tabs_btn}</nav>
  <section class="tabpanel" id="resumen" data-tab="resumen">
    <div class="panel"><h3>Resultado</h3>
      <div class="scroll"><table><thead><tr><th>Ticker</th><th>Compañía</th><th>Modelo</th><th class="r">Brecha en el screen</th>
        <th class="r">Precio</th><th class="r">Valor esperado</th><th class="r">Upside esperado</th><th class="r">Precio de entrada</th>
        <th>Veredicto</th></tr></thead><tbody>{filas}</tbody></table></div>
      <p class="note">{n_compra} de 5 pasan el margen de seguridad. La brecha del screen sale del consenso del año 1 con datos
        sin normalizar; el upside esperado sale de datos normalizados y tres escenarios con probabilidades.</p></div>
    <div class="callout"><p><b>Qué muestra el piloto.</b> Normalizar y pensar escenarios cambia la conclusión del screen en 4 de
      5 casos: LYB (+78% en el screen) baja a +7% al usar margen de ciclo medio en vez del TTM inflado; HPQ y LUV pasan a
      estar caras cuando se normaliza el margen y se reconoce que, con márgenes bajos, crecer destruye valor. Solo AT&amp;T
      pasa el margen de seguridad, y al límite.</p></div>
    <div class="callout"><p><b>Pendiente del analista.</b> Las probabilidades, los márgenes objetivo y las tesis son un borrador.
      Revisar en especial: el margen de ciclo medio de LYB (9%), la tasa de inversión de LUV (80%) y la utilidad normal de
      ACGL (3,7 mil M). Cada supuesto se edita en el Excel y el veredicto se recalcula.</p></div>
  </section>
  {panels}
</div>
<script>
(function () {{
  const panels = [...document.querySelectorAll(".tabpanel")];
  const btns = [...document.querySelectorAll(".tabbtn")];
  function show() {{
    const id = (location.hash || "#resumen").slice(1);
    const ok = panels.some(p => p.id === id) ? id : "resumen";
    panels.forEach(p => p.hidden = p.id !== ok);
    btns.forEach(b => b.getAttribute("href") === "#" + ok ? b.setAttribute("aria-current", "page") : b.removeAttribute("aria-current"));
  }}
  window.addEventListener("hashchange", () => {{ show(); window.scrollTo(0, 0); }});
  show();
}})();
</script>
"""
    with open(os.path.join(OUT, "piloto.html"), "w") as fh:
        fh.write(html)
    for f, r in zip(fichas, res):
        print(f"{f.ticker}: VE {r['valor_esperado']:.2f} vs {f.precio} ({r['upside_esperado']:+.0%}) -> {r['veredicto']}")
    return res


if __name__ == "__main__":
    main()
