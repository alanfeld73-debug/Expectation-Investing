# Registro de supuestos y cambios

Formato: fecha | qué | motivo. Los supuestos por compañía viven en `src/expectations_screen.py` (dict `A`);
todo cambio a ellos se anota acá.

## Convenciones vigentes (no cambiar sin consultar)
- NOPAT = EBIT GAAP x (1 - tasa); SBC es gasto.
- FCF = NOPAT - tasa de inversión x ΔVentas.
- Residual Rappaport: NOPAT_N / WACC, sin crecimiento después de 10 años.
- WACC: Rf (UST 10a) + beta 5a acotada [0,8; 1,8] x ERP 5% + prima riesgo país.
- Modelos FCF / RAMP / EQUITY.

## Pendientes de definir
- Prima de riesgo país: hoy va ad hoc por compañía (`crp` en `A`), sin tabla por país.

## Historial
| Fecha | Cambio | Motivo |
|---|---|---|
| 2026-11-26 | Código base v0.2 importado (screen, base rates, escenarios). | Inicio del repo. |
| 2026-11-26 | baserates: si las ventas son < USD 100 M, `prob` devuelve None. Antes caía al bucket > USD 50 bn. | Bug: TOYO, RX y CTEK recibían la distribución de megacaps. |
| 2026-11-26 | baserates: el caché solo escribe cuando la descarga terminó; ignora archivos vacíos. | Bug: una descarga fallida dejaba un JSON vacío que bloqueaba los reintentos. |
| 2026-11-26 | baserates: User-Agent desde SEC_USER_AGENT (se sacó el mail hardcodeado); caché en data/sec_frames; sin descarga al importar. | El brief pide el mail de Criteria y caché en data/. |
| 2026-11-26 | screen: scan de TradingView cacheado por día en data/; omite tickers con campos faltantes en vez de cortar la corrida; salida en data/screen_output.csv. | Robustez y caché. |
| 2026-11-26 | reverse_dcf.py v0.1 importado (caso BKNG). User-Agent de la SEC centralizado en src/config.py. | Archivo faltante; un solo lugar para el contacto. |
| 2026-11-26 | Test de consistencia: reverse_dcf y screen dan el mismo valor operativo con los mismos inputs. | Evitar que los dos motores diverjan. |
| 2026-11-26 | Rf = UST 10 años de FRED (DGS10), con fecha en la salida y caché en data/rates. Primera toma: 4,91% al 2026-11-24 (antes 4,85% fijo). Sin red usa el caché; sin caché, 4,85% marcado como respaldo. | Aprobado por el usuario (pregunta 2). |
| 2026-11-26 | Crecimiento previo para base rates = CAGR de ventas de 3 ejercicios desde la SEC (10-K/20-F/40-F, us-gaap o ifrs-full, moneda de reporte). Antes: crecimiento interanual TTM de TradingView. Si no hay datos en la SEC (TOYO, CTEK, GGGOF, RX, VU), se usa solo el tamaño y se marca en la nota. | Aprobado por el usuario (pregunta 1): alinea con el prior de los buckets (CAGR 2012-15). |
| 2026-11-26 | Mapa ticker->CIK propio en data/sec/cik_map.json (desde company_tickers.json) con overrides en sec.CIK_MANUAL. | Brief: www.sec.gov puede bloquearse. |
| 2026-11-26 | Excel de salida (src/exportar_excel.py). Recomendación del screen: COMPRA si upside ≥ 20%; VENTA si upside ≤ -20% (propuesto, simétrico; faltan las reglas de salida definitivas); REVISAR DATOS si valor sin crecimiento > 150% del EV, EV < USD 0,5 bn o "sin TTM". Umbrales editables en la hoja Criterios. | Pedido del usuario: Excel con colores por recomendación. Venta y revisar datos están pendientes de validar. |
| 2026-11-26 | Universo S&P 500: lista actual de datasets/s-and-p-500-companies (503, con GICS y CIK). Composición histórica desde 1996 de fja05680/sp500 en data/universo (para la Semana 2). | Semana 1. La lista actual tiene sesgo de supervivencia: el backtest debe usar la histórica. |
| 2026-11-26 | Base point-in-time: SEC companyfacts desde 2012 con fecha de presentación (filed) en data/pit/facts.parquet (1,45 M filas, 503 compañías). XOM agrega el CIK predecesor 34088 (holding nuevo en 2026). APA reporta ventas con etiqueta propia: sin ventas en la SEC. | Semana 1. |
| 2026-11-26 | Defaults por sector = medianas de la SEC, últimos 5 ejercicios. Tasa impositiva = Σ impuesto / Σ resultado antes de impuestos (acotada 0-40%). Tasa de inversión = [Σ (capex - depreciación) + Δ capital de trabajo] / Δ ventas (acotada -100% a 200%), con capex = PP&E + software capitalizado + inmuebles, y depreciación = D&A - amortización de intangibles (el M&A no cuenta como inversión, así que su amortización tampoco se resta). | Pedido del usuario: los toma Claude y el usuario los revisa después. Primera versión daba tasas negativas por la amortización de intangibles comprados. |
| 2026-11-26 | Utilities pasan al modelo EQUITY (utilidad TTM y ROE TTM, acotado 5-30%), como los generadores. | Su tasa de inversión mediana topea en 200% (capex sigue a la base tarifaria, no a las ventas): con FCF cualquier crecimiento destruiría valor. |
| 2026-11-26 | Modelo EQUITY también para bancos, aseguradoras, brokers, consumer finance y holdings (BRK). FCF para pagos, bolsas/datos y brokers de seguros. | Clasificación por subindustria GICS. |
| 2026-11-26 | Marcas [revisar] que sacan a la compañía de los quintiles: consenso año 1 > 30% (hipercrecimiento o M&A), TTM fuera del rango [último FY, consenso] por más de 15 pp, ventas TV vs SEC fuera de 0,85-1,6x, EBIT ≤ 0, valor negativo (financieras cautivas, leases), valor sin crecimiento > 150% del EV. Resultado: 420 rankeadas, 81 a revisar, 2 sin dato. | Corrida cruda sin overrides: separar lo que necesita normalización manual (Semana 2). |
| 2026-11-26 | Brecha principal: la desaceleración llega en el año 10 a la mediana del base rate (tamaño + crecimiento previo, acotada 0-15%) en vez de 4% fijo. Se conserva la brecha a 4% como variante (brecha_4). | Punto 1 del plan contra el sesgo value (aprobado). Efecto chico: las medianas dan 3-7% (3,5-3,9% en empresas > USD 10 bn). |
| 2026-11-26 | Rankings adicionales (src/sesgo.py): neutral por sector, P(base rate), rendimiento operativo (NOPAT/EV) y doble orden (brecha dentro de cada quintil de rendimiento). Diagnóstico en data/sesgo_value.csv: la brecha principal tiene correlación 0,76 con value. | Medir y controlar el sesgo value. |
| 2026-11-26 | src/factores.py: regresión contra Fama-French 5 + momentum con errores Newey-West. Biblioteca de Ken French habilitada y verificada (759 meses, 1963-07 a 2026-09). | Condición 2a del pre-registro. |
| 2026-11-26 | PREREGISTRO.md: estrategia principal, criterio de éxito y variantes secundarias fijados antes de ver resultados. Rebalanceo anual y costos de 20 pb por lado quedan propuestos, a confirmar. | Evitar elegir la variante después de ver los números. |
| 2026-11-26 | Backtest sin compañías deslistadas: universo = miembros históricos del S&P 500 que siguen cotizando hoy. Se agrega como referencia el promedio con pesos iguales del mismo universo. | Decisión del usuario: no hay precios gratis de deslistadas. Sesgo de supervivencia aceptado y documentado en PREREGISTRO.md. |
| 2026-11-26 | Backtest: rebalanceo a fin de abril (después de la mayoría de los 10-K de ejercicios a diciembre). Datos de cada compañía = último ejercicio presentado hasta esa fecha. | Implementación del rebalanceo anual pre-registrado. |
| 2026-11-26 | Backtest: tickers renombrados mapeados a su ticker actual (FB->META, ANTM->ELV, UTX->RTX y 21 más, en src/universo_bt.py). Sector por código SIC para 98 compañías que ya no están en la lista actual; bancos, brokers y seguros por SIC van al modelo EQUITY. | Recuperar compañías que siguen cotizando con otro nombre. |
| 2026-11-26 | Datos SEC: etiquetas de ventas previas a ASC 606 (SalesRevenueGoodsNet, SalesRevenueServicesNet). Sin línea de resultado operativo, EBIT ≈ resultado antes de impuestos + intereses (21% de las valuaciones del backtest). | Cobertura de 63-78% a 86-97%. No cambia la convención: sigue siendo EBIT GAAP aproximado cuando la empresa no lo publica. |
| 2026-11-26 | Acciones: dato del balance (dei) ajustado por splits posteriores con los eventos de Yahoo; si falta o difiere más de 2x, acciones diluidas promedio del ejercicio. Datos de acciones menores a 10.000 se toman como millones (error de escala de MCD). | Market caps validados contra TradingView: mediana 0,992; quedan ARES e IBKR por estructura de clases. |
| 2026-11-26 | Resultado del backtest v1: no aprobado (ver PREREGISTRO.md). | — |
| 2026-11-26 | Extensión v1b: rebalanceos desde abril de 2010, base SEC desde 2005 (comparativos del primer XBRL), precios desde 2005 con RSP. En abril de 2010 la cobertura es baja (181 de 356 valuadas; Q1 de 30 acciones) y queda afuera el 29% del índice. | Pedido del usuario (20 años; máximo posible con datos gratis: desde 2010). |
| 2026-11-26 | Resultado v1b: no aprobado en ningún tramo (ver PREREGISTRO.md). Alfa contra factores no significativo en todos; contra RSP, +1,5% anual con t = 1,78 en el período completo. | — |
| 2026-11-26 | Análisis exploratorio (no pre-registrado) de concentración: top 15 / 20 / 25 de brecha, 2010-2026. 12,9% / 13,6% / 12,7% anual vs Q1 13,2%; percentil 52% / 66% / 36% frente a 300 carteras al azar del mismo tamaño dentro del Q1. Conclusión: concentrar no agrega retorno, solo volatilidad. src/concentracion.py. | Pedido del usuario. Al ser posterior a los resultados, no puede aprobar el método. |
| 2026-11-30 | Piloto: 5 candidatos sorteados del Q1 del screen del 2026-11-24 (84 compañías), una por sector, semilla 20261130 fijada y commiteada antes de correr (src/sorteo.py). Resultado: ACGL, LYB, T, LUV, HPQ (resultados/sorteo_piloto.json). | Evitar el sesgo de elegir a criterio. |
| 2026-11-30 | Piloto: normalización y escenarios de ACGL, LYB, T, LUV y HPQ en src/fichas_piloto.py, basados en la investigación de resultados/piloto/research_*.md. Supuestos clave a revisar por el analista: margen de ciclo medio de LYB 9%; utilidad normal de ACGL 3,7 mil M; tasa de inversión de LUV 80%; HPQ trata 250 M por año de reestructuración como recurrente; T no saca las indemnizaciones (recurrentes). | Piloto del método completo (pasos 1-3). Probabilidades y tesis son borrador. |
| 2026-11-30 | Resultado del piloto: solo T pasa el margen de seguridad (+21%, al límite); ACGL +15% y LYB +7% en seguimiento; HPQ −17% y LUV −43% caras con datos normalizados. | — |
| 2026-11-30 | Q1 sistemático (src/q1_sistematico.py): margen normal = mediana de 10 años (SEC), escenarios p25/mediana/p75, crecimiento = consenso ±3 pp con fade al base rate, probabilidades 25/50/25. 18 de 81 superan 25%. | Pedido del usuario: mejores 25 del quintil 1 con upside esperado > 25%. Filtro previo a la verificación. |
| 2026-11-30 | Verificación con investigación de las 15 que pasan (src/fichas_q1.py, resultados/q1/research_*.md). Ajustes específicos: DVA resta ~300 M de EBIT de minoritarios; CHTR con ventas pro forma de Cox, 21% de Cox como acciones adicionales y preferidas como deuda; CPAY separa caja de clientes; petroleras con WTI de 60/68/78; BRO solo crecimiento orgánico; GL ROE sin efecto de pérdidas no realizadas. | El filtro mecánico sobreestimaba (consenso con M&A, márgenes que no vuelven, petróleo caro). |
| 2026-11-30 | Spread de deuda por compañía en las fichas (como el parámetro `spread` del screen): 2,25% CHTR y DVA, 2% UAL, 1,5% CVS y FIS; 1,25% el resto. | Con 1,25% para todos, las empresas muy apalancadas con deuda BB quedaban con WACC artificialmente bajo (CHTR 5,7%). |
| 2026-11-30 | Resultado: 4 superan 25% (CHTR +68%, CI +54%, DVA +35%, CMCSA +30%); CVS y T entre 20% y 25%. | — |
| 2026-11-30 | Se agrega a la lista el grupo con upside verificado entre 15% y 25%: CVS +21%, T +21%, GL +19%, ACGL +15%. CTSH, CLX, VZ y ADBE daban 18-24% en el filtro sistemático y no se verificaron. | Pedido del usuario. |
| 2026-11-30 | Verificación de CTSH, ADBE, CLX y VZ (18-24% en el filtro sistemático): CTSH +11%, VZ +8%, ADBE -4%, CLX -27%. Ninguna llega a 15%. Ajustes: crecimiento orgánico sin compras (CTSH, CLX), tasa impositiva de ADBE 21% (el filtro usaba 14%), tasa de inversión de VZ 90% (invierte en red y espectro aunque no crezca). | Pedido del usuario: cerrar el segundo grupo (15-25%). |
| 2026-12-01 | Watchlist (21 de expectations_screen.TICKERS) con el método completo: src/fichas_watchlist.py y src/watchlist.py, investigación en resultados/watchlist/. Ajustes clave: BKNG cargo FTC de 1,0 mil M; UBER ventas base sin el cambio del Reino Unido y participaciones como caja; CART como arbitraje de fusión (oferta de DoorDash USD 62,77, multa USD 5); DLO caja neta corporativa ~0,4 mil M y driver ganancia bruta; NU utilidad base 3,75 mil M; generadoras con base 2026E normalizada (CEG 4,2, VST 3,8, TLN 1,15 mil M) y TLN -USD 31,8 por acción por capacidad monetizada; NBIS con trayectoria explícita de ventas; MP con acciones diluidas; VIST a Brent 68; NVO sin la reversión 340B y -USD 1,3 por acción de capex excedente; CAD a 0,7004 y EUR a 1,0891. | Pedido del usuario. |
| 2026-12-01 | Motor de fichas: prima de riesgo país (convención del WACC, faltaba), tasa impositiva por escenario, trayectoria de crecimiento explícita y escenarios con valor fijo o extra por acción. Todo replicado en el Excel (diferencia con Python < 1e-11). | Necesario para casos especiales de la watchlist. |
| 2026-12-01 | Pendientes de decidir (cambian convenciones, no aplicados): prima por tamaño en microcaps; residual de vida finita en mineras y petroleras; piso cero a la inversión cuando las ventas caen. | Planteados por la investigación. |
| 2026-12-01 | Resultado watchlist: 4 de 21 pasan el margen de seguridad (GGGOF +220%, TOYO +159%, DLO +29%, CTEK +24%), las tres microcaps con advertencias fuertes. | — |
| 2026-12-01 | VERSIÓN 2 del modelo (aprobada por el usuario como cambio de convenciones; reglas en PREREGISTRO_V2.md, fijadas antes de calcular): horizonte = período de ventaja competitiva (CAP) por regla de ROIC (10/15/20/25 años; bajista 10, base CAP, alcista CAP+5) y residual con la inversión en intangibles (I+D a 5 años, 30% del SG&A a 3 años) llevada a nivel de mantenimiento. La v1 se conserva. | Pedido del usuario: el modelo castigaba a franquicias de ventaja larga e intensivas en intangibles. |
| 2026-12-01 | Datos v2 (src/v2_datos.py): ROIC = EBIT x (1 - tasa) / capital empleado de la SEC (us-gaap o ifrs-full), últimos 10 ejercicios; SG&A en partes se suma; series unidas por año; intensidad en 0 si el último ejercicio tiene más de 2 años (NBIS). Ventaja documentada: V, BKNG, UBER, MELI (efecto de red). | Aclaraciones de datos registradas en PREREGISTRO_V2.md antes de publicar. |
| 2026-12-01 | Resultado v2 (29 compañías): CAP de 15 años para V, BKNG y NVO; el resto 10. Compras: 12 en v2 contra 10 en v1 (se suman UBER y T/RX/CVS por el alcista a 15 años). V sigue cara (exige 36 años; la regla da 15), CEG sin cambio (no es caso de intangibles). | — |
| 2026-12-01 | El MIFP se muestra en todas las fichas ("el precio exige X años de ventaja") y en la v2 contra el CAP. | Pedido del usuario. |
| 2026-12-01 | Portafolio de Burry (posteo del 1-dic-2026, 25 posiciones) con la versión 2, en dos etapas (elegido por el usuario): filtro sistemático para todas (src/burry.py) e investigación de las grandes (TPW, JD), las que superaron 15% (ERO, TCEHY, HDALF, BIRK, MOH) y Fannie/Freddie (src/fichas_burry.py, resultados/burry/). MELI, LULU y ADBE con sus fichas previas a precio del 1-dic. Calls largas analizadas sobre la acción. Fannie/Freddie con escenarios de salida de la intervención (valor por acción directo, sin DCF). Pesos = punto medio de cada rango, normalizado. Correcciones del filtro: BIRK acciones post recompra y deuda con TRA; Haidilao beta de HKEX (1,61, no la del OTC); ERO ventas a cobre de ciclo medio. | Pedido del usuario. |
| 2026-12-01 | Resultado: pasan el margen JD (+109%), Molina (+39%), Tencent (+26%) y, como apuestas binarias, Freddie (+129%) y Fannie (+51%). Cartera ponderada ~+5% (aproximado; QXO y BYD con valor negativo en el filtro se acotan a -100%). | — |
| 2026-12-01 | Coherent (COHR) con la versión 2 (src/cohr.py, resultados/cohr/). EBIT GAAP limpio TTM US$1.063 M (sin deterioros ni ganancias por ventas de negocios); el consenso +58% FY27 es orgánico (guía pro forma +60%), por eso se usan trayectorias explícitas de crecimiento en lugar de la desaceleración lineal. Deuda suma US$0,6 mil M por el 25% minoritario de la filial de SiC (Denso/Mitsubishi). Inversión 60/45/35% de ΔVentas (el TTM de ~145% es capex anticipado). CAP 10 (ROIC mediano 6%). | Pedido del usuario. |
| 2026-12-01 | Resultado COHR: valor esperado v2 US$74 vs US$270 (-73%), MIFP >40 años; con beta en el piso de la convención (0,8) el valor esperado es US$145. SEGUIMIENTO. | — |
| 2026-12-03 | ASML con la versión 2 (src/asml.py, resultados/asml/). Ventaja clasificada como costos de cambio documentados (monopolio EUV, procesos de fabs calificados en ASML, base instalada >20 años, servicio 27% de ventas, Zeiss exclusivo): con ROIC mediano 36% y 90% de años >15%, la regla da CAP 20 (10/20/25 por escenario). No llega a 25 en el base (pide ROIC 50% y efecto de red). EURUSD 1,09. Caja incluye US$5,9 mil M de activos no operativos (Zeiss SMT, Mistral). Trayectorias explícitas con ciclo (año negativo en 2029-30 en el base). Inversión 25/12/5% de ΔVentas por anticipos de clientes. | Pedido del usuario ("monopolio, calidad pura"). |
| 2026-12-03 | Resultado ASML: valor esperado v2 US$596 vs US$1.364 (-56%), WACC 14,1% por beta 1,84 acotada a 1,8. Con beta 0,8 (WACC 9,1%): US$1.013 (-26%); alcista US$1.497. SEGUIMIENTO. | — |
| 2026-12-03 | src/individual.py: armador genérico de fichas individuales v2 (cohr.py y asml.py lo usan). | Reutilización. |
| 2026-12-03 | CAMBIO DE CONVENCIÓN (aprobado por el usuario): en compañías con ventaja documentada (CAP >= 20) se usa la beta de la industria en lugar de la propia: mediana de las betas de 60 meses vs SPY de los pares (src/betas.py, Yahoo), con el mismo acotamiento 0,8-1,8. Damodaran (pages.stern.nyu.edu) está bloqueado en el entorno, por eso se calcula con pares. | El usuario: la beta propia castiga a monopolios como ASML. |
| 2026-12-03 | ASML con beta de la industria: mediana de 8 pares de equipos para semiconductores 1,77 (ASML 1,84): valor esperado US$603 (-56%), sin cambio material. Diagnóstico en la página: el precio implica un costo del capital propio de 7,1% (Rf 5,06%); un monopolio perpetuo (100 años al 4%) vale US$637 en el base con la convención y US$1.239 con beta 0,8; el P/E de 22x contra su promedio de 32x no es barato contra la tasa (rendimiento de ganancias 4,5% vs bono 5,06%, antes 3,1% vs 2,95%) y está calculado sobre ganancias de pico de ciclo. | Pedido del usuario (gráfico de P/E). |
| 2026-12-03 | Prueba point-in-time de ASML (src/asml_pit.py; reglas fijadas antes de ver resultados, en el docstring): mismo modelo v2 en 17 fechas 2014-2026 con datos de la SEC presentados hasta cada fecha y escenarios mecánicos (CAGR 5 años con desaceleración a 4%, margen p25/mediana/p75). v2_datos.metricas acepta as_of. | Pedido del usuario: ¿el método castiga a los monopolios? |
| 2026-12-03 | Resultado: el modelo dijo "cara" en las 17 fechas y ASML le ganó al SPY a 3 años en 11 de 13. Con previsión perfecta (src/asml_pit_perfecto.py: ventas y márgenes realizados) habría dicho barata en 2016-2019 (+109% a +122% con CAP 10): el error es del pronóstico mecánico (reversión a la media), no de la maquinaria. La regla v2 no habría reconocido la ventaja hasta 2025 (ROIC con goodwill de Cymer 16-19%). Hoy: repetir la década (18% anual, margen 42%, CAP 20) vale ~US$1.800; el precio descuenta ~16% anual por 10 años. | — |
| 2026-12-03 | Backtest v3 (PREREGISTRO_V3.md, src/v3_backtest.py, resultados/v3_backtest.html): regla de persistencia (crecimiento = CAGR de 10 años constante 5 años) contra la actual de reversión, en franquicias mecánicas del S&P 500 (ROIC mediano >= 20%), 2014-2026. NO APROBADO: R1 le gana al universo en 6 de 11 años (pedía 60%), CAGR 15,6% vs 17,2% de R0, alfa 2,0% con t 1,37 (pedía 1,5). La v3 no se adopta; las convenciones no cambian. El universo arranca en 2014 (6 ejercicios de ROIC en la base point-in-time), no en 2010 como decía el pre-registro. | Pedido del usuario. |
| 2026-12-03 | Hallazgo exploratorio (no pre-registrado): dentro de las franquicias, el tercio de mayor brecha con la regla actual (R0) rindió 17,2% anual vs 14,0% del universo, alfa 3,4% con t 2,74 contra FF5 + momentum; las franquicias con pesos iguales le ganaron al SPY (14,0% vs 13,1%). Hipótesis para una prueba nueva: filtrar por calidad y elegir por brecha dentro del grupo. | — |
| 2026-12-03 | Estrategia calidad + upside (PREREGISTRO_CALIDAD.md, commiteado antes de armar la cartera): franquicias del S&P 500 actual (82), tercio de mayor brecha con la regla R0 del backtest v3 (28 acciones, pesos iguales), precios de entrada del cierre del 3-dic-2026 (TradingView, conciliados contra el cierre de noviembre de Yahoo: sin splits pendientes), betas hasta nov-2026. Seguimiento con retorno total de Yahoo contra SPY, RSP y el universo de calidad (src/calidad.py, calidad_seguimiento.py, calidad_pagina.py; resultados/calidad/). Alphabet entra con dos clases (GOOG y GOOGL), igual que en el backtest. Rebalanceo anual en diciembre; evaluación en dic-2029. v3_backtest.fecha acepta precios del día (precios, mes_px). | Pedido del usuario. |
| 2026-12-04 | Backtest de la estrategia calidad + upside (src/calidad_backtest.py, calidad_backtest_pagina.py; resultados/calidad/backtest.html). 2014-2026 con las reglas del pre-registro; 2011-2013 como extensión exploratoria con 3 ejercicios mínimos de ROIC (v3_backtest.MIN_ANIOS; la base de la SEC arranca en 2009, 2010 queda afuera). Resultado 2011-2026: 17,3% anual vs 14,1% franquicias, 13,2% SPY, 11,4% RSP; alfa vs franquicias 3,2% (t 2,9), 3,4% (t 2,7) en 2014-2026; franquicias solas sin alfa (0,4%, t 0,4). Perdió contra el SPY en 2023, 2024 y 2025. | Pedido del usuario. |

