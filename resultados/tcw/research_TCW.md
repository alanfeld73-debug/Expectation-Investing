# Trican Well Service (TSX:TCW): insumos para la ficha de escenarios

Fecha de corte: 9-dic-2026. Moneda: CAD (millones salvo que se indique). Trican reporta bajo IFRS.
Marcas: [H] = hecho con fuente y fecha. [I] = inferencia o cálculo propio. [TV] = dato del scanner de TradingView (sin validar).
EBIT = "operating income" IFRS (Yahoo `EBIT`, después de SBC). EBITDA ajustado y FCF son medidas no IFRS de la compañía.
La definición de FCF de Trican es EBITDA ajustado - capex de mantenimiento - intereses - impuestos corrientes, antes de capital de trabajo y de capex de crecimiento. No es CFO - capex.

## Límites de acceso (leer primero)

- No pude abrir directamente las fuentes primarias. El proxy de la sesión rechazó (HTTP 403 o DNS) estos sitios: tricanwellservice.com, newsfilecorp.com (vía cantechletter/boereport), boereport.com, cantechletter.com, newswire.ca, globenewswire.com, sedarplus.ca, marketscreener.com, money.tmx.com, finance.yahoo.com (web), webull.com, theglobeandmail.com, stockanalysis.com, investing.com, macrotrends.net y web.archive.org.
- Sí funcionaron: (a) la API de Yahoo Finance `query1.finance.yahoo.com` (series fundamentales anuales 2022-2025 y trimestrales desde 2T-25, y precios); (b) el scanner de TradingView (historia anual de 20 años de ventas, EBITDA, utilidad, FCF y deuda, y trimestres); (c) el buscador web, que devuelve extractos de los comunicados (Newsfile, BOE Report, Barchart, Yahoo/GuruFocus, Quartr, Rigzone, Torys, pm.gc.ca, Rystad).
- Las cifras marcadas [H] que vienen de comunicados de la compañía se tomaron de esos extractos del buscador, que citan el comunicado original. Las URL son las del comunicado. Conviene cotejar contra el MD&A en SEDAR+ antes de fijar los números.
- No encontré: EBIT ni D&A de 2015-2021 (solo EBITDA y utilidad), el capex anual de 2015-2018 y 2020-2021, la contribución separada de Iron Horse a ventas y EBITDA, la guía de capex para 2027 (no la han publicado al 9-dic: el presupuesto 2026 salió el 1-dic-2025, así que el de 2027 puede salir cualquier día), el consenso de EBITDA para 2027 con fecha, ni la cuota de mercado por compañía en Canadá.

## 0. Resumen en una línea

[I] Es el mayor pressure pumper de Canadá, con el balance limpio y en la parte media-alta del ciclo. El TTM (ventas de 1.206, margen EBIT ~12%) está inflado por la compra de Iron Horse (ago-2025), no por crecimiento orgánico. Al precio actual (EV ~1.390) el mercado descuenta un margen EBIT perpetuo de ~13% sin crecimiento, más de lo que la empresa promedió en el ciclo completo.

## 1. Cifras

### 1.1 Serie anual 2015 a TTM (CAD M)

| Año | Ventas | EBITDA aj. (cía.) | EBITDA [TV] | EBIT | Utilidad neta | CFO | Capex | FCF = CFO - capex | FCF (def. cía.) |
|---|---|---|---|---|---|---|---|---|---|
| 2015 | 649,7 [TV] | n.d. | 16,0 | n.d. | -882,0 [TV] | n.d. | n.d. | 102,7 [TV] | n.d. |
| 2016 | 325,2 [TV] | n.d. | -69,8 | n.d. | -18,0 [TV] | n.d. | n.d. | -95,4 [TV] | n.d. |
| 2017 | 901,9 (reexpr.) / 929,9 [TV] | 183,3 [H] | 155,0 | ~+80 [I] | 14,2 [TV] | n.d. | n.d. | 103,3 [TV] | n.d. |
| 2018 | 864,5 (reexpr.) / 900,6 orig. [H] | 83,2 reexpr. / 89,5 orig. [H] | 77,7 | ~-40 [I] | -229,1 a -233,6 [H] | n.d. | n.d. | 25,5 [TV] | n.d. |
| 2019 | 636,1 [H] | 28,0 [H] | 32,8 | ~-85 [I] | -71,4 cont. [H] / -73,5 [TV] | n.d. | ~33 + 4 por incendio [H] | -4,6 [TV] | n.d. |
| 2020 | 397,0 [H] | 14,6 orig. / 20,3 reexpr. [H] | 15,8 | n.d. (muy negativo) | -229,0 [TV] | n.d. | n.d. | 58,0 [TV] | n.d. |
| 2021 | 562,5 [H] | 101,6 [H] | 87,8 | n.d. | 17,2 [TV] | n.d. | n.d. | 20,2 [TV] | 79,4 [H] |
| 2022 | 866,3 [H] | 188,5 [H] | 189,4 | 110,5 | 79,2 | 152,2 | 103,6 [H] | 48,6 | 157,0 [H] |
| 2023 | 972,7 | 235,6 [H] | 235,2 | 161,6 | 121,0 | 248,5 | 79,3 [H] | 169,2 | 161,6 [H] |
| 2024 | 980,8 | 219,2 [H] | 220,3 | 148,0 | 109,5 | 154,8 | 75,1 [H] | 79,8 | 137,1 [H] |
| 2025 | 1.096,2 [H] | 239,1 [H] | 253,6 | 152,3 | 112,2 | 167,6 | 62,9 [H] | 104,7 | 149,4 [H] |
| TTM 3T-26 | 1.205,9 | 253,8 [I: suma de trimestres] | 275,5 | 144,8 | 107,9 | 285,3 | 81,0 | 204,3 | 175,2 [I] |

