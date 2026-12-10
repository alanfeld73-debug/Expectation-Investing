"""Fichas v2 de óptica y redes para IA: CRDO, CIEN, AAOI, VIAV, VISN, LITE y COHR.

Fuentes: TradingView (10-dic-2026), SEC (10-Q/8-K/XBRL) y resultados/<ticker>/research_<TICKER>.md.
Escenarios y probabilidades: BORRADOR. Uso: python opticas.py [TICKER ...]
Salida: resultados/<ticker>/ y resultados/opticas/fichas.html.
"""
import copy
import json
import os
import sys

import cohr
import individual as I
from ficha import Escenario as S, Ficha

B, M = 1e9, 1e6
FECHA = "10-12-2026"
FICHAS, COMP, VIG = {}, {}, {}


def tray(*g):
    g = list(g)
    return (g + [g[-1]] * 10)[:10]


# ---------------- CRDO ----------------
_c = 1.335 / 1.8632   # FY26 / TTM: el año 1 de la investigación es FY27 sobre FY26
FICHAS["CRDO"] = Ficha(
    ticker="CRDO", nombre="Credo Technology Group", modelo="FCF", fecha_datos="2026-12-10",
    precio=89.62, acciones=200.0 * M, ventas=1.8632 * B, ebit=0.5795 * B, deuda=0.0, caja=0.8726 * B,
    beta=3.34, tasa=0.13, inv=0.30,
    notas=("TTM al 2T FY27 (31-oct-2026): ventas US$1.863 M, EBIT GAAP US$580 M (31%); 2T: +101% interanual, margen bruto 63,9%, EBIT "
           "26,7% con SBC de 18,9% de las ventas y ~US$32 M de castigos de inventario. Guía 3T US$645-655 M; FY27 > +85% (consenso "
           "US$2.520 M). Cliente A (prensa: xAI) 51% de las ventas. Sin deuda; caja US$873 M; ~200 M de acciones diluidas. Beta 3,34 "
           "acotada a 1,8. Impuesto 13% (mínimo global). El año 1 lleva las ventas TTM a las de FY27 de cada escenario."),
    escenarios=[
        S("Bajista", 0.30, 0, 0, margen=0.18, anios_margen=3, inv=0.35,
          trayectoria=tray(1.85 * _c - 1, 0.15, -0.05, 0.05, 0.06, 0.05, 0.04, 0.04, 0.03, 0.03),
          tesis="xAI recorta y los AEC se comoditizan (Marvell, Broadcom, chinos); la óptica diluye el margen: EBIT de 18%."),
        S("Base", 0.45, 0, 0, margen=0.30, anios_margen=3,
          trayectoria=tray(1.88 * _c - 1, 0.45, 0.25, 0.18, 0.14, 0.11, 0.09, 0.07, 0.06, 0.05),
          tesis="Consenso FY27-28 y diversificación de clientes; AEC estándar en racks de IA: margen EBIT de 30% con SBC alta."),
        S("Alcista", 0.25, 0, 0, margen=0.37, anios_margen=3, inv=0.25,
          trayectoria=tray(1.92 * _c - 1, 0.60, 0.35, 0.25, 0.18, 0.14, 0.11, 0.09, 0.07, 0.06),
          tesis="AEC y óptica de DustPhotonics ganan en scale-out y scale-up; la SBC baja como % de las ventas: EBIT de 37%."),
    ])
COMP["CRDO"] = ["Líder en cables eléctricos activos (AEC) para racks de IA; SerDes propio de bajo consumo.",
                "Competencia de Marvell, Broadcom, Astera y fabricantes chinos; la ventaja de diseño es de 1-2 generaciones.",
                "Concentración extrema: un cliente 51% y tres clientes ~75%."]
VIG["CRDO"] = ["Ventas del 3T vs guía de US$645-655 M y margen bruto GAAP 62-64%.", "Peso de xAI y nuevos clientes de 10%+.",
               "Rampa de óptica (DustPhotonics) y SBC como % de las ventas."]

