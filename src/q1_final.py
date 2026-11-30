"""Lista final del quintil 1: filtro sistemático (84) -> verificación con investigación -> upside esperado > 25%.

Uso: python q1_final.py  -> resultados/q1/q1_final.json, q1_fichas.xlsx y q1.html
"""
import json
import os

import pandas as pd

import excel_fichas as X
import piloto as P
import rates
from ficha import calcular
from fichas_piloto import FICHAS as F_PIL
from fichas_q1 import FICHAS as F_Q1

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "resultados", "q1")
UMBRAL = 0.25
UMBRAL_2 = 0.15   # segundo grupo pedido por el usuario (2026-11-30)

COMP = {
    "CHTR": ["Mayor cableoperador de EE.UU.; con Cox (cerró ago-2026) suma ~66 mil M de ventas.",
             "Pierde clientes de internet cada vez más rápido frente a fibra, fixed wireless y móvil.",
             "Apalancamiento de ~4x EBITDA: el equity es ~20% del valor de la empresa, muy sensible a los supuestos.",
             "Convergencia móvil (Spectrum Mobile) y ahorro de USD 2.000 M como palancas."],
    "CI": ["Evernorth (PBM y especialidad) es el motor; vendió Medicare Advantage a HCSC en 2025.",
           "Margen bajo (~3,6%) pero estable y con mucho flujo; cotiza a ~12 veces la utilidad.",
           "Riesgo principal: reforma de PBM y paso a un modelo sin rebates en 2027-2028.",
           "Meta de BPA de +10-14% anual y ~USD 50 mil M de flujo operativo acumulado a 2030."],
    "DVA": ["Duopolio en diálisis en EE.UU. con Fresenius; volumen estable (+0,4%).",
            "Unos USD 300 M de EBIT son de socios minoritarios: se restaron.",
            "GLP-1 neutro a 3-5 años; fin de subsidios del ACA resta ~70 M en 2027.",
            "Recompras agresivas con deuda (3,4x) y patrimonio negativo; Berkshire vende para no pasar de 45%."],
    "CMCSA": ["Banda ancha en baja de clientes y de ARPU; margen sostenible ~15% (antes 19%).",
              "Versant salió en ene-2026; la escisión de NBCU + Sky cerraría a mediados de 2027.",
              "Peacock ya es rentable; parques en ciclo débil.",
              "Deuda neta ~2,4x; recompras suspendidas hasta la escisión."],
    "CVS": ["Aetna, Caremark y farmacias; separación en dos compañías anunciada (cierre 1S28).",
            "Medicare Advantage presionado: tarifa 2027 de +2,48% y estrellas en baja.",
            "Margen sostenible ~3,7%; sin recompras desde 2024."],
    "GL": ["Seguros de vida para clase media; ROE sostenible ~15%.",
           "SEC y DOJ cerraron la investigación de fraude; sigue la demanda colectiva.",
           "Fuerza de ventas de American Income en baja."],
    "CPAY": ["Pagos corporativos y tarjetas de combustible; margen EBIT ~44%.",
             "Orgánico ~10%; el consenso incluía compras y combustible caro.",
             "Calidad alta, pero el precio ya descuenta el escenario base."],
    "FIS": ["Procesamiento bancario y emisión (ex TSYS); crecimiento orgánico 0-3%.",
            "Recortó la guía, se fue el CFO; deuda de 3,65x.",
            "Riesgo de deterioro del goodwill de Banking."],
    "LULU": ["Ventas en baja (-5% a -7%), rebajas y competencia de Alo y Vuori.",
             "Aranceles y fin de la exención de minimis; margen sostenible ~15%.",
             "Sin deuda; nueva CEO desde sep-2026."],
    "UAL": ["Mezcla premium y lealtad a favor; costo laboral y combustible en contra.",
            "Capex de ~7,5 mil M contra D&A de ~3 mil M: crecer cuesta mucho capital.",
            "Ventas infladas por tarifas que trasladan combustible caro."],
    "BRO": ["Broker de seguros con margen ~28%, pero orgánico casi nulo.",
            "El consenso de +17% era la compra de Accession; mercado de seguros ablandándose.",
            "Fuga de talento a Howden."],
    "UHS": ["Hospitales y salud conductual; 67-80% del EBIT viene de programas suplementarios de Medicaid.",
            "La ley OBBBA recortaría ~USD 500 M por año hacia 2032.",
            "Margen sostenible ~9% contra 10,6% actual."],
    "FANG": ["Productora del Permian de bajo costo (breakeven ~USD 41-43).",
             "Valuada con WTI de ciclo medio: el precio descuenta ~USD 70-80.",
             "Compra a Double Eagle en dic-2026 (+15,6 M de acciones)."],
    "OXY": ["Vendió OxyChem a Berkshire; la preferente de Berkshire se trata como deuda.",
            "El precio descuenta un WTI de ~USD 71-81.",
            "Desapalancamiento en curso."],
    "CTSH": ["Servicios de IT; margen estable ~15,5%, crecimiento orgánico ~1%.",
             "Riesgo de deflación de precios por IA generativa; reservas -7%.",
             "Caja neta ~0; recompras de ~2 mil M por año."],
    "ADBE": ["Franquicia de software creativo y de marketing con margen GAAP ~34-36%.",
             "Crecimiento orgánico bajó a ~8%; el mercado teme la sustitución por IA (Canva, Figma, modelos).",
             "Nuevo CEO desde dic-2026; recompras de ~91% del FCF."],
    "CLX": ["Marcas de consumo masivo; margen en recuperación tras ciberataque y ERP.",
            "Compró GOJO (Purell); el consenso incluye la compra.",
            "Deuda de 3,5x, rating rebajado, nuevo CEO desde ene-2027."],
    "VZ": ["Móvil y fibra (Frontier desde ene-2026); margen récord tras recortes de personal.",
           "Ingreso postpago orgánico en baja y ARPA -1,9%.",
           "Invierte en red y espectro aunque no crezca: deuda neta ~162 mil M."],
    "COP": ["La E&P más grande y diversificada; plan de +7 mil M de FCF a 2029 (Willow, GNL).",
            "El precio descuenta un WTI de ~USD 85-88 sin el plan, ~70 con el plan.",
            "Recompras de 5,4 mil M en 9M26."],
}
VIG = {
    "CHTR": ["Altas/bajas de internet por trimestre", "Sinergias de Cox y capex 2027 (≤ 11 mil M)", "Apalancamiento hacia 3,5x"],
    "CI": ["Resultado del PBM en 2027", "Reforma de PBM en el Congreso", "Delinking de Part D desde 2028"],
    "DVA": ["Volumen de tratamientos", "Ingreso vs costo por tratamiento", "Guía 2027 (feb-2027)", "Ventas de Berkshire"],
    "CMCSA": ["Altas/bajas de banda ancha y ARPU", "Reparto de deuda en la escisión de NBCU", "Margen de conectividad"],
    "CVS": ["Margen de Aetna 2027", "Form 10 de la separación", "Guía de feb-2027"],
    "GL": ["Agentes de American Income", "Certificación de la demanda colectiva", "Persistencia de pólizas"],
    "CPAY": ["Precio del combustible", "Cierre de BILL", "Pérdidas crediticias"],
    "FIS": ["Retención de clientes de Banking", "Test de goodwill", "Guía 2027"],
    "LULU": ["Comparables de las Américas", "Resultados del 3T26 (dic-2026)", "Margen bruto y aranceles"],
    "UAL": ["Combustible y traslado a tarifas", "Contrato de técnicos y pilotos", "CASM-ex 2027"],
    "BRO": ["Crecimiento orgánico", "Renovaciones del 1-ene-2027", "Sinergias de Accession"],
    "UHS": ["Aprobaciones de CMS a pagos estatales", "Guía 2027", "Margen de salud conductual"],
    "FANG": ["WTI y curva de futuros", "Cierre de Double Eagle", "Guía 2027"],
    "OXY": ["WTI", "Recompra de bonos", "Guía 2027"],
    "COP": ["WTI", "Avance de Willow y GNL", "Cierre de Kirkuk"],
    "CTSH": ["Guía 2027 (feb-2027)", "Reservas y crecimiento orgánico", "Precios por IA en el sector"],
    "ADBE": ["Guía FY27 (dic-2026)", "ARR orgánico", "Margen y costo de cómputo de IA"],
    "CLX": ["Ventas orgánicas sin GOJO", "Margen bruto FY27", "Estrategia del nuevo CEO"],
    "VZ": ["Ingreso postpago y ARPA", "Guía 2027", "Capex y espectro"],
}


