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


def bloque_composicion(pct, num):
    """Composición contra el SPY, métricas y riesgo (resultados/calidad/composicion.json, de calidad_composicion.py)."""
    f = os.path.join(OUT, "composicion.json")
    if not os.path.exists(f):
        return ""
    D = json.load(open(f))
    bar = lambda w, c: f'<span style="display:inline-block;height:9px;width:{w * 400:.1f}px;background:{c};border-radius:0 2px 2px 0;vertical-align:middle"></span>'
    filas_sec = "".join(
        f"<tr><td>{s['sector']}</td><td class='r num'>{pct(s['cartera'])}</td><td class='r num'>{pct(s['spy'])}</td>"
        f"<td class='r num'>{'+' if s['cartera'] >= s['spy'] else ''}{pct(s['cartera'] - s['spy'])}</td>"
        f"<td>{bar(s['cartera'], 'var(--accent,#0b6e4f)')}<br>{bar(s['spy'], '#9aa3ad')}</td></tr>" for s in D["sectores"])
    filas_top = "".join(f"<tr><td><b>{t['ticker']}</b></td><td>{t['nombre'].replace(' (Class C)', ' (A + C)')}</td><td class='r num'>{pct(t['w_spy'], 1)}</td>"
                        f"<td class='r num'>{pct(t['w_cart'], 1) if t['w_cart'] else '—'}</td></tr>" for t in D["top_spy"])
    filas_c = "".join(f"<tr><td><b>{c['ticker']}</b></td><td>{c['sector']}</td><td class='r num'>{pct(c['w_cart'], 1)}</td>"
                      f"<td class='r num'>{pct(c['w_spy'], 2)}</td><td class='r num'>{c['w_cart'] / c['w_spy']:.0f}x</td></tr>" for c in D["cartera"])
    M = D["metricas"]
    defs = [("P/E (TTM)", "pe", "x"), ("P/E forward (EPS próximo año)", "pe_fwd", "x"), ("P/FCF", "pfcf", "x"), ("EV/EBIT", "ev_ebit", "x"),
            ("Dividend yield", "div", "%"), ("Margen EBIT", "margen", "%"), ("ROIC", "roic", "%"), ("Crecimiento de ventas (TTM)", "crec", "%"),
            ("Deuda neta / EBITDA", "deuda_ebitda", "x"), ("Beta 5 años", "beta", "b"), ("Capitalización mediana (US$ miles de millones)", "mcap_med", "m"),
            ("Cantidad de compañías", "n", "n")]
    fv = lambda v, t: "—" if v is None else (f"{v:.1f}x" if t == "x" else pct(v, 1) if t == "%" else f"{v:.2f}" if t == "b" else f"{v / 1e9:,.0f}" if t == "m" else f"{int(v)}")
    filas_m = "".join(f"<tr><td>{n}</td>" + "".join(f"<td class='r num'>{fv(M[k][c], t)}</td>" for k in ("cartera", "universo", "spy")) + "</tr>" for n, c, t in defs)
    nombres = {"Franquicias (pesos iguales)": "Franquicias (nuestro universo, pesos iguales)", "MOAT": "MOAT (VanEck Wide Moat ETF)",
               "QUAL": "QUAL (iShares MSCI USA Quality)", "SPHQ": "SPHQ (Invesco S&P 500 Quality)", "SPY": "SPY", "RSP": "RSP (S&P 500 pesos iguales)"}
    def filas_r(lista):
        out, sp = "", None
        for r in lista:
            if "serie" in r:
                continue
            if r["contra"] == "SPY":
                sp = r
            out += (f"<tr><td>{nombres[r['contra']]}</td><td class='r num'>{r['desde'][:4]}</td><td class='r num'>{pct(r['cagr'], 1)}</td><td class='r num'>{pct(r['cagr_ref'], 1)}</td>"
                    f"<td class='r num'>{num(r['sharpe'], 2)}</td><td class='r num'>{num(r['sharpe_ref'], 2)}</td><td class='r num'>{pct(r['te'], 1)}</td>"
                    f"<td class='r num'>{num(r['ir'], 2)}</td><td class='r num'>{num(r['beta'], 2)}</td></tr>")
        return out
    R1, R2 = D["riesgo"]["2011-2026"], D["riesgo"]["2014-2026"]
    sp1 = next(r for r in R1 if r["contra"] == "SPY" and "serie" not in r)
    fr1 = next(r for r in R1 if r["contra"].startswith("Franq") and "serie" not in r)
    return f"""
  <section class="panel"><h3>Contra el SPY: qué tiene y qué no tiene</h3>
    <div class="funnel">
      <div><b>{pct(D['active_share'])}</b><span>Active share (cuánto difiere de los pesos del SPY)</span></div>
      <div><b>{pct(D['peso_spy_en_cartera'])}</b><span>Peso en el SPY de los nombres que tenemos</span></div>
      <div><b>{pct(D['te_ex_ante'], 1)}</b><span>Tracking error de la cartera de hoy (60 meses)</span></div>
      <div><b>{pct(sp1['te'], 1)}</b><span>Tracking error histórico de la regla (2011-2026)</span></div>
    </div>
    <p>La cartera es casi otra cosa que el SPY: 87% de active share. Sobrepondera consumo discrecional (32% contra 11%) e
      industriales, subpondera tecnología (25% contra 35%, sin NVDA, AAPL ni AVGO) y no tiene financieras salvo FactSet, ni energía,
      utilities, real estate o materiales. De las 15 más grandes del SPY tiene solo Alphabet, Microsoft y Meta.</p>
    <div class="scroll"><table><thead><tr><th>Sector</th><th class="r">Cartera</th><th class="r">SPY</th><th class="r">Diferencia</th>
      <th>Cartera (azul) / SPY (gris)</th></tr></thead><tbody>{filas_sec}</tbody></table></div>
    <div class="scroll"><table><thead><tr><th>15 mayores del SPY</th><th>Compañía</th><th class="r">Peso SPY</th><th class="r">Peso cartera</th></tr></thead>
      <tbody>{filas_top}</tbody></table></div>
    <div class="scroll"><table><thead><tr><th>Cartera</th><th>Sector</th><th class="r">Peso cartera</th><th class="r">Peso SPY</th>
      <th class="r">Veces</th></tr></thead><tbody>{filas_c}</tbody></table></div>
    <p class="note">Pesos del SPY aproximados por capitalización de mercado (TradingView, 4-dic-2026); el SPY real usa capitalización
      flotante. Alphabet suma sus dos clases. Tracking error de hoy: desvío anualizado de la diferencia de retornos mensuales de los
      últimos 60 meses entre estos pesos y el SPY (mira hacia atrás; el futuro puede diferir).</p></section>
  <section class="panel"><h3>Métricas: más barata, mismos márgenes, menos crecimiento</h3>
    <div class="scroll"><table><thead><tr><th>Métrica</th><th class="r">Cartera</th><th class="r">Universo de calidad</th><th class="r">SPY</th></tr></thead>
      <tbody>{filas_m}</tbody></table></div>
    <p>La cartera paga {fv(M['cartera']['pe'], 'x')} ganancias y {fv(M['cartera']['pfcf'], 'x')} flujo libre contra {fv(M['spy']['pe'], 'x')} y
      {fv(M['spy']['pfcf'], 'x')} del SPY, con margen EBIT parecido al del universo de calidad ({pct(M['cartera']['margen'])}) y muy superior
      al del SPY ({pct(M['spy']['margen'])}). La contracara: crece menos ({pct(M['cartera']['crec'])} contra {pct(M['spy']['crec'])} del SPY, que
      arrastran NVDA y las grandes de IA) y tiene algo más de deuda que el universo (recompras financiadas con deuda en AZO, DPZ, YUM, LOW).</p>
    <p class="note">Cartera y universo con pesos iguales: los múltiplos son la inversa del rendimiento promedio (E/P, FCF/P, EBIT/EV),
      que es lo que paga una cartera de pesos iguales; margen y beta, promedio; ROIC, crecimiento y deuda neta/EBITDA, mediana.
      SPY: agregados por capitalización (suma de capitalizaciones / suma de ganancias) y promedios ponderados. Datos TTM de
      TradingView al 4-dic-2026; no conciliados contra la SEC compañía por compañía.</p></section>
  <section class="panel"><h3>Riesgo: Sharpe, tracking error e information ratio del backtest</h3>
    <p>De mayo de 2011 a noviembre de 2026 la regla rindió {pct(sp1['cagr'], 1)} anual con Sharpe {num(sp1['sharpe'], 2)}, contra
      {num(sp1['sharpe_ref'], 2)} del SPY y {num(fr1['sharpe_ref'], 2)} de nuestro universo de franquicias. Más retorno con volatilidad parecida
      (beta 1,0): el exceso no vino de tomar más riesgo de mercado. El costo es un tracking error de {pct(sp1['te'], 1)}: en años
      malos se queda muy atrás del SPY (cartera armada en abril de 2024: +11% contra +25%; abril de 2015: −3% contra +1%).</p>
    <div class="scroll"><table><thead><tr><th>Calidad + upside contra…</th><th class="r">Desde</th><th class="r">CAGR cartera</th><th class="r">CAGR ref.</th>
      <th class="r">Sharpe cartera</th><th class="r">Sharpe ref.</th><th class="r">Tracking error</th><th class="r">Inf. ratio</th><th class="r">Beta</th></tr></thead>
      <tbody>{filas_r(R1)}</tbody></table></div>
    <p class="note">Tramo 2014-2026 (universo con 6+ años de historia, el del backtest v3): Sharpe {num(R2[0]['sharpe'], 2)} contra
      {num(R2[0]['sharpe_ref'], 2)} del SPY, tracking error {pct(R2[0]['te'], 1)}, information ratio {num(R2[0]['ir'], 2)}. Sharpe con la tasa libre
      de riesgo de Fama-French; information ratio = exceso de CAGR / tracking error. Las filas de ETFs empiezan cuando hay datos
      (MOAT 2012, QUAL 2013) y comparan el mismo tramo.</p>
    <p><b>¿Franquicias es un índice o un ETF?</b> Ninguno: es el universo que construimos nosotros (todos los miembros del S&amp;P 500
      que pasan el filtro de ROIC en cada fecha, con pesos iguales). Mide si elegir por brecha agrega algo a la calidad. Para tener
      una referencia invertible se agregaron tres ETFs de calidad: MOAT ({pct(next(r for r in R1 if r.get('serie') == 'MOAT')['cagr'], 1)} anual),
      QUAL ({pct(next(r for r in R1 if r.get('serie') == 'QUAL')['cagr'], 1)}) y SPHQ ({pct(next(r for r in R1 if r.get('serie') == 'SPHQ')['cagr'], 1)}):
      en sus mismos tramos empataron con el SPY (SPHQ, +0,4 puntos); la regla les ganó a los tres por 3,7 a 4,1 puntos al año.</p></section>
"""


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
    comp_html = bloque_composicion(pct, num)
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
{comp_html}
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