# ---------------- CIEN ----------------
FICHAS["CIEN"] = Ficha(
    ticker="CIEN", nombre="Ciena Corporation", modelo="FCF", fecha_datos="2026-12-10",
    precio=236.53, acciones=145.0 * M, ventas=6.4665 * B, ebit=0.9635 * B, deuda=3.275 * B, caja=2.636 * B,
    beta=1.39, tasa=0.20, inv=0.30,
    notas=("FY26 (al 31-oct-2026, reportado el 10-dic): ventas US$6.467 M (+35,6%), EBIT GAAP 14,9% (4T 13,2% con cargo de inventario "
           "de 3,4 pp). Guía FY27 US$8.600 M ±200 (+33%) y margen operativo ajustado 27% (~22-23% GAAP). Margen EBIT GAAP FY21-25: "
           "13,7/6,1/8,2/4,1/4,1%. Deuda US$3.275 M (convertibles 0% 2031 a US$746,66, fuera del dinero: deuda) y caja US$2.636 M; "
           "~145 M de acciones diluidas; recompra nueva de US$5.000 M. Nube 53% de las ventas; dos clientes 42% en el 4T."),
    escenarios=[
        S("Bajista", 0.25, 0, 0, margen=0.12, anios_margen=3, inv=0.40,
          trayectoria=tray(0.25, 0.0, -0.08, 0.05, 0.05, 0.04, 0.04, 0.03, 0.03, 0.03),
          tesis="El ciclo de DCI de los hyperscalers se corta en 2028 y vuelve la competencia de Nokia/Infinera y Cisco/Acacia: EBIT 12%."),
        S("Base", 0.50, 0, 0, margen=0.19, anios_margen=3,
          trayectoria=tray(0.33, 0.22, 0.12, 0.07, 0.06, 0.05, 0.05, 0.04, 0.04, 0.03),
          tesis="Se cumple la guía FY27 y la óptica coherente para conectar data centers sigue: margen EBIT GAAP de 19%."),
        S("Alcista", 0.25, 0, 0, margen=0.23, anios_margen=3, inv=0.25,
          trayectoria=tray(0.35, 0.28, 0.18, 0.12, 0.09, 0.07, 0.06, 0.05, 0.05, 0.04),
          tesis="Pluggables 1.6T y óptica dentro del data center suman otro motor: EBIT de 23% (el ajustado de 27%)."),
    ])
COMP["CIEN"] = ["Líder occidental en óptica coherente (WaveLogic) para redes de larga distancia y entre data centers.",
                "Huawei fuera de EE.UU.; Nokia (con Infinera) y Cisco/Acacia como competidores principales.",
                "Historia de márgenes GAAP de 4-14%: la mejora actual es cíclica hasta que se pruebe lo contrario."]
VIG["CIEN"] = ["1T FY27 vs guía de US$1.850 M; margen bruto sin cargos de inventario.", "Pedidos de la nube y backlog.",
               "Uso de la recompra de US$5.000 M y dilución de los convertibles."]

