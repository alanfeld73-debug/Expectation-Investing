"""Dell Technologies (DELL) con el método de la versión 2: ficha, página resultados/dell/dell.html y Excel.

Investigación en tres frentes (15-dic-2026): resultados/dell/research_DELL_numeros.md, _competencia.md y _escenarios.md.
Escenarios y probabilidades: BORRADOR revisado. Uso: python dell.py
"""
import copy

import contextlib
import io

import individual as I
import rates
import v2_datos as V
from ficha import Escenario as S, Ficha, calcular_v2, co_escenario, construir_co

M = 1e6

FICHA = Ficha(
    ticker="DELL", nombre="Dell Technologies", modelo="FCF", fecha_datos="2026-12-15",
    precio=300.48, acciones=623.5 * M, ventas=179129 * M, ebit=19575 * M, deuda=37700 * M, caja=(13730 - 180 + 2700) * M,
    beta=1.51, tasa=0.19, inv=0.10,
    notas=("Año fiscal a fines de enero. Ventas TTM al 3T FY27 US$179,1 mil M; 3T +103% (ISG US$42,0 mil M con margen de 17%: IA "
           "US$22,0 mil M, tradicionales US$15,0 mil M +235% por precio de memoria, almacenamiento US$4,9 mil M; CSG US$12,9 mil M al "
           "5,5%). EBIT GAAP TTM US$19,6 mil M (10,9%; 13,5% en el 3T): margen de pico, por encima del rango de ISG de FY17-26 (10-13%). "
           "Margen normal ~7% (6,2-7,6% en FY19-26 sin la amortización de EMC; la mediana de 4,4% de la SEC está deprimida por ella). "
           "Backlog de IA US$132,3 mil M; ~70% de la IA en CoreWeave, xAI e IREN (estimación de Evercore). Inventario US$29,4 mil M "
           "(US$10,4 mil M en enero) y riesgo de memoria a la baja desde 2028. Deuda US$37,7 mil M (sin arrendamientos) incluye US$21,2 mil "
           "M del brazo financiero (DFS): su interés va debajo del EBIT y su ingreso está en las ventas, así que dejarla es coherente; "
           "separar bien DFS movería ~US$10-15 por acción. Caja sin la restringida más inversiones estratégicas (US$2,7 mil M). "
           "623,5 M de acciones A+B+C al 1-dic (TradingView cuenta solo la Clase C). En los años de caída el capital de trabajo no "
           "libera caja (FY23-24: proveedores restaron caja con ventas planas o en baja): se anula la liberación de la tasa de inversión. Michael Dell y Silver Lake ~92% del voto."),
    escenarios=[
        S("Bajista", 0.25, 0, 0, margen=0.045, anios_margen=3, inv=0.15,
          trayectoria=[0.15, -0.10, -0.25, -0.15, 0.00, 0.02, 0.02, 0.02, 0.02, 0.02],
          tesis="Los neoclouds pierden financiamiento, los hiperescaladores recortan en 2028 y la memoria baja: margen de 4,5%."),
        S("Base", 0.45, 0, 0, margen=0.075, anios_margen=4, inv=0.10,
          trayectoria=[0.32, 0.08, 0.03, -0.12, -0.08, 0.03, 0.03, 0.03, 0.03, 0.03],
          tesis="Consenso FY28, pico en 2029 y normalización de −19% (como Cisco 2001-02); IA a un dígito medio: margen de 7,5%."),
        S("Alcista", 0.20, 0, 0, margen=0.09, anios_margen=5, inv=0.05,
          trayectoria=[0.38, 0.15, 0.08, 0.00, -0.03, 0.04, 0.04, 0.04, 0.03, 0.03],
          tesis="La IA empresarial y soberana on-premise toma el relevo de los hiperescaladores: margen de 9%."),
        S("Pico temprano", 0.10, 0, 0, margen=0.055, anios_margen=3, inv=0.12,
          trayectoria=[0.20, -0.15, -0.10, -0.05, 0.02, 0.02, 0.02, 0.02, 0.02, 0.02],
          tesis="El ciclo llega al pico en 2027: se cancela parte del backlog y la memoria corrige antes: margen de 5,5%."),
    ])