## 2026-12-04 — Composición de la cartera calidad + upside contra el SPY (src/calidad_composicion.py)
- Pesos del SPY aproximados por capitalización de mercado de TradingView (4-dic-2026), no por capitalización flotante; las
  clases de Alphabet, Fox y News Corp se unen por compañía.
- Múltiplos de carteras de pesos iguales = inversa del rendimiento promedio (E/P, FCF/P, EBIT/EV); SPY = agregados por
  capitalización. Datos TTM de TradingView sin conciliar contra la SEC (es descriptivo, no entra al modelo).
- Tracking error ex ante = desvío anualizado de la diferencia mensual cartera de hoy - SPY en los últimos 60 meses (Yahoo).
  Histórico = desvío de la diferencia mensual del backtest. Sharpe con RF de Fama-French; IR = exceso de CAGR / TE.
- "Franquicias" es nuestro universo construido (pesos iguales), no un índice. Se agregan como referencias invertibles
  MOAT, QUAL y SPHQ (Yahoo, retornos ajustados) desde que hay datos. Solo descriptivo: no cambia el criterio pre-registrado.

## 2026-12-04 — Exploratorio: umbral de brecha >= 20% y rebalanceo cada 2 años (src/calidad_umbral.py)
- Pedido del usuario. No pre-registrado (datos ya vistos): no cambia la estrategia seguida hacia adelante.
- Mismo universo de franquicias 2011-2026; si ninguna pasa el umbral, la cartera queda en caja (RF de Fama-French).
- Bienal con dos arranques (2011 y 2012) para no depender de la fase. Tramo común 2012-05 a 2026-11.
- Resultado: tercio anual 17,9%; brecha >= 20% anual 16,7%; bienales 15,3-16,7%; franquicias 14,6%; SPY 13,8%.
- Corrección: los años de la tabla "anual" son calendario (no carteras abril-abril); se corrigió el texto de calidad.html.