# ---------------- AAOI ----------------
FICHAS["AAOI"] = Ficha(
    ticker="AAOI", nombre="Applied Optoelectronics", modelo="FCF", fecha_datos="2026-12-10",
    precio=35.75, acciones=92.1 * M, ventas=1.015 * B, ebit=0.010 * B, deuda=0.273 * B, caja=0.5195 * B,
    beta=4.11, tasa=0.18, inv=0.55,
    notas=("Ventas año 0 = 2026E (US$1.015 M; guía 4T US$385-420 M) porque crecen ~40% por trimestre; TTM al 3T US$747 M con EBIT "
           "GAAP de −US$51 M. EBIT año 0 ~1% (3T −0,5% GAAP). Capex de 3T US$367 M + US$117 M de anticipos: FCF de −US$370 M. Deuda "
           "US$273 M (convertibles 2030 a US$43,31, préstamos y aceptaciones; sin el term loan nuevo de US$170 M) y caja US$520 M "
           "después de pagar US$102 M por edificios. Acciones 90,8 M + 1,3 M del warrant de Amazon ejercible; ATM abierta de US$550 M "
           "(~+17% de acciones a US$36). Margen EBIT GAAP 2021-25 entre −12% y −28%. Beta 4,1 acotada a 1,8."),
    escenarios=[
        S("Bajista", 0.35, 0, 0, margen=0.03, anios_margen=3, inv=0.70,
          trayectoria=tray(0.40, 0.0, -0.15, -0.05, 0.03),
          tesis="La capacidad llega tarde, los precios de 1.6T caen y los chinos ganan: margen EBIT de 3%."),
        S("Base", 0.45, 0, 0, margen=0.10, anios_margen=3,
          trayectoria=tray(0.85, 0.30, 0.12, 0.06, 0.04, 0.03),
          tesis="Consenso 2027 (~US$1.900 M) con el contrato de 1.6T y CATV; margen EBIT de 10%, el máximo de su historia."),
        S("Alcista", 0.20, 0, 0, margen=0.16, anios_margen=3, inv=0.45,
          trayectoria=tray(1.30, 0.45, 0.20, 0.12, 0.08, 0.06, 0.05, 0.04, 0.04, 0.03),
          tesis="Proveedor estadounidense preferido por los hyperscalers (fábricas en Texas): margen EBIT de 16%."),
    ])
COMP["AAOI"] = ["Transceptores para data centers y CATV con fabricación propia en EE.UU., Taiwán y China.",
                "Commodity con competidores más grandes y baratos (Innolight, Eoptolink); diez clientes son el 99% de las ventas.",
                "Intensiva en capital: crece con ATMs y deuda."]
VIG["AAOI"] = ["4T vs guía de US$385-420 M y disponibilidad de DSP para 1.6T.", "Capacidad mensual (meta > 500 mil unidades a fin de 2026).",
               "Uso de la ATM de US$550 M y cobranza de Digicomm (US$235 M)."]

# ---------------- VIAV ----------------
FICHAS["VIAV"] = Ficha(
    ticker="VIAV", nombre="Viavi Solutions", modelo="FCF", fecha_datos="2026-12-10",
    precio=31.84, acciones=276.0 * M, ventas=1.6885 * B, ebit=0.228 * B, deuda=0.493 * B, caja=0.535 * B,
    beta=1.30, tasa=0.16, inv=0.15,
    notas=("TTM al 1T FY27 (3-oct-2026): ventas US$1.689 M, EBIT GAAP limpio ~US$228 M (13,5%; sin reintegro de aranceles y con "
           "earn-outs). 1T: +57% (~+39% orgánico), margen bruto 61%, EBIT limpio 17,9%. Guía 2T US$505-515 M; consenso FY27 "
           "US$2.041 M. Margen EBIT GAAP FY21-26 entre 2% y 14%. Spirent HSE/CE (US$399 M) aporta ~11% de las ventas. Deuda: bonos "
           "2029 US$400 M + earn-outs US$93 M; los convertibles (US$250 M a US$13,79) están en el dinero: se cuentan como ~10 M de "
           "acciones (266 + 10 = 276 M). Caja US$535 M; recompra de US$500 M."),
    escenarios=[
        S("Bajista", 0.25, 0, 0, margen=0.11, anios_margen=3, inv=0.20,
          trayectoria=tray(0.08, -0.05, 0.0, 0.03, 0.03, 0.03, 0.03, 0.03, 0.03, 0.02),
          tesis="Se frena el gasto en pruebas de óptica para IA y vuelve el ciclo débil de telecom: EBIT de 11%."),
        S("Base", 0.50, 0, 0, margen=0.18, anios_margen=3,
          trayectoria=tray(0.20, 0.12, 0.07, 0.06, 0.05, 0.05, 0.04, 0.04, 0.03, 0.03),
          tesis="Consenso FY27 (~US$2.000 M) y crecimiento con las pruebas de 1.6T/3.2T y defensa: EBIT de 18%."),
        S("Alcista", 0.25, 0, 0, margen=0.22, anios_margen=3, inv=0.12,
          trayectoria=tray(0.25, 0.18, 0.12, 0.09, 0.07, 0.06, 0.05, 0.05, 0.04, 0.04),
          tesis="Pruebas de producción de óptica en volumen y recuperación de telecom: EBIT de 22%."),
    ])
