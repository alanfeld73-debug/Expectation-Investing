"""Página de la estrategia calidad + upside: resultados/calidad/calidad.html (cartera, reglas y seguimiento).

Uso: python calidad_pagina.py [fecha de la cartera]  (correr antes calidad_seguimiento.py)
"""
import json
import os
import sys

import pandas as pd

import piloto as P
from pit import ROOT

OUT = os.path.join(ROOT, "resultados", "calidad")


def main(fecha):
    pct, num = P.pct, P.num
    C = pd.read_csv(os.path.join(OUT, f"cartera_{fecha}.csv"))
    U = pd.read_csv(os.path.join(OUT, f"universo_{fecha}.csv"))
    meta = json.load(open(os.path.join(OUT, f"cartera_{fecha}.json")))
    S = json.load(open(os.path.join(OUT, "seguimiento.json")))
    bt = json.load(open(os.path.join(ROOT, "resultados", "v3_resultado.json")))
    fmt = lambda x: f'<span class="{"pos" if x >= 0 else "neg"}">{pct(x, 1)}</span>'
    filas = "".join(
        f"<tr><td><b>{r.ticker}</b></td><td>{r.nombre}</td><td>{r.sector}</td><td class='r num'>{num(r.precio)}</td>"
        f"<td class='r num'>{fmt(r.brecha_r0)}</td><td class='r num'>{pct(r.roic_med)}</td><td class='r num'>{int(r.cap)}</td>"
        f"<td class='r num'>{pct(r.g_r0, 1)}</td><td class='r num'>{pct(r.margen)}</td><td class='r num'>{pct(r.wacc, 1)}</td></tr>"
        for r in C.itertuples())
    sect = C.groupby("sector").size().sort_values(ascending=False)
    filas_s = "".join(f"<tr><td>{s}</td><td class='r num'>{n}</td><td class='r num'>{pct(n / len(C))}</td>"
                      f"<td class='r num'>{int((U[U.valido].sector == s).sum())}</td></tr>" for s, n in sect.items())
    ret = S["retorno"]
    filas_r = "".join(f"<tr><td>{k}</td><td class='r num'>{fmt(v)}</td></tr>" for k, v in ret.items())
    otras = U[U.valido & (U.tercio_r0 != 1)].sort_values("brecha_r0", ascending=False)
    filas_o = ", ".join(f"{r.ticker} ({pct(r.brecha_r0)})" for r in otras.itertuples())
    cg = bt["cagr"]
    estilo = open(os.path.join(ROOT, "src", "q1_final.py")).read().split("<style>{P.ESTILO}")[1].split("</style>")[0].replace("{{", "{").replace("}}", "}")
    html = f"""<title>Calidad + upside</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap">
<style>{P.ESTILO}{estilo} .wrapt td,.wrapt th{{white-space:normal}}</style>
<div class="wrap">
  <header>
    <div class="eyebrow">Expectations Investing · estrategia pre-registrada · armada el {fecha}</div>
    <h1>Calidad + upside</h1>
    <p class="lede">Cartera sistemática: entre las franquicias del S&amp;P 500 (ROIC mediano ≥ 20% sostenido), el tercio con mayor
      brecha entre el valor del modelo y el precio, con pesos iguales. Se sigue hacia adelante contra SPY, RSP y el universo de
      calidad, sin cambiar reglas (PREREGISTRO_CALIDAD.md). Rebalanceo anual en diciembre; evaluación formal en diciembre de 2029.</p>
  </header>
  <div class="funnel">
    <div><b>{meta['n_universo']}</b><span>Franquicias en el universo</span></div>
    <div><b>{meta['n_cartera']}</b><span>En la cartera (tercio de mayor brecha)</span></div>
    <div><b>{S['dias']}</b><span>Días de seguimiento (al {S['ultima_fecha']})</span></div>
    <div><b>{pct(ret['Cartera calidad + upside'] - ret['SPY'], 1)}</b><span>Cartera menos SPY</span></div>
  </div>
  <section class="panel"><h3>Seguimiento</h3>
    <div class="scroll"><table class="wrapt"><thead><tr><th>Desde el {fecha}</th><th class="r">Retorno total</th></tr></thead><tbody>{filas_r}</tbody></table></div>
    <p class="note">Precios ajustados por dividendos (Yahoo); la cartera y el universo descuentan 20 pb de entrada. Para actualizar:
      python src/calidad_seguimiento.py y python src/calidad_pagina.py.</p></section>
  <section class="panel"><h3>Por qué esta estrategia</h3>
    <p>En el backtest v3 (2015-2026, datos point-in-time) esta misma regla rindió <b>{pct(cg['R0 tercio 1'], 1)}</b> anual contra
      {pct(cg['Franquicias (pesos iguales)'], 1)} del universo de franquicias, {pct(cg['SPY'], 1)} del SPY y {pct(cg['RSP'], 1)} del RSP, con
      alfa de {pct(bt['criterio3']['r0_alfa_anual'], 1)} (t = {num(bt['criterio3']['r0_t'], 2)}) contra Fama-French 5 + momentum. Fue un hallazgo
      no buscado sobre datos ya vistos: por eso se valida solo hacia adelante.</p>
    <p><b>Criterio de éxito a 3 años (fijado hoy):</b> retorno acumulado neto mayor que SPY y que RSP, y mayor que el universo de
      calidad con pesos iguales.</p></section>
  <section class="panel"><h3>La cartera ({meta['n_cartera']} acciones, {pct(1 / meta['n_cartera'], 1)} cada una)</h3>
    <div class="scroll"><table><thead><tr><th>Ticker</th><th>Compañía</th><th>Sector</th><th class="r">Precio de entrada</th>
      <th class="r">Brecha</th><th class="r">ROIC mediano</th><th class="r">CAP</th><th class="r">Crec. año 1</th><th class="r">Margen EBIT</th>
      <th class="r">WACC</th></tr></thead><tbody>{filas}</tbody></table></div>
    <p class="note">Brecha = valor del modelo sistemático / precio - 1 (crecimiento del último ejercicio con desaceleración al base
      rate, margen actual, sin escenarios investigados). No es la ficha completa: LULU, ADBE, DECK y ZTS tienen ficha investigada
      con resultados distintos. Alphabet entra con sus dos clases (GOOG y GOOGL), como en el backtest: pesa el doble.</p></section>
  <section class="panel"><h3>Sectores</h3>
    <div class="scroll"><table><thead><tr><th>Sector</th><th class="r">En cartera</th><th class="r">Peso</th><th class="r">En el universo</th></tr></thead>
      <tbody>{filas_s}</tbody></table></div></section>
  <section class="panel"><h3>Resto del universo de calidad (fuera de la cartera)</h3><p class="note" style="white-space:normal">{filas_o}</p></section>
</div>
"""
    open(os.path.join(OUT, "calidad.html"), "w").write(html)
    print("ok", len(C))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "2026-12-03")