## 2026-12-04 — Exploratorio: sobreponderar brecha >= 20% dentro del tercio (src/calidad_sobrepeso.py)
- Pedido del usuario. No pre-registrado; no cambia la cartera seguida.
- Dos reglas: doble relativo (2x contra 1x) y propuesta del usuario (2/N cada una de brecha >= 20%, resto parejo; si
  2/N x cantidad > 100%, solo esas con pesos iguales: pasó en 2011-2023 cuando casi todo el tercio superaba 20%).
- Resultado 2011-2026: 17,3% (igual), 17,3% (doble relativo), 17,1% (propuesta). Sin diferencia relevante.

## 2026-12-09 — Screen de Canadá: TSX SmallCap y TSX Venture (src/canada_screen.py, src/canada_pagina.py)
- Pedido del usuario: mejores quintiles con el mismo método, solo rentables y con FCF TTM positivo.
- Composición aproximada (S&P no publica listas; TradingView no informa pertenencia): Venture = comunes de TSXV con cap. >= C$10 M;
  SmallCap = comunes de TSX con cap. C$100 M - 1.500 M y precio >= C$1. Sin fondos, fideicomisos tipificados como fondo, CDRs ni preferidas.
- Datos TTM de TradingView en CAD sin conciliar contra SEDAR+. Tasa impositiva 26,5% (combinada de Canadá); inversión incremental =
  default del sector GICS equivalente (mapa de sectores de TradingView a GICS en el script).
