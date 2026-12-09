"""Página del screen de Canadá: resultados/canada/canada.html (de data/canada_screen.csv)."""
import json
import os

import pandas as pd

import piloto as P
from pit import ROOT

OUT = os.path.join(ROOT, "resultados", "canada")


def tabla(d, pct, num, extra_nota=True):
    fmt = lambda x: "—" if pd.isna(x) else f'<span class="{"pos" if x >= 0 else "neg"}">{pct(x)}</span>'
    f = lambda x, s="x": "—" if pd.isna(x) or x <= 0 or x > 500 else f"{x:.1f}{s}"
    filas = "".join(
        f"<tr><td><b>{r.ticker}</b></td><td>{r.nombre}</td><td>{r.sector_tv}</td><td class='r num'>{num(r.precio)}</td>"
        f"<td class='r num'>{r.mcap_m:,.0f}</td><td class='r num'>{fmt(r.brecha)}</td>"
        f"<td class='r num'>{pct(r.margen_ebit) if pd.notna(r.margen_ebit) else ('ROE ' + pct(r.roe) if pd.notna(r.roe) else '—')}</td>"
        f"<td class='r num'>{pct(r.roic) if pd.notna(r.roic) else '—'}</td><td class='r num'>{pct(r.g_ref)}</td>"
        f"<td class='r num'>{f(r.pe)}</td><td class='r num'>{f(r.p_fcf)}</td><td class='r num'>{r.vol_diario_k:,.0f}</td>"
        + (f"<td class='nota'>{r.nota if isinstance(r.nota, str) else ''}</td>" if extra_nota else "") + "</tr>"
        for r in d.itertuples())
    return (f"<div class='scroll'><table class='wrapt'><thead><tr><th>Ticker</th><th>Compañía</th><th>Sector</th><th class='r'>Precio C$</th>"
            f"<th class='r'>Cap. C$ M</th><th class='r'>Brecha</th><th class='r'>Margen EBIT</th><th class='r'>ROIC TTM</th>"
            f"<th class='r'>Crec. año 1</th><th class='r'>P/E</th><th class='r'>P/FCF</th><th class='r'>Volumen diario C$ mil</th>"
            + ("<th>Notas</th>" if extra_nota else "") + f"</tr></thead><tbody>{filas}</tbody></table></div>")


