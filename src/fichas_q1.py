"""Fichas verificadas del quintil 1 (2026-11-30): las 15 que superaron 25% en el filtro sistemático.

Fuentes: TradingView (precio, market cap, beta; 30-nov-2026), SEC y la investigación de resultados/q1/research_*.md.
Escenarios y probabilidades: BORRADOR para el analista. Montos en USD.
"""
from ficha import Escenario as S, Ficha

B, M, F_ = 1e9, 1e6, "2026-11-30"


def fcf(t, nombre, precio, mcap, ventas, ebit, deuda, caja, beta, tasa, inv, ajustes, notas, esc, acciones=None, g_hist3=None,
        spread=0.0125):
    return Ficha(ticker=t, nombre=nombre, modelo="FCF", precio=precio, acciones=acciones or mcap / precio, ventas=ventas,
                 ebit=ebit, deuda=deuda, caja=caja, beta=beta, tasa=tasa, inv=inv, ajustes=ajustes, notas=notas,
                 escenarios=esc, fecha_datos=F_, g_hist3=g_hist3, spread=spread)

# Spread de deuda por calificación (aprox.): grado inversión BBB 1,25-1,5%; BB 2-2,5%.
SPREADS = {"CHTR": 0.0225, "UAL": 0.02, "DVA": 0.0225, "CVS": 0.015, "FIS": 0.015}