- WACC con Rf UST 10 años (convención, sin prima país) y beta acotada. Base rates de la SEC con ventas en USD (USDCAD de Yahoo);
  ventas < US$100 M: crecimiento terminal 4%. Mismas marcas [revisar] que el screen del S&P 500.
- Marca de calidad: ROIC TTM >= 20% (TradingView); más débil que el filtro de 10 años de la estrategia calidad + upside.

## 2026-12-09 — Fichas v2 de BRM, CTZ y TCW (src/canada_fichas.py)
- Sin datos en la SEC: CAP 10 por regla (15 en el alcista, como en toda la v2). individual.py ahora tolera metricas() = None.
- Fuentes: TradingView, API de Yahoo y extractos de comunicados vía buscador; SEDAR+ y los sitios de las compañías bloqueados.
- Beta acotada a 0,8 (betas medidas 0,5 o menos en ilíquidas); la convención no suma prima por iliquidez: el WACC de ~9% es optimista
  para microcaps. Tasas: 26,5% (BRM, CTZ) y 24% (TCW, efectiva 2025).
- TCW: margen de ciclo constante por escenario (el modelo no simula el ciclo año a año); deuda neta con leases cargada como deuda.
- piloto.py: montos menores a mil millones se muestran en millones (antes "0,00 mil M").