def main():
    rf, rf_fecha, _ = rates.rf10()
    sist = pd.read_csv(os.path.join(ROOT, "data", "q1_sistematico.csv")).set_index("ticker")
    sc = pd.read_csv(os.path.join(ROOT, "data", "screen_sp500.csv")).set_index("ticker")
    fichas = dict(F_Q1)
    pil = {t: F_PIL[t] for t in ("LYB", "LUV", "HPQ", "T", "ACGL")}
    res = {t: calcular(f, rf) for t, f in {**fichas, **pil}.items()}
    filas = []
    for t, r in res.items():
        filas.append(dict(ticker=t, nombre=r["nombre"], sector=sc.sector.get(t), brecha_screen=sc.brecha.get(t),
                          upside_sistematico=sist.upside_esperado.get(t), upside_verificado=r["upside_esperado"],
                          precio=r["precio"], valor_esperado=r["valor_esperado"], precio_entrada=r["precio_entrada"],
                          origen="piloto" if t in pil else "verificación Q1"))
    V = pd.DataFrame(filas).sort_values("upside_verificado", ascending=False)
    final = V[V.upside_verificado > UMBRAL]
    grupo2 = V[(V.upside_verificado >= UMBRAL_2) & (V.upside_verificado <= UMBRAL)]
    sin_verif = sist[(sist.upside_esperado >= UMBRAL_2) & (sist.upside_esperado <= UMBRAL) & ~sist.index.isin(V.ticker)]
    os.makedirs(OUT, exist_ok=True)
    V.to_csv(os.path.join(OUT, "q1_verificadas.csv"), index=False)
    with open(os.path.join(OUT, "q1_final.json"), "w") as fh:
        json.dump(dict(rf=rf, rf_fecha=rf_fecha, umbral=UMBRAL, final=final.to_dict("records"),
                       grupo_15_25=grupo2.to_dict("records"), sin_verificar_15_25=list(sin_verif.index),
                       verificadas=V.to_dict("records")), fh, indent=1, default=str, ensure_ascii=False)
    orden = list(V.ticker[V.origen == "verificación Q1"])
    X.build([fichas[t] for t in orden], [res[t] for t in orden], rf, os.path.join(OUT, "q1_fichas.xlsx"))

    pct, num, pill = P.pct, P.num, P.pill
    n_sist = int(sist.upside_esperado.notna().sum())
    n_25 = int((sist.upside_esperado > UMBRAL).sum())
    def link(t, origen):
        return f'<a class="tk" href="#{t.lower()}">{t}</a>' if origen != "piloto" else f'<span class="tk">{t}</span>'
    fil_g2 = "".join(
        f'<tr><td>{link(r.ticker, r.origen)}</td><td>{r.nombre}</td><td>{r.sector}</td>'
        f'<td class="r num">{num(r.precio)}</td><td class="r num">{num(r.valor_esperado)}</td>'
        f'<td class="r num pos"><b>{pct(r.upside_verificado)}</b></td><td class="r num">{num(r.precio_entrada)}</td>'
        f'<td class="r num">{pct(r.upside_sistematico)}</td><td class="r num">{pct(r.brecha_screen)}</td></tr>'
        for r in grupo2.itertuples())
    fil_final = "".join(
        f'<tr><td><a class="tk" href="#{r.ticker.lower()}">{r.ticker}</a></td><td>{r.nombre}</td><td>{r.sector}</td>'
        f'<td class="r num">{num(r.precio)}</td><td class="r num">{num(r.valor_esperado)}</td>'
        f'<td class="r num pos"><b>{pct(r.upside_verificado)}</b></td><td class="r num">{num(r.precio_entrada)}</td>'
        f'<td class="r num">{pct(r.upside_sistematico)}</td><td class="r num">{pct(r.brecha_screen)}</td></tr>'
        for r in final.itertuples())
    fil_ver = "".join(
        f'<tr><td>{"<a class=tk href=#" + r.ticker.lower() + ">" + r.ticker + "</a>" if r.origen != "piloto" else r.ticker}</td>'
        f'<td>{r.nombre}</td><td class="r num">{pct(r.brecha_screen)}</td><td class="r num">{pct(r.upside_sistematico)}</td>'
        f'<td class="r num {"pos" if r.upside_verificado > 0 else "neg"}"><b>{pct(r.upside_verificado)}</b></td>'
        f'<td>{"<span class=\'pill c-COMPRA\'>Pasa</span>" if r.upside_verificado > UMBRAL else ("<span class=\'pill c-MANTENER\'>Compra &lt; 25%</span>" if r.upside_verificado >= 0.2 else "<span class=\'pill c-VENTA\'>No pasa</span>")}</td>'
        f'<td>{r.origen}</td></tr>' for r in V.itertuples())
    tabs_btn = "".join(f'<a class="tabbtn" href="#{t.lower()}">{t}</a>' for t in orden)
    panels = "".join(P.tab(fichas[t], res[t], sc.loc[t].to_dict(), COMP, VIG, OUT) for t in orden)
    html = f"""<title>Quintil 1 verificado</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap">
<style>{P.ESTILO}
nav.tabs {{ display: flex; flex-wrap: wrap; gap: 6px; position: sticky; top: env(safe-area-inset-top, 0px); z-index: 5;
  background: var(--bg); padding-block: 8px; border-bottom: 1px solid var(--line); }}
.tabbtn {{ font-family: var(--f-num); font-size: 13px; padding: 6px 10px; border: 1px solid var(--line); border-radius: 8px;
  color: var(--ink); text-decoration: none; background: var(--surface); }}
.tabbtn[aria-current="page"] {{ background: var(--accent); color: var(--surface); border-color: var(--accent); }}
.tabpanel {{ display: grid; gap: 20px; }} .tabpanel[hidden] {{ display: none !important; }}
.chart-esc {{ max-width: 680px; }}
.tabhead {{ display: flex; flex-wrap: wrap; justify-content: space-between; gap: 16px; align-items: end; }}
.co {{ font-size: 26px; margin: 2px 0 0; }} .co .tk {{ color: var(--muted); font-size: 18px; }}
.kpis {{ display: flex; flex-wrap: wrap; gap: 18px; }} .kpis div {{ display: grid; gap: 2px; }}
.kpis span {{ font-size: 11px; color: var(--muted); text-transform: uppercase; letter-spacing: .05em; }}
.kpis b {{ font-size: 20px; font-weight: 500; }}
.panel h3 {{ font-size: 15px; margin: 0 0 10px; }} .panel ul {{ padding-left: 18px; margin: 0; display: grid; gap: 6px; }}
td.tesis {{ white-space: normal; min-width: 260px; color: var(--muted); font-size: 12.5px; }}
details.research summary {{ cursor: pointer; font-weight: 600; }}
details.research h3 {{ font-size: 14px; margin: 16px 0 6px; color: var(--accent); }}
details.research h4 {{ font-size: 13px; margin: 12px 0 4px; }}
details.research p, details.research li {{ max-width: 95ch; font-size: 13px; }}
.funnel {{ display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 10px; }}
.funnel div {{ background: var(--surface); border: 1px solid var(--line); border-radius: 10px; padding: 12px 14px; display: grid; gap: 2px; }}
.funnel b {{ font-family: var(--f-num); font-size: 26px; font-weight: 500; color: var(--accent); }}
.funnel span {{ font-size: 12px; color: var(--muted); }}
.callout {{ border-left: 4px solid var(--hold); background: var(--hold-bg); border-radius: 10px; padding: 12px 16px; }}
.callout p {{ margin: 0; max-width: 90ch; }}
a.tk {{ color: var(--accent); font-family: var(--f-num); }}
@media (max-width: 760px) {{ .funnel {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }} }}
</style>
<div class="wrap">
  <header>
    <div class="eyebrow">Expectations Investing · quintil 1 · 30-11-2026</div>
    <h1>Quintil 1 verificado</h1>
    <p class="lede">Las 84 compañías del quintil 1 del screen pasaron por el método completo con reglas fijas; las que superaron
      {pct(UMBRAL)} de upside esperado se verificaron con investigación (normalización, escenarios y análisis competitivo).
      Margen de seguridad del método: 20%. Rf {pct(rf, 2)} (FRED, {rf_fecha}).</p>
  </header>
  <nav class="tabs" aria-label="Compañías"><a class="tabbtn" href="#resumen">Resumen</a>{tabs_btn}</nav>
  <section class="tabpanel" id="resumen">
    <div class="funnel">
      <div><b>84</b><span>Quintil 1 del screen</span></div>
      <div><b>{n_sist}</b><span>Analizadas con reglas fijas</span></div>
      <div><b>{n_25}</b><span>Upside &gt; 25% en el filtro sistemático</span></div>
      <div><b>{len(final)} + {len(grupo2)}</b><span>Upside &gt; 25% y entre 15-25% después de verificar</span></div>
    </div>
    <div class="panel"><h3>Lista final: upside esperado &gt; {pct(UMBRAL)}</h3>
      <div class="scroll"><table><thead><tr><th>Ticker</th><th>Compañía</th><th>Sector</th><th class="r">Precio</th>
        <th class="r">Valor esperado</th><th class="r">Upside esperado</th><th class="r">Precio de entrada</th>
        <th class="r">Filtro sistemático</th><th class="r">Brecha screen</th></tr></thead><tbody>{fil_final}</tbody></table></div>
      <p class="note">Pediste 25 nombres: con la verificación quedan {len(final)}. No se completó la lista con nombres que no pasan.</p></div>
    <div class="panel"><h3>Segundo grupo: upside esperado entre {pct(UMBRAL_2)} y {pct(UMBRAL)}</h3>
      <div class="scroll"><table><thead><tr><th>Ticker</th><th>Compañía</th><th>Sector</th><th class="r">Precio</th>
        <th class="r">Valor esperado</th><th class="r">Upside esperado</th><th class="r">Precio de entrada</th>
        <th class="r">Filtro sistemático</th><th class="r">Brecha screen</th></tr></thead><tbody>{fil_g2}</tbody></table></div>
      <p class="note">CVS y AT&amp;T pasan el margen de seguridad del método (20%); GL y ACGL no. AT&amp;T y ACGL vienen del
        piloto (su ficha está en la página del piloto). Sin verificar: {", ".join(sin_verif.index) or "ninguna"} daban entre
        {pct(UMBRAL_2)} y {pct(UMBRAL)} en el filtro sistemático pero no se investigaron (la verificación suele bajar el upside).</p></div>
    <div class="callout"><p><b>Por qué cae tanto.</b> El filtro sistemático usa la mediana de 10 años del margen y el consenso. La
      investigación encontró en casi todas un motivo para que esa historia no sirva: fusiones que inflan el consenso (FIS, BRO, CHTR),
      márgenes que no vuelven (CMCSA, LULU, UHS), petróleo caro en el TTM (FANG, OXY, COP), capex subestimado (UAL) o socios
      minoritarios (DVA). En promedio, el upside verificado es mucho menor que el sistemático.</p></div>
    <div class="panel"><h3>Las 20 verificadas (15 del Q1 + 5 del piloto)</h3>
      <div class="scroll"><table><thead><tr><th>Ticker</th><th>Compañía</th><th class="r">Brecha screen</th>
        <th class="r">Filtro sistemático</th><th class="r">Verificado</th><th>Resultado</th><th>Origen</th></tr></thead>
        <tbody>{fil_ver}</tbody></table></div></div>
    <div class="callout"><p><b>Pendiente del analista.</b> Escenarios y probabilidades son borrador. Las cuatro finalistas tienen
      riesgos concretos: CHTR (apalancamiento de 4x; el bajista queda por debajo del precio), CI (reforma de PBM), DVA (deuda y
      patrimonio negativo) y CMCSA (escisión de NBCU). Los supuestos se editan en el Excel.</p></div>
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
    with open(os.path.join(OUT, "q1.html"), "w") as fh:
        fh.write(html)
    print(final[["ticker", "upside_verificado", "precio", "valor_esperado", "precio_entrada"]].round(3).to_string(index=False))
    return V


if __name__ == "__main__":
    main()
