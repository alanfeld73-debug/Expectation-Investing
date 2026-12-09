"""Fichas v2 de las canadienses elegidas del screen (BRM, CTZ, TCW): resultados/<ticker>/.

Fuentes: TradingView (9-dic-2026) e investigaciones en resultados/<ticker>/research_<TICKER>.md. Escenarios: BORRADOR.
Sin datos en la SEC: CAP 10 por regla (no hay historia de ROIC verificable). Montos en CAD.
Uso: python canada_fichas.py [TICKER ...]
"""
import sys

import individual as I
from ficha import Escenario as S, Ficha

M = 1e6
FICHAS, COMP, VIG, LEDE = {}, {}, {}, {}

FICHAS["BRM"] = Ficha(
    ticker="BRM", nombre="Biorem Inc.", modelo="FCF", fecha_datos="2026-12-09",
    precio=4.59, acciones=18.24 * M, ventas=56.1 * M, ebit=10.35 * M, deuda=2.3 * M, caja=7.9 * M,
    beta=0.8, tasa=0.265, inv=0.20,
    notas=("CAD. Ventas TTM al 3T26 C$56,1 M (+61%), EBIT C$10,35 M (18,5%; promedio de margen EBITDA 2015-2023 ~8%: el TTM es pico "
           "por mezcla de proyectos). FCF TTM casi cero por consumo de anticipos de 2025 (FCF 2025 C$7,3 M > utilidad): timing, no "
           "deterioro. Backlog C$74,5 M (estancado desde mar-26, book-to-bill ~1,07). Caja neta C$5,6 M. Acciones diluidas 18,24 M. "
           "Beta acotada a 0,8 (microcap ilíquida: la beta medida subestima el riesgo; la convención no suma prima por iliquidez). "
           "Datos de TradingView y extractos de comunicados; SEDAR+ no accesible."),
    escenarios=[
        S("Bajista", 0.25, -0.15, 0.03, margen=0.08, anios_margen=2, inv=0.15,
          trayectoria=[-0.15, -0.08, 0.03, 0.03, 0.03, 0.03, 0.03, 0.03, 0.03, 0.03],
          tesis="Se ejecuta el backlog sin reponerlo: ventas vuelven a ~C$50 M y el margen al promedio histórico de 8%."),
        S("Base", 0.50, 0.03, 0.04, margen=0.13, anios_margen=3,
          trayectoria=[0.03, 0.06, 0.06, 0.055, 0.05, 0.05, 0.045, 0.04, 0.04, 0.04],
          tesis="Biogás, residuos en Medio Oriente y aguas residuales sostienen ~6% de crecimiento; margen de 13%, mitad de camino del pico."),
        S("Alcista", 0.25, 0.15, 0.05, margen=0.17, anios_margen=3,
          trayectoria=[0.15, 0.12, 0.10, 0.09, 0.08, 0.07, 0.06, 0.05, 0.05, 0.05],
          tesis="Regulación de emisiones y RNG empujan pedidos por encima de la ejecución: ventas de ~C$140 M y margen de 17%."),
    ])
COMP["BRM"] = ["Know-how y más de 450 instalaciones de biofiltración; sin patentes fuertes ni escala dominante.",
               "Negocio de proyectos: ingresos irregulares (caídas anuales de hasta -45%), pérdidas en 2006-2012, 2014 y 2019.",
               "Ventaja estrecha: no califica para CAP largo."]
VIG["BRM"] = ["Backlog trimestral y book-to-bill (estancado en ~C$75 M desde mar-26).",
              "Margen bruto vs 26-30% histórico; si el 18% de margen EBIT era pico.",
              "Recuperación del FCF (consumo de anticipos) y caja neta."]
LEDE["BRM"] = ("Ficha del método completo (versión 2) de una microcap de la TSX Venture que salió en el quintil 1 del screen de Canadá "
               "con ROIC alto. La clave es si el margen de 18,5% de los últimos 12 meses es sostenible o un pico de mezcla de proyectos.")

FICHAS["CTZ"] = Ficha(
    ticker="CTZ", nombre="NamSys Inc.", modelo="FCF", fecha_datos="2026-12-09",
    precio=1.19, acciones=26.9 * M, ventas=8.52 * M, ebit=3.30 * M, deuda=0.0, caja=7.91 * M,
    beta=0.8, tasa=0.265, inv=0.10,
    notas=("CAD (más de 95% facturado en USD); año fiscal a oct. Ventas TTM a jul-26 C$8,52 M (+10%), ~99% recurrentes (SaaS Cirreon); "
           "EBIT C$3,30 M (38,7%) con SBC única de C$0,15 M. Margen bruto en baja (65% -> 59%). Caja neta C$7,91 M tras dividendo especial "
           "de C$0,15 (mar-26); sin deuda. Cliente principal 20% de ventas (FY24). ROIC sin caja > 200%. Venta de bloques de la familia "
           "Sparks en 2026. Liquidez ~C$12 mil por día. Beta acotada a 0,8 (no se suma prima por iliquidez)."),
    escenarios=[
        S("Bajista", 0.25, 0.03, -0.03, margen=0.32, anios_margen=2,
          trayectoria=[0.03, -0.12, 0.02, 0.0, -0.01, -0.02, -0.03, -0.03, -0.03, -0.03],
          tesis="Pierde el cliente principal y el uso de efectivo físico cae: ventas planas a la baja y margen de 32%."),
        S("Base", 0.50, 0.10, 0.03, margen=0.39, anios_margen=3,
          trayectoria=[0.10, 0.09, 0.08, 0.07, 0.06, 0.05, 0.045, 0.04, 0.035, 0.03],
          tesis="Sigue ganando participación en transportadoras de valores de EE.UU.: crecimiento de 10% que baja a 3%, margen actual."),
        S("Alcista", 0.25, 0.15, 0.06, margen=0.43, anios_margen=3, inv=0.15,
          trayectoria=[0.15, 0.14, 0.12, 0.11, 0.10, 0.09, 0.08, 0.07, 0.065, 0.06],
          tesis="Expansión a retail y bancos y apalancamiento operativo: crecimiento de dos dígitos por años y margen de 43%."),
    ])
COMP["CTZ"] = ["Nicho: software de gestión de efectivo en ~8% de los vehículos de transportadoras de valores de EE.UU.",
               "Costos de cambio moderados (integración operativa), pero sin contratos largos y un cliente con 20% de ventas.",
               "Riesgo secular: menos uso de efectivo físico."]
VIG["CTZ"] = ["Resultado FY26 (~feb-27): crecimiento en USD y peso del cliente principal.",
              "Margen bruto (de 65% a 59% en tres trimestres).",
              "Uso de la caja (dividendos especiales, recompras) y ventas de insiders."]
LEDE["CTZ"] = ("Ficha del método completo (versión 2) de una microcap SaaS de la TSX Venture, quintil 1 del screen de Canadá con ROIC "
               "alto. Con caja de un cuarto de la capitalización y margen de 39%, el precio descuenta crecimiento cero.")


def main(tickers):
    out = {}
    for t in tickers:
        print("==", t)
        out[t] = I.publicar(FICHAS[t], f"{FICHAS[t].nombre} v2", LEDE[t], COMP[t], VIG[t], sec_ticker=f"SIN_SEC_{t}", fecha="09-12-2026")
    return out


if __name__ == "__main__":
    main(sys.argv[1:] or list(FICHAS))
