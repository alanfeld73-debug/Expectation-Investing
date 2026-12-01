"""Fichas de la watchlist del usuario (21 compañías de expectations_screen.TICKERS), 2026-11-30.

Fuentes: TradingView (30-nov-2026) y la investigación de resultados/watchlist/research_*.md. Escenarios y probabilidades
son BORRADOR para el analista. Montos en USD (se convirtieron CAD a 0,7004 y EUR a 1,0891).
Convenciones: WACC sin prima por tamaño; residual perpetuo también en la minera (ver advertencias en las notas).
"""
from ficha import Escenario as S, Ficha

B, M, F_ = 1e9, 1e6, "2026-11-30"
CAD, EUR = 0.7004, 1.0891


def f(t, nombre, modelo="FCF", **kw):
    return Ficha(ticker=t, nombre=nombre, modelo=modelo, fecha_datos=F_, **kw)


def eq_g1(ni_esc, g1_esc, ni_base):
    """Convierte (utilidad base del escenario, crecimiento año 1) a crecimiento sobre la utilidad base común."""
    return ni_esc * (1 + g1_esc) / ni_base - 1


FICHAS = {
    "BKNG": f("BKNG", "Booking Holdings", precio=149.915, acciones=743.7 * M, ventas=29.026 * B, ebit=9.219 * B,
              deuda=20.576 * B, caja=15.776 * B, beta=1.17, tasa=0.22, inv=0.0,
              ajustes=[(1.0 * B, "Cargo FTC (900 M de menores ventas, ya sumados a las ventas, y 100 M de G&A)"),
                       (108 * M - 89 * M - 14 * M, "Reestructuración menos litigio e impuesto digital de Canadá")],
              notas=("EBIT normalizado ~10,2 mil M (35,2%). Ventas ajustadas por el cargo FTC. Deuda neta ~4,8 mil M incluido el "
                     "pasivo FTC. Capital de trabajo negativo: tasa de inversión ~0. Meta de largo plazo: 8% de bookings y ventas."),
              escenarios=[S("Bajista", 0.30, 0.03, 0.02, margen=0.28, anios_margen=3, tesis="Agentes de IA intermedian y cobran peaje: take rate y margen caen a 28%."),
                          S("Base", 0.50, 0.07, 0.04, margen=0.34, anios_margen=3, tesis="Crecimiento de 7-8% según la meta y margen de 34%."),
                          S("Alcista", 0.20, 0.09, 0.05, margen=0.37, anios_margen=3, tesis="Connected trip, pagos y apalancamiento operativo: margen de 37%.")]),
    "UBER": f("UBER", "Uber Technologies", precio=65.865, acciones=2041.9 * M, ventas=55.4 * B, ebit=7.034 * B,
              deuda=17.737 * B, caja=17.737 * B - 5.6 * B + 12.95 * B, beta=1.33, tasa=0.23, inv=0.05,
              ajustes=[(553 * M + 207 * M + 126 * M + 50 * M, "Legales, reestructuración, adquisiciones y liquidación de premios en acciones")],
              notas=("Ventas base 55,4 mil M (desde 2026 un cambio de modelo en el Reino Unido resta ~1,1 mil M por trimestre sin "
                     "tocar el EBIT). EBIT normalizado ~8,0 mil M (14,4%). Deuda neta 5,6 mil M menos 12,95 mil M en participaciones "
                     "(Didi, Grab, Aurora, Delivery Hero). La oferta por Delivery Hero (cierre 2S27) no se incluye."),
              escenarios=[S("Bajista", 0.30, 0.11, 0.03, margen=0.12, anios_margen=4, tesis="Los vehículos autónomos de terceros desintermedian: margen de 12%."),
                          S("Base", 0.45, 0.16, 0.05, margen=0.18, anios_margen=4, tesis="Bookings creciendo en el rango guiado y margen de 18%."),
                          S("Alcista", 0.25, 0.19, 0.07, margen=0.22, anios_margen=4, tesis="Uber agrega la oferta autónoma y publicidad: margen de 22%.")]),
    "CART": f("CART", "Maplebear (Instacart)", precio=56.915, acciones=236.6 * M, ventas=4.149 * B, ebit=0.596 * B,
              deuda=0.034 * B, caja=0.974 * B, beta=0.69, tasa=0.23, inv=0.05,
              ajustes=[(80 * M, "Legales, impuestos indirectos y gastos de la transacción")],
              notas=("DoorDash firmó la compra el 28-oct-2026: USD 48,75 + 0,0843 acciones DASH = USD 62,77 hoy. Si cae por "
                     "regulación, DoorDash paga 1.250 M (~USD 5 por acción). Se valúa como arbitraje de fusión: el valor sin "
                     "fusión sale del DCF (margen normalizado 16,3%, caja neta ~0,94 mil M)."),
              escenarios=[S("Ruptura sin multa", 0.05, 0.07, 0.03, margen=0.12, anios_margen=3, tesis="La fusión cae por otra causa y Amazon presiona: DCF bajista."),
                          S("Base (cierre)", 0.70, 0.11, 0.04, margen=0.19, anios_margen=3, valor_fijo=62.77,
                            tesis="Se cierra la compra al precio de la oferta (USD 62,77 a la cotización de DASH)."),
                          S("Ruptura regulatoria", 0.25, 0.11, 0.04, margen=0.19, anios_margen=3, extra=5.0,
                            tesis="La FTC bloquea la fusión: DCF base más la multa de USD ~5 por acción.")]),
    "V": f("V", "Visa", precio=429.76, acciones=1880 * M, ventas=45.903 * B, ebit=28.1 * B,
           deuda=22.071 * B, caja=14.171 * B, beta=0.80, tasa=0.18, inv=0.15,
           ajustes=[(2.0 * B, "Litigios, severance, donación y adquisiciones (el litigio se repite: promedio de 10 años ~760 M, no se saca entero)")],
           notas=("Margen normalizado ~65,6%. Tasa de inversión 15% porque el M&A es recurrente (BioCatch cierra en el 2T FY27). "
                  "Riesgos: caso DOJ de débito, reescritura del tope de Reg II, stablecoins. Recompras de 20,5 mil M por año."),
           escenarios=[S("Bajista", 0.25, 0.07, 0.04, margen=0.61, anios_margen=3, tesis="Regulación de interchange y pagos cuenta a cuenta: margen de 61%."),
                       S("Base", 0.50, 0.11, 0.06, margen=0.65, anios_margen=3, tesis="Crecimiento de dos dígitos bajos y margen de 65%."),
                       S("Alcista", 0.25, 0.13, 0.075, margen=0.67, anios_margen=3, tesis="Servicios de valor agregado y flujos nuevos: margen de 67%.")]),
    "DLO": f("DLO", "dLocal", precio=12.895, acciones=286.5 * M, ventas=493.6 * M, ebit=255.8 * M,
             deuda=163 * M, caja=563 * M, beta=0.92, tasa=0.16, inv=0.10, crp=0.03,
             ajustes=[(9.7 * M, "Ajuste de impuestos de años previos (1T26)")],
             notas=("Driver = ganancia bruta (TPV x take rate): las ventas de la ficha son la ganancia bruta TTM (493,6 M) y el "
                    "margen es EBIT / ganancia bruta. Take rate neto cayó de 0,99% a 0,72%. Caja neta corporativa ~0,4 mil M (la "
                    "caja total incluye fondos de comercios). Los 10 mayores comercios son 61% de los ingresos."),
             escenarios=[S("Bajista", 0.30, 0.08, 0.04, margen=0.45, anios_margen=2, tesis="El take rate sigue cayendo y pesa el FX: margen de 45% de la GP."),
                         S("Base", 0.45, 0.18, 0.06, margen=0.55, anios_margen=3, tesis="GP crece 18% y margen de 55%."),
                         S("Alcista", 0.25, 0.28, 0.08, margen=0.62, anios_margen=3, tesis="El take rate toca piso y el TPV sigue a +50%: margen de 62%.")]),
    "NU": f("NU", "Nu Holdings", "EQUITY", precio=12.945, acciones=62.635 * B / 12.945, ventas=0, ebit=0, deuda=0, caja=0,
            beta=0.97, tasa=0.21, inv=0, utilidad=3.92 * B, roe=0.26, crp=0.025,
            ajustes=[(-0.17 * B, "Tasa efectiva de 9M26 (14,6%) llevada a ~21%; pérdida por instituciones intervenidas y beneficio fiscal")],
            notas=("Banco digital: modelo de equity con utilidad base de ~3,75 mil M y ROE incremental de 26%. ROE actual ~32%, "
                   "cartera +33%, mora 90+ de 7,3%. La CSLL sube a 15-20% desde 2028. Prima de riesgo país 2,5%."),
            escenarios=[S("Bajista", 0.30, -0.02, 0.04, roe=0.20, tesis="Sube la mora y el costo de fondeo en México: utilidad estancada y ROE de 20%."),
                        S("Base", 0.45, 0.20, 0.06, roe=0.26, tesis="Crece 20% con ROE incremental de 26%."),
                        S("Alcista", 0.25, 0.36, 0.07, roe=0.30, tesis="México y Colombia replican a Brasil: ROE de 30%.")]),
    "CEG": f("CEG", "Constellation Energy", "EQUITY", precio=238.76, acciones=351.6 * M, ventas=0, ebit=0, deuda=0, caja=0,
             beta=1.13, tasa=0.21, inv=0, utilidad=4.2 * B, roe=0.20,
             notas=("Generadora: EBIT GAAP distorsionado por coberturas; base = utilidad ajustada 2026E normalizada (~4,2 mil M; "
                    "bajista 3,6 y alcista 4,6 expresadas como crecimiento del año 1). La parte 'Enhanced' (precios altos) ya es 47% "
                    "de la utilidad 2026. Contratos con Amazon, Google, Meta y Microsoft. Calpine cerró en ene-2026."),
             escenarios=[S("Bajista", 0.25, eq_g1(3.6, 0.04, 4.2), 0.02, roe=0.12, tesis="La utilidad 'Enhanced' vuelve a 30-35% y el techo de capacidad PJM se extiende."),
                         S("Base", 0.50, 0.11, 0.03, roe=0.20, tesis="La utilidad contratada crece 20% por año y compensa la normalización de precios."),
                         S("Alcista", 0.25, eq_g1(4.6, 0.15, 4.2), 0.04, roe=0.30, tesis="Más contratos nucleares con hiperescaladores a precios altos.")]),
    "VST": f("VST", "Vistra", "EQUITY", precio=125.55, acciones=339 * M, ventas=0, ebit=0, deuda=0, caja=0,
             beta=1.38, tasa=0.21, inv=0, utilidad=3.8 * B, roe=0.16,
             notas=("Base = FCF antes de crecimiento normalizado (~3,8 mil M): descuenta cierre de activos, SBC, preferida C e "
                    "impuestos normalizados (la guía supone impuestos en caja casi nulos). Cobertura de 98% en 2027 y 78% en 2028. "
                    "Cogentrix cerró en oct-2026; deuda neta ~3x."),
             escenarios=[S("Bajista", 0.25, eq_g1(3.3, 0.0, 3.8), 0.015, roe=0.11, tesis="Precios de ERCOT en baja y la parte abierta de 2028 se vende barata."),
                         S("Base", 0.50, 0.06, 0.03, roe=0.16, tesis="Se cumple la guía 2027 y crece ~6% con contratos de data centers."),
                         S("Alcista", 0.25, eq_g1(4.2, 0.11, 3.8), 0.04, roe=0.22, tesis="Contratos con AWS y Meta a precios altos y recompras de 3 mil M por año.")]),
    "TLN": f("TLN", "Talen Energy", "EQUITY", precio=371.82, acciones=42.5 * M, ventas=0, ebit=0, deuda=0, caja=0,
             beta=1.58, tasa=0.21, inv=0, utilidad=1.15 * B, roe=0.15,
             notas=("Base = FCF ajustado normalizado (~1,15 mil M; el screen usaba 1,625 mil M). Se restan ~USD 31,8 por acción por "
                    "la capacidad PJM 2027-29 ya monetizada (1,35 mil M) para financiar el ASR. Contrato con AWS en Susquehanna "
                    "hasta 2042. Cobertura de solo 35% en 2028; nuevo CEO desde ene-2027."),
             escenarios=[S("Bajista", 0.30, eq_g1(1.0, 0.03, 1.15), 0.015, roe=0.10, extra=-31.8, tesis="Problemas en el paso de AWS a front-of-the-meter y precios bajos en 2028."),
                         S("Base", 0.50, 0.10, 0.03, roe=0.15, extra=-31.8, tesis="Se cumple la guía 2027 y la meta de FCF por acción de 2028."),
                         S("Alcista", 0.20, eq_g1(1.25, 0.155, 1.15), 0.04, roe=0.20, extra=-31.8, tesis="Nuevos contratos con data centers y recompras.")]),
    "NBIS": f("NBIS", "Nebius Group", precio=95.645, acciones=292.9 * M, ventas=3.0 * B, ebit=-0.6 * B,
              deuda=15.96 * B, caja=15.96 * B - 5.2 * B, beta=1.56, tasa=0.21, inv=1.4,
              notas=("Neocloud de GPUs. Año base = 2026E (ventas ~3,0 mil M, EBIT ~−0,6 mil M); trayectoria explícita: 12,5 mil M "
                     "en 2027 (contratos con Microsoft y Meta), 40 mil M en 2030 y ~65 mil M en 2035 en el base. Capex de 27 mil M "
                     "en 2026 y 40-45 mil M en 2027. Deuda neta ~5,2 mil M (descontando ClickHouse); acciones de todas las clases "
                     "(292,9 M); ~9,1 mil M de convertibles. El valor depende del ROIC incremental."),
              escenarios=[S("Bajista", 0.35, 2.0, 0.03, margen=0.12, anios_margen=7, inv=2.0, tasa=0.25,
                            trayectoria=[2.0, 0.556, 0.357, 0.21, 0.08, 0.08, 0.08, 0.08, 0.08, 0.03],
                            tesis="Sobreoferta de GPUs y precios en baja: CAGR ~28% y margen de 12%."),
                          S("Base", 0.45, 3.17, 0.06, margen=0.22, anios_margen=5, inv=1.4, tasa=0.21,
                            trayectoria=[3.17, 0.76, 0.455, 0.25, 0.102, 0.102, 0.102, 0.102, 0.102, 0.06],
                            tesis="Se ejecutan Microsoft y Meta: CAGR ~40% y margen de 22%."),
                          S("Alcista", 0.20, 3.33, 0.08, margen=0.30, anios_margen=4, inv=1.0, tasa=0.18,
                            trayectoria=[3.33, 1.0, 0.54, 0.30, 0.12, 0.12, 0.12, 0.12, 0.12, 0.08],
                            tesis="Demanda de inferencia sostenida: CAGR ~47% y margen de 30%.")]),
    "MP": f("MP", "MP Materials", precio=37.47, acciones=236 * M, ventas=487 * M, ebit=-40 * M,
            deuda=0, caja=1.49 * B, beta=2.06, tasa=0.24, inv=1.0,
            notas=("Ventas base = ventas TTM + ingreso del precio piso del DoD − venta puntual de SEG+ (~487 M). Acciones diluidas "
                   "(~236 M: convertibles 2030, preferidas y warrant del DoD en el dinero) y caja neta en esa vista (~1,49 mil M). "
                   "Precio piso de NdPr de USD 110/kg hasta 2035; el DoD compra los imanes del 10X con EBITDA garantizado de 140 M."),
            escenarios=[S("Bajista", 0.30, 0.10, 0.02, margen=0.12, anios_margen=7, inv=1.4, tasa=0.26, tesis="Demoras en el 10X y precios de NdPr en el piso: margen de 12%."),
                        S("Base", 0.50, 0.30, 0.03, margen=0.25, anios_margen=5, inv=1.0, tasa=0.24, tesis="10X en 2028 y offtake con Apple: margen de 25%."),
                        S("Alcista", 0.20, 0.50, 0.04, margen=0.35, anios_margen=4, inv=0.7, tasa=0.22, tesis="Precios de tierras raras altos y cadena de imanes integrada: margen de 35%.")]),
    "CROX": f("CROX", "Crocs", precio=163.57, acciones=7.479 * B / 163.57, ventas=4.101 * B, ebit=0.925 * B,
              deuda=1.663 * B, caja=0.513 * B, beta=1.49, tasa=0.22, inv=0.15,
              ajustes=[(-64 * M, "Reintegros de aranceles IEEPA"), (33 * M, "Costos de transición")],
              notas=("EBIT normalizado ~894 M (21,8%). HEYDUDE volvió a crecer (+6,1% en el 3T26); Crocs Norteamérica cae. Deuda "
                     "neta ~1,15 mil M. Tasa de caja menor (~18%) por el escalón fiscal de la propiedad intelectual."),
              escenarios=[S("Bajista", 0.30, -0.02, 0.01, margen=0.18, anios_margen=2, inv=0.25, tasa=0.25, tesis="Moda que se apaga en Norteamérica: margen de 18%."),
                          S("Base", 0.50, 0.03, 0.03, margen=0.215, anios_margen=3, tasa=0.22, tesis="Crecimiento bajo y margen de 21,5%."),
                          S("Alcista", 0.20, 0.06, 0.04, margen=0.24, anios_margen=3, inv=0.10, tasa=0.18, tesis="Internacional y HEYDUDE aceleran: margen de 24%.")]),
    "GTBIF": f("GTBIF", "Green Thumb Industries", precio=6.18, acciones=219.3 * M, ventas=1.242 * B, ebit=104.8 * M,
               deuda=0.553 * B, caja=0.553 * B + 38.7 * M + 31 * M, beta=1.29, tasa=0.45, inv=0.20,
               notas=("Cannabis EE.UU. El uso medicinal pasó a Schedule III en abr-2026; el uso adulto sigue bajo 280E (impuesto "
                      "sobre utilidad bruta): la tasa impositiva es la palanca principal (bajista 60%, base ~45%, alcista 35%). El "
                      "licenciamiento de marca a RYTHM (70 M por año) es permanente. Caja neta +38,7 M; se suman la participación en "
                      "RYTHM y se resta el pasivo fiscal incierto (neto +31 M)."),
               escenarios=[S("Bajista", 0.30, 0.0, 0.02, margen=0.07, anios_margen=2, tasa=0.60, tesis="El uso adulto sigue en 280E y bajan los precios: margen de 7%."),
                           S("Base", 0.50, 0.05, 0.03, margen=0.11, anios_margen=3, tasa=0.45, tesis="Reprogramación parcial y crecimiento por nuevos estados: margen de 11%."),
                           S("Alcista", 0.20, 0.10, 0.035, margen=0.15, anios_margen=3, tasa=0.35, tesis="Reprogramación total y adulto en Virginia: margen de 15%.")]),
    "VU": f("VU", "VusionGroup (USD)", precio=145.3 * EUR, acciones=17.95 * M, ventas=1.762 * B * EUR, ebit=0.176 * B * EUR,
            deuda=0.059 * B, caja=0.2735 * B, beta=0.89, tasa=0.25, inv=0.20,
            notas=("Euronext París; precio €145,3 convertido a USD a 1,0891. Ventas TTM ~€1,76 mil M, EBIT IFRS ~10%. Walmart es más "
                   "de 70% de las ventas y su despliegue en EE.UU. termina a fin de 2026; el plan 2030 apunta a ~€3 mil M de ventas. "
                   "Acciones diluidas (incluye warrants de Walmart). Datos de prensa por bloqueo del sitio de la compañía."),
            escenarios=[S("Bajista", 0.30, -0.10, 0.03, margen=0.09, anios_margen=2, inv=0.25, tesis="Termina Walmart sin reemplazo: ventas -10% y margen de 9%."),
                        S("Base", 0.50, 0.05, 0.04, margen=0.14, anios_margen=3, tesis="Nuevos clientes compensan a Walmart: margen de 14%."),
                        S("Alcista", 0.20, 0.15, 0.05, margen=0.17, anios_margen=3, inv=0.15, tesis="Se cumple el plan 2030: margen de 17%.")]),
    "TOYO": f("TOYO", "TOYO Co.", precio=3.59, acciones=42.75 * M, ventas=542.7 * M, ebit=84.6 * M,
              deuda=71.9 * M, caja=74.0 * M, beta=1.41, tasa=0.21, inv=0.40, crp=0.015,
              notas=("Solar (Vietnam/Etiopía, planta de 2 GW en Houston en 2027). El margen del 3T26 fue de 4% (margen bruto de 16,6%). "
                     "Decisión preliminar anti-elusión sobre celdas etíopes a mediados de diciembre; el mayor cliente no compró entre "
                     "junio y septiembre. En el bajista se restan USD 1,5 por acción por riesgo de baja de inventario (165 M)."),
              escenarios=[S("Bajista", 0.35, -0.25, 0.0, margen=0.025, anios_margen=2, inv=0.50, extra=-1.5, tesis="Arancel anti-elusión y pérdida del mayor cliente."),
                          S("Base", 0.45, 0.05, 0.02, margen=0.07, anios_margen=3, tesis="Contratos firmes hasta 2027 y Houston operativo: margen de 7%."),
                          S("Alcista", 0.20, 0.20, 0.03, margen=0.13, anios_margen=3, inv=0.35, tasa=0.18, tesis="Créditos 45X y planta HJT: margen de 13%.")]),
    "CTEK": f("CTEK", "Cleantek Industries (USD)", precio=0.68 * CAD, acciones=29.5 * M, ventas=20 * M * CAD, ebit=20 * M * CAD * 0.207,
              deuda=9.6 * M * CAD, caja=0, beta=2.31, tasa=0.23, inv=0.40,
              notas=("TSXV, reporta en CAD (convertido a 0,7004). Ventas año 0 ~CAD 20 M; margen TTM 20,7%. Las ventas de HALO a EAU "
                     "vienen de un solo contrato. Muy ilíquida (~CAD 27 mil por día). Sin prima por tamaño (convención): con +2-3% "
                     "el valor baja de forma importante."),
              escenarios=[S("Bajista", 0.30, -0.15, 0.02, margen=0.10, anios_margen=2, inv=0.55, tesis="No se repite el contrato internacional: ventas -15% y margen de 10%."),
                          S("Base", 0.50, 0.05, 0.03, margen=0.17, anios_margen=3, tesis="Crecimiento moderado y margen de 17%."),
                          S("Alcista", 0.20, 0.25, 0.04, margen=0.22, anios_margen=3, inv=0.30, tesis="Segundo contrato internacional: ventas +25% y margen de 22%.")]),
    "GGGOF": f("GGGOF", "Golconda Gold", precio=1.658, acciones=71.4 * M, ventas=37 * M, ebit=37 * M * 0.30,
               deuda=0, caja=7.6 * M, beta=1.44, tasa=0.28, inv=0.30, crp=0.03,
               notas=("Minera de oro (Sudáfrica y Nuevo México), reporta en USD. Ventas año 0 normalizadas con oro de USD 3.500/oz "
                      "(~37 M; el TTM de 50,5 M es a precio spot). Sin reserva NI 43-101 vigente: ~9-10 años de vida. ADVERTENCIA: el "
                      "residual perpetuo de la convención sobrevalora una mina que se agota (habría que usar NAV o residual cero)."),
               escenarios=[S("Bajista", 0.30, 30 / 37 * 0.90 - 1, -0.03, margen=0.15, anios_margen=2, inv=0.45, tasa=0.30, tesis="Oro a USD 2.800 y problemas operativos: margen de 15%."),
                           S("Base", 0.50, 0.20, 0.0, margen=0.30, anios_margen=2, tesis="Oro a USD 3.500 y Summit en producción: margen de 30%."),
                           S("Alcista", 0.20, 50 / 37 * 1.45 - 1, 0.0, margen=0.45, anios_margen=2, inv=0.20, tasa=0.27, tesis="Oro a USD 4.500 y meta de 50 koz: margen de 45%.")]),
    "RX": f("RX", "BioSyent (USD)", precio=18.10 * CAD, acciones=11.31 * M, ventas=74 * M * CAD, ebit=74 * M * CAD * 0.218,
            deuda=0, caja=12 * M * CAD, beta=0.63, tasa=0.265, inv=0.15,
            notas=("TSXV, reporta en CAD (convertido a 0,7004). Ventas año 0 = FY2026E ~CAD 74 M (incluye Oral Science, comprada en "
                   "mar-2026, de menor margen). Caja neta ~CAD 12 M. Concentración en FeraMAX. Sin prima por tamaño (convención): con "
                   "+2-3% el valor queda cerca del precio."),
            escenarios=[S("Bajista", 0.25, 0.05, 0.02, margen=0.18, anios_margen=2, inv=0.25, tesis="Competencia en FeraMAX y licencias que no se renuevan: margen de 18%."),
                        S("Base", 0.55, 0.12, 0.03, margen=0.22, anios_margen=3, tesis="Lanzamientos de 2027 y Oral Science: margen de 22%."),
                        S("Alcista", 0.20, 0.18, 0.04, margen=0.26, anios_margen=3, inv=0.10, tesis="Nuevas licencias exitosas: margen de 26%.")]),
}

