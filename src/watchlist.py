"""Watchlist del usuario (21 compañías) con el método completo: resultados/watchlist/watchlist.html, .xlsx y .json.

Uso: python watchlist.py
"""
import json
import os

import pandas as pd

import excel_fichas as X
import piloto as P
import rates
from ficha import calcular
from fichas_watchlist import FICHAS, ORDEN

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "resultados", "watchlist")

COMP = {
    "BKNG": ["Líder global en reservas de hoteles con margen ~35% y capital de trabajo negativo.",
             "Riesgo central: agentes de IA que intermedien y cobren peaje (hoy <1% de las reservas).",
             "Recompras de ~10 mil M por año."],
    "UBER": ["Red de movilidad y delivery con margen en expansión (~14% normalizado).",
             "Vehículos autónomos: oportunidad (agregador) o amenaza (desintermediación).",
             "Oferta por Delivery Hero (no incluida)."],
    "CART": ["En proceso de compra por DoorDash a USD 62,77 por acción.",
             "Riesgo regulatorio: DoorDash tiene 65% de las órdenes de delivery en EE.UU.",
             "Multa de USD ~5 por acción si la FTC la bloquea."],
    "V": ["Red de pagos con margen de ~65%: una de las mejores franquicias del mundo.",
          "El residual de Rappaport (sin crecimiento después del año 10) castiga a franquicias de ventaja larga: mirar MIFP.",
          "Riesgos regulatorios (DOJ débito, Reg II) y stablecoins."],
    "DLO": ["Procesador de pagos en mercados emergentes; TPV +77% pero take rate cayendo.",
            "Concentración: 10 comercios son 61% de los ingresos.",
            "Caja neta corporativa ~0,4 mil M (no la caja total)."],
    "NU": ["Banco digital líder en Brasil, en expansión en México y Colombia.",
           "ROE de ~32%, cartera +33%, mora 90+ de 7,3%.",
           "Riesgo de crédito y regulatorio; la tasa efectiva sube desde 2028."],
    "MELI": ["E-commerce y fintech dominante en América Latina.",
             "Margen deprimido por inversión en envíos y crédito; competencia de Shopee, Temu, Amazon y Nu.",
             "Prima de riesgo país y WACC alto (14%)."],
    "VIST": ["Productor de bajo costo en Vaca Muerta con crecimiento de producción de ~20% por año.",
             "Muy sensible al Brent y al riesgo argentino.",
             "Recompras en curso, sin dividendos."],
    "NVO": ["Líder en diabetes y obesidad, pero perdiendo frente a Lilly.",
            "Recortes de precio en EE.UU. y genéricos de semaglutida fuera de EE.UU.",
            "Patente en EE.UU. hasta ~2031-32; la cartera de reemplazo es la clave."],
    "CEG": ["Mayor operador nuclear de EE.UU.; contratos con hiperescaladores.",
            "La mitad de la utilidad 2026 viene de precios por encima de lo normal.",
            "Techo de capacidad PJM hasta 2029/30."],
    "VST": ["Generadora diversificada (ERCOT y PJM) con contratos con AWS y Meta.",
            "Cobertura alta en 2027; la parte abierta de 2028 es el riesgo.",
            "El FCF ajustado suma la SBC y casi no paga impuestos en caja."],
    "TLN": ["Contrato nuclear con AWS en Susquehanna hasta 2042.",
            "Capacidad 2027-29 ya monetizada para recompras.",
            "Cobertura de 35% en 2028; nuevo CEO."],
    "NBIS": ["Neocloud de GPUs con contratos con Microsoft y Meta.",
             "Capex enorme (27 mil M en 2026, 40-45 mil M en 2027) y dilución.",
             "El valor depende del ROIC incremental: el bajista vale menos que cero."],
    "MP": ["Única cadena integrada de tierras raras e imanes en EE.UU.",
           "Precio piso del DoD de USD 110/kg y offtake de imanes con EBITDA garantizado.",
           "El precio exige el escenario alcista o una ventaja muy larga."],
    "CROX": ["Margen alto (~22%) con HEYDUDE recuperándose.",
             "Riesgo de moda en Norteamérica.",
             "Recompras agresivas."],
    "GTBIF": ["Operador de cannabis multiestado.",
              "La tasa impositiva (280E) es la palanca principal.",
              "Licencia de marca a RYTHM como costo permanente."],
    "VU": ["Etiquetas electrónicas para retail; Walmart es más de 70% de las ventas.",
           "El despliegue en Walmart EE.UU. termina a fin de 2026.",
           "Datos de prensa: el sitio de la compañía estaba bloqueado."],
    "TOYO": ["Fabricante solar con costos bajos, P/E de ~2,4x.",
             "Decisión anti-elusión sobre celdas etíopes en diciembre.",
             "El mayor cliente dejó de comprar; inventario duplicado."],
    "CTEK": ["Microcap canadiense de servicios para petróleo y gas.",
             "Un solo contrato internacional explica el crecimiento.",
             "Muy ilíquida."],
    "GGGOF": ["Minera de oro pequeña en Sudáfrica y Nuevo México.",
              "Valor muy sensible al precio del oro.",
              "El residual perpetuo sobrevalora una mina con ~10 años de vida."],
    "RX": ["Farmacéutica especializada canadiense con caja neta.",
           "Concentración en FeraMAX y licencias de terceros.",
           "Sin prima por tamaño queda con margen; con prima, cerca del precio."],
}
VIG = {t: ["Ver la investigación completa más abajo"] for t in ORDEN}
VIG.update({"CART": ["Revisión antimonopolio de la FTC", "Precio de DASH"], "TOYO": ["Decisión del Departamento de Comercio (10-17 dic)"],
            "BKNG": ["Marketing como % de bookings", "Guía 2027 (feb)"], "NVO": ["Ventas de Wegovy pill", "Resultados de CagriSema"],
            "DLO": ["Take rate", "Guía 2027"], "VIST": ["Brent", "Producción vs 185 Mboe/d"], "UBER": ["Delivery Hero", "Flota autónoma"]})


