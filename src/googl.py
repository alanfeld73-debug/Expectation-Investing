"""Alphabet (GOOGL) con el método de la versión 2: ficha, página resultados/googl/googl.html y Excel.

Investigación en tres frentes (15-dic-2026): resultados/googl/research_GOOGL_numeros.md, _competencia.md y _escenarios.md.
Escenarios y probabilidades: BORRADOR revisado. Uso: python googl.py
"""
import individual as I
import rates
from ficha import Escenario as S, Ficha, co_escenario, construir_co

B = 1e9

FICHA = Ficha(
    ticker="GOOGL", nombre="Alphabet Inc.", modelo="FCF", fecha_datos="2026-12-15",
    precio=264.06, acciones=12.349 * B, ventas=471.1 * B, ebit=0.34 * 471.1 * B,
    deuda=126.1 * B + 11.2 * B + 13.8 * B, caja=174.7 * B + 65 * B + 190 * B + 6.7 * B,
    beta=1.20, tasa=0.165, inv=0.90,
    notas=("Ventas TTM al 3T26 US$471,1 mil M (+22%): Search +12%, Cloud +103% (US$30,7 mil M en el 3T; margen 34% TTM, incluye venta "
           "de TPU como hardware). EBIT GAAP normalizado 34% (33,3% reportado; se suman el cargo de Waymo y parte de las multas). SBC "
           "6,5% de las ventas, como gasto. Acciones A+B+C 12.294 M más la preferida convertible (12.349 M; TradingView cuenta solo la "
           "Clase A). Caja y bonos US$174,7 mil M más SpaceX (~US$65 mil M después de impuestos), Anthropic a precio de mercado "
           "(cotiza desde el 18-nov; ~US$190 mil M después del impuesto sobre la ganancia, sin descuento por lock-up) y otras acciones "
           "cotizadas (US$6,7 mil M) como activos no operativos; deuda US$137,3 mil M más multas devengadas (US$13,8 mil M). Capex TTM US$159,8 mil M (34% de las ventas), guía 2026 US$195-205 mil M y "
           "2027 'significativamente' mayor: la tasa de inversión incremental pasó de 25% (2016-20) a 79% (2021-25) y 184% (TTM); la "
           "ficha usa 85-100% y resta aparte la joroba de 2027-29 (inversión neta explícita por escenario, de la investigación). En 2026 no recompró y emitió ~US$62 mil M "
           "de acciones (incluye Berkshire a ~US$350). Backlog US$567,7 mil M (55% a 24 meses; incluye partes relacionadas)."),
    escenarios=[
        S("Disrupción IA", 0.10, 0, 0, margen=0.20, anios_margen=5, inv=1.00, tasa=0.19,
          trayectoria=[0.12, 0.05, 0.02, 0.01, 0.01, 0.01, 0.01, 0.01, 0.01, 0.01],
          tesis="Los asistentes de IA se llevan las consultas comerciales y el capex no rinde: margen de 20%."),
        S("Bajista", 0.25, 0, 0, margen=0.26, anios_margen=4, inv=0.90, tasa=0.18,
          trayectoria=[0.15, 0.09, 0.07, 0.06, 0.05, 0.04, 0.04, 0.04, 0.03, 0.03],
          tesis="Search crece 4-6% (más volumen, menos precio por consulta); Cloud baja a +15-20%; depreciación de IA: margen de 26%."),
        S("Base", 0.45, 0, 0, margen=0.31, anios_margen=3, inv=0.90, tasa=0.17,
          trayectoria=[0.19, 0.14, 0.11, 0.09, 0.08, 0.07, 0.06, 0.05, 0.05, 0.04],
          tesis="El backlog de Cloud se convierte y Search sostiene +8-10% con anuncios en AI Mode: margen de 31%."),
        S("Alcista", 0.20, 0, 0, margen=0.34, anios_margen=3, inv=0.85, tasa=0.165,
          trayectoria=[0.23, 0.18, 0.15, 0.12, 0.10, 0.09, 0.08, 0.07, 0.06, 0.05],
          tesis="TPU como segundo estándar de cómputo y Gemini gana: margen de 34%."),
    ])
COMP = ["Search (~90% de participación), YouTube, Android y Cloud (16% del mercado, creciendo 103%); Gemini con más de 1.000 M de usuarios.",
        "Ventaja de escala, datos y costo de cómputo propio (TPU); el ROIC operativo fue 37-89% en 2015-25, pero el incremental bajó a 15-23%.",
        "Riesgos: la IA baja el precio por consulta (AI Mode monetiza menos), capex de US$200-300 mil M por año y regulación (apelación en ene-27)."]
VIG = ["4T26 (fines de ene-2027): Search <10% con clics <=5% confirma el bajista; 13-15% con anuncios en AI Mode lo refuta.",
       "Guía de capex 2027 (>= US$300 mil M sin aceleración de Cloud es negativo), depreciación y vuelta del FCF y las recompras.",
       "Conversión del backlog de Cloud y su concentración (Anthropic, Meta, Crux AI).",
       "Apelación del caso de búsqueda (audiencia en ene-2027) y acuerdo con Apple."]
EXTRA = """<section class="panel"><h3>Lo que no está en los escenarios</h3>
<p><b>Opciones reales</b> (Black-Scholes, de la investigación; no sumadas): Waymo a escala US$1,9 por acción, TPU a terceros US$1,3 e
Isomorphic US$0,55; ponderadas por los escenarios que no las incluyen suman ~US$3,1 al valor esperado. <b>Joroba de capex</b>
(incluida): la inversión neta de 2027-29 por encima de la tasa de cada escenario se resta como extra: {joroba}. <b>Costo de capital</b>:
con la regla (beta 1,20) el WACC es ~10,65%; el mercado parece usar 8-9%. <b>Ventaja</b>: el ROIC mediano (30%) queda en el borde del
CAP 20, que además exige documentar efecto de red o costos de cambio y usar la beta de la industria; con CAP 20 y beta 1,0 el valor
esperado sería ~US$190. Se deja en CAP 15 (decisión pendiente del usuario).</p></section>"""
# Inversión neta de los años 1-3 (US$ mil M) de la investigación de escenarios (guía 2026 y consenso de capex 2027)
JOROBA = {"Disrupción IA": (220, 100, 40), "Bajista": (230, 170, 110), "Base": (238, 230, 200), "Alcista": (245, 270, 260)}


def joroba(f, rf):
    """Resta como extra el VP de la inversión de los años 1-3 que excede la tasa de inversión del escenario."""
    base, txt = construir_co(f, rf), []
    for e in f.escenarios:
        c = co_escenario(base, e)
        pv, s_prev = 0.0, f.ventas
        for t, g in enumerate(c.fade_path(10)[:3], 1):
            s = s_prev * (1 + g)
            pv += (JOROBA[e.nombre][t - 1] * B - c.inv * (s - s_prev)) / (1 + c.wacc) ** t
            s_prev = s
        e.extra = -pv / f.acciones
        txt.append(f"{e.nombre} −US${-e.extra:.1f}".replace(".", ","))
    return ", ".join(txt)


def main():
    global EXTRA
    EXTRA = EXTRA.replace("{joroba}", joroba(FICHA, rates.rf10()[0]) + " por acción")
    return I.publicar(FICHA, "Alphabet v2",
                      "Ficha completa con la versión 2 del método y cuatro escenarios (incluye disrupción por IA): investigación en tres "
                      "frentes (números, competencia y escenarios), acciones de todas las clases y participaciones como activos.",
                      COMP, VIG, fecha="15-12-2026", extra_html=EXTRA)


if __name__ == "__main__":
    main()