def main():
    pct, num = P.pct, P.num
    D = pd.read_csv(os.path.join(ROOT, "data", "canada_screen.csv"))
    M = json.load(open(os.path.join(OUT, "meta.json")))
    secs = ""
    for ind, titulo, desc in (("SmallCap", "S&amp;P/TSX SmallCap (aproximado)", "acciones comunes de la TSX entre C$100 M y C$1.500 M"),
                              ("Venture", "S&amp;P/TSX Venture Composite (aproximado)", "acciones comunes de la TSX Venture con capitalización de C$10 M o más")):
        g = D[D.indice == ind]
        q1 = g[g.quintil == 1]
        q2 = g[g.quintil == 2]
        rev = g[g.pasa_filtro & g.nota.fillna("").str.contains("[revisar]", regex=False) & g.brecha.notna()].sort_values("brecha", ascending=False).head(12)
        secs += f"""
  <section class="panel"><h3>{titulo}: quintil 1 ({len(q1)} de {M['n_valido'].get(ind, 0)})</h3>
    <p class="note">Universo: {desc} ({M['n_universo'][ind]}). Pasan el filtro de rentabilidad y FCF: {M['n_filtro'][ind]}.
      Con brecha válida (sin marca [revisar]): {M['n_valido'].get(ind, 0)}.</p>
    {tabla(q1, pct, num)}
    <h3 style="margin-top:18px">Quintil 2</h3>{tabla(q2, pct, num)}
    <h3 style="margin-top:18px">Brechas altas excluidas hasta normalizar (marca [revisar])</h3>
    <p class="note">Mismo criterio que en el S&amp;P 500: crecimiento del año 1 mayor a 30%, salto del TTM o valor sin crecimiento mayor a
      150% del EV. En Canadá son sobre todo mineras de oro y plata con ventas infladas por el precio del metal: la brecha mecánica supone
      que el precio actual dura para siempre.</p>
    {tabla(rev, pct, num)}</section>"""
    cal = D[D.calidad == True].sort_values(["indice", "brecha"], ascending=[True, False])
    estilo = open(os.path.join(ROOT, "src", "q1_final.py")).read().split("<style>{P.ESTILO}")[1].split("</style>")[0].replace("{{", "{").replace("}}", "}")
    html = f"""<title>Canadá small y micro caps</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap">
<style>{P.ESTILO}{estilo} .wrapt td,.wrapt th{{white-space:normal}} td.nota{{font-size:12px;color:var(--muted,#667);min-width:180px}}</style>
<div class="wrap">
  <header>
    <div class="eyebrow">Expectations Investing · screen de Canadá · {M['fecha']}</div>
    <h1>Canadá: small y micro caps</h1>
    <p class="lede">El mismo screen del S&amp;P 500 (DCF con consenso o crecimiento TTM desacelerando al base rate, margen EBIT actual, residual
      NOPAT/WACC) aplicado a aproximaciones del S&amp;P/TSX SmallCap y del S&amp;P/TSX Venture Composite, solo con compañías rentables y con
      flujo libre positivo en los últimos 12 meses. Quintil 1 = mayor brecha entre valor y precio dentro de cada índice.</p>
  </header>
  <div class="funnel">
    <div><b>{M['n_universo']['SmallCap']} / {M['n_universo']['Venture']}</b><span>Universo SmallCap / Venture</span></div>
    <div><b>{M['n_filtro']['SmallCap']} / {M['n_filtro']['Venture']}</b><span>Rentables y con FCF positivo</span></div>
    <div><b>{M['n_valido'].get('SmallCap', 0)} / {M['n_valido'].get('Venture', 0)}</b><span>Con brecha válida</span></div>
    <div><b>{pct(M['rf'], 2)}</b><span>Rf (UST 10 años, {M['rf_fecha']})</span></div>
  </div>
  <section class="panel"><h3>Cómo leerlo</h3>
    <p><b>Esto es el paso 1 del método (el screen), no una recomendación.</b> En el S&amp;P 500 el quintil 1 de este screen no le ganó al
      SPY (backtest v1); lo que funcionó fue elegir por brecha dentro de franquicias (ROIC alto y sostenido). Acá no hay historia de ROIC
      point-in-time (las canadienses no presentan en la SEC), así que la marca de calidad usa el ROIC de los últimos 12 meses de TradingView
      (≥ 20%): es más débil que el filtro de 10 años de la estrategia.</p>
    <p>Para pasar a compra cada nombre necesita la ficha completa: normalizar márgenes, escenarios y, en estas compañías, revisar liquidez
      (algunas operan menos de C$20 mil por día) y la calidad del dato.</p></section>
  <section class="panel"><h3>Calidad + upside (ROIC TTM ≥ 20%)</h3>
    <p class="note">Las pocas compañías con brecha válida y ROIC alto, ordenadas por brecha. Es la combinación que funcionó en el S&amp;P 500,
      con un filtro de calidad más débil.</p>
    {tabla(cal, pct, num)}</section>
  {secs}
  <section class="panel"><h3>Supuestos y limitaciones</h3>
    <ul>
      <li>Composición aproximada: S&amp;P no publica las listas y TradingView no informa la pertenencia a índices S&amp;P/TSX. Quedan fuera
        fondos, fideicomisos de ingresos, REITs en unidades tipificados como fondo y CDRs.</li>
      <li>Datos TTM de TradingView en dólares canadienses, sin conciliar contra los estados presentados en SEDAR+.</li>
      <li>Tasa impositiva 26,5% (combinada de Canadá); inversión incremental = default del sector equivalente del S&amp;P 500.</li>
      <li>WACC con la tasa del Tesoro de EE.UU. a 10 años (convención del proyecto) y beta de 5 años acotada 0,8-1,8. Base rates del universo
        de la SEC; con ventas menores a US$100 M (tipo de cambio {M['usdcad']:.4f}, {M['usdcad_fuente']}) el crecimiento converge a 4%.</li>
      <li>Financieras con el modelo EQUITY (utilidad y ROE). En REITs la utilidad incluye revaluaciones de propiedades: tomar con cuidado.</li>
      <li>Con pocos nombres válidos (Venture), los quintiles tienen 4-5 compañías: el orden es frágil.</li>
    </ul></section>
</div>
"""
    open(os.path.join(OUT, "canada.html"), "w").write(html)
    print("ok")


if __name__ == "__main__":
    main()
