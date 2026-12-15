"""Asana (ASAN) con el método de la versión 2: ficha, página resultados/asan/asan.html y Excel.

Fuentes: TradingView (15-dic-2026), 10-Q y 8-K del 3T FY27 y XBRL (SEC), resultados/asan/research_ASAN.md.
Escenarios y probabilidades: BORRADOR. Uso: python asan.py
"""
import copy

import canada_fichas as CF
import individual as I
import rates
from ficha import Escenario as S, Ficha, calcular_v2

M = 1e6
NOL_ASAN = 1588 * M          # pérdidas fiscales federales (10-K FY26)
PARTE_EEUU = 0.60            # solo la parte de EE.UU. del resultado usa el NOL federal

FICHA = Ficha(
    ticker="ASAN", nombre="Asana Inc.", modelo="FCF", fecha_datos="2026-12-15",
    precio=7.55, acciones=240 * M, ventas=846.4 * M, ebit=-113.5 * M, deuda=0.0, caja=286 * M,
    beta=0.99, tasa=0.21, inv=0.0,
    notas=("Año fiscal al 31-ene. Ventas TTM al 3T FY27 (oct-26) US$846,4 M (+9%); guía FY27 US$862-864 M y margen non-GAAP ~10,5%. "
           "EBIT GAAP TTM −US$122,1 M; normalizado −US$113,5 M (−13,4%) sin reestructuración (US$6,7 M) ni costos de la compra de "
           "StackAI (US$1,9 M). SBC de 22,6% de las ventas (31% en FY24): la SBC es gasto. FCF TTM US$107,5 M (≈ −US$83 M restando la "
           "SBC). Acciones diluidas ~240 M (161,97 M Clase A + 69,48 M Clase B + RSU; TradingView cuenta solo la A). Caja neta pro forma "
           "US$286 M (term loan pagado en nov-26; revolver de US$150 M sin uso). NRR 97%, clientes >US$100 mil +20%, RPO +2%. Moskovitz "
           "controla el 74% del voto; Dan Rogers CEO desde jul-25. NOL federal US$1.588 M: escudo fiscal sumado como extra (60% del "
           "resultado en EE.UU.). Inversión incremental ~0%: los ingresos diferidos financian el capital de trabajo."),
    escenarios=[
        S("Bajista", 0.30, 0, 0, margen=0.03, anios_margen=5, inv=0.10,
          trayectoria=[0.06, 0.04, 0.03, 0.03, 0.02, 0.02, 0.02, 0.02, 0.02, 0.02],
          tesis="Los agentes de IA reemplazan asientos, la NRR vuelve a 95% y la SBC baja poco: margen GAAP de 3%."),
        S("Base", 0.50, 0, 0, margen=0.13, anios_margen=5,
          trayectoria=[0.09, 0.085, 0.08, 0.075, 0.07, 0.06, 0.05, 0.05, 0.04, 0.04],
          tesis="Core +11-12% compensa el autoservicio; margen non-GAAP ~25% y SBC ~12%: margen GAAP de 13%."),
        S("Alcista", 0.20, 0, 0, margen=0.20, anios_margen=5, inv=-0.10,
          trayectoria=[0.11, 0.12, 0.12, 0.11, 0.10, 0.09, 0.08, 0.07, 0.06, 0.05],
          tesis="El cobro por consumo de agentes y las apps nuevas reaceleran (NRR >105%): margen GAAP de 20%."),
    ])
COMP = ["Gestión del trabajo (work management) para empresas: ~941 clientes de más de US$100 mil (+20%), margen bruto ~88%.",
        "Competencia de monday.com, Atlassian, Smartsheet (privada), ClickUp, Notion y Microsoft; costos de cambio moderados.",
        "La IA es amenaza para el cobro por asiento y opción por consumo de agentes (AI Studio, StackAI)."]
VIG = ["4T FY27 (~mar-2027) y guía FY28: crecimiento, margen non-GAAP y meta de SBC.",
       "NRR (97%) y RPO (+2%): si se reaceleran, la tesis base gana; si siguen débiles, el bajista.",
       "Ingresos por consumo de IA (hoy no materiales) y apps verticales.",
       "Recompras (US$73 M disponibles) y posibles movimientos de Moskovitz (74% del voto)."]


def escudo(f, rf):
    CF.escudo_fiscal(f, rf, NOL_ASAN)
    for e in f.escenarios:
        e.extra *= PARTE_EEUU


def main():
    rf = rates.rf10()[0]
    sin = calcular_v2(copy.deepcopy(FICHA), rf, 10)["v2"]
    escudo(FICHA, rf)
    extra = (f"<section class='panel'><h3>Escudo fiscal (pérdidas acumuladas)</h3><p>Asana tiene US$1.588 M de pérdidas fiscales "
             f"federales. Mientras dure el EBIT positivo de cada escenario no paga impuesto federal sobre el 60% del resultado (EE.UU.). "
             f"Valor por acción: " + ", ".join(f"{e.nombre} US${e.extra:.2f}" for e in FICHA.escenarios) +
             f". Sin el escudo, el valor esperado sería US${sin['valor_esperado']:.2f} ({sin['upside_esperado']:+.0%}).</p></section>")
    return I.publicar(FICHA, "Asana v2",
                      "Ficha completa con la versión 2 del método: EBIT GAAP normalizado (la SBC es gasto), rampa de margen a 5 años "
                      "y escudo fiscal de las pérdidas acumuladas.", COMP, VIG, fecha="15-12-2026", extra_html=extra)


if __name__ == "__main__":
    main()