COMP["VIAV"] = ["Equipos de prueba de redes y de óptica (laboratorio y producción); filtros ópticos (OSP) con posición fuerte.",
                "Competidores: Keysight, EXFO, Anritsu. Ciclo atado al gasto de telecom y de los fabricantes de óptica.",
                "Márgenes GAAP históricos de 2-14%."]
VIG["VIAV"] = ["2T FY27 vs guía de US$505-515 M.", "Crecimiento orgánico sin Spirent y margen bruto.", "Recompra de US$500 M."]

# ---------------- VISN ----------------
FICHAS["VISN"] = Ficha(
    ticker="VISN", nombre="Vistance Networks (ex CommScope)", modelo="FCF", fecha_datos="2026-12-10",
    precio=4.065, acciones=205.0 * M, ventas=1.285 * B, ebit=0.055 * B, deuda=0.0, caja=0.385 * B,
    beta=2.17, tasa=0.23, inv=0.25,
    notas=("Solo queda Aurora Networks (CMTS, amplificadores DOCSIS 4.0 y PON) tras vender CCS a Amphenol y RUCKUS a Belden. Ventas TTM "
           "de Aurora US$1.285 M; EBIT GAAP ~4,3% (guía 2026: US$40-52 M; 3T limpio 6,2% sin ingresos de TSA). Sin deuda. Caja "
           "ajustada ~US$385 M: US$683 M al 30-sep menos la distribución de US$1,50 y recompras de octubre, más el reembolso fiscal "
           "esperado de US$160 M y menos dividendos equivalentes. ~205 M de acciones después de las recompras. Comcast 61% de las "
           "ventas; el CEO se va el 1-feb-2027. Beta 2,17 acotada a 1,8."),
    escenarios=[
        S("Bajista", 0.30, 0, 0, margen=0.04, anios_margen=2, inv=0.25,
          trayectoria=tray(0.0, -0.08, -0.08, -0.06, -0.05, -0.03, -0.02, 0, 0, 0),
          tesis="Comcast termina el ciclo de DOCSIS 4.0 y el cable pierde frente a la fibra: ventas en baja y EBIT de 4%."),
        S("Base", 0.50, 0, 0, margen=0.09, anios_margen=3,
          trayectoria=tray(0.12, 0.05, 0.0, -0.03, -0.03, 0.0, 0.02, 0.02, 0.02, 0.02),
          tesis="Rampa de DOCSIS 4.0 con Comcast y Charter en 2027-28 y después madurez: EBIT de 9%."),
        S("Alcista", 0.20, 0, 0, margen=0.13, anios_margen=3, inv=0.20,
          trayectoria=tray(0.18, 0.10, 0.05, 0.02, 0.0, 0.02, 0.03, 0.03, 0.03, 0.03),
          tesis="Gana PON y nuevos operadores; la caja se usa bien: EBIT de 13%."),
    ])
COMP["VISN"] = ["Uno de dos proveedores grandes de equipos de acceso para cable (con Harmonic/Vecima).", "Concentración extrema en Comcast.",
                "Mercado maduro: el cable pierde suscriptores frente a la fibra."]
VIG["VISN"] = ["Uso de la caja (adquisiciones o más distribuciones) y nuevo CEO.", "Pedidos de Comcast y Charter.",
               "Cobro del reembolso fiscal de US$160 M en 2027."]