FICHAS = {
    "CPAY": fcf("CPAY", "Corpay", 458.30, 29.318 * B, 5.23 * B, 2.30 * B, 11.233 * B, 11.233 * B - 5.86 * B, 0.95, 0.26, 0.30,
                [(-179 * M, "Ganancia por venta de negocios (PayByPhone)"), (100 * M, "Provisión FTC"),
                 (139 * M, "Integración"), (21 * M, "Reestructuración")],
                "EBIT normalizado ~45,5%; margen sostenible 43-44% (más pagos corporativos, de menor margen, y combustible caro "
                "en 2026). Crecimiento orgánico ~10%; el consenso de +18% incluye la compra de Alpha y el combustible. Deuda neta "
                "~5,9 mil M (la caja reportada incluye fondos de clientes).",
                [S("Bajista", 0.25, 0.06, 0.04, margen=0.41, anios_margen=2, tesis="Cae el combustible, se frena el crédito corporativo y la mezcla baja el margen a 41%."),
                 S("Base", 0.50, 0.10, 0.05, margen=0.435, anios_margen=3, tesis="Orgánico de 9-11% según la guía 2027 y margen de 43,5%."),
                 S("Alcista", 0.25, 0.12, 0.06, margen=0.46, anios_margen=3, tesis="Pagos corporativos a tasa media de dos dígitos y opción sobre BILL bien ejecutada.")],
                g_hist3=0.097),
    "FIS": fcf("FIS", "Fidelity National Information Services", 28.21, 14.541 * B, 12.938 * B, 2.12 * B, 20.846 * B, 0.765 * B, 0.86, 0.21, 0.15,
               [(118 * M, "Deterioros"), (359 * M, "La mitad de los costos de integración (718 M); la otra mitad se repite como 'transformación'")],
               "Las ventas ya incluyen Total Issuing Solutions (ex TSYS); el consenso de +26% era M&A. Crecimiento pro forma 2026 de "
               "3-3,6% y 2027 de -0,5% a +1% (prensa). Margen GAAP sostenible 20-22%. Deuda neta ~20 mil M (3,65x). Recortó la guía, "
               "se fue el CFO y el goodwill de Banking tiene solo ~7% de holgura.",
               [S("Bajista", 0.30, -0.01, 0.02, margen=0.17, anios_margen=2, tesis="Banking pierde clientes, deterioro de goodwill y margen de 17%."),
                S("Base", 0.50, 0.02, 0.025, margen=0.205, anios_margen=3, tesis="Crecimiento bajo y sinergias de la integración: margen GAAP de 20,5%."),
                S("Alcista", 0.20, 0.04, 0.03, margen=0.23, anios_margen=3, tesis="Se capturan las sinergias y se desapalanca: margen de 23%.")],
               g_hist3=0.032),
    "LULU": fcf("LULU", "Lululemon", 108.01, 12.51 * B, 11.094 * B, 1.975 * B, 2.141 * B, 1.39 * B, 0.84, 0.29, 0.26,
                [(-134.5 * M, "Reembolso de aranceles IEEPA (2T26)")],
                "Ventas 2026 de -5% a -7%, comparables de las Américas -10% a -12%. Margen sostenible ~15% (12-18%) por aranceles, "
                "fin de la exención de minimis, rebajas y competencia (Alo, Vuori). Sin deuda financiera. Nueva CEO desde sep-2026.",
                [S("Bajista", 0.30, -0.09, 0.02, margen=0.12, anios_margen=2, tesis="Siguen las rebajas y la pérdida de participación: margen de 12%."),
                 S("Base", 0.50, -0.06, 0.035, margen=0.15, anios_margen=3, tesis="Se estabiliza en 2027 con margen de 15%."),
                 S("Alcista", 0.20, -0.02, 0.04, margen=0.18, anios_margen=3, tesis="La nueva CEO reactiva el producto y el margen vuelve a 18%.")],
                g_hist3=0.11),
    "CHTR": fcf("CHTR", "Charter Communications", 153.87, 26.945 * B, 66.5 * B, 66.5 * B * 0.225, 108.6 * B + 6.0 * B, 0.616 * B, 0.73, 0.21, 0.50,
                [], "Ventas y EBIT pro forma con Cox (cerró el 19-ago-2026): ~66,5 mil M y margen de ~22,5%. Cox tiene ~21% de Charter "
                "Holdings: se cuenta como acciones adicionales (las acciones usadas son las públicas / 0,79). Deuda de 108,6 mil M más "
                "6 mil M de preferidas de Cox tratadas como deuda (~4x EBITDA). Bajas de internet aceleradas por fibra y fixed wireless.",
                [S("Bajista", 0.30, -0.03, 0.0, margen=0.19, anios_margen=3, tesis="La pérdida de clientes se acelera y el margen cae a 19%."),
                 S("Base", 0.50, -0.015, 0.01, margen=0.215, anios_margen=3, tesis="Ventas en leve baja y sinergias de Cox: margen de 21,5%."),
                 S("Alcista", 0.20, 0.0, 0.015, margen=0.24, anios_margen=3, tesis="Vuelve a sumar clientes con convergencia móvil y ahorro de USD 2.000 M.")],
                acciones=26.945 * B / 153.87 / 0.79, g_hist3=0.005),
    "CMCSA": fcf("CMCSA", "Comcast", 26.08, 92.61 * B, 123.005 * B, 18.1 * B, 79.8 * B + 7.596 * B, 7.596 * B, 0.71, 0.25, 0.60,
                 [(0.5 * B, "No recurrentes del TTM (normalizado ~15,1%)")],
                 "Banda ancha en baja de clientes y de ARPU; Versant salió en ene-2026; la escisión de NBCU + Sky cerraría a mediados de "
                 "2027 (se valúa la compañía entera). Margen sostenible ~15% (13-17%). Deuda neta ~79,8 mil M (2,4x).",
                 [S("Bajista", 0.30, -0.03, 0.0, margen=0.13, anios_margen=3, tesis="La conectividad sigue cayendo y media pierde margen: 13%."),
                  S("Base", 0.50, -0.01, 0.01, margen=0.15, anios_margen=3, tesis="Banda ancha estable en ingresos, Peacock rentable: margen de 15%."),
                  S("Alcista", 0.20, 0.01, 0.015, margen=0.17, anios_margen=3, tesis="Móvil y fibra estabilizan la banda ancha; parques se recuperan.")],
                 g_hist3=0.006),
    "UAL": fcf("UAL", "United Airlines", 108.09, 35.118 * B, 63.0 * B, 4.17 * B, 34.294 * B, 14.653 * B, 1.38, 0.23, 0.75,
               [], "Ventas normalizadas a ~63 mil M (las del TTM, 65,6 mil M, están infladas por tarifas que trasladan combustible caro). "
               "EBIT ajustado TTM de 4,17 mil M (6,4%); el GAAP incluye ~1,1 mil M de ganancias por sale-leaseback. Margen sostenible "
               "~8,5% (5-11%). Capex de ~7,5 mil M contra D&A de ~3 mil M: tasa de inversión 75%.",
               [S("Bajista", 0.30, 0.0, 0.02, margen=0.055, anios_margen=2, tesis="Combustible caro sin traslado completo y costos laborales: margen de 5,5%."),
                S("Base", 0.50, 0.04, 0.03, margen=0.085, anios_margen=3, tesis="Mezcla premium y lealtad sostienen un margen de 8,5%."),
                S("Alcista", 0.20, 0.06, 0.03, margen=0.11, anios_margen=3, tesis="Margen de dos dígitos según la meta de la gerencia.")],
               g_hist3=0.095),
    "DVA": fcf("DVA", "DaVita", 164.49, 10.346 * B, 14.168 * B, 2.121 * B, 10.95 * B, 0.65 * B, 0.87, 0.21, 0.31,
               [(62 * M, "Deterioro en China (3T26)"), (25 * M, "Costos del ciberataque"),
                (-300 * M, "EBIT de socios minoritarios (no es de los accionistas)")],
               "EBIT atribuible ~1,9 mil M (~13,5%). Volumen estable (+0,4%), GLP-1 neutro a 3-5 años, fin de subsidios del ACA "
               "(-70 M en 2027). Deuda neta ~10,3 mil M (3,4x) y patrimonio negativo por recompras.",
               [S("Bajista", 0.30, 0.01, 0.02, margen=0.115, anios_margen=2, tesis="Cae la mezcla comercial y suben costos: margen atribuible de 11,5%."),
                S("Base", 0.50, 0.035, 0.03, margen=0.135, anios_margen=3, tesis="Volumen estable y reembolsos en línea: margen de 13,5%."),
                S("Alcista", 0.20, 0.05, 0.035, margen=0.15, anios_margen=3, tesis="Recupera volumen y productividad: margen de 15%.")],
               g_hist3=0.055),
    "BRO": fcf("BRO", "Brown & Brown", 78.38, 25.998 * B, 6.909 * B, 1.955 * B, 8.095 * B, 1.099 * B, 0.52, 0.23, 0.05,
               [(-145 * M, "Revaluación del escrow de Accession"), (120 * M, "Costos de integración")],
               "Margen EBIT sostenible 27-29%. El consenso de +17% incluye la compra de Accession; el orgánico fue 0,3% en 9M26 y la "
               "guía 2027 es 1-4%. Se modela solo crecimiento orgánico (el comprado no es gratis). Mercado de seguros ablandándose.",
               [S("Bajista", 0.30, 0.0, 0.03, margen=0.26, anios_margen=2, tesis="Mercado blando y fuga de talento: orgánico nulo y margen de 26%."),
                S("Base", 0.50, 0.03, 0.04, margen=0.28, anios_margen=3, tesis="Orgánico de 2-4% y sinergias de Accession: margen de 28%."),
                S("Alcista", 0.20, 0.05, 0.045, margen=0.295, anios_margen=3, tesis="El mercado se endurece de nuevo: orgánico de 5% y margen de 29,5%.")],
               g_hist3=0.182),
    "CI": fcf("CI", "The Cigna Group", 272.12, 71.704 * B, 286.3 * B, 9.775 * B, 31.142 * B, 6.14 * B, 0.26, 0.19, 0.15,
              [(1026 * M, "Reestructuración, litigios, integración y venta de negocios")],
              "Margen GAAP normalizado 3,77%; sostenible ~3,6% (3,3-4,0%): la mediana de 10 años mezcla la Cigna previa a Express "
              "Scripts. Sale del ACA individual en 2027 y pasa a un modelo sin rebates. Meta de BPA de +10-14% anual. Deuda neta ~25 mil M.",
              [S("Bajista", 0.25, 0.02, 0.03, margen=0.032, anios_margen=2, tesis="La reforma de PBM y el modelo sin rebates comprimen el margen a 3,2%."),
               S("Base", 0.50, 0.05, 0.035, margen=0.036, anios_margen=3, tesis="Crecimiento de especialidad y Evernorth: margen de 3,6%."),
               S("Alcista", 0.25, 0.07, 0.04, margen=0.040, anios_margen=3, tesis="Se cumple la meta de BPA y el margen sube a 4%.")],
              g_hist3=0.15),
    "CVS": fcf("CVS", "CVS Health", 82.61, 105.697 * B, 420.6 * B, 15.061 * B, 60.9 * B, 14.887 * B, 0.58, 0.25, 0.20,
               [(256 * M, "Garantía Omnicare e integración"), (-650 * M, "La mitad de la liberación de reservas de Aetna (1,3 mil M en 9M26)")],
               "Margen normalizado ~3,5%; sostenible 3,7% (3,2-4,1%). Separación en dos compañías anunciada (cierre 1S28). Tarifa de "
               "Medicare Advantage 2027 de solo +2,48% y estrellas en baja. Deuda neta ~46 mil M.",
               [S("Bajista", 0.30, 0.0, 0.025, margen=0.032, anios_margen=2, tesis="Estrellas y tarifas de MA presionan Aetna; Caremark toca piso: 3,2%."),
                S("Base", 0.50, 0.03, 0.03, margen=0.037, anios_margen=3, tesis="Aetna se recupera y la separación ordena el negocio: 3,7%."),
                S("Alcista", 0.20, 0.05, 0.035, margen=0.041, anios_margen=3, tesis="Margen de MA vuelve a niveles históricos: 4,1%.")],
               g_hist3=0.076),
    "UHS": fcf("UHS", "Universal Health Services", 192.96, 11.122 * B, 18.353 * B, 1.991 * B, 5.67 * B, 0.169 * B, 1.11, 0.23, 0.40,
               [(-100 * M, "Programa de Florida de un período anterior"), (54 * M, "Reservas por litigios")],
               "Los programas suplementarios de Medicaid son ~67-80% del EBIT (USD 1.584 M en 2026); la ley OBBBA recortaría ~500 M "
               "por año hacia 2032. Margen sostenible ~9% (7,5-10%). Deuda neta ~5,5 mil M (2,1x).",
               [S("Bajista", 0.30, 0.02, 0.025, margen=0.075, anios_margen=3, tesis="Recortes de Medicaid antes y más fuertes: margen de 7,5%."),
                S("Base", 0.50, 0.04, 0.03, margen=0.09, anios_margen=4, tesis="Recortes graduales compensados por volumen y tarifas: 9%."),
                S("Alcista", 0.20, 0.05, 0.035, margen=0.10, anios_margen=4, tesis="Los programas estatales se sostienen: margen de 10%.")],
               g_hist3=0.09),
    "GL": Ficha(ticker="GL", nombre="Globe Life", modelo="EQUITY", precio=157.21, acciones=11.86 * B / 157.21, ventas=0, ebit=0,
                deuda=2.985 * B, caja=0, beta=0.47, tasa=0.19, inv=0, utilidad=1.185 * B, roe=0.15, fecha_datos=F_,
                ajustes=[(-95 * M, "Ganancia por cambio de supuestos de reservas (+120,5 M antes de impuestos)"),
                         (14 * M, "Litigios")],
                notas=("ROE sostenible ~15% (el ROE contable de ~20% está inflado porque el patrimonio cae por pérdidas no realizadas "
                       "en bonos). Utilidad normal ~1,1 mil M. SEC y DOJ cerraron la investigación de fraude sin acción; sigue la "
                       "demanda colectiva. Guía de BPA 2027 +7% (incluye recompras)."),
                escenarios=[S("Bajista", 0.25, 0.0, 0.03, roe=0.13, tesis="Caen los agentes de American Income y la demanda colectiva cuesta caro."),
                            S("Base", 0.50, 0.04, 0.04, roe=0.15, tesis="Crecimiento de salud y ROE de 15% estable desde 2010."),
                            S("Alcista", 0.25, 0.06, 0.045, roe=0.16, tesis="Se recupera la fuerza de ventas y la persistencia de pólizas.")]),
}

