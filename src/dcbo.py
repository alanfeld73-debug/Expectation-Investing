"""Docebo (DCBO) con el método de la versión 2: ficha, página resultados/dcbo/dcbo.html y Excel.

Fuentes: TradingView y Yahoo (10-dic-2026), 6-K y XBRL IFRS de los 40-F (SEC) y resultados/dcbo/research_DCBO.md.
Escenarios y probabilidades: BORRADOR. Uso: python dcbo.py
"""
import individual as I
from ficha import Escenario as S, Ficha

M = 1e6

FICHA = Ficha(
    ticker="DCBO", nombre="Docebo Inc.", modelo="FCF", fecha_datos="2026-12-10",
    precio=34.29, acciones=26.2 * M, ventas=260.8 * M, ebit=36.5 * M, deuda=150.0 * M, caja=45.0 * M,
    beta=1.14, tasa=0.25, inv=0.0,
    notas=("USD (IFRS). Ventas TTM al 3T26 US$260,8 M; 3T26 +14,1% (suscripción +12,4%), ARR US$261,5 M (+11%; ~+13% sin Dayforce, "
           "compras ni cambio), margen bruto 79%, EBIT IFRS 16,0%. EBIT normalizado US$36,5 M (14%): el TTM reportado (US$25 M, 9,6%) "
           "incluye reestructuración (US$6,5 M en 9M26), pérdida cambiaria (US$3,8 M) y costos de compras. SBC baja (2-3% de las ventas). "
           "Guía 2026: ventas US$276,7 M (+14%, ~US$9 M de 365Talents) y EBITDA ajustado 20,2%. Metas: suscripción +10-15% y EBITDA "
           "ajustado ~27% (EBIT IFRS ~20-25%). Dayforce (9,5% del ARR en 2024) se va: 2,1% en sep-26, nada desde 2028; AWS no renovó "
           "(~US$4 M). Deuda ~US$150 M y caja ~US$45 M después del dividendo especial de US$60 M (30-nov). ~26,2 M de acciones diluidas "
           "(−17% desde 2025 por dos recompras). Intercap (presidente del directorio) controla ~64%. Inversión incremental ~0%: los "
           "cobros anticipados financian el capital de trabajo y el capex es ~0,4% de las ventas. Sin historia en la SEC (40-F): CAP 10."),
    escenarios=[
        S("Bajista", 0.25, 0, 0, margen=0.16, anios_margen=3, inv=0.05,
          trayectoria=[0.09, 0.08, 0.07, 0.06, 0.05, 0.05, 0.04, 0.04, 0.03, 0.03],
          tesis="La IA reduce usuarios pagos y presupuestos de capacitación; Workday/Sana y Cornerstone presionan: margen de 16%."),
        S("Base", 0.50, 0, 0, margen=0.22, anios_margen=3,
          trayectoria=[0.12, 0.12, 0.11, 0.10, 0.09, 0.08, 0.07, 0.06, 0.05, 0.04],
          tesis="Se cumplen las metas de mediano plazo (suscripción +10-15%, gastos en rango): margen EBIT IFRS de 22%."),
        S("Alcista", 0.25, 0, 0, margen=0.27, anios_margen=3, inv=-0.05,
          trayectoria=[0.15, 0.15, 0.14, 0.13, 0.12, 0.10, 0.09, 0.08, 0.07, 0.06],
          tesis="Los agentes de IA suben el ARR por cliente (+24%) y gobierno/FedRAMP acelera: margen de 27%."),
    ])
COMP = ["LMS corporativo en la nube con IA; ~3.400 clientes, ARR promedio US$78 mil (+24%).",
        "Competencia de suites (Workday con Sana, SAP, Oracle) y especialistas (Cornerstone, 360Learning, Absorb); costos de cambio moderados.",
        "La IA generativa es a la vez amenaza (menos usuarios, contenido automático) y palanca de precio."]
VIG = ["4T26 vs guía (ventas US$71,9-72,1 M) y guía 2027 (~feb-2027): crecimiento de suscripción sin Dayforce.",
       "Retención neta y ARR por cliente; contratos de gobierno.",
       "Uso de la deuda (dividendo especial, recompras) y movimientos de Intercap."]


def main():
    return I.publicar(FICHA, "Docebo v2",
                      "Ficha completa con la versión 2 del método: EBIT IFRS normalizado (sin reestructuración ni efecto cambiario), "
                      "escenarios con trayectorias explícitas y ventaja de 10 años por regla (sin historia en la SEC).", COMP, VIG,
                      sec_ticker="SIN_SEC_DCBO", fecha="10-12-2026")


if __name__ == "__main__":
    main()