# ---------------- LITE ----------------
_l = 3.014 / 3.7428   # FY26 / TTM: el año 1 de la investigación es FY27 sobre FY26
FICHAS["LITE"] = Ficha(
    ticker="LITE", nombre="Lumentum Holdings", modelo="FCF", fecha_datos="2026-12-10",
    precio=575.90, acciones=100.4 * M, ventas=3.7428 * B, ebit=(0.8779 + 0.0894) * B, deuda=1.430 * B, caja=1.980 * B,
    beta=1.76, tasa=0.18, inv=0.35,
    notas=("FUSIÓN PENDIENTE: el 2-nov-2026 Marvell acordó comprarla con 4,5 acciones de MRVL por acción (cierre esperado en el 1S 2028, "
           "falta China; ruptura US$5.800 M a cargo de Marvell). Esta ficha es el valor sola. TTM al 1T FY27: ventas US$3.743 M, EBIT "
           "GAAP US$878 M + US$89 M de SBC de una sola vez (premios de un ejecutivo que se retira) = US$967 M (25,8%). La pérdida neta "
           "TTM de −US$6.579 M es contable (extinción de convertibles canjeados) y no toca el EBIT. Guía 2T US$1.575-1.625 M; consenso "
           "FY27 US$6.629 M; plan de la gerencia en el S-4: US$14.000 M en FY28. Caja US$1.980 M, deuda US$1.430 M (convertibles con "
           "pago de capital en efectivo); ~100,4 M de acciones diluidas. Margen EBIT GAAP FY22-26: 17,7/−6,5/−31,9/−10,9/17,4%."),
    escenarios=[
        S("Bajista", 0.30, 0, 0, margen=0.18, anios_margen=3, inv=0.50,
          trayectoria=tray(1.70 * _l - 1, 0.05, -0.15, 0.05, 0.05, 0.05, 0.04, 0.04, 0.03, 0.03),
          tesis="La capacidad de EML se duplica, los precios caen en 2028 y vuelve el ciclo: margen EBIT de 18%."),
        S("Base", 0.50, 0, 0, margen=0.32, anios_margen=3,
          trayectoria=tray(2.00 * _l - 1, 0.45, 0.25, 0.15, 0.10, 0.08, 0.07, 0.06, 0.05, 0.04),
          tesis="Consenso FY27 y láseres para 1.6T, OCS y CPO sostienen el crecimiento: margen EBIT GAAP de 32%."),
        S("Alcista", 0.20, 0, 0, margen=0.42, anios_margen=3, inv=0.28,
          trayectoria=tray(2.20 * _l - 1, 0.70, 0.35, 0.20, 0.18, 0.16, 0.14, 0.13, 0.11, 0.09),
          tesis="Se acerca al plan de la gerencia del S-4 (US$14.000 M en FY28) con oligopolio de EML: margen de 42%."),
    ])
COMP["LITE"] = ["Lumentum, Broadcom y Mitsubishi tienen ~72% de los láseres EML; InP propio; OCS y CPO como nuevos motores.",
                "Un cliente 37% y otro 11% de las ventas. Historia muy cíclica (márgenes GAAP de −32% a +18% en 5 años).",
                "La fusión con Marvell convierte la acción en un canje: su precio sigue a MRVL."]
VIG["LITE"] = ["Aprobaciones de la fusión (China) y precio de MRVL.", "2T FY27 vs guía de US$1.575-1.625 M.", "Capacidad de InP y precios de EML."]

# ---------------- COHR (actualiza la ficha del 1-dic) ----------------
FICHAS["COHR"] = copy.deepcopy(cohr.FICHA)
FICHAS["COHR"].precio, FICHAS["COHR"].fecha_datos = 244.78, "2026-12-10"
FICHAS["COHR"].notas += (" Actualización 10-dic: precio US$244,78 (−9,4% desde el 1-dic por la venta del hardware para IA; sin "
                         "noticias propias); renunció la CAO. Consenso sin cambios.")