# Petroleras: escenarios por precio del petróleo (WTI). EBIT a cada precio según research_<T>.md (sensibilidad por USD 1);
# el margen se expresa sobre las ventas del TTM (WTI realizado ~78-80) y converge en 2 años.
def petrolera(t, nombre, precio, mcap, ventas, ebit_ttm, ebit_wti, deuda, caja, tasa, notas, acciones=None, g_alc=0.0):
    m = {k: v / ventas for k, v in ebit_wti.items()}
    return fcf(t, nombre, precio, mcap, ventas, ebit_ttm, deuda, caja, 0.8, tasa, 0.50, [], notas,
               [S("Bajista", 0.30, 0.0, 0.01, margen=m[60], anios_margen=2, tesis="WTI de USD 60: excedente de oferta (IEA) y fin del shock de Ormuz."),
                S("Base", 0.45, 0.0, 0.02, margen=m[68], anios_margen=2, tesis="WTI de USD 68, en línea con los futuros de 2027-28."),
                S("Alcista", 0.25, g_alc, 0.02, margen=m[78], anios_margen=2, tesis="WTI de USD 78: la oferta de Medio Oriente sigue restringida.")],
               acciones=acciones)


FICHAS.update({
    "FANG": petrolera("FANG", "Diamondback Energy", 182.26, 50.881 * B, 18.609 * B, 7.398 * B,
                      {60: 4.35 * B, 68: 6.03 * B, 78: 8.23 * B}, 15.0 * B, 0.56 * B, 0.21,
                      "Incluye la compra a Double Eagle (cierra 21-dic-2026): +15,56 M de acciones y deuda neta pro forma ~15 mil M. "
                      "EBIT de ~5,4 mil M a WTI 65 y ~7,6 mil M a 75 (~210 M por USD 1). El precio descuenta un WTI de ~70-80.",
                      acciones=50.881 * B / 182.26 + 15.56 * M),
    "OXY": petrolera("OXY", "Occidental Petroleum", 54.17, 54.164 * B, 24.71 * B, 7.6 * B,
                     {60: 3.5 * B, 68: 5.5 * B, 78: 8.0 * B}, 10.0 * B + 8.287 * B, 3.9 * B, 0.22,
                     "Sin OxyChem (vendida a Berkshire en ene-2026). EBIT de ~4,75 mil M a WTI 65 y ~7,25 mil M a 75 (~250 M por USD 1). "
                     "La preferente de Berkshire (8,3 mil M al 8%) se trata como deuda. El precio descuenta un WTI de ~71-81."),
    "COP": petrolera("COP", "ConocoPhillips", 136.80, 161.743 * B, 67.68 * B, 18.4 * B,
                     {60: 10.2 * B, 68: 14.4 * B, 78: 19.6 * B}, 23.262 * B, 9.929 * B, 0.30,
                     "EBIT de ~12,8 mil M a WTI 65 y ~18 mil M a 75. Las ventas incluyen ~25 mil M de reventa. Plan de +7 mil M de FCF a "
                     "2029 con WTI 70 (Willow, GNL): en el alcista se suma crecimiento. El precio descuenta un WTI de ~85-88 estático.",
                     g_alc=0.03),
})
ENERGIA = ["FANG", "OXY", "COP"]