Fuentes y notas:
- 2022-2025 y TTM: CFO, capex, EBIT y utilidad de la API de Yahoo (`fundamentals-timeseries`, TCW.TO, consultada el 9-dic-2026). TTM = 4T-25 + 1T a 3T-26.
- [H] 2025: comunicado anual del 18-feb-2026 (https://www.newsfilecorp.com/release/284402). Ventas 1.096,2 (+12%), EBITDA aj. 239,1 (EBITDAS 251,7), FCF 149,4 (C$0,77 por acción), capex 62,9 "mayormente mantenimiento y equipos auxiliares eléctricos".
- [H] 2023: comunicado anual del 21-feb-2024 (theglobeandmail/newsfile). EBITDA aj. 235,6, FCF 161,6, capex 79,3 (mantenimiento, actualización a Tier 4 DGB y auxiliares eléctricos).
- [H] 2021-2022: comunicados anuales del 23-feb-2022 (https://www.newsfilecorp.com/release/114647) y 22-feb-2023 (https://www.newsfilecorp.com/release/155875).
- [H] 2017-2019: comunicados anuales del 22-feb-2018 (globenewswire), 20-feb-2019 (https://www.newsfilecorp.com/release/42954) y 27-feb-2020 (https://www.newsfilecorp.com/release/52873). La utilidad bruta fue de 130,5 en 2017, 8,5 en 2018 y -44,6 en 2019. El EBITDA de 2018 reexpresado incluye 22,0 de gasto por fluid ends de acero inoxidable (cambio contable). La pérdida de 2018 incluye 76,1 de pérdida en la inversión en Keane y 134,0 de deterioro, sobre todo del goodwill de pressure pumping.
- [H] 2020: comunicado del 23-feb-2021 (energynow/newsfile). EBITDA aj. 14,6 después de 17,1 de indemnizaciones y 9,1 de deterioro de cuentas por cobrar, compensados con 14,1 de subsidio CEWS. Deterioro de activos no financieros: 163,4 (10,1 en 2019).
- [H] 2015: comunicado del 24-feb-2016 (boereport). Pérdida ajustada de -54,8 (C$-0,37 por acción). En 2015 vendió Rusia a Rosneft (C$197M) y el 16-mar-2016 vendió el pressure pumping de EE.UU. a Keane (US$200M más 10% de Keane). Los [TV] de 2015-2016 son de operaciones continuas (Canadá), reexpresados. Las ventas de 2014 con operaciones internacionales eran de ~2.704 [TV].
- [I] El EBIT de 2017-2019 es una estimación gruesa: utilidad bruta (que ya incluye D&A) menos ~45-50 de gastos de administración. No lo encontré publicado.
- La diferencia entre EBITDA aj. de la compañía y el de [TV] en 2025 (239 vs 254) y TTM se explica sobre todo por la SBC y otros ajustes. Yahoo informa SBC = 0, lo que es un error: la SBC de Trican es en su mayor parte liquidada en efectivo y se ve en la diferencia entre EBITDAS y EBITDA.

### 1.2 Últimos trimestres (CAD M)

| | 4T-25 | 1T-26 | 2T-26 | 3T-26 | 4T-26e (consenso [TV]) |
|---|---|---|---|---|---|
| Ventas | 322,7 | 330,3 | 214,6 | 338,3 | 332,6 |
| Ventas mismo trimestre del año anterior | 275,5 | 259,1 | 213,8 | 300,6 | 322,7 |
| EBITDA aj. (margen) | 73,4 (23%) | 70,1 (21%) | 22,6 (11%) | 87,7 (26%) | |
| EBITDAS aj. | 75,3 | 77,7 | 25,2 | 87,1 | |
| SBC implícita (EBITDAS - EBITDA) [I] | 1,9 | 7,6 | 2,6 | -0,6 | |
| EBIT (Yahoo) | 45,5 | 41,3 | -3,3 | 61,3 | |
| D&A (Yahoo) | 27,8 | 27,3 | 25,5 | 26,3 | |
| Utilidad neta (por acción) | 31,9 (0,15) | 30,3 (0,14) | -2,3 (-0,01) | 48,0 (0,23) | BPA 0,1675 |
| CFO (Yahoo) | 88,6 | 92,2 | 84,8 | 19,7 | |
| Capex (Yahoo) | 15,2 | 18,5 | 20,8 | 26,5 | |
| FCF (def. cía.) | 46,6 | 49,6 | 13,0 | 66,0 | |
| Recompras NCIB | 8,2 | 4,9 | 6,4 | 41,8 | |
| Dividendos | 11,6 | 11,6 | 11,5 | 11,2 | |
| Deuda neta (cía., sin leases) | 79,9 | 29,8 | ~-15 [I] | 50,3 | |

Fuentes: [H] comunicados del 18-feb-2026 (4T-25), 11-may-2026 (1T-26, https://www.newsfilecorp.com/release/297061), 28-jul-2026 (2T-26, https://www.newsfilecorp.com/release/306979) y 27-oct-2026 (3T-26, vía boereport y extractos de la llamada en webull/benzinga). EBIT, D&A, CFO y capex de la API de Yahoo. Consenso del 4T-26 del scanner de TradingView, consultado el 9-dic-2026.
- [H] 2T-26: primavera normal (breakup), junio lluvioso y la comparación contra un 2T-25 inusualmente fuerte, además de presión de precios e inflación de costos. La pérdida también se debe a más depreciación (Iron Horse), gastos en tecnología y SBC.
- [H] 1T-26: la compañía esperaba que el 1T fuera "el piso" de precios. 3T-26: la gerencia dijo que todavía ve "significant pricing pressure" en las licitaciones de los últimos meses. Octubre fue un mes récord, pero espera que todas las divisiones salvo cementación se frenen hacia fin de año y que el 4T quede por debajo del 3T.
- [I] El CFO del 3T-26 (19,7) quedó muy por debajo del FCF de la compañía (66,0) por acumulación de capital de trabajo, con un trimestre récord facturado al cierre. El CFO alto del 4T-25 al 2T-26 tuvo el efecto contrario. Por eso el FCF TTM de 204 [TV] (CFO - capex) sobrestima el FCF normal. La medida de la compañía da 175 y, restando el capex de crecimiento, la cifra normal se acerca más a ~150-160.

## 2. Balance, acciones y retorno al accionista

- [H] Al 30-sep-2026: 72,7 girados del crédito revolvente y caja de 22,4, o sea deuda neta de 50,3 sin leases. Liquidez disponible: 127,3. (Comunicado del 3T-26, 27-oct-2026.)
- Leases al 30-sep-2026: 29,1 según Yahoo (`CapitalLeaseObligations`). El comunicado muestra 21,6 de leases no corrientes, así que la diferencia sería la porción corriente. Deuda total en Yahoo: 101,1. Deuda neta con leases [I]: 101,1 - 22,4 = 78,7.
- Al 31-dic-2025 [H]: préstamos de 92,4, caja de 12,5 y deuda neta de 79,9.
- Acciones: 202,5 M al 30-sep-2026 (Yahoo `OrdinarySharesNumber`); 202,47 M [TV]. [H] Entre el 30-sep y el 27-oct-2026 recompró 517.900 más, así que hoy hay ~201,9 M. No encontré el detalle de opciones y PSU. [I] Usar ~203 M diluidas (las unidades de compensación se liquidan sobre todo en efectivo).
- Historia de acciones (Yahoo): 229,8 M (2022), 209,1 M (2023), 188,9 M (2024), 178,5 M (jun-2025), 210,8 M (dic-2025, por las 33,76 M emitidas para Iron Horse) y 202,5 M (sep-2026).
- NCIB [H]: en 9M-2026 recompró 8.508.300 acciones a C$6,25 en promedio (~53,2), de las cuales 6.866.100 en el 3T a C$6,09. NCIB renovada del 5-oct-2026 al 4-oct-2027 por hasta 18.057.151 acciones (~9% del total). La anterior era por 18.405.613.
- Recompras anuales (Yahoo): 69,0 (2022), 78,5 (2023), 95,0 (2024) y 54,7 (2025).
- Dividendo [H]: C$0,055 trimestral (0,22 al año, rendimiento de 3,4% a C$6,46; +10% desde feb-2026). Pagado: 34,3 (2023), 35,6 (2024), 41,6 (2025) y ~45 al año hoy. Lo reinició en 2023 después de no pagar en 2016-2022.
- [H] La política es destinar ~50% del FCF al accionista (llamada del 4T-25, feb-2026). En 2025 devolvió 96,3: 41,6 de dividendos y 54,7 de recompras.
- [I] EV = 1.308 de capitalización + 78,7 de deuda neta con leases = ~1.387 (TV: 1.386,6). EV/EBITDA aj. TTM: 5,5x. EV/EBIT TTM: 9,6x. P/U TTM: 12,1x.

## 3. Adquisiciones y su efecto en el TTM

- [H] Iron Horse Coiled Tubing / Iron Horse Energy Services: contrato del 3-jul-2025, cierre el 27-ago-2025. Precio: C$77,35 M en efectivo más 33,76 M de acciones de Trican. Más de C$200 M en total al precio del 2-jul-2025 (Canadian Lawyer; Torys; Rigzone del 2-sep-2025). Trae 4 frac spreads y 10 unidades de coiled tubing, con experiencia en fractura integrada con coiled tubing en Alberta y Saskatchewan. Trican dijo que el múltiplo era "<3,0x EBITDA" con un acretivo de dos dígitos y deuda neta/EBITDA pro forma <0,5x (comunicado del 3-jul-2025). Su CEO, Tom Coolen, entró al directorio.
- [H] Yahoo registra 54,7 de `PurchaseOfBusiness` en 2025 (el efectivo neto de la caja adquirida, supongo).
- No encontré otras adquisiciones en 2026. [H] En la llamada del 4T-25 la gerencia dijo que evalúa más compras manteniendo un balance conservador.
- Efecto en el TTM [I]:
  - El TTM (4T-25 a 3T-26) tiene 4 trimestres completos de Iron Horse; el FY2025, ~4 meses.
  - Los TTM comparables: 1.049,0 sin Iron Horse (4T-24 a 3T-25) contra 1.205,9 ahora, +15%.
  - Por trimestre: 1T-26 +71,2 (+27%), casi todo atribuido por la compañía a Iron Horse; 2T-26 +0,8 (plano, aun con Iron Horse); 3T-26 +37,7 (+13%, y el 3T-25 ya tenía ~1 mes de Iron Horse).
  - [I] Si Iron Horse aporta ~C$50-70 M por trimestre activo (~C$180-230 M al año), las ventas orgánicas del TTM fueron planas o algo negativas. **El salto de ventas es por M&A, no por mercado.** Para la proyección, tomar como base ~1.200-1.215 (FY2026e) ya con Iron Horse y no extrapolar el +10-15%.
  - [I] Margen: el margen EBITDA aj. TTM (21%) está por debajo del de 2023 (24%). Iron Horse no compensó la presión de precios y la inflación de costos. La D&A subió de ~77 a ~107 al año (amortización de la asignación del precio de compra), y por eso el margen EBIT bajó de 16,6% (2023) a 12,0% (TTM).

## 4. Ítems no recurrentes en el TTM

- [H] Yahoo `TotalUnusualItems`: -0,7 (4T-25), -0,2, -0,8 y -0,2 (2026), o sea ~-1,9 en el TTM. No son materiales.
- [H] La SBC es volátil porque se marca al precio de la acción: 7,6 en el 1T-26 y -0,6 en el 3T-26 (reversión por la caída de la acción). Ya está en el EBIT y por convención de la firma es gasto. [I] La SBC normal es ~8-12 al año.
- [H] Gastos de "technology initiatives" en 1T-2T-26: la compañía los mencionó como causa de la menor utilidad, sin cifra en los extractos. [I] Tratarlos como recurrentes (son parte de la estrategia de digitalización y eficiencia).
- [I] Estacionalidad y clima: el 2T-26 fue débil por la lluvia y el 2T-25 muy fuerte. Se compensa dentro de los 12 meses y no hay que ajustarlo.
- [I] Capital de trabajo: el CFO del TTM (285) incluye liberación de capital de trabajo. No usar 204 de FCF como base normal.
- [I] Tasa impositiva: 22,7% en el TTM (impuesto 31,6 sobre utilidad antes de impuestos de 139,4). En el 2T-26 hubo recupero (-1,6). En 2025 fue 24,1% (35,7/147,9) y en 2023, 23,9%. La tasa combinada de Alberta es 23%.
- No se ven deterioros, ganancias por venta de activos ni costos de transacción materiales en el TTM. Los costos de Iron Horse quedaron en el 3T-25, fuera del TTM. No pude confirmarlo en el MD&A.

## 5. Ciclo, márgenes, ROIC y sensibilidades

### 5.1 Márgenes y ROIC en el ciclo [I]

| Año | Margen EBITDA aj. | Margen EBIT | ROIC (NOPAT / capital invertido) |
|---|---|---|---|
| 2015 | ~2% [TV] | negativo | negativo (pérdida de -882 por deterioros) |
| 2016 | -21% [TV] | muy negativo | negativo |
| 2017 | 20% | ~9% [I] | ~5-6% [I] |
| 2018 | 10% | ~-5% [I] | negativo |
| 2019 | 4% | ~-13% [I] | negativo |
| 2020 | 4-5% | muy negativo | negativo |
| 2021 | 18% | ~3-5% [I] | ~2-4% [I] |
| 2022 | 22% | 12,8% | ~16% (110,5 x 0,76 / 534,5) |
| 2023 | 24% | 16,6% | ~24% (161,6 x 0,76 / 517,1) |
| 2024 | 22% | 15,1% | ~23% (148,0 x 0,76 / 488,4) |
| 2025 | 22% | 13,9% | ~15% (152,3 x 0,76 / 788,2, con Iron Horse) |
| TTM | 21% | 12,0% | ~14% (144,8 x 0,77 / ~790); 13,3% [TV] |

Capital invertido de Yahoo (`InvestedCapital`). Las estimaciones de EBIT de 2017-2021 son gruesas (no encontré la D&A).
- [I] **Promedio del ciclo 2015-TTM:** margen EBIT de ~3-5% con unos 6 años de pérdidas (2015-2016 y 2018-2020) y 5 años buenos (2022-2026). El ROIC promedio queda en ~5-8%, por debajo del WACC. Sin los años de pérdidas, el margen EBIT en la fase alta ronda 13-16%.
- [I] ¿Por qué el ciclo que viene podría ser mejor que el de 2015-2020? (1) El capital está disciplinado: la industria no está construyendo flotas nuevas en Canadá. (2) Hubo consolidación: STEP pasó a manos privadas en dic-2025, Iron Horse fue absorbida y quedan Trican, Calfrac y algunos privados. (3) La demanda de gas para LNG es estructural (fase 1 de LNG Canada en marcha y fase 2 aprobada). (4) Trican no tiene deuda importante. El argumento en contra: el negocio sigue siendo commodity, y en 2026 hubo presión de precios con un mercado con exceso de HHP aun con petróleo alto.

### 5.2 Sensibilidades

- [H] Gas y LNG: LNG Canada (Shell y socios) tomó la decisión final de inversión de la fase 2 el 29-sep-2026: $33 mil millones (cifra de pm.gc.ca, presumiblemente CAD), dos trenes más, de 14 a 28 Mtpa, con operación comercial "a principios de la década de 2030". TC Energy aprobó la fase 2 de Coastal GasLink. (pm.gc.ca, 29-sep-2026; World Oil, 29-sep-2026). Entre los proyectos menores (que no son de la compañía) están Cedar LNG y Woodfibre LNG (energiesmedia, oct-2026).
- [I] Para Trican, la fase 2 implica más perforación y fractura en el Montney entre ~2028 y 2031 (los pozos se completan antes del arranque). En el escenario base es un empuje de demanda para 2028-2031, más que para 2027.
- [H] Precios: AER (sep-2026) proyecta WTI de US$73/bbl en 2027 y US$70 en 2028, y Henry Hub de US$3,85/MMBtu en 2027. AECO promedió C$1,74/GJ en 2025. Advantage Energy cubrió AECO a C$3,10/mcf para nov-2026 a mar-2027 (presentación del 30-jul-2026). Rystad dice que en 2S-2026 hubo un repunte de actividad por precios más altos "después de la guerra EE.UU.-Irán".
- [H] Actividad: Baker Hughes contaba 237 equipos en Canadá en la semana al 4-dic-2026. Para 2027, la CAOEC proyecta 5.900 pozos (contra ~6.559 en 2026, -10%) y 205 equipos activos (contra 218). Rystad espera +4-5% de perforación y pressure pumping en 2027 y +11% de demanda de HHP para 2030. Enserva: +4% de perforación en 2027 y +7% en pozos de gas. (Rystad, dic-2026; Western Standard y BNN Bloomberg, 23-nov-2026; RBN Energy.) Las fuentes no coinciden en la dirección.
- [H] Exceso de HHP y éxodo a EE.UU.: según Rystad (dic-2026), varias empresas canadienses mandaron o van a mandar flotas a EE.UU., donde los precios son mejores. Si se van ≥150.000 HHP por un tiempo largo, el mercado canadiense quedaría "más ajustado que en años". [I] Es un catalizador de precios para 2027 si se concreta.
- [I] Elasticidad operativa: entre 2023 y el 2T-26, cada punto de margen EBITDA equivale a ~C$12 M de EBITDA. En el 2T, un trimestre malo bajó el margen EBITDA de 21% a 11%. En una recesión (2019-2020) las ventas caen 40-60% y el margen EBITDA se va a ~4%.
- [I] Mezcla: con cementación (más estable, ligada al conteo de pozos), coiled tubing y fractura, Trican está ~60-70% expuesta a gas y líquidos del Montney y el Duvernay, y cada vez más a petróleo pesado y SAGD (la gerencia habló de "expansión hacia petróleo pesado y SAGD" en la llamada del 3T-26).

### 5.3 Flota y tecnología

- [H] Cinco flotas activas Tier 4 Dynamic Gas Blending con 210.000 HHP en Tier 4 DGB (comunicado del 1T-26). Más de 75 motores Caterpillar 3512E DGB Tier 4 (caso de estudio de Caterpillar).
- [H] Iron Horse sumó 4 frac spreads (fractura con coiled tubing) y 10 unidades de coiled tubing. La gerencia habla de "dos divisiones de fractura" y cuatro divisiones en total (llamada del 3T-26).
- [H] Flota de gas natural: "la primera flota de Canadá 100% a gas natural, continua y de servicio pesado" (bombas Caterpillar 3520 de alto caudal). ~C$40 M en el presupuesto 2026. Primer despliegue en el 4T-26 y la flota completa en 2027 (comunicados del 1-dic-2025 y del 27-oct-2026).
- [H] Tres sets de equipos auxiliares eléctricos y un cuarto en construcción para el 3T-26 (1T-26). Cementación híbrida en desarrollo (llamada del 4T-25).
- [H] Kimberlite Research (2026) dice que se percibe a Trican como el líder en cuota con precio y desempeño "justos". Un tercero cita una cuota del 75% en el Duvernay en ciertas líneas de servicio (sin verificar).
- No encontré el total de HHP de la compañía (incluidos diésel Tier 2 y frac spreads activos y ociosos), el número de unidades de cementación ni la cifra exacta de flotas activas.

## 6. Competencia y ventaja

- [H] Calfrac (TSX:CFW): ventas TTM de 1.390 [TV] (con Argentina; vendió Rusia antes), margen EBIT TTM de 6,4% [TV], EV/EBITDA de 3,5x [TV]. Su historia muestra márgenes más bajos y deuda alta.
- [H] STEP Energy Services: privatizada por ARC Financial a C$5,50 por acción, con cierre el 16-dic-2025 y salida de la bolsa (Business Wire / BOE Report, dic-2025). Ya no publica resultados.
- [H] Otros: Halliburton y Liberty (presencia en Canadá con precio premium según Kimberlite) y privados regionales. Iron Horse ya es parte de Trican.
- [I] Ventaja: modesta y de escala. (1) Es el mayor jugador, con densidad de flota y logística en la WCSB (arena, químicos, talleres). (2) Tiene una flota relativamente moderna (Tier 4 DGB y gas natural) que baja el costo de combustible del cliente y le da preferencia con los operadores grandes de gas. (3) Tiene el mejor balance del sector, lo que le permite invertir en el ciclo bajo y comprar activos baratos (Iron Horse a <3x EBITDA). (4) Integra servicios (cementación, coiled tubing y fractura).
- [I] No es una ventaja de precio: en 2026 aceptó baja de precios. Los ROIC de 23-24% de 2023-2024 fueron cíclicos (mercado ajustado después de 5 años de desinversión), no estructurales. **CAP sugerido: corto (3-5 años); no usar la beta mediana de la industria por ventaja documentada.** El ROIC TTM de ~14% está apenas por encima del WACC (~9%).

## 7. Guía de la gerencia y consenso

- [H] Presupuesto de capex 2026: C$122 M, "mayormente mantenimiento", con ~C$40 M de crecimiento para la flota a gas natural (comunicado del 1-dic-2025). [I] Esto implica ~C$80 M de mantenimiento (~7% de las ventas).
- [I] Capex de 9M-26 según Yahoo: 65,8. Si el presupuesto se cumple, el 4T-26 implicaría ~56 (o parte se pasa a 2027).
- [H] **2027:** al 9-dic-2026 no encontré el presupuesto de capex 2027 publicado. Cualitativamente, la gerencia espera que 2027 sea "busy", ve crecimiento continuo en la WCSB y expansión en petróleo pesado y SAGD, y la flota a gas natural completa estará lista en 2027 (llamada del 3T-26). [I] Esperar un presupuesto de C$90-120 M (mantenimiento ~80 más algo de crecimiento) en las próximas semanas.
- [TV] Consenso: ventas del "próximo año fiscal" de 1.208,3, que corresponden a FY2026 (el FY2026 no fue reportado todavía). Ventas del 4T-26e: 332,6. BPA del 4T-26e: 0,1675. BPA del próximo año fiscal: 0,536. Precio objetivo promedio: C$8,54. Recomendación: 1,43 (compra). **El "+10%" del scanner es FY2026 contra FY2025 e incluye Iron Horse: no es crecimiento para 2027.**
- [H] Consenso 2027 (Yahoo Finance, citado por buscador, sin fecha): ventas de ~C$1,28 mil millones (8 analistas, ~+5-6% sobre 2026e) y BPA de ~C$0,64 (6 analistas). Consenso de EBITDA 2026: ~C$274 M (7 analistas, rango de 248 a 310). Precio objetivo: C$8,38-8,46 (rango de 7,75 a 9,50). RBC subió a C$8,50 (13-may-2026) y BMO subió a Outperform con C$9,00 (may-2026).
- [I] Con FY2026e ≈ 1.215 de ventas y ~250-255 de EBITDA aj. (el 4T-26 por debajo del 3T según la guía), el consenso de 274 de EBITDA para 2026 parece optimista o desactualizado (de mayo).

## 8. Riesgos, catalizadores y qué vigilar

Riesgos:
1. Precio y sobreoferta de HHP en Canadá: la presión de precios durante 2026 con petróleo alto muestra poco poder de fijación de precios.
2. Ciclo de commodities: una caída del WTI por debajo de US$60 o del AECO por debajo de C$2 recortaría la actividad de petróleo y gas seco. Antecedente: 2019-2020 con ventas de -40% y EBITDA de ~4%.
3. Concentración en una cuenca (WCSB) y en pocos clientes grandes del Montney.
4. Inflación de costos (mano de obra escasa, combustible, arena) que no se traslada.
5. Riesgo de asignación de capital: más M&A pagado con acciones en la parte alta del ciclo (Iron Horse diluyó ~19%).
6. La CAOEC proyecta -10% de pozos en 2027: si acierta, 2027 sería plano o en baja.

Catalizadores:
1. Éxodo de flotas canadienses a EE.UU., que ajusta la oferta y sube precios en 2027.
2. Construcción de la fase 2 de LNG Canada y Coastal GasLink, con más perforación de gas en el Montney entre 2028 y 2031. Además, Cedar, Woodfibre y Ksi Lisims.
3. Flota 100% a gas natural en 2027: diferenciación y precio premium con operadores que usan su propio gas.
4. Recompras de hasta ~9% de las acciones al año (NCIB) a un FCF yield de ~12% (sobre 150-160 normal) más un dividendo de 3,4%.
5. Más consolidación: compra de activos privados con descuento.

**Tres cosas a vigilar:**
1. **Presupuesto de capex 2027 y su mezcla mantenimiento/crecimiento** (diciembre 2026 o enero 2027) y la guía de actividad del 1T-27.
2. **Margen EBITDA aj. del 1T-27 contra el 1T-26 (21%):** si el precio dejó de bajar, debería volver a ≥23-24%. Por debajo de 20%, el escenario bajista gana peso.
3. **Oferta de HHP en Canadá:** flotas que se van a EE.UU. (Rystad, empresas) y frac spreads activos de Trican y Calfrac, además del conteo de pozos del Montney y el ritmo de los proyectos de LNG.

## 9. Propuesta de escenarios a 10 años (2027-2036)

Base de partida [I]: ventas FY2026e de ~1.215 (9M reales 883,2 + 4T-26e de 332,6 [TV]). Margen EBIT FY2026e de ~12%. Tasa impositiva efectiva: **24%** (23% de Alberta combinado más algo de no deducibles; 24,1% en 2025 y 22,7% en el TTM). Capex de mantenimiento: ~7% de las ventas, similar a la D&A orgánica de largo plazo (la D&A de 9% incluye amortización de M&A).
Tasa de inversión incremental = (capex - D&A + Δ capital de trabajo + M&A) / Δventas. Referencias [I]: el capital de trabajo es ~15-18% de las ventas; Iron Horse costó ~1,0x sus ventas (~C$200+ M por ~C$200 M de ventas); una flota nueva cuesta ~C$40 M de capex por ~C$80-120 M de ventas al año. En las caídas, la inversión neta debería ser negativa (se libera capital de trabajo), y aplicar la misma tasa a Δventas negativas lo captura.

| | Bajista | Base | Alcista |
|---|---|---|---|
| Probabilidad | 30% | 50% | 20% |
| Crecimiento de ventas 2027-2036 (%) | -5, -15, -10, +10, +8, +5, -10, +5, +3, +2 | +5, +3, -8, +6, +5, +4, -6, +5, +4, +3 | +8, +10, +8, +5, -5, +6, +6, +4, -3, +4 |
| Ventas 2036 (CAGR) | ~1.094 (-1,0%) | ~1.479 (+2,0%) | ~1.833 (+4,2%) |
| Margen EBIT de ciclo (promedio 10 años) | 6% (rango anual de 0% a 12%) | 11% (rango de 7% a 15%) | 14% (rango de 11% a 17%) |
| Tasa de inversión incremental | 50% | 35% | 30% |
| Tasa impositiva | 24% | 24% | 24% |
| Tesis | Sobreoferta de HHP y ciclo bajo 2027-2029 (CAOEC: menos pozos; petróleo a US$60): vuelve el patrón de 2019-2020 sin pérdidas tan grandes por el balance limpio | Ciclo normal de 2-3 años con la WCSB plana y LNG que sostiene el gas a partir de 2028; Trican mantiene su cuota y márgenes medios cerca de los de 2024-2026 menos un descuento cíclico | La fase 2 de LNG Canada y otros proyectos de LNG más el éxodo de HHP a EE.UU. ajustan el mercado; la flota a gas y la consolidación devuelven márgenes como los de 2023 (EBIT de ~16%) la mayor parte de la década |

Notas a los escenarios [I]:
- Base rates: el sector no tiene crecimiento de largo plazo. Trican pasó de ~2.310 en 2011 (con internacional) a 1.096 en 2025; Calfrac pasó de 2.497 en 2014 a 1.388 en 2025 [TV]. Por eso un CAGR de más de 4% ya es optimista y se asigna solo 20%.
- El margen de ciclo de la base (11%) queda por debajo del TTM (12%) y del promedio 2022-2026 (~14%). Refleja que los años de 2015-2021 tuvieron pérdidas, pero con una industria más consolidada y disciplinada que entonces. Si el comité prefiere el promedio histórico completo (~4%), el bajista ya queda cerca.
- Chequeo inverso [I] con WACC ≈ 5,0% (UST 10 años al 7-dic-2026) + 0,8 (beta 5 años de 0,51 [TV], acotada al piso de 0,8) x 5% = ~9,0% y residual NOPAT/WACC sin crecimiento: el EV de ~1.387 equivale a un NOPAT perpetuo de ~125, o sea un margen EBIT de ~13,6% sobre 1.215 de ventas, sin crecimiento. El precio descuenta márgenes de mitad de ciclo alto en forma permanente. La base (11% con crecimiento de 2%) debería salir por debajo del precio y la alcista por encima. La compra depende de creer en un margen de ciclo de ≥13%.
- Para el modelo: usar el modelo FCF estándar (no RAMP). Para la ficha, revisar la sensibilidad de la beta: con la beta real (~0,5), un WACC de ~7,5% movería el valor ~+20%.

## 10. Datos de mercado

- [TV] Precio C$6,46 (cierre del 8-dic-2026, coincide con la API de Yahoo), capitalización de 1.307,9, máximo/mínimo de 52 semanas de 8,40/5,53, beta de 5 años de 0,51, variación anual de +2,4%. Volumen promedio de 30 días: ~0,7 M de acciones, es decir ~C$4,5-4,8 M por día.
- Precio mensual de cierre en 2026 (Yahoo): ene 6,99; mar 7,31; may 7,46; jul 5,92; sep 5,98; oct 6,99; nov 6,39; dic 6,46.
- Contraste con el scanner del pedido: ventas TTM de 1.206 ✔; utilidad de 108 ✔; FCF de 204 ✔ (CFO - capex, inflado por capital de trabajo, ver §1.2); margen EBIT de ~14% [TV] contra 12,0% calculado con el EBIT de Yahoo (TV parece usar un EBIT antes de algunos cargos o el `OperatingIncome` de 146,7, que da 12,2%; no pude reconciliar el 14%); ROIC de 13% ✔ (~14% propio); dividendo de 3,4% ✔; consenso de "+10%" = FY2026 contra FY2025 con M&A, no 2027.