COMP = ["Número uno en servidores (14% según IDC) y número dos-tres en PCs; ventaja de escala, cadena de suministro y financiamiento (DFS).",
        "En la IA el valor lo capturan NVIDIA y la memoria: el que arma los racks gana 5-13% de margen bruto (Quanta 4,75%, SMCI 12,8%).",
        "Sin poder de precio: el ROIC alto (~25% estructural) viene de capital de trabajo negativo, no de márgenes."]
VIG = ["Margen de ISG del 4T FY27 y guía de FY28 (fines de feb-2027): <12% confirma la normalización.",
       "Pedidos contra entregas de IA, cancelaciones de neoclouds y cuentas por cobrar de DFS (calificación baja de 1,8 a 4,5 mil M).",
       "Precios de contrato de DRAM y NAND, inventario y unidades contra precio en servidores tradicionales.",
       "Capex de los hiperescaladores 2027-28 y si NVIDIA extiende el alquiler de sistemas a soberanos y empresas."]


def sin_liberacion(f, rf):
    """Anula la caja que la tasa de inversión 'libera' en los años de ventas en baja (se resta como extra)."""
    base = construir_co(f, rf)
    for e in f.escenarios:
        c = co_escenario(base, e)
        pv, s_prev = 0.0, f.ventas
        for t, g in enumerate(c.fade_path(10), 1):
            s = s_prev * (1 + g)
            if s < s_prev:
                pv += c.inv * (s_prev - s) / (1 + c.wacc) ** t
            s_prev = s
        e.extra = -pv / f.acciones


def cap_k():
    with contextlib.redirect_stdout(io.StringIO()):
        m = V.metricas("DELL", FICHA.tasa) or {}
    return V.cap_regla(m)[0], m.get("k_rd", 0), m.get("k_sga", 0)


def demora(rf):
    cap, krd, ksga = cap_k()
    out = []
    for anios in (0, 1, 2):
        g = copy.deepcopy(FICHA)
        b = g.escenarios[1]
        b.trayectoria = ([0.0] * anios + b.trayectoria)[:10]
        sin_liberacion(g, rf)
        r = calcular_v2(g, rf, cap, krd, ksga)["v2"]
        out.append((anios, r["escenarios"][1]["valor"], r["valor_esperado"]))
    return out


def main():
    rf = rates.rf10()[0]
    sin_liberacion(FICHA, rf)
    filas = "".join(f"<tr><td>{a} año{'s' if a != 1 else ''}</td><td class='r num'>US${vb:,.0f}</td>"
                    f"<td class='r num'>US${ve:,.0f}</td></tr>" for a, vb, ve in demora(rf))
    extra = f"""<section class="panel"><h3>Margen de pico, demoras y lo que no está en los escenarios</h3>
<p>Cada punto de margen de largo plazo mueve el valor del base ~US$24 por acción: es el trigger que más pesa. El 11% de hoy viene de
precios de memoria trasladados a los servidores tradicionales; el margen normal es ~7%. <b>Opciones reales</b> (de la investigación):
IA empresarial on-premise US$9,3 por acción, servicios y software US$2,5, PCs con IA US$1,0; sumadas donde no están, el valor esperado
sube ~US$11. <b>Recompras</b>: con un valor menor al precio, recomprar US$10 mil M a US$300 resta ~US$7,5 por acción.</p>
<div class="scroll"><table><thead><tr><th>Demora del ciclo</th><th class="r">Valor del base</th><th class="r">Valor esperado</th></tr></thead>
<tbody>{filas}</tbody></table></div></section>"""
    return I.publicar(FICHA, "Dell v2",
                      "Ficha completa con la versión 2 del método y cuatro escenarios del ciclo de IA (incluye pico temprano): investigación "
                      "en tres frentes, margen de pico que se normaliza y acciones de todas las clases.",
                      COMP, VIG, fecha="15-12-2026", extra_html=extra)


if __name__ == "__main__":
    main()
