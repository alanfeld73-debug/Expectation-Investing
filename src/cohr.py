"""Coherent (COHR) con el método de la versión 2: ficha, página resultados/cohr/cohr.html y Excel.

Fuentes: TradingView (1-dic-2026) y resultados/cohr/research_COHR.md. Escenarios y probabilidades: BORRADOR.
Uso: python cohr.py
"""
import individual as I
from ficha import Escenario as S, Ficha

B, M = 1e9, 1e6

FICHA = Ficha(
    ticker="COHR", nombre="Coherent Corp.", modelo="FCF", fecha_datos="2026-12-01",
    precio=270.07, acciones=202.0 * M, ventas=7.907 * B, ebit=1.063 * B,
    deuda=4.347 * B + 0.6 * B, caja=1.798 * B, beta=2.16, tasa=0.20, inv=0.45,
    notas=("EBIT GAAP limpio TTM US$1.063 M (13,4%), sin deterioros ni ganancias por ventas de negocios; 1T FY27: 15,9% GAAP y "
           "23,2% no-GAAP (SBC 3,1 pp, amortización 2,9 pp, reestructuración 1,3 pp). Guía FY27 pro forma +60% por transceptores "
           "800G/1.6T; PhotonLink (CPO) con contrato de ~US$20 mil M a 5 años desde 2028. Capex TTM US$1,8 mil M (InP de 6 "
           "pulgadas), por eso el FCF es negativo. Deuda incluye US$0,6 mil M por el 25% de la filial de SiC en manos de Denso y "
           "Mitsubishi Electric. Acciones diluidas 202,0 M (sin preferidas de Bain). Beta 2,16 acotada a 1,8 por convención."),
    escenarios=[
        S("Bajista", 0.30, 0.30, 0.03, margen=0.12, anios_margen=3, inv=0.60,
          trayectoria=[0.30, 0.0, -0.05, 0.05, 0.05, 0.04, 0.04, 0.03, 0.03, 0.03],
          tesis="Se cumple la rampa de 2027 pero en 2028 sobra capacidad de InP y caen los precios: proveedor cíclico, margen de 12%."),
        S("Base", 0.50, 0.50, 0.04, margen=0.20, anios_margen=3,
          trayectoria=[0.50, 0.22, 0.12, 0.08, 0.07, 0.06, 0.05, 0.05, 0.04, 0.04],
          tesis="Se cumple la guía FY27-28 (trimestres de US$3 y 4 mil M) y después crece con la óptica para IA: margen de 20%."),
        S("Alcista", 0.20, 0.58, 0.05, margen=0.24, anios_margen=3, inv=0.35,
          trayectoria=[0.58, 0.30, 0.20, 0.12, 0.10, 0.08, 0.07, 0.06, 0.05, 0.05],
          tesis="PhotonLink/CPO y la escasez de láseres sostienen el crecimiento y el margen bruto de 45%: margen EBIT de 24%."),
    ])
COMP = {"COHR": ["Integración vertical en láseres de InP y fosfuro de indio de 6 pulgadas; ~17% de transceptores (Innolight ~27%).",
                 "Sin efecto de red; costos de cambio moderados (cada generación se recalifica). Dos clientes de más de 10%.",
                 "Riesgo de óptica co-empaquetada y de exceso de capacidad china en 2028."]}
VIG = {"COHR": ["Ventas vs guía (US$2.550-2.750 M en el 2T; trimestre de US$3 mil M antes de jun-2027).",
                "Margen bruto no-GAAP hacia 42-45%; capex trimestral y FCF.",
                "PhotonLink: más de US$100 M en mar-2027; capex de los hyperscalers."]}


def main():
    return I.publicar(FICHA, "Coherent v2",
                      "Ficha completa con la versión 2 del método: escenarios con trayectorias explícitas (el consenso de +58% "
                      "para el FY27 es crecimiento orgánico por transceptores para IA), horizonte de ventaja por la regla de ROIC "
                      "e intangibles en el residual.", COMP["COHR"], VIG["COHR"])


if __name__ == "__main__":
    main()
