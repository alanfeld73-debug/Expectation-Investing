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
           "Presentación del CEO (MicroCap, ~sep-oct 2026): pedidos del año ~C$50 M, backlog > C$70 M, licitaciones sin adjudicar > C$100 M "
           "con tasa de éxito histórica de 35-52%, embudo > C$220 M; servicio C$4 M en 2025 y C$4 M en el 1S26; meta de C$10 M de "
           "utilidad antes de llegar a C$100 M de ventas; modelo sin activos fijos (90% al entregar, 10% de retención). "
           "Datos de TradingView y extractos de comunicados; SEDAR+ no accesible."),
    escenarios=[
        S("Bajista", 0.25, -0.15, 0.03, margen=0.10, anios_margen=2, inv=0.15,
          trayectoria=[-0.15, -0.05, 0.03, 0.03, 0.03, 0.03, 0.03, 0.03, 0.03, 0.03],
          tesis="Los C$100 M de licitaciones se adjudican por debajo de la tasa histórica y se agota el backlog: margen de 10% (piso 2020-2023)."),
        S("Base", 0.50, 0.03, 0.04, margen=0.15, anios_margen=3,
          trayectoria=[0.03, 0.08, 0.08, 0.07, 0.07, 0.06, 0.05, 0.05, 0.04, 0.04],
          tesis="Pedidos de ~C$50 M por año sostienen 2027; después servicio y productos nuevos crecen por encima del mercado (5-7%): margen de 15%."),
        S("Alcista", 0.25, 0.12, 0.05, margen=0.18, anios_margen=3,
          trayectoria=[0.12, 0.12, 0.12, 0.12, 0.12, 0.08, 0.07, 0.06, 0.05, 0.05],
          tesis="Se cumple el 12% anual de la gerencia por 5 años (servicio recurrente, Medio Oriente, M&A sin dilución): margen de 18%."),
    ])
COMP["BRM"] = ["Know-how y más de 450 instalaciones de biofiltración; sin patentes fuertes ni escala dominante.",
               "Negocio de proyectos: ingresos irregulares (caídas anuales de hasta -45%), pérdidas en 2006-2012, 2014 y 2019.",
               "Ventaja estrecha: no califica para CAP largo."]
