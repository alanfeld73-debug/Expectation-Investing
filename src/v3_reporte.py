"""Página de resultados del backtest v3 (PREREGISTRO_V3.md): resultados/v3_backtest.html."""
import json
import os

import pandas as pd

import piloto as P
from pit import ROOT

R = json.load(open(os.path.join(ROOT, "data", "backtest", "v3_resultado.json")))
pct, num = P.pct, P.num
A = pd.DataFrame(R["anual"])
cols = ["R1 tercio 1", "R0 tercio 1", "Franquicias (pesos iguales)", "SPY", "RSP"]
fmt = lambda x: f'<span class="{"pos" if x >= 0 else "neg"}">{pct(x, 1)}</span>'
filas = "".join(f"<tr><td>{y}</td>" + "".join(f"<td class='r num'>{fmt(A.loc[y, c])}</td>" for c in cols) + "</tr>" for y in A.index)
filas += "<tr><td><b>CAGR</b></td>" + "".join(f"<td class='r num'><b>{fmt(R['cagr'][c])}</b></td>" for c in cols) + "</tr>"
ok = lambda b: '<span class="pill compra">Cumple</span>' if b else '<span class="pill venta">No cumple</span>'
c1, c2, c3 = R["criterio1"], R["criterio2"], R["criterio3"]
pf = pd.DataFrame(R["por_fecha"])
filas_f = "".join(f"<tr><td>{str(r.fecha)[:7]}</td><td class='r num'>{r.n}</td><td class='r num'>{pct(r.med_r0)}</td><td class='r num'>{pct(r.med_r1)}</td>"
                  f"<td class='r num'>{r.baratas_r0}</td><td class='r num'>{r.baratas_r1}</td></tr>" for r in pf.itertuples())
ac, ab = R["acierto_3a"], R["acierto_base_3a"]
html = f"""<title>Backtest v3</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap">
<style>{P.ESTILO} .pill.compra{{background:var(--pos-bg,#e3f4e8);color:var(--pos,#1a7f37)}} 
.wrapt td,.wrapt th{{white-space:normal;min-width:70px}} .pill.venta{{background:var(--neg-bg,#fbe4e4);color:var(--neg,#b42318)}}</style>
<div class="wrap">
  <header>
    <div class="eyebrow">Expectations Investing · prueba pre-registrada · 03-12-2026</div>
    <h1>Backtest v3: persistencia en franquicias</h1>
    <p class="lede">¿Mejora la selección suponer que las franquicias siguen creciendo como en los últimos 10 años (R1) en lugar de
      volver a la media (R0)? Universo mecánico: miembros del S&amp;P 500 con ROIC mediano ≥ 20% y ≥ 12% en el 80% de los años, con
      datos de la SEC presentados hasta cada fecha (28 a 90 compañías por año). Tercio de mayor brecha, pesos iguales, 12 meses, 20 pb
      por lado. Reglas y criterio fijados antes de calcular (PREREGISTRO_V3.md).</p>
  </header>
  <section class="panel"><h3>Veredicto: la v3 no se adopta</h3>
    <div class="scroll"><table class="wrapt"><thead><tr><th>Criterio pre-registrado</th><th>Resultado</th><th></th></tr></thead><tbody>
      <tr><td>1. R1 le gana al universo de franquicias en ≥ 60% de los años y en CAGR</td><td>{c1['gana_universo']} de {c1['de']} años; CAGR {pct(R['cagr']['R1 tercio 1'], 1)} vs {pct(R['cagr']['Franquicias (pesos iguales)'], 1)}</td><td>{ok(c1['cumple'])}</td></tr>
      <tr><td>2. R1 con mayor CAGR que R0</td><td>{pct(c2['cagr_r1'], 1)} vs {pct(c2['cagr_r0'], 1)}</td><td>{ok(c2['cumple'])}</td></tr>
      <tr><td>3. Alfa de R1 sobre el universo (FF5 + momentum) con t ≥ 1,5</td><td>{pct(c3['alfa_anual'], 1)} anual, t = {num(c3['t'], 2)}</td><td>{ok(c3['cumple'])}</td></tr>
    </tbody></table></div>
    <p>La lección de ASML no se generaliza: suponer que cada franquicia mantiene su crecimiento pasado lleva a comprar las que más
      crecieron, y en promedio no le ganan a las demás franquicias. La reversión a la media es real en el promedio (es lo que dicen
      los base rates del libro); ASML fue la excepción, y la elegimos sabiendo que ganó.</p></section>
  <section class="panel"><h3>Retornos anuales (años completos)</h3>
    <div class="scroll"><table><thead><tr><th>Año</th>{"".join(f"<th class='r'>{c}</th>" for c in cols)}</tr></thead><tbody>{filas}</tbody></table></div>
    <p class="note">Período {R['desde']} a {R['hasta']}. El universo arranca en 2014 porque el ROIC necesita 6 ejercicios en la base
      point-in-time (XBRL desde 2009).</p></section>
  <section class="panel"><h3>Hallazgo exploratorio (no pre-registrado)</h3>
    <p>El modelo actual (R0) <b>sí</b> eligió bien dentro de las franquicias: su tercio de mayor brecha rindió {pct(R['cagr']['R0 tercio 1'], 1)}
      anual contra {pct(R['cagr']['Franquicias (pesos iguales)'], 1)} del universo, con alfa de {pct(c3['r0_alfa_anual'], 1)} anual (t =
      {num(c3['r0_t'], 2)}) contra Fama-French 5 + momentum. Y las franquicias con pesos iguales le ganaron al SPY
      ({pct(R['cagr']['Franquicias (pesos iguales)'], 1)} vs {pct(R['cagr']['SPY'], 1)}). Sugiere un uso del método: <b>filtrar por calidad
      y elegir por brecha dentro de ese grupo</b>. Como no estaba pre-registrado, es una hipótesis para una prueba nueva, no una
      conclusión.</p>
    <p>Tasa de acierto a 3 años (franquicias con brecha ≥ 0 que después le ganaron al SPY): R0 {pct(ac['r0']['tasa'])} (n = {ac['r0']['n']}),
      R1 {pct(ac['r1']['tasa'])} (n = {ac['r1']['n']}), todas las franquicias {pct(ab['tasa'])} (n = {ab['n']}).</p></section>
  <section class="panel"><h3>¿R1 declara barato a todo?</h3>
    <div class="scroll"><table><thead><tr><th>Fecha</th><th class="r">Franquicias</th><th class="r">Brecha mediana R0</th>
      <th class="r">Brecha mediana R1</th><th class="r">Con brecha ≥ 20% R0</th><th class="r">Con brecha ≥ 20% R1</th></tr></thead>
      <tbody>{filas_f}</tbody></table></div>
    <p class="note">R1 sube la brecha en los años de crecimiento previo alto, pero no convierte a todo en barato: desde 2024 la
      mediana sigue en -25% a -31%.</p></section>
</div>
"""
open(os.path.join(ROOT, "resultados", "v3_backtest.html"), "w").write(html)
print("ok")