def main():
    rf, rf_fecha, _ = rates.rf10()
    fichas = [FICHAS[t] for t in ORDEN]
    res = {t: calcular(FICHAS[t], rf) for t in ORDEN}
    V = pd.DataFrame([dict(ticker=t, nombre=FICHAS[t].nombre, modelo=FICHAS[t].modelo, precio=FICHAS[t].precio,
                           valor_esperado=r["valor_esperado"], upside=r["upside_esperado"], precio_entrada=r["precio_entrada"],
                           bajista=r["escenarios"][0]["valor"], base=r["escenarios"][1]["valor"],
                           alcista=r["escenarios"][2]["valor"], veredicto=r["veredicto"]) for t, r in res.items()])
    V = V.sort_values("upside", ascending=False)
    os.makedirs(OUT, exist_ok=True)
    V.to_csv(os.path.join(OUT, "watchlist.csv"), index=False)
    with open(os.path.join(OUT, "watchlist.json"), "w") as fh:
        json.dump(dict(rf=rf, rf_fecha=rf_fecha, fichas=V.to_dict("records")), fh, indent=1, default=str, ensure_ascii=False)
    orden = list(V.ticker)
    X.build([FICHAS[t] for t in orden], [res[t] for t in orden], rf, os.path.join(OUT, "watchlist_fichas.xlsx"))
    pct, num, pill = P.pct, P.num, P.pill
    advert = {"GGGOF": "residual perpetuo en una mina", "TOYO": "decisión arancelaria en diciembre", "CTEK": "microcap ilíquida",
              "RX": "depende de la prima por tamaño", "CART": "arbitraje de fusión", "VU": "datos de prensa", "NBIS": "bajista negativo"}
    filas = "".join(
        f'<tr><td><a class="tk" href="#{r.ticker.lower()}">{r.ticker}</a></td><td>{r.nombre}</td><td class="r num">{num(r.precio)}</td>'
        f'<td class="r num">{num(r.bajista)}</td><td class="r num">{num(r.base)}</td><td class="r num">{num(r.alcista)}</td>'
        f'<td class="r num">{num(r.valor_esperado)}</td><td class="r num {"pos" if r.upside >= 0 else "neg"}"><b>{pct(r.upside)}</b></td>'
        f'<td class="r num">{num(r.precio_entrada)}</td><td>{pill(r.veredicto)}</td><td class="note" style="margin:0">{advert.get(r.ticker, "")}</td></tr>'
        for r in V.itertuples())
    tabs_btn = "".join(f'<a class="tabbtn" href="#{t.lower()}">{t}</a>' for t in orden)
    panels = "".join(P.tab(FICHAS[t], res[t], {}, COMP, VIG, OUT) for t in orden)
    n_c = int((V.veredicto == "COMPRA").sum())
    estilo = open(os.path.join(ROOT, "src", "q1_final.py")).read().split("<style>{P.ESTILO}")[1].split("</style>")[0].replace("{{", "{").replace("}}", "}")
    html = f"""<title>Watchlist analizada</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap">
<style>{P.ESTILO}{estilo}</style>
<div class="wrap">
  <header>
    <div class="eyebrow">Expectations Investing · watchlist · 01-12-2026</div>
    <h1>Watchlist analizada</h1>
    <p class="lede">Las 21 compañías de tu lista con el método completo: investigación, normalización, tres escenarios con
      probabilidades y veredicto con margen de seguridad de 20%. Precios de TradingView del 30-11-2026; Rf {pct(rf, 2)} (FRED, {rf_fecha}).
      Montos en USD (CAD y EUR convertidos).</p>
  </header>
  <nav class="tabs" aria-label="Compañías"><a class="tabbtn" href="#resumen">Resumen</a>{tabs_btn}</nav>
  <section class="tabpanel" id="resumen">
    <div class="panel"><h3>Resultado ({n_c} de 21 pasan el margen de seguridad)</h3>
      <div class="scroll"><table><thead><tr><th>Ticker</th><th>Compañía</th><th class="r">Precio</th><th class="r">Bajista</th>
        <th class="r">Base</th><th class="r">Alcista</th><th class="r">Valor esperado</th><th class="r">Upside</th>
        <th class="r">Entrada</th><th>Veredicto</th><th>Advertencia</th></tr></thead><tbody>{filas}</tbody></table></div></div>
    <div class="callout"><p><b>Cómo leerlo.</b> Las compras de mayor upside son microcaps o casos especiales (GGGOF, TOYO, CTEK)
      con advertencias fuertes: datos sin validar, iliquidez o decisiones regulatorias inminentes. Entre las grandes, solo dLocal pasa
      el margen. Las franquicias de crecimiento largo (V, NVO, CEG, TLN, MELI) salen caras con el residual de Rappaport sin
      crecimiento: conviene mirar el MIFP antes de concluir.</p></div>
    <div class="callout"><p><b>Pendiente de decidir.</b> Dos cambios de convención que no apliqué: prima por tamaño en microcaps
      (bajaría CTEK y RX) y residual de vida finita en mineras y petroleras (bajaría GGGOF y VIST). Escenarios y probabilidades son
      borrador para el analista; se editan en el Excel.</p></div>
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
    with open(os.path.join(OUT, "watchlist.html"), "w") as fh:
        fh.write(html)
    print(V[["ticker", "upside", "precio", "valor_esperado", "veredicto"]].round(3).to_string(index=False))
    return V


if __name__ == "__main__":
    main()