## 2026-12-09 — Ficha v2 de CTEK en CAD (src/canada_fichas.py)
- Pedido del usuario. Reemplaza la de la watchlist (30-nov, en USD): base = TTM al 3T26 (C$17,25 M de ventas, EBIT C$3,57 M) en lugar
  de ventas FY2026E de C$20 M con margen TTM; precio C$0,67; beta 2,16 acotada a 1,8. Investigación de la watchlist (sin resultados nuevos).
- Resultado: valor esperado C$0,68 (+2%), seguimiento; la ficha de la watchlist daba +30% por partir de ventas 2026E.

## 2026-12-09 — Ficha v2 de Golconda Gold (GG) y corrección de la de la watchlist (src/canada_fichas.py)
- En USD (reporta en USD; precio C$2,51 / 1,4239). Ventas año 0 normalizadas con oro de US$3.500 (US$37 M), margen 30%, prima país 3%.
- ERROR en la ficha de la watchlist (GGGOF, 30-nov): los escenarios usaban g1 como crecimiento que se desacelera linealmente hasta g10,
  cuando representaba un salto de nivel único (precio del oro y volumen). El alcista (+96% en el año 1) multiplicaba las ventas ~10 veces
  en 10 años; de ahí el +220%. Corregido con trayectorias explícitas: salto en el año 1 y volumen plano (bajista: -3% anual).
