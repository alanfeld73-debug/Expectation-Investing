"""ASML con el método de la versión 2. Fuentes: TradingView (3-dic-2026) y resultados/asml/research_ASML.md.
Cifras en EUR convertidas a USD con EURUSD 1,09 (FRED DEXUSEU, 23-nov-2026). Escenarios y probabilidades: BORRADOR.
Uso: python asml.py
"""
import contextlib
import dataclasses as dc
import io

import betas as BT
import ficha as FI
import individual as I
import piloto as P
import rates
from ficha import Escenario as S, Ficha

PARES = ["AMAT", "LRCX", "KLAC", "TER", "ONTO", "NVMI", "ENTG", "ACLS"]   # equipos para semiconductores (EE.UU.)
BETA_IND, BETAS = BT.beta_industria(PARES, "2026-11")
K_RD, K_SGA = 0.1438, 0.01155   # intensidades de la SEC (v2_datos.metricas)

B, M, FX = 1e9, 1e6, 1.09

FICHA = Ficha(
    ticker="ASML", nombre="ASML Holding", modelo="FCF", fecha_datos="2026-12-03",
    precio=1363.67, acciones=381.5 * M, ventas=39.474 * B * FX, ebit=15.218 * B * FX,
    deuda=3.02 * B * FX, caja=12.735 * B * FX + 5.9 * B, beta=BETA_IND, tasa=0.17, inv=0.12,
    notas=("Ventas TTM EUR 39.474 M y EBIT GAAP EUR 15.218 M (38,6%; 44,4% en el 3T26), crecimiento orgánico (guía 2026 subida "
           "tres veces a EUR 44-45 mil M; la meta mínima 2030 llega cuatro años antes). Servicio y upgrades: 27% de las ventas. "
           "China ~20% en 2026 (riesgo MATCH Act sobre DUV). Caja incluye US$5,9 mil M de activos no operativos (participación en "
           "Carl Zeiss SMT, préstamos a Zeiss y Mistral AI). Acciones ~381,5 M después de recompras de 2026. Tasa 17% (innovation "
           "box). Inversión incremental baja porque los anticipos de clientes financian el inventario. Beta: mediana de la industria (equipos para semiconductores, 60 meses vs SPY) por ventaja documentada; la propia es 1,84."),
    escenarios=[
        S("Bajista", 0.25, 0.30, 0.03, margen=0.33, anios_margen=2, inv=0.25,
          trayectoria=[0.30, 0.02, -0.15, -0.10, 0.08, 0.06, 0.05, 0.04, 0.03, 0.03],
          tesis="Recorte del capex de IA en 2028-29 y el MATCH Act golpea China: margen de 33%."),
        S("Base", 0.50, 0.38, 0.04, margen=0.42, anios_margen=2,
          trayectoria=[0.38, 0.18, 0.08, -0.05, 0.05, 0.07, 0.06, 0.05, 0.04, 0.04],
          tesis="Entrega la oferta de 2027-28 que pide la IA, con pausa cíclica en 2029-30: margen de 42%."),
        S("Alcista", 0.25, 0.42, 0.04, margen=0.47, anios_margen=3, inv=0.05,
          trayectoria=[0.42, 0.22, 0.15, 0.08, 0.06, 0.06, 0.05, 0.05, 0.04, 0.04],
          tesis="High-NA en volumen, suba de precios y margen bruto de 60% en 2030: margen EBIT de 47%."),
    ])
COMP = ["Monopolio en EUV (100% de cuota); Zeiss SMT es proveedor exclusivo de la óptica y Cymer es propio.",
        "Costos de cambio documentados: procesos de las fabs calificados en herramientas ASML, base instalada de más de 20 años; "
        "servicio y upgrades 27% de las ventas. Sin efecto de red en sentido estricto.",
        "Riesgos: ciclo de capex (cuatro clientes = 61% de las ventas), controles de exportación a China, EUV chino a largo plazo."]
VIG = ["Ventas y margen bruto vs guía (2026: EUR 44-45 mil M); capacidad +30% en 2027.",
       "Capex de TSMC, Samsung, Intel y memoria para IA; señales de pausa en 2028-29.",
       "MATCH Act y servicio en China; adopción de High-NA (EXE)."]


def _valor(f, cap=20, ke=None, rf=None):
    if ke is not None:
        f = dc.replace(f, beta=0.8, crp=ke - (rf + 0.8 * 0.05))   # costo del capital propio fijado (sin la regla de beta)
    with contextlib.redirect_stdout(io.StringIO()):
        return FI.calcular_v2(f, rf, cap, K_RD, K_SGA)["v2"]["valor_esperado"]