FICHAS.update({
    "MELI": f("MELI", "MercadoLibre", precio=1544.49, acciones=78.301 * B / 1544.49, ventas=38.523 * B, ebit=2.859 * B,
              deuda=2.8 * B, caja=0, beta=1.42, tasa=0.28, inv=0.11, crp=0.025,
              ajustes=[(-99 * M, "Créditos fiscales one-off en Brasil (4T25)")],
              notas=("Margen deprimido de forma deliberada (7,2%: envíos gratis, tarjeta de crédito, incobrables de 13% de ventas); "
                     "máximos de 12,7% (2024) y 14,6% (2023). La deuda fintech se trata como operativa: deuda neta corporativa "
                     "~2,8 mil M (notas y préstamos de comercio; la caja respalda Mercado Pago). Prima de riesgo país 2,5%. Sin guía."),
              escenarios=[S("Bajista", 0.25, 0.20, 0.05, margen=0.08, anios_margen=5, inv=0.15, tasa=0.30, tesis="Shopee, Temu, Amazon y Nu obligan a subsidiar: margen de 8%."),
                          S("Base", 0.50, 0.28, 0.07, margen=0.12, anios_margen=5, tasa=0.28, tesis="Maduran crédito y logística; publicidad crece: margen de 12%."),
                          S("Alcista", 0.25, 0.36, 0.10, margen=0.16, anios_margen=5, inv=0.08, tasa=0.26, tesis="Escala logística y publicidad: margen de 16%.")]),
    "VIST": f("VIST", "Vista Energy", precio=52.15, acciones=5.911 * B / 52.15, ventas=3.04 * B, ebit=1.02 * B,
              deuda=3.62 * B + 0.785 * B, caja=0.785 * B, beta=0.58, tasa=0.35, inv=1.20, crp=0.05,
              notas=("Vaca Muerta. Ventas año 0 normalizadas a Brent 68 con la producción TTM (149 Mboe/d): ~3,04 mil M y EBIT "
                     "~1,02 mil M (las ventas TTM de 4,1 mil M son con Brent 80-90). Guía 2027: 185 Mboe/d; plateau ~230. Deuda neta "
                     "2,86 mil M más contingente a Equinor, pasivo con Petronas y minoritario (~3,62 mil M). Prima de riesgo país 5%. "
                     "Residual perpetuo generoso para un recurso de ~10 años de reservas P1."),
              escenarios=[S("Bajista", 0.25, 0.12, -0.03, margen=0.25, anios_margen=2, inv=1.40, tesis="Brent 60 y retrasos en el oleoducto VMOS: margen de 25%."),
                          S("Base", 0.50, 0.22, 0.0, margen=0.33, anios_margen=2, tesis="Brent 68 y 185 Mboe/d en 2027: margen de 33%."),
                          S("Alcista", 0.25, 0.28, 0.02, margen=0.40, anios_margen=2, inv=1.00, tasa=0.30, tesis="Brent 78 y meta de 250 Mboe/d en 2030: margen de 40%.")]),
    "NVO": f("NVO", "Novo Nordisk", precio=40.935, acciones=4417 * M, ventas=44.72 * B, ebit=20.61 * B,
             deuda=11.6 * B + 6.754 * B, caja=6.754 * B, beta=0.71, tasa=0.22, inv=0.30,
             ajustes=[(-26760 / 6.863 * M, "Reversión de la provisión de rebates 340B (sin caja)"),
                      (15037 / 6.863 * M, "Deterioros de pipeline (monlunabant, ziltivekimab) y de manufactura")],
             notas=("En USD a 6,863 DKK por dólar (ADR = acción B). Ventas ajustadas TTM sin la reversión 340B; EBIT ajustado 42,3%. "
                    "Recortes de precio en EE.UU. (MFN), genéricos de semaglutida fuera de EE.UU. y Lilly; patente en EE.UU. hasta "
                    "~2031-32. Se restan USD ~1,3 por acción por el capex excedente de 2027-28 (VP ~DKK 40 mil M). Deuda neta ~11,6 mil M."),
             escenarios=[S("Bajista", 0.30, -0.12, -0.01, margen=0.27, anios_margen=3, inv=0.40, tasa=0.23, extra=-1.32, tesis="Recortes de precio y Lilly: ventas -12% y margen de 27%."),
                         S("Base", 0.45, -0.04, 0.02, margen=0.35, anios_margen=3, extra=-1.32, tesis="Wegovy pill y CagriSema compensan en parte: margen de 35%."),
                         S("Alcista", 0.25, 0.03, 0.04, margen=0.42, anios_margen=3, inv=0.20, tasa=0.21, extra=-1.32, tesis="La obesidad oral sostiene el margen en 42%.")]),
})

ORDEN = ["BKNG", "UBER", "CART", "V", "DLO", "NU", "MELI", "VIST", "NVO", "CEG", "VST", "TLN",
         "NBIS", "MP", "CROX", "GTBIF", "VU", "TOYO", "CTEK", "GGGOF", "RX"]