- Resultado corregido: valor esperado US$0,99 (-44%); con residual cero (mina de ~10 años) US$0,80 (-55%). Seguimiento.
- Se agrega la sensibilidad "residual cero" para mineras sin cambiar la convención del residual perpetuo.

## 2026-12-09 — Golconda Gold: costo del 3T26 y recompra (corrección señalada por el usuario)
- El costo en efectivo del 3T26 fue US$1.559/oz pagable (no US$1.830, que era el del 2T26). Costo EBIT ~US$2.205/oz: margen
  normalizado 37% (base), 18% (bajista, oro US$2.800) y 50% (alcista, US$4.500). Base: volumen del 3T26 (+28%) y +10% de Summit.
- Recompra anunciada por el CEO (4-dic-2026 según el usuario; NCIB formal no verificada). El modelo no la incorpora: recomprar por encima
  del valor del modelo no crea valor por acción.
- Resultado: valor esperado US$1,20 (-32%); residual cero US$0,97 (-45%). Se agrega sensibilidad al precio del oro.

## 2026-12-09 — BRM: escenarios revisados con la presentación del CEO (transcripción aportada por el usuario)
- Margen EBIT: bajista 10% (antes 8%; piso 2020-2023 tras la reestructuración), base 15% (antes 13%; nivel 2025), alcista 18%.
- Crecimiento base: +3% en 2027 (pedidos ~C$50 M por año) y 8% -> 4% después; alcista: 12% por 5 años (meta de la gerencia).
- Resultado: valor esperado C$6,1 (+32%), COMPRA. Sensible al WACC: con 11% el upside es ~0%; la convención (beta 0,8) da 8,9%.

## 2026-12-10 — CHWY: ficha v2
- Datos: TradingView (10-dic) y 3T FY2026 (SEC). Deuda = préstamo a plazo de US$600 M (sin arrendamientos operativos); acciones 400 M diluidas.
- Inversión incremental 15% de ΔVentas (capex ~1,2% de ventas y capital de trabajo negativo; adquisiciones fuera). Tasa 27%. CAP 10 (solo 3 años de ROIC en la SEC).
- Escenarios: márgenes EBIT GAAP 3,5% / 5,2% / 6,8% (la meta de 10% de EBITDA ajustado equivale a ~6,3% de EBIT tras SBC), crecimiento 3% / 6,5%->4% / 8,5%->5%.
- Resultado: valor esperado US$14,6 (−45%), SEGUIMIENTO. El precio requiere ~9,5% de margen EBIT GAAP con WACC 11,6%.

## 2026-12-10 — CTEK: escudo fiscal de las pérdidas fiscales
- Motivo: comparación con el modelo de unit economics del usuario (tasa de impuesto en efectivo 0% por C$65,4 M de pérdidas no de capital, MD&A dic-2025). La ficha cobraba 23% desde el año 1.
- Cómo: `escudo_fiscal` en canada_fichas.py suma por escenario (campo `extra`) el valor presente de tasa x pérdidas usadas, con base imponible = EBIT del escenario menos intereses de la deuda actual (7,5%), descontado al WACC, y uso solo hasta ~2040 (vencen desde 2033, sin calendario publicado). No cambia la convención NOPAT = EBIT x (1 - tasa): es un activo separado, como la caja.
- Valor: bajista C$0,05, base C$0,19, alcista C$0,29 por acción. Valor esperado v2 de C$0,68 (+2%) a C$0,85 (+27%): COMPRA.
- Pendiente: la ficha usa 29,49 M de acciones básicas; diluidas son 31,8 M (MD&A 2T26), lo que restaría ~7% al valor por acción.

## 2026-12-10 — Fichas v2 de óptica y redes para IA (src/opticas.py)
- CRDO, CIEN, AAOI, VIAV, VISN, LITE y COHR (actualizada al precio de US$244,78). Datos: TradingView y SEC al 10-dic; investigación en resultados/<ticker>/.
- Todas con CAP 10 (ninguna tiene ROIC de 20% sostenido en la SEC). Betas acotadas a 1,8.
- Normalizaciones: CRDO y LITE con año 1 = ventas FY27 de cada escenario sobre la base TTM; AAOI con ventas año 0 = 2026E (US$1.015 M, crece ~40% por trimestre) y EBIT ~1%; LITE suma al EBIT US$89 M de SBC de una sola vez; VIAV con EBIT limpio (sin reintegro de aranceles, con earn-outs) y convertibles en el dinero como acciones; VISN solo Aurora (ventas TTM US$1.285 M) y caja ajustada ~US$385 M (después de la distribución de US$1,50, con el reembolso fiscal de US$160 M).
- LITE: fusión pendiente con Marvell (4,5 MRVL por acción, cierre 1S 2028); la ficha es el valor sola.
- Resultado: solo VISN da COMPRA (+26%); el resto entre −33% (CRDO) y −70% (COHR).

## 2026-12-10 — MU: ficha v2 (en src/opticas.py)
- Base FY26: ventas US$133.188 M, EBIT GAAP US$99.340 M + US$500 M de cargo por patentes. Depósitos de clientes (US$12.895 M, reembolsables 2029-31) tratados como deuda. Tasa 17%, inversión 60% de ΔVentas (80% bajista, 45% alcista). CAP 10 (ROIC mediano 15%).
- Escenarios de ciclo: márgenes de largo plazo 20% / 35% / 48% (promedio de ciclo histórico ~21%) con caídas de ventas de −30% a −40% en FY29-30.
- Limitación: en las caídas el motor libera inversión (tasa x ΔVentas negativa); si solo se liberara capital de trabajo el base bajaría ~3-14%. No se cambió la convención.
- Resultado: valor esperado US$541 (−27%), SEGUIMIENTO.

## 2026-12-10 — DCBO: ficha v2 (src/dcbo.py)
- USD, IFRS. EBIT normalizado US$36,5 M (14% de ventas TTM US$260,8 M) sin reestructuración, pérdida cambiaria ni costos de compras (reportado 9,6%).
- Deuda ~US$150 M y caja ~US$45 M después del dividendo especial de US$60 M financiado con deuda; 26,2 M de acciones diluidas.
- Inversión incremental 0% (base), +5% bajista, −5% alcista: cobros anticipados financian el capital de trabajo. Tasa 25%. CAP 10 (40-F, sin historia en la SEC).
- Escenarios: márgenes 16% / 22% / 27% (metas de la gerencia ~20-25% EBIT IFRS); crecimiento 9%->3% / 12%->4% / 15%->6%.
- Resultado: valor esperado US$28,4 (−17%), SEGUIMIENTO. El precio requiere ~27% de margen en el base.