def _base_perpetua(f, ke, rf, n=100):
    f = dc.replace(f, beta=0.8, crp=ke - (rf + 0.8 * 0.05))
    with contextlib.redirect_stdout(io.StringIO()):
        c = FI.co_escenario(FI.construir_co(f, rf), f.escenarios[1])
        return FI.valor_v2(c, f.escenarios[1], n, K_RD, K_SGA)


def diagnostico():
    rf = rates.rf10()[0]
    lo, hi = 0.05, 0.15
    for _ in range(40):   # costo del capital propio que iguala el valor esperado al precio
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if _valor(FICHA, 20, mid, rf) > FICHA.precio else (lo, mid)
    ke_impl = (lo + hi) / 2
    pct, num = P.pct, P.num
    filas_b = "".join(f"<tr><td>{t}</td><td class='r num'>{num(b, 2)}</td></tr>" for t, b in sorted(BETAS.items(), key=lambda x: -x[1]))
    filas_k = "".join(f"<tr><td>{n}</td><td class='r num'>{pct(k, 1)}</td><td class='r num'>{num(_valor(FICHA, 20, k, rf))}</td></tr>"
                      for n, k in [("Convención (beta de la industria)", rf + min(BETA_IND, 1.8) * 0.05),
                                   ("Beta 1,0", rf + 0.05), ("Beta 0,8 (piso)", rf + 0.04), ("8%", 0.08), ("7%", 0.07)])
    pp = [(k, _base_perpetua(FICHA, k, rf)) for k in (rf + min(BETA_IND, 1.8) * 0.05, rf + 0.04)]
    html = f"""<section class="panel"><h3>¿El modelo se queda corto con un monopolio?</h3>
  <p><b>1. Beta de la industria.</b> Mediana de {len(BETAS)} pares de equipos para semiconductores: <b>{num(BETA_IND, 2)}</b> (ASML
    1,84). El mercado trata a toda la industria como cíclica, así que usar la beta de la industria casi no cambia el WACC.</p>
  <div class="scroll"><table><thead><tr><th>Par</th><th class="r">Beta 60 meses</th></tr></thead><tbody>{filas_b}</tbody></table></div>
  <p><b>2. ¿Qué costo de capital exige el precio?</b> Con estos escenarios y 20 años de ventaja, el valor esperado iguala a
    US${num(FICHA.precio)} con un costo del capital propio de <b>{pct(ke_impl, 1)}</b>: apenas {pct(ke_impl - rf, 1)} sobre el bono
    del Tesoro ({pct(rf, 2)}). Es, aproximadamente, el retorno anual que deja comprar hoy si se cumplen los escenarios.</p>
  <div class="scroll"><table><thead><tr><th>Costo del capital propio</th><th class="r">Ke</th><th class="r">Valor esperado</th></tr></thead>
    <tbody>{filas_k}</tbody></table></div>
  <p><b>3. Monopolio para siempre.</b> Si la ventaja no se termina nunca (100 años de crecimiento de 4% con retornos altos, en lugar
    del residual sin crecimiento), el escenario base vale US${num(pp[0][1])} con el WACC de la convención y US${num(pp[1][1])} con
    beta 0,8. La duración de la ventaja no es lo que falta: falta crecimiento o un costo de capital mucho menor.</p>
  <p><b>4. El P/E de 22x contra su promedio de 32x.</b> El promedio de 10 años se formó con el bono a ~2,95% (0,9% en 2020); hoy
    está en {pct(rf, 2)}. El rendimiento de las ganancias (1/P/E) era 3,1% contra 2,95% del bono (+0,15 pp); hoy es 4,5% contra
    {pct(rf, 2)} ({pct(1 / 22 - rf, 1)}): contra la tasa, ASML no está más barata que su promedio. Además, el P/E bajó de ~49x a 22x
    porque el precio cayó 31% desde junio (US$1.989) mientras la ganancia esperada subió ~55%: es un múltiplo sobre ganancias de pico
    de ciclo (margen EBIT de 44% en el 3T26 contra 24-36% histórico).</p>
</section>"""
    return html, ke_impl