COMP["COHR"], VIG["COHR"] = cohr.COMP["COHR"], cohr.VIG["COHR"]

# ---------------- MU ----------------
FICHAS["MU"] = Ficha(
    ticker="MU", nombre="Micron Technology", modelo="FCF", fecha_datos="2026-12-10",
    precio=741.12, acciones=1150.0 * M, ventas=133.188 * B, ebit=(99.340 + 0.500) * B, deuda=(5.179 + 12.895) * B,
    caja=73.453 * B, beta=2.46, tasa=0.17, inv=0.60,
    notas=("FY26 (al 3-sep-2026): ventas US$133.188 M (+256%; DRAM 76%, NAND 24%), EBIT GAAP US$99.340 M + US$500 M de cargo por "
           "patentes = US$99.840 M (75%). 4T: ventas US$54.229 M y EBIT 80,7%. Guía 1T FY27 US$61.500 M ±1.500 (EBIT ~82%; reporta el "
           "17-dic); consenso FY27 ~US$277.000 M y FY28 ~US$315.000 M. Margen EBIT GAAP FY17-25: 29/49/32/14/23/32/−37/5/26%; promedio "
           "ponderado de ciclo ~21%. Caídas de ventas de pico a valle de −24%, −29% y −49%. Capex/ventas ~37% en el ciclo (D&A 24%). "
           "Deuda US$5.179 M + US$12.895 M de depósitos de clientes reembolsables en 2029-31 (tratados como deuda); caja US$73.453 M. "
           "HBM ~18-21% del mercado (SK Hynix 50-62%). Beta 2,46 acotada a 1,8. Ojo: en los años de caída el modelo libera inversión "
           "(tasa x ΔVentas negativa), lo que favorece algo a los escenarios con caídas fuertes."),
    escenarios=[
        S("Bajista", 0.35, 0, 0, margen=0.20, anios_margen=3, inv=0.80,
          trayectoria=tray(0.95, -0.20, -0.40, -0.10, 0.10, 0.08, 0.06, 0.05, 0.04, 0.04),
          tesis="FY27 es el pico: la capacidad nueva de los tres fabricantes llega en 2028 y los precios caen como en FY23: margen de ciclo de 20%."),
        S("Base", 0.45, 0, 0, margen=0.35, anios_margen=4,
          trayectoria=tray(1.05, 0.05, -0.30, -0.15, 0.08, 0.06, 0.06, 0.05, 0.05, 0.04),
          tesis="Consenso FY27, meseta en FY28 y corrección cíclica; HBM y contratos largos suben el margen de ciclo a 35%."),
        S("Alcista", 0.20, 0, 0, margen=0.48, anios_margen=4, inv=0.45,
          trayectoria=tray(1.10, 0.18, 0.05, -0.10, 0.08, 0.08, 0.07, 0.06, 0.06, 0.05),
          tesis="La IA convierte la memoria en un negocio menos cíclico (HBM a contrato, oligopolio de tres): margen de 48%."),
    ])
COMP["MU"] = ["Oligopolio de tres (Samsung, SK Hynix, Micron) en DRAM; en HBM es tercera o segunda con ~20%.",
              "Commodity con ciclos violentos: el margen EBIT GAAP pasó de −37% (FY23) a 75% (FY26).",
              "Capex enorme (~US$50.000 M en FY27); la capacidad nueva llega a fines de 2028."]
VIG["MU"] = ["1T FY27 (17-dic) vs guía de US$61.500 M y margen bruto de ~86%.", "Precios de contrato de DRAM/NAND (TrendForce) y HBM4 2027.",
             "Capex FY27 y anuncios de capacidad de Samsung y SK Hynix."]

EXTRA = {"LITE": """<section class="panel"><h3>La fusión con Marvell manda</h3>
<p>Mientras la fusión siga, LITE vale 4,5 acciones de MRVL: con MRVL a US$151,09 son US$680 por acción, ~18% más que el precio
(US$575,90). Ese descuento paga el riesgo de que China no apruebe y el tiempo hasta el 1S 2028. Si la fusión se cae, vuelve el valor
de esta ficha (más la indemnización de US$3.200-5.800 M de Marvell, ~US$32-58 por acción). Para decidir hay que valuar MRVL.</p></section>"""}


