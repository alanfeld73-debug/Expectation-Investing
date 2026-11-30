"""Configuración del piloto (2026-11-30): normalización y escenarios de las 5 compañías sorteadas.

Fuentes: TradingView (precio, market cap, deuda, caja, beta, ventas TTM; 30-nov-2026), SEC XBRL (EBIT GAAP e
historia), y la investigación de resultados/piloto/research_*.md. Los escenarios y las probabilidades son un
BORRADOR para que el analista los revise: se editan acá o en el Excel.
Montos en USD.
"""
from ficha import Escenario, Ficha

B = 1e9
M = 1e6
FECHA = "2026-11-30"

FICHAS = {
    "LYB": Ficha(
        ticker="LYB", nombre="LyondellBasell", modelo="FCF", precio=57.77, acciones=18.67 * B / 57.77,
        ventas=31.964 * B, ebit=2.761 * B, deuda=13.57 * B, caja=3.23 * B, beta=0.33, tasa=0.21, inv=0.50,
        g_hist3=-0.158, fecha_datos=FECHA,
        ajustes=[(89 * M, "Deterioros de activos 9M26 (identified items)"),
                 (60 * M, "Costos de cierre del JV europeo de PO y del Cash Improvement Plan (estimado)")],
        notas=("El TTM está inflado por el corte de oferta de Medio Oriente desde marzo de 2026: el margen normalizado "
               "(~9,5%) está por encima del ciclo medio estimado (9%, rango 7-11%). 2025 fue el valle (3,5%). "
               "Tasa impositiva 21% (la histórica de 17% incluye años con pérdidas). Tasa de inversión 50%: capex de "
               "mantenimiento ≈ D&A; crecer exige capacidad nueva, intensiva en capital."),
        escenarios=[
            Escenario("Bajista", 0.30, g1=-0.08, g10=0.02, margen=0.055, anios_margen=2,
                      tesis="Vuelve la oferta de Medio Oriente y llega la ola china de PE en 2027: precios y márgenes "
                            "caen hacia el valle; la mejora de costos no alcanza."),
            Escenario("Base", 0.45, g1=-0.03, g10=0.025, margen=0.09, anios_margen=3,
                      tesis="Los precios se normalizan y el margen converge al ciclo medio (9%); el Value Enhancement "
                            "Program compensa parte de la presión china."),
            Escenario("Alcista", 0.25, g1=0.02, g10=0.03, margen=0.11, anios_margen=3,
                      tesis="El corte de oferta dura más, Europa cierra capacidad y se cumplen los USD 1.500 M de EBITDA "
                            "recurrente: margen de 11%, parte alta del ciclo medio."),
        ]),
    "T": Ficha(
        ticker="T", nombre="AT&T", modelo="FCF", precio=23.21, acciones=156.35 * B / 23.21,
        ventas=128.85 * B, ebit=23.6 * B, deuda=149.8 * B + 11.16 * B, caja=11.16 * B, beta=0.29, tasa=0.24, inv=0.80,
        g_hist3=0.013, fecha_datos=FECHA,
        ajustes=[(2.6 * B, "Deterioro de México (3T26)"),
                 (0.6 * B, "Baja de activos de espectro (2T26) y otros no recurrentes; las indemnizaciones (~0,9 mil M) "
                           "quedan como costo porque se repiten todos los años")],
        notas=("EBIT normalizado ~26,8 mil M (20,8%), cerca del ajustado de la compañía. Deuda neta de 149,8 mil M después "
               "de EchoStar y Lumen (3,1x EBITDA). Tasa de inversión 80%: capex de 22-23 mil M contra D&A de ~21 mil M "
               "para crecer 1-2% por año. TradingView usa un EBIT TTM de 27,9 mil M (más cerca del ajustado)."),
        escenarios=[
            Escenario("Bajista", 0.25, g1=0.0, g10=0.01, margen=0.185, anios_margen=3,
                      tesis="Guerra de precios en móvil y banda ancha (Verizon, T-Mobile, cable convergente), el legacy cae "
                            "más rápido y la fibra no compensa: margen baja a 18,5%."),
            Escenario("Base", 0.50, g1=0.02, g10=0.02, margen=0.21, anios_margen=3,
                      tesis="Se cumple la guía: EBITDA +3-5% por año, ahorro por el apagado del cobre, penetración de "
                            "fibra en alza. Margen estable en ~21%."),
            Escenario("Alcista", 0.25, g1=0.03, g10=0.025, margen=0.23, anios_margen=4, inv=0.60,
                      tesis="Fibra a 40-50% de penetración y convergencia móvil-fibra; el capex baja a 22 mil M y el "
                            "margen sube a 23% con el fin del cobre."),
        ]),
    "HPQ": Ficha(
        ticker="HPQ", nombre="HP Inc.", modelo="FCF", precio=32.15, acciones=28.99 * B / 32.15,
        ventas=60.53 * B, ebit=3.107 * B, deuda=9.28 * B, caja=4.39 * B, beta=1.18, tasa=0.15, inv=0.10,
        g_hist3=-0.042, fecha_datos=FECHA,
        ajustes=[(611 * M - 250 * M, "Reestructuración FY26 (611 M) menos 250 M por año tratados como recurrentes"),
                 (-300 * M, "Reembolsos de aranceles IEEPA en costo de ventas (no recurrente)"),
                 (78 * M, "Litigios")],
        notas=("Ejercicio FY26 (cerrado en octubre, reportado el 24-nov-2026). EBIT normalizado ~3,25 mil M (5,4%), con "
               "amortización y SBC como gasto. Tasa impositiva 15% (histórica 12-14%). Tasa de inversión 10%: capex ≈ D&A "
               "y capital de trabajo negativo (días de pago de 155). Nueva CEO desde el 4-ene-2027."),
        escenarios=[
            Escenario("Bajista", 0.30, g1=-0.05, g10=0.0, margen=0.04, anios_margen=2,
                      tesis="Sigue la pérdida de participación en PCs (−31% en unidades), la memoria cara comprime el margen "
                            "y los suministros de impresión caen más rápido."),
            Escenario("Base", 0.45, g1=-0.02, g10=0.01, margen=0.055, anios_margen=3,
                      tesis="Unidades en baja compensadas por precio; el plan de ahorro de USD 1.000 M neutraliza la caída de "
                            "impresión. Margen ~5,5%, en línea con la última década."),
            Escenario("Alcista", 0.25, g1=0.02, g10=0.015, margen=0.068, anios_margen=3,
                      tesis="Renovación de PCs con IA, normaliza la memoria y llega buena parte del ahorro: margen vuelve "
                            "a 6,8% (máximos de 2021-2022)."),
        ]),
    "LUV": Ficha(
        ticker="LUV", nombre="Southwest Airlines", modelo="FCF", precio=47.21, acciones=23.11 * B / 47.21,
        ventas=31.545 * B, ebit=1.385 * B, deuda=6.87 * B, caja=3.62 * B, beta=1.23, tasa=0.23, inv=0.80,
        g_hist3=0.056, fecha_datos=FECHA,
        ajustes=[(285 * M, "Reversión de breakage (2T26), no recurrente"),
                 (-272 * M, "Ganancias por venta de activos 9M26"),
                 (-118 * M, "Ganancia por sale-leaseback (3T26)")],
        notas=("EBIT normalizado ~1,28 mil M (4,1%). El combustible sin coberturas (Irán/Ormuz) deprime el margen actual; "
               "cada USD 0,10 por galón mueve ~USD 210-220 M de EBIT. Margen 2014-2019: 12-21%; 2022-2025: 1-4%. El costo "
               "laboral subió de 37% a 44-46% de las ventas (estructural). Tasa de inversión 80%: capex de flota alto."),
        escenarios=[
            Escenario("Bajista", 0.35, g1=0.04, g10=0.02, margen=0.04, anios_margen=3,
                      tesis="El combustible sigue caro, los costos laborales siguen altos y las iniciativas (asientos "
                            "asignados, equipaje) rinden menos de lo prometido: margen se queda en ~4%."),
            Escenario("Base", 0.45, g1=0.06, g10=0.03, margen=0.08, anios_margen=3,
                      tesis="Las iniciativas aportan ~USD 1.500 M de run-rate en 2027 y el combustible se normaliza: margen "
                            "de 8%, la mitad del nivel pre-pandemia."),
            Escenario("Alcista", 0.20, g1=0.08, g10=0.03, margen=0.11, anios_margen=3,
                      tesis="Se cumple el plan de transformación (meta de ~USD 4.000 M de EBIT incremental) y entra el MAX 7: "
                            "margen de 11%."),
        ]),
    "ACGL": Ficha(
        ticker="ACGL", nombre="Arch Capital Group", modelo="EQUITY", precio=110.33, acciones=35.92 * B / 110.33,
        ventas=0.0, ebit=0.0, deuda=4.29 * B, caja=0.0, beta=0.20, tasa=0.15, inv=0.0, utilidad=4.38 * B, roe=0.15,
        fecha_datos=FECHA,
        ajustes=[(-0.68 * B, "Normalización a ~3,7 mil M: pérdidas catastróficas por debajo del promedio (4,8% de las "
                             "primas vs 7,3% en 2024), liberación de reservas de 662 M que viene bajando, ganancias de "
                             "inversiones; se suman los 735 M de fondos por participación que son recurrentes")],
        notas=("Modelo de equity: utilidad normalizada que crece y ROE sobre el capital incremental. ROE operativo de "
               "16-17%, BVPS de 67,90 (P/B 1,62x). El precio equivale a una utilidad perpetua de ~3,2 mil M (escenario "
               "conservador). El ciclo de reaseguro se ablanda: property cat −12-16% en 2026, más bajas en 2027."),
        escenarios=[
            Escenario("Bajista", 0.30, g1=-0.12, g10=0.03, roe=0.12,
                      tesis="El mercado blando se profundiza (property cat y reaseguro), se agotan las liberaciones de "
                            "reservas y el hipotecario se normaliza: utilidad cae a ~3,2 mil M y el ROE a 12%."),
            Escenario("Base", 0.45, g1=-0.04, g10=0.04, roe=0.15,
                      tesis="Ablandamiento moderado compensado por casualty (+6%) y recompras: utilidad normal de ~3,7 mil M "
                            "que cae algo en 2027 y luego crece con las primas."),
            Escenario("Alcista", 0.25, g1=0.03, g10=0.045, roe=0.18,
                      tesis="La disciplina de suscripción sostiene un combined ratio de ~82% en el ciclo blando y las "
                            "tasas altas sostienen el ingreso por inversiones: ROE de 18%."),
        ]),
}

ORDEN = ["ACGL", "LYB", "T", "LUV", "HPQ"]