## 2026-12-10 — Cadena de valor de la IA (src/cadena_ia.py)
- Universo: la lámina del usuario (10 eslabones, ~70 tickers). SK Hynix y Samsung desde la bolsa de Corea (KRW); Anthropic/OpenAI no cotizan.
- Modelo: el del screen del S&P 500 (screen_sp500.construir) con precios de hoy, con dos cambios solo para este ejercicio:
  1) Año 1 = consenso del próximo ejercicio / TTM − 1 cuando el TTM ya superó al último ejercicio (el screen usaba consenso / último ejercicio y contaba dos veces el crecimiento ya ocurrido).
  2) Normalización de las marcadas [revisar] por hipercrecimiento: margen EBIT que converge en 3 años a la mitad entre el actual y la mediana de 10 ejercicios de la SEC.
- Prioridad: ficha v2 (valor de la ficha / precio de hoy) > screen. Excluidas por no confiables: SKHY y SMSN (memoria en el pico sin historia para normalizar) y SMCI (EV/EBIT ~3x por riesgo contable).

## 2026-12-15 — Opciones reales (prueba con CTEK y LITE; src/opciones_reales.py)
- Regla: valor = ficha v2 sin tocar + opciones reales identificables (call europea de Black-Scholes: S = VP hoy de los flujos del proyecto, X = inversión, T = años hasta decidir, sigma = volatilidad del proyecto, r = UST 10 años). Se suman como `extra` solo en los escenarios cuya tesis no incluye el proyecto (contra el doble conteo). No cambia ninguna convención; es una capa aparte.
- CTEK: programa internacional de HALO (40 unidades por año, contribución 45%, 8 años, WACC 14%), X = C$3 M, T = 2, sigma 60%: C$0,135 por acción en bajista y base. Valor esperado +29% -> +45%.
- LITE: CPO a escala por encima del base (US$4.000 M de ventas, EBIT 30%, 12 años, WACC 13,6%), X = US$2.500 M, T = 3, sigma 50%: US$20,5 por acción en bajista y base. Valor esperado −52% -> −49%.
- Supuestos de las opciones en borrador; ver sensibilidad en resultados/opciones_reales/.

## 2026-12-15: opciones reales para GG y NBIS
- GG: opción de completar Summit a plena capacidad (por encima del +10% del base). PEA 2022 con 40% de recorte por reapertura
  (~5.700 oz Au + 266.000 oz Ag por año), oro US$3.500 y plata US$40, menos lo que ya cuenta el base; margen EBIT 30%, impuesto 25%,
  7 años, k = WACC de la ficha (16,9%), X = US$10 M (resto del capex del PEA), T = 1,5 años, σ = 50%. Precio actualizado a C$2,30
  (USDCAD 1,4426) solo en esta prueba. No se modela la extensión de vida de Galaxy porque el residual perpetuo ya la cuenta.
- NBIS: opción de construir 1 GW más que el base (sitios propios 2027-2030). US$20 M de ventas por MW, margen 22%, impuesto 21%,
  15 años, k = WACC de la ficha (9,6%), X = 1,4 x ΔVentas (tasa neta de la ficha), T = 3 años, σ = 60%. Precio US$84,40.
  El VPN del proyecto hoy es negativo (−US$0,7 mil M): todo el valor es flexibilidad, muy sensible a σ y a los flujos.
- Ambas se suman solo a Bajista y Base (el Alcista ya incluye Summit plena / más capacidad). Motivo: pedido del usuario de
  probar opciones reales en GG y NBIS. La ficha publicada no cambia.

## 2026-12-15: opciones reales para MELI, UBER, NU y NVO
- MELI: Mercado Pago como banco a escala. US$20 mil M de cartera adicional, capital 15% (X = US$3 mil M), ROE 25%, 15 años,
  k = 14,2%, T = 3, σ = 45%. Se suma a los tres escenarios. Precio US$1.424.
- UBER: plataforma de flotas autónomas. US$8 mil M de ventas adicionales, margen 20%, impuesto 23%, 15 años, k = 10,7%,
  X = US$6 mil M, T = 4, σ = 60%. Solo en el Base (el Bajista es desintermediación por AV y el Alcista ya la incluye). Precio US$60,23.
- NU: Nu en EE.UU. 15 M de clientes x US$40 de utilidad, 15 años, k = 12,2%, X = US$2 mil M, T = 3, σ = 70%. Los tres escenarios.
  Precio US$12,54.
- NVO: amicretina. Ventas pico US$10 mil M, margen 40%, impuesto 22%, ponderado por 65% de éxito de fase 3, 10 años, k = 8,5%,
  X = US$5 mil M, T = 3, σ = 55%. Bajista y Base. Precio US$39,51.
- Motivo: pedido del usuario. Las fichas publicadas no cambian; los precios se actualizan solo en esta prueba.

## 2026-12-15: MELI como cartera de opciones
- A la opción bancaria se suman tres más, valuadas una por una y sumadas (techo: supone independencia):
  publicidad fuera del sitio (US$3 mil M de ventas, margen 40%, X = US$1,5 mil M, T = 3, σ = 50%, Bajista y Base);
  logística para terceros (US$4 mil M, margen 10%, X = US$2,5 mil M, T = 3, σ = 45%, Bajista y Base);
  ecosistema completo en Chile y Colombia (US$3 mil M, margen 10%, X = US$1,5 mil M, T = 4, σ = 55%, los tres).
  Todas a 15 años, impuesto 28%, k = 14,2%. Tamaños estimados [I]: MELI no publica ventas de publicidad ni de logística.
- Comparación: un punto de margen del escenario base mueve el valor esperado ~US$56 por acción.
- Motivo: el usuario señaló que con una sola opción no se ven las demás que tiene MELI.

## 2026-12-15: Asana (ASAN), ficha v2
- Precio US$7,55 (TradingView), 240 M de acciones diluidas (A + B + RSU), ventas TTM US$846,4 M, EBIT GAAP normalizado
  −US$113,5 M (sin reestructuración ni costos de StackAI; la SBC de 22,6% queda como gasto), caja neta US$286 M, beta 0,99,
  impuesto 21%, inversión 0% (base), +10% (bajista), −10% (alcista).