def pit_html():
    """Panel con la prueba point-in-time (asml_pit.py y asml_pit_perfecto.py)."""
    import json
    import os
    import pandas as pd
    base = os.path.join(I.ROOT, "resultados", "asml")
    if not os.path.exists(os.path.join(base, "asml_pit.csv")):
        return ""
    D = pd.read_csv(os.path.join(base, "asml_pit.csv"))
    pf = json.load(open(os.path.join(base, "asml_pit_perfecto.json")))
    pct, num = P.pct, P.num
    fmt = lambda x: "—" if pd.isna(x) else f'<span class="{"pos" if x >= 0 else "neg"}">{pct(x)}</span>'
    filas = "".join(
        f"<tr><td>{r.fecha}</td><td>{r.tipo}</td><td class='r num'>{num(r.precio)}</td><td class='r num'>{num(r.pe_trailing, 0)}x</td>"
        f"<td class='r num'>{pct(r.roic_mediano)}</td><td class='r num'>{int(r.cap_regla)}</td><td class='r num'>{fmt(r.upside_regla)}</td>"
        f"<td class='r num'>{fmt(r.upside_cap20)}</td><td class='r num'>{fmt(r.exceso_12m)}</td><td class='r num'>{fmt(r.exceso_36m)}</td></tr>"
        for r in D.itertuples())
    filas_pf = "".join(
        f"<tr><td>{k}</td><td class='r num'>{num(v['precio'])}</td><td class='r num'>{pct(v['cagr'], 1)}</td><td class='r num'>{pct(v['margen'], 1)}</td>"
        + "".join(f"<td class='r num'>{fmt(x['upside'])}</td>" for x in v["res"][:2]) + f"<td class='r num'>{fmt(v['exceso36'])}</td></tr>"
        for k, v in pf.items())
    n36 = D.exceso_36m.notna().sum()
    gana = int((D.exceso_36m > 0).sum())
    return f"""<section class="panel"><h3>Prueba histórica: ¿el método castiga a los monopolios?</h3>
  <p>El mismo modelo v2 en fechas pasadas, solo con datos presentados a la SEC hasta cada fecha y escenarios mecánicos (crecimiento =
    CAGR de ventas de 5 años con desaceleración a 4%; margen p25 / mediana / p75 de 10 años). Reglas fijadas antes de ver resultados
    (src/asml_pit.py).</p>
  <div class="scroll"><table><thead><tr><th>Fecha</th><th>Momento</th><th class="r">Precio</th><th class="r">P/E hist.</th>
    <th class="r">ROIC med.</th><th class="r">CAP regla</th><th class="r">Upside (regla)</th><th class="r">Upside (CAP 20)</th>
    <th class="r">vs SPY 1 año</th><th class="r">vs SPY 3 años</th></tr></thead><tbody>{filas}</tbody></table></div>
  <p><b>El modelo dijo "cara" en las {len(D)} fechas</b>, y ASML le ganó al SPY a 3 años en {gana} de {n36}. La regla v2 tampoco
    habría reconocido el monopolio: hasta 2024 el ROIC mediano (con el goodwill de Cymer) daba 16-19% y CAP 10.</p>
  <p><b>¿Falló el pronóstico o la valuación?</b> Con las ventas y márgenes que efectivamente ocurrieron (2026: guía; después, el
    escenario base actual), la misma maquinaria da:</p>
  <div class="scroll"><table><thead><tr><th>Fecha</th><th class="r">Precio</th><th class="r">CAGR ventas 10 años</th><th class="r">Margen prom.</th>
    <th class="r">Upside CAP 10</th><th class="r">Upside CAP 20</th><th class="r">vs SPY 3 años</th></tr></thead><tbody>{filas_pf}</tbody></table></div>
  <p><b>Lectura.</b> Con el futuro correcto, el modelo habría dicho "barata" (+109% a +122% en 2016-2019). El error estuvo en el
    pronóstico mecánico, que supone que el crecimiento y el margen vuelven a la media: ASML creció 18% anual 2015-2025 y subió el
    margen de 22% a 35%. Para un monopolio, la reversión a la media es el supuesto equivocado. Hoy, si ASML repitiera la década
    (18% anual por 10 años, margen de 42%, 20 años de ventaja) valdría ~US$1.800 (+33%); con 15% anual, ~US$1.260 (-7%). El precio
    descuenta, en los hechos, ~16% anual por 10 años; el escenario base de la ficha supone 8,5%.</p>
</section>"""


def main():
    extra, ke = diagnostico()
    extra += pit_html()
    print("beta industria", round(BETA_IND, 2), "Ke implícito", round(ke, 4))
    return I.publicar(FICHA, "ASML v2",
                      "Ficha completa con la versión 2 del método. Monopolio en EUV con costos de cambio documentados: la regla "
                      "de ROIC (mediana 36% en 10 años) más la ventaja da 20 años de horizonte en el base (10 bajista, 25 alcista). "
                      "Escenarios con trayectorias explícitas que incluyen el ciclo; intangibles (I+D) en el residual. Beta de la "
                      "industria por ventaja documentada.",
                      COMP, VIG, ventaja="costos_cambio", nota_ventaja="Monopolio EUV: costos de cambio documentados",
                      fecha="03-12-2026", extra_html=extra)


if __name__ == "__main__":
    main()
