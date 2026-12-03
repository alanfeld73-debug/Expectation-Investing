"""ASML con el método de la versión 2. Fuentes: TradingView (3-dic-2026) y resultados/asml/research_ASML.md.
Cifras en EUR convertidas a USD con EURUSD 1,09 (FRED DEXUSEU, 23-nov-2026). Escenarios y probabilidades: BORRADOR.
Uso: python asml.py
"""
import individual as I
from ficha import Escenario as S, Ficha

B, M, FX = 1e9, 1e6, 1.09

FICHA = Ficha(
    ticker="ASML", nombre="ASML Holding", modelo="FCF", fecha_datos="2026-12-03",
    precio=1363.67, acciones=381.5 * M, ventas=39.474 * B * FX, ebit=15.218 * B * FX,
    deuda=3.02 * B * FX, caja=12.735 * B * FX + 5.9 * B, beta=1.84, tasa=0.17, inv=0.12,
    notas=("Ventas TTM EUR 39.474 M y EBIT GAAP EUR 15.218 M (38,6%; 44,4% en el 3T26), crecimiento orgánico (guía 2026 subida "
           "tres veces a EUR 44-45 mil M; la meta mínima 2030 llega cuatro años antes). Servicio y upgrades: 27% de las ventas. "
           "China ~20% en 2026 (riesgo MATCH Act sobre DUV). Caja incluye US$5,9 mil M de activos no operativos (participación en "
           "Carl Zeiss SMT, préstamos a Zeiss y Mistral AI). Acciones ~381,5 M después de recompras de 2026. Tasa 17% (innovation "
           "box). Inversión incremental baja porque los anticipos de clientes financian el inventario. Beta 1,84 acotada a 1,8."),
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


def main():
    return I.publicar(FICHA, "ASML v2",
                      "Ficha completa con la versión 2 del método. Monopolio en EUV con costos de cambio documentados: la regla "
                      "de ROIC (mediana 36% en 10 años) más la ventaja da 20 años de horizonte en el base (10 bajista, 25 alcista). "
                      "Escenarios con trayectorias explícitas que incluyen el ciclo; intangibles (I+D) en el residual.",
                      COMP, VIG, ventaja="costos_cambio", nota_ventaja="Monopolio EUV: costos de cambio documentados",
                      fecha="03-12-2026")


if __name__ == "__main__":
    main()
