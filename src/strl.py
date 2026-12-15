"""Sterling Infrastructure (STRL) con el método de la versión 2: ficha, página resultados/strl/strl.html y Excel.

Fuentes: TradingView y Yahoo (15-dic-2026), 10-Q y 8-K del 3T26 y XBRL (SEC), resultados/strl/research_STRL.md.
Riesgos de demoras y ciclo: Apollo (Carnegie Endowment, jun-2026) — una demora de 1,5 años baja el valor de un data
center 8,9%; el capex de los hiperescaladores pasa de 1,4% del PIB (2025) a 3,5% (2028-29).
Escenarios y probabilidades: BORRADOR. Uso: python strl.py
"""
import copy

import individual as I
import rates
from ficha import Escenario as S, Ficha, calcular_v2

M = 1e6

FICHA = Ficha(
    ticker="STRL", nombre="Sterling Infrastructure", modelo="FCF", fecha_datos="2026-12-15",
    precio=293.5, acciones=30.5 * M, ventas=4313 * M, ebit=784 * M, deuda=250 * M, caja=110 * M,
    beta=2.03, tasa=0.25, inv=0.12,
    notas=("Ventas TTM al 3T26 US$4.313 M (2025: US$2.490 M); guía 2026 US$4.630-4.730 M (+88%: año completo de CEC, eléctrica de "
           "Texas comprada en sep-25, y ~50-70% orgánico). EBIT GAAP TTM US$784 M (18,2%; TradingView muestra 808 con costos de "
           "adquisición). E-Infrastructure: 77% de las ventas TTM con margen de 22,5%; data centers, fábricas de chips y manufactura "
           "~95% del trabajo identificado (~US$8 mil M). Backlog firmado US$4.143 M (+61%), book-to-burn 0,9x en el 3T. Deuda neta "
           "ajustada ~US$140 M (revolver, arrendamientos, earn-outs; solo la mitad de la caja de las JV). Beta 2,03 acotada a 1,8. "
           "Caída de 67% desde el máximo de may-26: auditoría de ERCOT, pausa de permisos y promesa de moratoria a data centers del "
           "nuevo gobernador de Texas (asume el 19-ene-27). Base rates: mediana de crecimiento a 10 años 7,2%; 14% crece >=15% anual."),
    escenarios=[
        S("Bajista", 0.30, 0, 0, margen=0.08, anios_margen=3, inv=0.20,
          trayectoria=[-0.05, -0.10, -0.20, -0.10, 0.03, 0.03, 0.03, 0.03, 0.03, 0.03],
          tesis="Moratoria en Texas y demoras de permisos y equipos; el capex de IA se recorta en 2029: ventas −38% y margen de 8%."),
        S("Base", 0.50, 0, 0, margen=0.13, anios_margen=4,
          trayectoria=[0.15, 0.10, 0.05, -0.10, -0.05, 0.03, 0.03, 0.03, 0.03, 0.03],
          tesis="El ciclo llega al pico en 2028-29 (3,5% del PIB) y se normaliza; el margen vuelve a 13%, alto para la industria."),
        S("Alcista", 0.20, 0, 0, margen=0.16, anios_margen=4, inv=0.06,
          trayectoria=[0.25, 0.18, 0.12, 0.08, 0.05, 0.05, 0.04, 0.04, 0.03, 0.03],
          tesis="Sin moratoria; Texas se vuelve el mayor mercado y la construcción de data centers dura una década: margen de 16%."),
    ])
COMP = ["Preparación de sitio y eléctrica para data centers, fábricas de chips y manufactura (E-Infrastructure), más rutas y viviendas.",
        "Barreras moderadas: escala, equipos y relación con los hiperescaladores; los 4 mayores clientes son el 27% del segmento.",
        "Negocio de proyecto: márgenes de pico de ciclo (18%) muy por encima de la historia de la industria (8-10%)."]
VIG = ["Texas: revisión del informe de ERCOT (17-dic) y decretos del gobernador Hinojosa (desde el 19-ene-2027).",
       "Book-to-burn del 4T26 y guía 2027 (fines de feb-2027); backlog firmado contra el combinado.",
       "Capex de los hiperescaladores 2027 y demoras de transformadores y equipos eléctricos.",
       "Margen de E-Infrastructure (de 26,8% a 23,2% por la mezcla eléctrica)."]


def demora(rf):
    """Escenario base con un año de demora: el año 1 queda plano y el resto del camino se corre un año."""
    out = []
    for anios in (0, 1, 2):
        g = copy.deepcopy(FICHA)
        b = g.escenarios[1]
        b.trayectoria = ([0.0] * anios + b.trayectoria)[:10]
        r = calcular_v2(g, rf, 10)["v2"]
        out.append((anios, r["escenarios"][1]["valor"], r["valor_esperado"]))
    return out


def main():
    rf = rates.rf10()[0]
    filas = "".join(f"<tr><td>{a} año{'s' if a != 1 else ''}</td><td class='r num'>US${vb:,.0f}</td>"
                    f"<td class='r num'>US${ve:,.0f}</td><td class='r num'>{ve / FICHA.precio - 1:+.0%}</td></tr>"
                    for a, vb, ve in demora(rf))
    extra = f"""<section class="panel"><h3>Demoras: el mayor riesgo del ciclo</h3>
<p>Según Apollo y el Carnegie Endowment, una demora de 1,5 años baja 8,9% el valor de un data center; para el constructor la obra
no se pierde, pero las ventas se corren en el tiempo. Sterling hace la primera etapa (preparación del sitio), que frenan las
moratorias y los permisos más que la falta de transformadores. Abajo, el escenario base con las ventas corridas (WACC con beta
acotada, sin el CAP de la ficha):</p>
<div class="scroll"><table><thead><tr><th>Demora</th><th class="r">Valor del base</th><th class="r">Valor esperado</th>
<th class="r">Vs precio</th></tr></thead><tbody>{filas}</tbody></table></div>
<p class="note">El ciclo: el capex de los hiperescaladores pasa de 1,4% del PIB (2025) a 3,5% (2028-29). Por eso el base sube hasta
2029 y después cae, como el boom de telecomunicaciones de 2000.</p></section>"""
    return I.publicar(FICHA, "Sterling Infrastructure v2",
                      "Ficha completa con la versión 2 del método: margen de pico de ciclo que se normaliza, ciclo de data centers "
                      "con pico en 2028-29 y sensibilidad a demoras.", COMP, VIG, fecha="15-12-2026", extra_html=extra)


if __name__ == "__main__":
    main()