VIG["BRM"] = ["Backlog trimestral y book-to-bill (estancado en ~C$75 M desde mar-26); adjudicación de los C$100 M de licitaciones.",
              "Ventas de servicio (segmento propio desde el 2T26): ¿pasan de C$8 M anualizados?",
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

FICHAS["TCW"] = Ficha(
    ticker="TCW", nombre="Trican Well Service Ltd.", modelo="FCF", fecha_datos="2026-12-09",
    precio=6.46, acciones=202.5 * M, ventas=1206 * M, ebit=145 * M, deuda=78.7 * M, caja=0.0,
    beta=0.8, tasa=0.24, inv=0.35,
    notas=("CAD. Ventas TTM al 3T26 C$1.206 M, EBIT C$145 M (12,0%; TradingView informa ~14% sin conciliar). El salto de ventas es por "
           "M&A (Iron Horse, ago-2025, C$77 M + 33,8 M de acciones): orgánico plano. Deuda neta con leases C$78,7 M (se carga como deuda "
           "con caja 0). 202,5 M de acciones; dividendo 3,4% y NCIB activa. Ciclo: pérdidas en 2015-16 y 2018-20; margen EBIT promedio "
           "del ciclo 3-5% y 13-17% en 2022-26. Los escenarios usan margen de ciclo constante (el modelo no simula el ciclo año a año). "
           "Beta medida 0,51, acotada a 0,8."),
    escenarios=[
        S("Bajista", 0.30, -0.05, 0.02, margen=0.06, anios_margen=3, inv=0.50,
          trayectoria=[-0.05, -0.15, -0.10, 0.10, 0.08, 0.05, -0.10, 0.05, 0.03, 0.02],
          tesis="Sobreoferta de HHP y ciclo bajo 2027-2029: vuelve un margen de ciclo de 6%, como antes de la consolidación."),
        S("Base", 0.50, 0.05, 0.03, margen=0.11, anios_margen=3,
          trayectoria=[0.05, 0.03, -0.08, 0.06, 0.05, 0.04, -0.06, 0.05, 0.04, 0.03],
          tesis="Ciclos normales con la WCSB plana y LNG sosteniendo el gas: margen de ciclo de 11%, algo debajo del actual."),
        S("Alcista", 0.20, 0.08, 0.04, margen=0.14, anios_margen=3, inv=0.30,
          trayectoria=[0.08, 0.10, 0.08, 0.05, -0.05, 0.06, 0.06, 0.04, -0.03, 0.04],
          tesis="LNG Canada fase 2 y salida de flotas a EE.UU. ajustan el mercado: margen de ciclo de 14% toda la década."),
    ])
COMP["TCW"] = ["Mayor proveedor de fractura de Canadá tras la privatización de STEP; rival principal Calfrac.",
               "Ventaja de escala y balance, no de precio: servicio commodity con presión de precios.",
               "Flotas Tier 4 a gas como diferencial operativo; la industria no crece en el largo plazo."]
VIG["TCW"] = ["Presupuesto de capex 2027 y guía de actividad.",
              "Margen EBITDA del 1T27 (¿vuelve a >= 23%?).",
              "Oferta de HHP en Canadá (flotas que migran a EE.UU.) y precios."]
LEDE["TCW"] = ("Ficha del método completo (versión 2) de una small cap de servicios petroleros, control del quintil 1 'value' del screen "
               "de Canadá. La pregunta es qué margen de ciclo descuenta el precio frente al historial de la industria.")

FICHAS["CTEK"] = Ficha(
    ticker="CTEK", nombre="Cleantek Industries Inc.", modelo="FCF", fecha_datos="2026-12-09",
    precio=0.67, acciones=29.49 * M, ventas=17.25 * M, ebit=3.57 * M, deuda=10.97 * M, caja=1.39 * M,
    beta=1.8, tasa=0.23, inv=0.40,
    notas=("CAD. Ventas TTM al 3T26 C$17,25 M (+47%: incluye la venta de equipos HALO del contrato de EAU, un solo contrato por hasta "
           "60 unidades), EBIT C$3,57 M (20,7%; FY25 15,8%). Alquiler y servicio +12% en el 3T26. Guía 2026: ventas C$21,5-22,5 M y "
           "EBITDA ajustado C$7,2-7,5 M (riesgo de no cumplir la de ventas). Deuda C$10,97 M (BDC, incluye arrendamientos) y caja C$1,39 M. "
           "FCF TTM C$0,3 M por capital de trabajo y capex del contrato. Beta 2,16 acotada a 1,8. Muy ilíquida (~C$35 mil por día). "
           "Pérdidas fiscales de C$65,4 M (MD&A, dic-2025): el impuesto que no se paga se suma por escenario como valor presente (extra), con uso hasta ~2040 porque vencen desde 2033; uso limitado ante cambio de control. "
           "Investigación: resultados/watchlist/research_CTEK.md (30-nov-2026; sin resultados nuevos desde el 3T26)."),
    escenarios=[
        S("Bajista", 0.30, 0.0, 0.02, margen=0.10, anios_margen=2, inv=0.55,
          trayectoria=[0.0, -0.15, -0.05, 0.03, 0.02, 0.02, 0.02, 0.02, 0.02, 0.02],
          tesis="El contrato de EAU termina sin repetirse y baja la actividad en Canadá: ventas vuelven a ~C$14 M y margen de 10%."),
        S("Base", 0.50, 0.12, 0.03, margen=0.17, anios_margen=3,
          trayectoria=[0.12, 0.05, 0.06, 0.06, 0.05, 0.05, 0.04, 0.04, 0.03, 0.03],
          tesis="Se completa EAU y el alquiler HALO crece ~10% y compensa la baja de equipos: margen de 17%."),
        S("Alcista", 0.20, 0.25, 0.04, margen=0.22, anios_margen=3, inv=0.30,
          trayectoria=[0.25, 0.25, 0.12, 0.10, 0.08, 0.07, 0.06, 0.05, 0.04, 0.04],
          tesis="Segundo contrato internacional y escala en alquiler: ventas de ~C$45 M en 10 años y margen de 22%."),
    ])
COMP["CTEK"] = ["Tecnología propia de iluminación solar/híbrida (HALO) y deshidratación de aguas (ZeroE) que baja diésel y emisiones.",
                "Nicho chico frente a grandes empresas de alquiler; depende de los equipos de perforación activos en la WCSB.",
                "Un solo contrato explica el salto de 2026: ventaja no probada fuera de Canadá."]
VIG["CTEK"] = ["Cumplimiento de la guía 2026 (resultados ~abr-2027) y guía 2027 (~feb-2027).",
               "Segundo contrato internacional o extensión del de EAU; cobro de EAU.",
               "Utilización y tarifas de la flota HALO; capex y deuda."]
LEDE["CTEK"] = ("Ficha del método completo (versión 2) de una microcap de servicios petroleros de la TSX Venture de la watchlist. El screen "
                "la excluyó por crecimiento de +47% (un solo contrato en EAU): la pregunta es cuánto de ese salto se repite.")

USDCAD = 1.4239   # Yahoo CAD=X, 9-dic-2026 (resultados/canada/meta.json)
FICHAS["GG"] = Ficha(
    ticker="GG", nombre="Golconda Gold Ltd.", modelo="FCF", fecha_datos="2026-12-09",
    precio=2.51 / USDCAD, acciones=71.4 * M, ventas=37 * M, ebit=37 * M * 0.37, deuda=0.0, caja=10.82 * M / USDCAD,
    beta=1.8, tasa=0.28, inv=0.30, crp=0.03,
    notas=("USD (reporta en USD; la acción cotiza C$2,51 en la TSXV = US$1,76). Ventas año 0 = volumen TTM (~10.600 oz pagables) con oro "
           "de ciclo medio US$3.500/oz: ~US$37 M. 3T26: 3.395 oz pagables (ritmo de ~13.600 por año, +28%), precio realizado US$4.434, "
           "costo en efectivo US$1.559/oz pagable sin regalías (2T26: US$1.830), regalías ~US$246/oz. Costo EBIT estimado ~US$2.200/oz "
           "(más ~250 de D&A y ~150 de G&A): margen normalizado a US$3.500 de ~37%. Summit sin primer oro confirmado. Sin deuda, caja "
           "US$7,6 M. Recompra: el CEO (Ravi Sood) anunció recompras programáticas (VWAP) una vez que Summit esté encaminado (el usuario "
           "informa anuncio del 4-dic-2026; no encontré el aviso formal de NCIB). Beta 3,34 acotada a 1,8; prima país Sudáfrica 3%. Sin "
           "reservas NI 43-101 vigentes: vida estimada ~9-10 años; ver valor con residual cero. Escenarios: salto de nivel en el año 1 "
           "(precio y volumen) y después volumen plano. Investigación: resultados/watchlist/research_GGGOF.md y su anexo del 9-dic."),
    escenarios=[
        S("Bajista", 0.30, 30 / 37 * 1.10 - 1, -0.03, margen=0.18, anios_margen=2, inv=0.45, tasa=0.30,
          trayectoria=[30 / 37 * 1.10 - 1, 0, 0, -0.03, -0.03, -0.03, -0.03, -0.03, -0.03, -0.03],
          tesis="Oro a US$2.800, Galaxy se queda en el ritmo actual y Summit se demora; costos firmes: margen de 18%."),
        S("Base", 0.50, 0.28, 0.0, margen=0.37, anios_margen=2,
          trayectoria=[0.28, 0.10, 0, 0, 0, 0, 0, 0, 0, 0],
          tesis="Oro a US$3.500, Galaxy al ritmo del 3T26 y Summit suma ~10%: costo en efectivo de ~US$1.560, margen de 37%."),
        S("Alcista", 0.20, 50 / 37 * 1.45 - 1, 0.0, margen=0.50, anios_margen=2, inv=0.20, tasa=0.27,
          trayectoria=[50 / 37 * 1.45 - 1, 0.10, 0, 0, 0, 0, 0, 0, 0, 0],
          tesis="Oro a US$4.500 y Summit plena con Galaxy en expansión: margen de 50%."),
    ])
COMP["GG"] = ["Productora chica de oro: Galaxy (Sudáfrica, subterránea, concentrado) y Summit (Nuevo México, en puesta en marcha).",
              "Tomadora de precio: sin ventaja estructural; el costo en efectivo de ~US$1.830/oz es medio-alto.",
              "Recursos sin reservas declaradas: la vida de la mina no está asegurada."]
VIG["GG"] = ["Primer oro y ritmo de Summit; producción trimestral de Galaxy (récord de 4.301 oz contenidas en el 3T26).",
             "Ejecución de la recompra anunciada por el CEO (precio frente al valor del modelo).",
             "Precio del oro y costo en efectivo/AISC por onza pagable.",
             "Informe técnico NI 43-101 con reservas (define la vida de la mina)."]
LEDE["GG"] = ("Ficha del método completo (versión 2) de una minera de oro chica de la TSX Venture de la watchlist, con ventas normalizadas a "
              "oro de US$3.500. El screen la excluyó por crecimiento de ventas inflado por el precio del metal.")


def residuo_cero(f, rf):
    """Valor por acción de cada escenario con residual cero al año 10 (mina agotada), sin rescate de capital."""
    from ficha import construir_co, co_escenario
    base, out = construir_co(f, rf), []
    for e in f.escenarios:
        c = co_escenario(base, e)
        pv, s_prev = 0.0, c.sales0
        for t, g in enumerate(c.fade_path(10), 1):
            s = s_prev * (1 + g)
            pv += (s * c.margin(t) * (1 - c.tax) - c.inv * (s - s_prev)) / (1 + c.wacc) ** t
            s_prev = s
        out.append((e.nombre, e.prob, (pv - c.net_debt) / f.acciones, c.wacc))
    return out


def extra_gg(rf):
    import piloto as P
    f, r = FICHAS["GG"], residuo_cero(FICHAS["GG"], rf)
    ve = sum(p * v for _, p, v, _ in r)
    filas = "".join(f"<tr><td>{n}</td><td class='r num'>{P.pct(p)}</td><td class='r num'>{P.num(v)}</td>"
                    f"<td class='r num'>{P.pct(v / f.precio - 1)}</td></tr>" for n, p, v, _ in r)
    return ve, f"""<section class="panel"><h3>Sensibilidad: residual cero (la mina se agota en 10 años)</h3>
    <p>La convención del proyecto suma al final del horizonte un residual perpetuo (NOPAT / WACC). Una mina sin reservas declaradas y con
      ~9-10 años de vida no genera flujos para siempre: con residual cero (sin rescate de capital de trabajo ni equipos) el valor esperado
      es <b>US${P.num(ve)}</b> ({P.pct(ve / f.precio - 1)} contra el precio de US${P.num(f.precio)}), WACC {P.pct(r[0][3], 1)}.
      Para una minera, esta lectura es la más cercana a un NAV. No cambia la convención: se muestra al lado.</p>
    <div class="scroll"><table><thead><tr><th>Escenario</th><th class="r">Prob.</th><th class="r">Valor residual cero (US$)</th>
      <th class="r">Vs precio</th></tr></thead><tbody>{filas}</tbody></table></div></section>
  <section class="panel"><h3>Sensibilidad al precio del oro (volumen del escenario base)</h3>
    <p class="note">Volumen del 3T26 (+28% sobre el TTM) y +10% de Summit, costo EBIT de ~US$2.205 por onza pagable, precio del oro constante.</p>
    <div class="scroll"><table><thead><tr><th>Oro (US$/oz)</th><th class="r">Margen EBIT</th><th class="r">Valor con residual perpetuo</th>
      <th class="r">Vs precio</th><th class="r">Valor con residual cero</th><th class="r">Vs precio</th></tr></thead><tbody>{sens_oro(rf)}</tbody></table></div></section>"""


def sens_oro(rf):
    import copy
    import piloto as P
    from ficha import construir_co, co_escenario
    f, out = copy.deepcopy(FICHAS["GG"]), ""
    for oro in (2800, 3500, 4000, 4434):
        m, g1 = (oro - 2205) / oro, 1.28 * oro / 3500 - 1
        f.escenarios = [S("x", 1.0, g1, 0, margen=m, anios_margen=1, trayectoria=[g1, 0.10, 0, 0, 0, 0, 0, 0, 0, 0])]
        f.ebit = f.ventas * m
        c = co_escenario(construir_co(f, rf), f.escenarios[0])
        vp, v0 = c.value_per_share(c.fade_path(10)), residuo_cero(f, rf)[0][2]
        out += (f"<tr><td>{oro:,}{' (realizado 3T26)' if oro == 4434 else ''}</td><td class='r num'>{P.pct(m)}</td><td class='r num'>{P.num(vp)}</td>"
                f"<td class='r num'>{P.pct(vp / f.precio - 1)}</td><td class='r num'>{P.num(v0)}</td><td class='r num'>{P.pct(v0 / f.precio - 1)}</td></tr>")
    return out


NOL_CTEK = 65.4 * M   # pérdidas fiscales no de capital a dic-2025 (MD&A); las primeras vencen en 2033


def escudo_fiscal(f, rf, nol, anios=14, interes=0.075):
    """Valor presente por acción del impuesto que no se paga mientras duren las pérdidas fiscales.

    Por escenario: base imponible = EBIT del camino del escenario menos intereses de la deuda actual; ahorro = tasa x lo
    que se usa de las pérdidas; descontado al WACC. Uso permitido solo por `anios` (hasta ~2040) porque los quebrantos
    vencen desde 2033 sin calendario publicado (conservador). Se suma como `extra` del escenario.
    """
    from ficha import construir_co, co_escenario
    base = construir_co(f, rf)
    for e in f.escenarios:
        c = co_escenario(base, e)
        rest, pv, s = nol, 0.0, f.ventas
        for t, g in enumerate(c.fade_path(anios), 1):
            s *= 1 + g
            uso = min(rest, max(s * c.margin(t) - f.deuda * interes, 0.0))
            rest -= uso
            pv += c.tax * uso / (1 + c.wacc) ** t
        e.extra = pv / f.acciones
        print(f"  escudo {e.nombre}: C${e.extra:.3f} por acción (usa C${(nol - rest) / M:.1f} M)")


def main(tickers):
    out = {}
    for t in tickers:
        print("==", t)
        extra = ""
        if t == "CTEK":
            import rates
            escudo_fiscal(FICHAS[t], rates.rf10()[0], NOL_CTEK)
        if t == "GG":
            import rates
            ve, extra = extra_gg(rates.rf10()[0])
            print("GG residual cero", round(ve, 2))
        out[t] = I.publicar(FICHAS[t], f"{FICHAS[t].nombre} v2", LEDE[t], COMP[t], VIG[t], sec_ticker=f"SIN_SEC_{t}", fecha="09-12-2026",
                            extra_html=extra)
    pagina()
    return out


def pagina():
    """Página conjunta resultados/canada/fichas.html: resumen y las tres fichas."""
    import json
    import os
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
    html = f"""<title>Fichas de Canadá</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap">
<style>{estilo}</style>
<div class="wrap">
  <header>
    <div class="eyebrow">Expectations Investing · versión 2 · 09-12-2026 · montos en CAD (GG en USD)</div>
    <h1>Fichas de Canadá: BRM, CTZ, TCW, CTEK y GG</h1>
    <p class="lede">Las tres compañías elegidas del screen de small y micro caps canadienses: Biorem y NamSys (ROIC alto y brecha grande,
      la combinación que funcionó en el S&amp;P 500) Trican como control del quintil "value", y Cleantek y Golconda Gold, de la watchlist (Golconda en USD; el resto en CAD). Escenarios con probabilidades,
      margen de seguridad de 20%. Sin historia de ROIC en la SEC: CAP 10 por regla (15 en el escenario alcista).</p>
  </header>
  <section class="panel"><h3>Resumen</h3>
    <div class="scroll"><table><thead><tr><th>Ticker</th><th>Compañía</th><th class="r">Precio</th><th class="r">Valor esperado</th>
      <th class="r">Upside</th><th>Veredicto</th><th>Escenarios (upside)</th></tr></thead><tbody>{filas}</tbody></table></div>
    <p class="note">Datos de TradingView y extractos de comunicados: SEDAR+ y los sitios de las compañías no fueron accesibles. Escenarios en
      borrador. Beta acotada a 0,8 por convención: en microcaps ilíquidas subestima el riesgo y no se suma prima por iliquidez.
      Investigaciones completas en resultados/brm, resultados/ctz, resultados/tcw y resultados/watchlist (CTEK).</p></section>
  {cuerpos}
</div>
"""
    open(os.path.join(ROOT, "resultados", "canada", "fichas.html"), "w").write(html)


if __name__ == "__main__":
    main(sys.argv[1:] or list(FICHAS))