- Escenarios: Bajista 30% (margen GAAP 3%), Base 50% (13%), Alcista 20% (20%); rampa de margen a 5 años, trayectorias explícitas.
- Escudo fiscal: NOL federal US$1.588 M con la misma función que CTEK (`escudo_fiscal`, 14 años), multiplicado por 0,60
  (parte del resultado en EE.UU.). No se modelan límites de la sección 382.
- Motivo: pedido del usuario. Investigación: resultados/asan/research_ASAN.md.

## 2026-12-15: Sterling Infrastructure (STRL), ficha v2
- Precio US$293,5, 30,5 M de acciones, ventas TTM US$4.313 M, EBIT GAAP TTM US$784 M (18,2%), deuda neta ajustada ~US$140 M
  (deuda 250, caja 110: solo la mitad de la caja de las JV), beta 2,03 acotada a 1,8, impuesto 25%.
- Escenarios con el ciclo de data centers (pedido del usuario, gráficos de Apollo/Carnegie sobre demoras y capex como % del PIB):
  Bajista 30% (moratoria en Texas y recorte de capex: −5%, −10%, −20%, −10%, luego +3%; margen 8%, inversión 20%),
  Base 50% (pico 2028-29 y caída: +15%, +10%, +5%, −10%, −5%, luego +3%; margen 13%, inversión 12%),
  Alcista 20% (ciclo largo: +25% bajando a +3%; margen 16%, inversión 6%).
- Sensibilidad de demora: el base con 1 y 2 años de ventas corridas.
- Investigación: resultados/strl/research_STRL.md (transcripciones de llamadas solo vía resúmenes de segunda mano).

## 2026-12-15: qué descuenta el precio en la cadena de IA (src/implicito_ia.py)
- DCF inverso para 18 compañías de la lámina de Equity Taste (consenso Koyfin al 15-dic-2026), salteando TSM, AVGO, MU, NVDA,
  ASML, STRL y NBIS. Crecimiento de ventas a 10 años que justifica el precio con el margen EBIT de 12 meses; tasas impositivas
  (acotadas 10-25%) y de inversión (acotadas 0-1) de data/defaults_compania.csv, 18% y 21,7% si faltan; beta acotada 0,8-1,8 (sin
  beta de industria). CRWV: margen supuesto de 20% (pérdidas). CEG y VST: EBIT GAAP distorsionado por coberturas (problema conocido).
- Lectura relativa: por las convenciones (10 años, residual sin crecimiento, WACC 10-14%) los crecimientos implícitos son más
  altos que los que calcularía el mercado; sirven para ordenar, no como número absoluto.
- CORRECCIÓN (2026-12-15, mismo día): TradingView (total_shares_outstanding) da una sola clase de acciones en compañías con
  varias (GOOGL solo la A: 5.868 M de 12.149 M; DELL solo la C: 306 M de 624 M; también META, PLTR, CRWV, ORCL). Ahora se usan
  las acciones implícitas en la capitalización (market_cap_basic / precio). Crecimiento implícito corregido: GOOGL +3% -> +16%,
  DELL -4% -> +8%, META +19% -> +21%. Lo detectó el agente de escenarios de DELL. Es el mismo error que con Asana (Clase A).

## 2026-12-15: Alphabet (GOOGL) y Dell (DELL), fichas v2 con investigación en tres frentes (números, competencia, escenarios)
- GOOGL: 12.349 M de acciones (A+B+C + preferida convertible), EBIT normalizado 34%, caja US$174,7 mil M + SpaceX (~US$65 mil M)
  + Anthropic (~US$111 mil M) netos de impuestos como activos no operativos, deuda US$137,3 mil M, beta 1,20, tasa de inversión
  85-100% (joroba de capex no explícita: −US$17 en la sensibilidad). Cuatro escenarios: Disrupción IA 10% (margen 20%), Bajista 25%
  (26%), Base 45% (31%), Alcista 20% (34%). CAP 15 por la regla (ROIC mediano 30%).
- DELL: 631 M de acciones diluidas, EBIT TTM US$19,6 mil M (10,9%, de pico), deuda total US$38,5 mil M (incluye US$21,2 mil M de
  DFS sin netear sus cuentas por cobrar: no se cambia la convención), caja US$13,7 mil M, beta 1,51. Cuatro escenarios del ciclo de
  IA: Bajista 25% (4,5%), Base 45% (7,5%, pico en 2029 y −19%), Alcista 20% (9%), Pico temprano 10% (5,5%). CAP 10.
- Motor: calcular_v2 asigna el CAP por nombre de escenario (bajista/disrupción/pico 10, base = cap, alcista = cap+5) para fichas con
  más de 3 escenarios; con 3 escenarios en el orden habitual no cambia nada. El Excel admite hasta 5 escenarios.
- Revisión independiente en curso antes del veredicto.
- Revisión independiente (mismo día) y correcciones aplicadas:
  GOOGL: joroba de capex 2027-29 restada como extra por escenario (−US$19 a −34 por acción); Anthropic a precio de mercado
  (cotiza desde el 18-nov: ~US$190 mil M netos, antes US$111 mil M de libros); multas devengadas US$13,8 mil M a la deuda y otras
  acciones cotizadas US$6,7 mil M a la caja; textos de WACC (10,65%) y opciones (~US$3,1 ponderadas). CAP 20 queda como decisión
  pendiente (exige documentar la ventaja y beta de industria; daría ~US$190). Resultado: US$148,6 (−44%).
  DELL: en años de ventas en baja el capital de trabajo no libera caja (FY23-24 lo consumió): se anula la liberación con un extra;
  deuda sin arrendamientos (US$37,7 mil M), caja sin restringida más inversiones estratégicas (US$2,7 mil M); 623,5 M de acciones
  (mismo criterio que GOOGL); la tabla de demoras usa el mismo CAP y ajuste de intangibles que la ficha. Nota de DFS corregida.
  Resultado: US$165,4 (−45%). Márgenes del bajista (4,5%) y pico temprano (5,5%) debajo del piso histórico: se mantienen
  (cubren el riesgo de inventario con memoria cara, US$29,4 mil M).
