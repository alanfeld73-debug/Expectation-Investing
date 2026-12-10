"""Chewy (CHWY) con el método de la versión 2: ficha, página resultados/chwy/chwy.html y Excel.

Fuentes: TradingView (10-dic-2026), SEC (10-Q y 8-K del 3T FY2026) y resultados/chwy/research_CHWY.md.
Escenarios y probabilidades: BORRADOR.
Uso: python chwy.py
"""
import individual as I
from ficha import Escenario as S, Ficha

B, M = 1e9, 1e6

FICHA = Ficha(
    ticker="CHWY", nombre="Chewy, Inc.", modelo="FCF", fecha_datos="2026-12-10",
    precio=26.57, acciones=400.0 * M, ventas=13.327 * B, ebit=0.401 * B,
    deuda=0.600 * B, caja=0.612 * B, beta=1.32, tasa=0.27, inv=0.15,
    notas=("EBIT GAAP TTM US$401 M (3,0%) después de SBC de ~2,3-2,5% de las ventas; el EBITDA ajustado de la guía FY2026 es "
           "6,75-6,8% (~US$920 M). 3T FY2026 (al 1-nov): ventas +8,3% (+6,4% orgánico), margen bruto 30,1%, EBIT 3,2%, Autoship 84,7% "
           "de las ventas, 21,9 M de clientes activos. Deuda: préstamo a plazo de US$600 M (2033); se excluyen US$560 M de "
           "arrendamientos operativos (convención). Acciones: 392,8 M básicas + RSU, ~400 M diluidas (-5,5% interanual por recompras; "
           "quedan ~US$1.400 M autorizados). Inversión incremental 15% de ΔVentas: capex ~1,2% de las ventas y capital de trabajo "
           "negativo; no incluye adquisiciones (SmartPak US$175 M, Modern Animal US$400 M en 2026). Meta de la gerencia: EBITDA "
           "ajustado de 10%+, equivalente a ~6,3% de EBIT GAAP. CAP 10: solo 3 años de ROIC positivo en la SEC."),
    escenarios=[
        S("Bajista", 0.25, 0.035, 0.03, margen=0.035, anios_margen=3, inv=0.20,
          trayectoria=[0.035, 0.035, 0.03, 0.03, 0.03, 0.03, 0.03, 0.03, 0.03, 0.03],
          tesis="Crece con la categoría (~3-4%); Amazon y Walmart presionan precios en consumibles; el EBITDA ajustado se estanca "
                "en ~7,5% y el margen EBIT GAAP en 3,5%."),
        S("Base", 0.50, 0.065, 0.04, margen=0.052, anios_margen=4,
          trayectoria=[0.065, 0.065, 0.06, 0.06, 0.055, 0.05, 0.05, 0.045, 0.04, 0.04],
          tesis="Consenso (+6,5-7% en FY2027) y después converge a la industria; publicidad, salud y clínicas llevan el EBITDA "
                "ajustado a 8,5-9% y el EBIT GAAP a 5,2% con SBC de 2%."),
        S("Alcista", 0.25, 0.085, 0.05, margen=0.068, anios_margen=5, inv=0.12,
          trayectoria=[0.085, 0.085, 0.085, 0.08, 0.07, 0.065, 0.06, 0.055, 0.05, 0.05],
          tesis="Se cumple la meta de 10% de EBITDA ajustado: publicidad de 2-3% de las ventas, veterinarias y farmacia; gana "
                "participación (8-9% de un mercado de US$165 mil M). Margen EBIT de 6,8%."),
    ])
COMP = ["Líder del e-commerce de mascotas en EE.UU.: ~8-9% de la categoría y más de un tercio del canal online.",
        "Autoship (85% de las ventas) da recurrencia y costos de cambio moderados; servicio al cliente como diferencial.",
        "Sin ventaja de costos frente a Amazon y Walmart en consumibles; la ventaja se juega en salud, farmacia y servicios."]
VIG = ["Guía FY2027 en marzo de 2027: ventas +6-7% y margen de EBITDA ajustado de 7,3% o más.",
       "Margen bruto (30%+) y publicidad patrocinada hacia 1-3% de las ventas; SBC bajando hacia 2%.",
       "Clientes activos (+3,5%) y NSPAC; integración de Modern Animal y el uso de la recompra de US$1.250 M."]


EXTRA = """<section class="panel"><h2>¿Qué descuenta el precio?</h2>
<p>Con WACC de 11,6% (Rf 5,0% + beta 1,32 × 5%), el precio de US$26,6 recién se justifica con un margen EBIT GAAP de ~9,5% en los
tres escenarios: más que la meta de la gerencia (EBITDA ajustado de 10%+, equivalente a ~6,3% de EBIT después de SBC de 2-2,5% y D&A de ~1,2%).
El FCF TTM de US$610 M suma la SBC (~US$300 M); descontada, el FCF del accionista ronda US$310 M (~34x).</p>
<div style="overflow-x:auto"><table><thead><tr><th>Sensibilidad</th><th>Valor esperado</th><th>vs. precio</th></tr></thead><tbody>
<tr><td>Ficha (beta 1,32, márgenes 3,5/5,2/6,8%)</td><td>14,6</td><td>−45%</td></tr>
<tr><td>Beta 1,0 (WACC 10,0%)</td><td>17,7</td><td>−33%</td></tr>
<tr><td>Beta 0,8, piso de la convención (WACC 9,0%)</td><td>20,2</td><td>−24%</td></tr>
<tr><td>Margen 6,5% en los tres escenarios (meta de la gerencia)</td><td>18,0</td><td>−32%</td></tr>
<tr><td>Margen 8% en los tres</td><td>22,3</td><td>−16%</td></tr>
<tr><td>Margen 10% en los tres</td><td>27,9</td><td>+5%</td></tr>
</tbody></table></div></section>"""


def main():
    return I.publicar(FICHA, "Chewy v2",
                      "Ficha completa con la versión 2 del método: EBIT GAAP con la SBC como gasto, escenarios con trayectorias "
                      "explícitas, horizonte de ventaja por la regla de ROIC e intangibles en el residual.", COMP, VIG,
                      fecha="10-12-2026", extra_html=EXTRA)


if __name__ == "__main__":
    main()
