"""Fichas del portafolio de Burry (posteo del 2026-12-01): las 7 nuevas investigadas, más MELI, LULU y ADBE ya
investigadas. Fuentes: TradingView (1-dic-2026) y resultados/burry/research_*.md. Escenarios y probabilidades: BORRADOR.
Montos en USD (AUDUSD 0,663; USDCNY 6,663; EURUSD 1,086). Se valúan con la versión 2 (PREREGISTRO_V2.md).
"""
from ficha import Escenario as S, Ficha
from fichas_q1 import FICHAS as FQ
from fichas_watchlist import FICHAS as FW

B, M, F_ = 1e9, 1e6, "2026-12-01"


def f(t, nombre, **kw):
    return Ficha(ticker=t, nombre=nombre, modelo="FCF", fecha_datos=F_, **kw)


import dataclasses as _dc

FICHAS = {
    # Ya investigadas; precio actualizado al 1-dic-2026 (TradingView)
    "MELI": _dc.replace(FW["MELI"], precio=1534.92, fecha_datos=F_),
    "LULU": _dc.replace(FQ["LULU"], precio=101.705, fecha_datos=F_),
    "ADBE": _dc.replace(FQ["ADBE"], precio=223.272, fecha_datos=F_),
    "TPW": f("TPW", "Temple & Webster (USD)", precio=7.08 * 0.663, acciones=116.4 * M, ventas=441 * M, ebit=441 * M * 0.012,
             deuda=0, caja=81 * M, beta=2.24, tasa=0.30, inv=0.05,
             notas=("ASX; precio A$7,08 convertido a USD. FY26 (jun-2026): ventas A$665 M, margen EBIT ~1,2%; ventas -8% en el "
                    "arranque del FY27. Metas: margen EBITDA 15%+ y A$1.000 M de ventas (atrasada al ~FY30). Caja neta US$81 M. "
                    "Burry la reveló como posición 'bastante grande' (sep-2026). Datos de prensa (ASX bloqueado)."),
             escenarios=[S("Bajista", 0.30, -0.06, 0.03, margen=0.03, anios_margen=3, inv=0.10, tesis="Consumo débil y competencia (Amazon, retail físico): margen de 3%."),
                         S("Base", 0.50, 0.0, 0.04, margen=0.065, anios_margen=4, trayectoria=[0.0, 0.11, 0.11, 0.11, 0.11, 0.09, 0.07, 0.06, 0.05, 0.04],
                           tesis="Vuelve a crecer a dos dígitos desde el FY28 y el margen sube a 6,5%."),
                         S("Alcista", 0.20, 0.05, 0.05, margen=0.10, anios_margen=5, inv=0.0, trayectoria=[0.05, 0.14, 0.14, 0.13, 0.12, 0.10, 0.08, 0.07, 0.06, 0.05],
                           tesis="Gana cuota online y llega a la meta de A$1.000 M: margen de 10%.")]),
    "JD": f("JD", "JD.com", precio=25.945, acciones=1345.5 * M, ventas=224.8 * B, ebit=1.15 * B + 0.52 * B,
            deuda=0, caja=20.0 * B, beta=0.29, tasa=0.20, inv=0.15, crp=0.012,
            notas=("Ventas pro forma con CECONOMY (desde 12-nov-2026). EBIT TTM 0,6% por pérdidas de RMB 44,6 mil M en nuevos negocios "
                   "(delivery de comida); JD Retail gana 4,7-5,8%. Caja neta ~US$19,7 mil M, menos minoritarios (~9,7) más "
                   "participaciones (~10) = ~US$20 mil M. Estructura VIE/Cayman. Burry la aumentó ('significant add')."),
            escenarios=[S("Bajista", 0.30, 0.0, 0.015, margen=0.015, anios_margen=3, inv=0.25, tasa=0.22, tesis="Sigue la guerra de precios en delivery: margen de 1,5%."),
                        S("Base", 0.50, 0.04, 0.03, margen=0.027, anios_margen=3, tasa=0.20, tesis="Se achican las pérdidas de nuevos negocios: margen de 2,7%."),
                        S("Alcista", 0.20, 0.07, 0.04, margen=0.038, anios_margen=3, inv=0.08, tasa=0.18, tesis="Retail recupera y CECONOMY suma escala: margen de 3,8%.")]),
    "TCEHY": f("TCEHY", "Tencent", precio=44.52, acciones=9008 * M, ventas=120.5 * B, ebit=39.3 * B,
               deuda=2.06 * B, caja=96 * B, beta=0.26, tasa=0.20, inv=0.50, crp=0.012,
               notas=("EBIT operativo ~32,6% después de SBC, sin ganancias por inversiones. Capex de IA de RMB 81 mil M en el 3T26; se "
                      "resta el capex extraordinario 2026-27 (US$35/25/12 mil M según escenario). Cartera de inversiones US$77/96/116 mil "
                      "M (la base, 96, va como caja). Efecto de red de WeChat, pero sin datos en la SEC: la regla da 10 años de ventaja."),
               escenarios=[S("Bajista", 0.30, 0.05, 0.025, margen=0.26, anios_margen=3, inv=0.90, extra=-5.99,
                             tesis="El capex de IA no rinde y la regulación aprieta: margen de 26% y cartera a US$77 mil M."),
                           S("Base", 0.50, 0.09, 0.04, margen=0.31, anios_margen=3, extra=-2.78, tesis="Juegos y publicidad con IA: margen de 31%."),
                           S("Alcista", 0.20, 0.12, 0.05, margen=0.35, anios_margen=3, inv=0.30, extra=0.87,
                             tesis="La IA monetiza en WeChat y nube: margen de 35% y cartera a US$116 mil M.")]),
    "MOH": f("MOH", "Molina Healthcare", precio=202.23, acciones=52.2 * M, ventas=44.127 * B, ebit=0.265 * B,
             deuda=3.34 * B, caja=0, beta=0.75, tasa=0.25, inv=0.08,
             notas=("Margen EBIT TTM 0,6% (MCR de 92,5-93%). Meta 2029 de la gerencia: margen antes de impuestos de 2-3% (EBIT ~2,4-3,4%); "
                    "la mediana histórica (~3,9%) es mayor que la propia meta. La OBBBA saca ~6% de Medicaid en 2027. Deuda neta "
                    "corporativa US$3,34 mil M (la caja regulada no cuenta). Burry: tesis 'Ghosts of GEICO Past'."),
             escenarios=[S("Bajista", 0.25, 0.05, 0.03, margen=0.02, anios_margen=3, tesis="Las tarifas de Medicaid no alcanzan a los costos: margen de 2%."),
                         S("Base", 0.50, 0.07, 0.04, margen=0.03, anios_margen=3, tesis="Se cumple la meta 2029: margen de 3%."),
                         S("Alcista", 0.25, 0.09, 0.045, margen=0.04, anios_margen=3, tesis="Vuelve al margen histórico: 4%.")]),
    "BIRK": f("BIRK", "Birkenstock", precio=34.29, acciones=165.1 * M, ventas=2.461 * B, ebit=549 * M * 1.086,
              deuda=2.12 * B, caja=0, beta=1.26, tasa=0.27, inv=0.40,
              notas=("Margen EBIT TTM 24,2%; guía FY26 +15% a tipo constante; aranceles -70 pb de margen bruto. Acciones post recompra "
                     "(165,1 M) y deuda neta ajustada ~US$2,12 mil M (incluye arrendamientos y pasivo TRA). Inversión 40% de Δventas "
                     "(capacidad). Burry: 'proud Birkie since 87'."),
              escenarios=[S("Bajista", 0.25, 0.06, 0.03, margen=0.20, anios_margen=3, tesis="Moda que se enfría y aranceles: margen de 20%."),
                          S("Base", 0.50, 0.10, 0.04, margen=0.24, anios_margen=3, tesis="Crecimiento de 13-15% hasta FY28 limitado por capacidad: 24%."),
                          S("Alcista", 0.25, 0.13, 0.045, margen=0.27, anios_margen=3, tesis="Precio y mezcla premium: margen de 27%.")]),
    "HDALF": f("HDALF", "Haidilao", precio=1.25, acciones=5415 * M, ventas=6.732 * B, ebit=6.732 * B * 0.119,
               deuda=0, caja=1.1 * B, beta=1.61, tasa=0.28, inv=0.28, crp=0.012,
               notas=("Hong Kong; beta de la cotización de HKEX (1,61; la del OTC es -0,44 y no sirve). Margen EBIT ~11,9%; la marca "
                      "principal cae 4%, crecen delivery y marcas nuevas; rotación de mesas 3,9 veces/día. Caja neta ~US$1,1 mil M; "
                      "dividendo ~7,8%. Datos de prensa (HKEX bloqueado). Burry: su favorita entre BYD, Haidilao y PDD."),
               escenarios=[S("Bajista", 0.25, 0.02, 0.025, margen=0.09, anios_margen=3, tesis="Baja la rotación de mesas: margen de 9%."),
                           S("Base", 0.50, 0.05, 0.03, margen=0.115, anios_margen=3, tesis="Marcas nuevas compensan: margen de 11,5%."),
                           S("Alcista", 0.25, 0.07, 0.035, margen=0.135, anios_margen=3, tesis="Vuelve la rotación de 2023-24: margen de 13,5%.")]),
    "ERO": f("ERO", "Ero Copper", precio=21.81, acciones=104.4 * M, ventas=0.90 * B, ebit=0.487 * B * 0.90 / 1.216,
             deuda=0.354 * B, caja=0, beta=1.33, tasa=0.17, inv=1.0, crp=0.025,
             notas=("Ventas normalizadas a cobre de ciclo medio (~US$0,9 mil M con 75 kt; el TTM de 1,2 mil M es con cobre a US$6,2/lb y "
                    "oro de concentrados históricos que se terminan). Tucumã está parada desde el 26-nov-2026 por orden ambiental. "
                    "ADVERTENCIA: el residual perpetuo sobrevalora una mina con vida finita (una anualidad de 15 años vale ~0,83x)."),
             escenarios=[S("Bajista", 0.30, 0.0, -0.03, margen=0.067, anios_margen=2, tesis="Cobre a US$4,00/lb y Tucumã parada más tiempo."),
                         S("Base", 0.45, 0.0, -0.03, margen=0.156, anios_margen=2, tesis="Cobre a US$4,50/lb y 75 kt en 2027."),
                         S("Alcista", 0.25, 0.10, 0.0, margen=0.33, anios_margen=2, tesis="Cobre a US$5,50/lb y 80-90 kt en 2028.")]),
}

# Fannie Mae y Freddie Mac: valor por acción común según cómo se resuelva la intervención (research_FNMA/FMCC.md).
GSE = {
    "FNMA": dict(nombre="Fannie Mae", precio=4.14, escenarios=[("Sigue la intervención", 0.55, 1.5), ("Salida dilutiva", 0.30, 7.8),
                                                                ("Salida favorable", 0.15, 20.5)]),
    "FMCC": dict(nombre="Freddie Mac", precio=3.91, escenarios=[("Sigue la intervención", 0.55, 1.5), ("Salida dilutiva", 0.30, 11.6),
                                                                 ("Salida favorable", 0.15, 31.0)]),
}
VENTAJA = {"MELI": "red"}
SEC_TICKER = {"TPW": None, "TCEHY": None, "HDALF": None}