# Segundo grupo (15-25% en el filtro sistemático), verificado a pedido del usuario el 2026-11-30.
FICHAS.update({
    "CTSH": fcf("CTSH", "Cognizant", 63.42, 28.351 * B, 21.891 * B, 3.442 * B, 1.552 * B, 1.552 * B, 0.83, 0.25, 0.15,
                [(35 * M, "Project Leap (135 M) menos 100 M por año de reestructuración recurrente"),
                 (-81 * M, "Reversión de un pasivo en India")],
                "Margen histórico representativo (~15,5%). El crecimiento no: la guía 2026 (+4%) incluye compras (3Cloud, Astreya) "
                "y reventa de bajo margen; orgánico ~1%, reservas -7%. Riesgo de deflación de precios por IA. Caja neta ~0.",
                [S("Bajista", 0.30, -0.01, 0.01, margen=0.14, anios_margen=2, tesis="La IA deflaciona los precios de servicios: ventas en baja y margen de 14%."),
                 S("Base", 0.50, 0.02, 0.025, margen=0.15, anios_margen=3, tesis="Crecimiento orgánico bajo y margen de 15%."),
                 S("Alcista", 0.20, 0.04, 0.03, margen=0.16, anios_margen=3, tesis="La IA amplía la demanda de integración y el margen sube a 16%.")],
                g_hist3=0.028),
    "ADBE": fcf("ADBE", "Adobe", 234.79, 91.38 * B, 25.97 * B, 9.271 * B, 6.762 * B, 5.639 * B, 1.37, 0.21, 0.10,
                [(92 * M, "Acuerdo con el DOJ"), (70 * M, "Deterioro de goodwill"), (26 * M, "Gastos de adquisición")],
                "Margen GAAP normalizado 36,4%, en baja por el costo de cómputo de IA; sostenible ~34% (31-36%). Crecimiento orgánico "
                "~8% (la meta de ARR no cambió tras sumar Semrush). Tasa impositiva 21% (el filtro usaba 14%). Nuevo CEO desde el "
                "1-dic-2026; guía FY27 a mediados de diciembre. Riesgo de sustitución (Canva, Figma, modelos de IA).",
                [S("Bajista", 0.30, 0.04, 0.03, margen=0.30, anios_margen=3, tesis="La IA generativa y Canva erosionan la base: crecimiento de 4% y margen de 30%."),
                 S("Base", 0.50, 0.08, 0.04, margen=0.34, anios_margen=3, tesis="Crecimiento de ~8% que desacelera y margen de 34%."),
                 S("Alcista", 0.20, 0.09, 0.05, margen=0.36, anios_margen=3, tesis="Monetiza la IA (Firefly, GenStudio) y sostiene el margen en 36%.")],
                g_hist3=0.105),
    "CLX": fcf("CLX", "Clorox", 111.26, 13.479 * B, 7.196 * B, 1.043 * B, 5.184 * B, 0.184 * B, 0.58, 0.23, 0.20,
               [(27 * M, "Costos del ERP"), (84 * M, "Costos de la compra de GOJO")],
               "La mediana de 10 años mezcla FY16-20 (18-19%) con FY21-24 (4-14%). Margen GAAP sostenible ~15,5% (14-17%) con la "
               "amortización de GOJO. Ventas FY27 guiadas en ~7.630 M (incluye GOJO y el rebote del ERP); orgánico ~0-1%. Deuda neta "
               "~5 mil M (3,5x), sin recompras. Nuevo CEO desde ene-2027.",
               [S("Bajista", 0.30, 0.04, 0.02, margen=0.14, anios_margen=2, tesis="Marcas propias y costos de insumos: margen de 14%."),
                S("Base", 0.50, 0.06, 0.03, margen=0.155, anios_margen=3, tesis="Se cumple la guía FY27 y el margen se estabiliza en 15,5%."),
                S("Alcista", 0.20, 0.07, 0.03, margen=0.17, anios_margen=3, tesis="Sinergias de GOJO y eficiencia del ERP: margen de 17%.")],
               g_hist3=0.0),
    "VZ": fcf("VZ", "Verizon", 47.54, 197.034 * B, 139.387 * B, 29.13 * B, 166.4 * B, 4.678 * B, 0.27, 0.235, 0.90,
              [(4.191 * B - 1.39 * B, "Ítems especiales (4,2 mil M) menos ~1 pp de ventas que se repite casi todos los años")],
              "Margen GAAP sostenible ~23% (21,5-24,5%) tras los recortes de Schulman. Crecimiento orgánico ~0 (Frontier explica el "
              "crecimiento reportado). Capex de 16-16,5 mil M más espectro aunque las ventas no crezcan: tasa de inversión 90% para "
              "capturar esa inversión. Deuda neta ~161,7 mil M.",
              [S("Bajista", 0.25, -0.01, 0.005, margen=0.215, anios_margen=3, tesis="Guerra de precios en móvil y caída de ARPA: margen de 21,5%."),
               S("Base", 0.50, 0.01, 0.015, margen=0.23, anios_margen=3, tesis="Frontier y fixed wireless compensan el móvil: margen de 23%."),
               S("Alcista", 0.25, 0.02, 0.02, margen=0.245, anios_margen=3, tesis="Convergencia fibra-móvil y más recortes: margen de 24,5%.")],
              g_hist3=0.003),
})

for _t, _s in SPREADS.items():
    FICHAS[_t].spread = _s