def main(tickers):
    out = {}
    for t in tickers:
        print("==", t)
        f = FICHAS[t]
        out[t] = I.publicar(f, f"{f.nombre} v2", "Ficha del método completo (versión 2) de una compañía de óptica y redes para IA.",
                            COMP[t], VIG[t], fecha=FECHA, extra_html=EXTRA.get(t, ""))
    pagina()
    return out


def pagina():
    """Página conjunta resultados/opticas/fichas.html: resumen y las ocho fichas."""
    import piloto as P
    from pit import ROOT
    filas, cuerpos, estilo = "", "", None
    for t in FICHAS:
        d = os.path.join(ROOT, "resultados", t.lower())
        j = json.load(open(os.path.join(d, f"{t.lower()}.json")))
        h = open(os.path.join(d, f"{t.lower()}.html")).read()
        estilo = estilo or h.split("<style>")[1].split("</style>")[0]
        cuerpo = h.split("</header>", 1)[1].rsplit("</div>", 1)[0]
        cuerpos += f'<h2 id="{t.lower()}" style="margin:36px 0 8px">{FICHAS[t].nombre} ({t})</h2>' + cuerpo
        f, v2 = FICHAS[t], j["v2"]
        esc = " · ".join(f"{e['nombre']} {P.pct(e['upside'])}" for e in v2["escenarios"])
        cls = "pos" if v2["upside"] >= 0 else "neg"
        filas += (f"<tr><td><b><a href='#{t.lower()}'>{t}</a></b></td><td>{f.nombre}</td><td class='r num'>{P.num(f.precio)}</td>"
                  f"<td class='r num'>{P.num(v2['valor'])}</td><td class='r num'><span class='{cls}'>{P.pct(v2['upside'])}</span></td>"
                  f"<td><b>{v2['veredicto']}</b></td><td>{esc}</td></tr>")
    html = f"""<title>Fichas de óptica para IA</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap">
<style>{estilo}</style>
<div class="wrap">
  <header>
    <div class="eyebrow">Expectations Investing · versión 2 · {FECHA} · montos en USD</div>
    <h1>Óptica, redes y memoria para IA: CRDO, CIEN, AAOI, VIAV, VISN, LITE, COHR y MU</h1>
    <p class="lede">Método completo con escenarios, probabilidades y margen de seguridad de 20%. EBIT GAAP con la SBC como gasto; ninguna
      tiene ROIC de 20% sostenido en la SEC, así que la ventaja dura 10 años por regla (15 en el escenario alcista).</p>
  </header>
  <section class="panel"><h3>Resumen</h3>
    <div class="scroll"><table><thead><tr><th>Ticker</th><th>Compañía</th><th class="r">Precio</th><th class="r">Valor esperado</th>
      <th class="r">Upside</th><th>Veredicto</th><th>Escenarios (upside)</th></tr></thead><tbody>{filas}</tbody></table></div>
    <p class="note">Datos de TradingView y la SEC al 10-dic-2026. Escenarios en borrador. Betas acotadas a 1,8 por convención (CRDO 3,3,
      AAOI 4,1, VISN 2,2, COHR 2,2). LITE tiene una fusión pendiente con Marvell (ver su ficha). Investigaciones completas en
      resultados/&lt;ticker&gt;/research_&lt;TICKER&gt;.md.</p></section>
  {cuerpos}
</div>
"""
    os.makedirs(os.path.join(ROOT, "resultados", "opticas"), exist_ok=True)
    open(os.path.join(ROOT, "resultados", "opticas", "fichas.html"), "w").write(html)


if __name__ == "__main__":
    main(sys.argv[1:] or list(FICHAS))
