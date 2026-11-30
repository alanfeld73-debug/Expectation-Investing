# GTBIF: Green Thumb Industries Inc. (CSE: GTII; OTCQX: GTBIF)

Fecha: 30-nov-2026. Marcas: [H] hecho con fuente, [I] inferencia propia, [TV] dato del scanner de TradingView (sin validar).
Moneda: la compañía reporta en **USD** (US GAAP, presenta 10-K/10-Q/8-K en la SEC, CIK 1795139). No hace falta convertir. En la CSE cotiza en CAD: CAD 8,80 / USD 6,20 implica 1 CAD ≈ 0,7045 USD (Yahoo, cierre 30-nov-2026).

**Fuentes primarias consultadas:** comunicado del 3T26 (8-K, 4-nov-2026), 10-Q al 30-sep-2026, comunicado del 4T25/FY25 (8-K, 25-feb-2026) y companyfacts XBRL de la SEC. Todos bajados con curl desde sec.gov. Lo que dijo la gerencia en la llamada (guía del 4T, prioridades del Tesoro) viene de resúmenes secundarios, porque la transcripción estaba detrás de un muro de pago.

## 1. Cifras financieras (USD M)

| Concepto | FY2025 | TTM a sep-26 | 3T26 | Fuente |
|---|---|---|---|---|
| Ventas | 1.175,3 (+3,4%) | 1.242,4 | 324,4 (+11,3% a/a) | [H] 8-K FY25, 10-Q 3T26. TTM [I] = 4T25 311,1 + 9M26 931,3 |
| Utilidad bruta (margen) | 574,9 (48,9%) | 569,6 (45,8%) | 146,8 (45,2%) | [H]. Desde el 4T25 el COGS incluye el fee de licencia a RYTHM |
| EBIT GAAP (margen) | 137,7 (11,7%) | 104,8 (8,4%) | 25,1 (7,7%) | [H]. TTM [I] = 19,0 + 85,8 |
| EBITDA normalizado (no GAAP) | 348,4 (29,6%) | n.d. | 89,4 (27,6%) | [H]. Excluye SBC, costos de transacción y el fee de licencia |
| SBC | 44,9 | ~42 | 10,4 | [H]. Por convención la tratamos como gasto (ya está dentro del EBIT GAAP) |
| D&A | 145,4 | ~156 | 34,2 | [H]. El 4T25 tuvo D&A de 56,3 contra ~30 por trimestre (sin explicación encontrada) |
| Utilidad neta atribuible | 114,2 | 98,7 | −4,8 | [H]. Ver no recurrentes: incluye la ganancia por valor razonable de warrants de RYM |
| Impuesto contable | 147,3 | 134,0 | 28,1 | [H]. Es mayor que el resultado antes de impuestos recurrente por la 280E y la reserva por posiciones fiscales inciertas |
| Impuestos pagados en caja | n.d. | 20,0 (9M26) | | [H] 10-Q, información complementaria de flujo de caja (9M25: 22,1) |
| Flujo operativo (CFO) | 294,9 | 253,1 | 58,3 | [H]. TTM [I] = 90,0 + 163,1 |
| Capex | 81,1 | 74,0 | | [H]. TTM [I] = 14,7 + 59,3 |
| FCF (CFO − capex) | 213,8 (18,2%) | 179,1 (14,4%) | | [I]. **Inflado** porque el impuesto contable no se paga (ver §4) |

- **Acciones** [H] al 2-nov-2026: 198,08 M subordinadas + 25.561 de voto múltiple + 186.690 súper voto. [I] Las MVS y SVS convierten 100:1, así que el equivalente es **≈219,3 M** (coincide con el promedio ponderado del 3T de 218,6 M). Potencialmente dilutivos [H]: 6,94 M opciones, 9,55 M RSU y 0,24 M warrants.
- **Precio:** USD 6,20 (OTC) y CAD 8,80 (CSE), cierre del 30-nov-2026 [Yahoo]. Rango de 52 semanas: USD 5,50–10,43.
- **Market cap:** ≈ **USD 1.360 M** [I] (TV 1.355 M [TV]). EV ≈ USD 1.320 M antes de los ajustes de §6.
- Recompras [H]: desde 2023 recompró 29,5 M de acciones por USD 203,4 M (precio promedio USD 6,90), más de USD 80 M en 2026. Hay un nuevo programa de USD 50 M hasta el 22-sep-2027.

## 2. Ítems no recurrentes
- [H] 4T25: **+USD 125,9 M** de ajuste por valor razonable de warrants de parte relacionada (RYM), en otros ingresos. Explica casi toda la utilidad neta de 2025 y del TTM. Sin ese ítem, la utilidad TTM queda en torno a cero o es negativa [I].
- [H] 3T25: ganancia por venta de PI y del negocio de cáñamo a RYTHM de **+USD 29,9 M** (9M25), más USD 55,1 M cobrados en efectivo.
- [H] Costos de adquisición, transacción y otros no operativos: USD 13,5 M en FY25; USD 4,8 M en el 2T26 y USD 4,0 M en el 3T26.
- [H] **Fee de licencia a RYTHM** registrado en COGS: USD 6,8 M en el 4T25 y USD 15,75 M por trimestre en 2026. El 31-mar-2026 se modificó a un fijo de **USD 70 M anuales**, con un ajuste anual de 2 veces el IPC. **No es no recurrente**: es un costo permanente mientras siga el acuerdo [I]. Bajó el margen bruto de ~50% a ~45%.
- [H] Consolidación de RYM desde el 10-oct-2026, por la eliminación del límite de 49,99% en las notas convertibles y los warrants. GTI tiene ~33% económico. Desde el 4T26 las cifras **no son comparables**: el fee se elimina en la consolidación, entran las ventas y costos de RYM y aparece un interés minoritario del ~67% [I].
- [H] Impuestos: la provisión del 3T26 bajó a USD 28,1 M (contra 49,1 M) por la orden del DOJ que pasó el cannabis medicinal a Schedule III. La tasa efectiva puede ser "muy variable" hasta que el Tesoro emita guías.

## 3. Guía y metas
- [H, secundaria] Ventas del 4T26 planas o levemente menores contra el 3T, por presión de precios (llamada del 4-nov-2026). El 4T25 había guiado un 1T26 con caída de un dígito medio por estacionalidad.
- [H] No hay guía anual de ventas, margen ni capex. Prioridades declaradas: inversiones de crecimiento, M&A y recompras.
- [H] Catalizadores de mercado: uso adulto en Virginia desde **julio de 2027**, donde ya tiene presencia medicinal. Licencia condicional en **Texas**. Nueve aperturas RISE desde el 2T26, cinco de ellas en Florida. Comparables +3,0% en el 3T26 (108 tiendas), el primer dato positivo desde el 3T24.
- [H] Registros de la DEA para ciertas licencias medicinales bajo el nuevo marco de Schedule III.

## 4. Estimaciones para el modelo (USD; la tasa de inversión se aplica sobre ΔVentas)

Base de ventas año 0: FY2026E ≈ **USD 1.250 M** [I] (9M 931 + 4T ~318), sin RYM.

**Fee de licencia y RYM.** Para valuar al accionista de GTI conviene mantener el fee de USD 70 M como costo (el ~67% va a minoritarios de RYM) y sumar la participación en RYM como activo no operativo (§6). No conviene usar las cifras consolidadas desde el 4T26 sin restar el interés minoritario [I].

**Impuesto (280E).** [I] Bajo la 280E el impuesto se calcula sobre la utilidad bruta. El impuesto contable TTM (USD 134 M) equivale al 23,5% de la utilidad bruta y a **>120% del EBIT GAAP**. Con t sobre EBIT, una tasa "real" del 100% destruye el valor. Pero el impuesto pagado en caja es de solo ~USD 27 M/año: la compañía acumula pasivos (USD 203 M de beneficios fiscales no reconocidos y USD 43,6 M de impuesto a pagar). Tras la orden del 23-abr-2026 la 280E ya no aplica al negocio **medicinal** [H]. El negocio de **uso adulto** sigue alcanzado hasta que la DEA resuelva: la audiencia se hizo del 29-jun al 15-jul-2026 y no encontré decisión. El Tesoro y el IRS pusieron la guía de la 280E entre sus prioridades del año fiscal 2027 [H, secundaria].

| Supuesto | Bajista | Base | Alcista | Razonamiento |
|---|---|---|---|---|
| Crecimiento año 1 (2027) | 0% | +5% | +10% | [I] Bajista: compresión de precios y competencia del cáñamo con THC. Base: Minnesota anualizado, aperturas en FL/PA y comparables apenas positivos. Alcista: uso adulto en VA (jul-27), PA o FL y Texas |
| Crecimiento año 10 | 2% | 3% | 3,5% | [I] Categoría de consumo madura y regulada |
| Margen EBIT GAAP sostenible | 7% | 11% | 15% | [I] TTM 8,4% (con fee USD 70 M ≈ 5,6% de las ventas). FY24 19,7% sin fee. EBITDA normalizado ~28% − SBC ~3,4% − D&A ~12% − fee ~5,6% ≈ 7% hoy. Base: escala y menor presión de precios. Alcista: recuperación de precios o renegociación del fee |
| Tasa impositiva sobre EBIT | 60% | 55% años 1–3, luego 30% | 35% año 1, luego 27% | [I] Bajista: el uso adulto sigue en Schedule I y la 280E aplica al ~60–65% del negocio. Base: el uso adulto pasa a Schedule III hacia 2029–30. Alcista: guía favorable del Tesoro y reprogramación total en 2027 (21% federal + ~6% estatal) |
| Tasa de inversión (ΔVentas) | 20% | 20% | 20% | [I] Capex ~6% de las ventas, por debajo de la D&A (amortización de licencias adquiridas). Capital de trabajo chico. Sube si hay M&A |
| WACC | 11% | 10,5% | 10% | [I] Rf 4,85% (DGS10, 25-nov-2026) + beta 1,29 [TV] × 5% = Ke 11,3%. Deuda ~17% del EV a SOFR+500 (~9%). Sin prima país. Sugiero +0,5% en el bajista por iliquidez OTC y riesgo regulatorio |
| Probabilidad | 30% | 50% | 20% | |

- [I] **Control rápido con el DCF de la firma** (10 años, margen que converge en 4 años desde 8,4%, residual NOPAT/WACC, 219,3 M acciones, ajustes no operativos netos +USD 173 M de §6):
  bajista ≈ **USD 2,4**, base ≈ **USD 5,5**, alcista ≈ **USD 9,4** por acción. **Valor esperado ≈ USD 5,3, por debajo del precio (6,20).** Sin margen de seguridad.
- [I] Lectura de expectativas: con la base de impuestos y crecimiento, el precio de USD 6,20 descuenta un margen EBIT sostenible de **~13–14%**. Eso equivale a volver casi al margen de 2024 pagando el fee, o a que la reprogramación llegue antes de lo que supone la base. **El valor es muy sensible a la tasa impositiva:** cada 10 pp de t mueven ~USD 0,8–1,0 por acción.

## 5. Posición competitiva y riesgos
- [H] Fortalezas: marcas líderes según BDSA 2025 (RYTHM fue la marca de flor N°1 de EE.UU., Dogwalkers N°1 en pre-rolls y incredibles N°1 en chocolate). Integración vertical con 113+ tiendas RISE en 14 estados y balance con caja neta. [I] Es de los pocos MSO con FCF positivo sostenido y recompras.
- [I] Riesgos: (1) **compresión de precios** en mercados maduros (IL, PA, NJ) y competencia del cáñamo con THC, cuyas reglas "se están reescribiendo" [H]; (2) **280E y pasivo fiscal acumulado**: si el IRS reclama los USD 203 M de UTP más intereses, sale caja; (3) estructura con RYM, una parte relacionada que cobra un fee fijo e indexado a 2 veces el IPC y que ahora se consolida, lo que hace más opaca la lectura de márgenes; (4) cannabis sigue siendo federalmente ilegal para uso adulto (bancos, NASDAQ/NYSE vedados, no se puede listar en EE.UU.); (5) control: el fundador tiene súper voto; (6) liquidez OTC.
- [H] Tributario: la compañía advierte que la tasa efectiva "puede ser muy variable y no correlacionar con el resultado antes de impuestos".

## 6. Deuda neta / caja neta (30-sep-2026, USD M)
- [H] Caja 316,0. Deuda financiera total 277,3: senior 177,0 (línea Valley National de USD 200 M, SOFR+500, vence en sep-2029) y el resto en otros pagarés. **Caja neta ≈ +38,7** [I].
- [H] Otros pasivos que funcionan como deuda: beneficios fiscales no reconocidos (UTP) **203,5**; impuesto a pagar 43,6; contraprestación de adquisición a pagar 30,3. Arrendamientos operativos 277,2, que no resto porque su costo ya está en el EBIT.
- [H] Activos no operativos: participación del ~33% en RYM (valor contable 162,7) y notas convertibles de parte relacionada 72,0.
- [I] Para el modelo sugiero sumar **+173**: caja neta 38,7 + RYM 162,7 + notas 72,0 − 50% de la UTP (~100). Más conservador: solo la caja neta (+38,7), que baja el valor ~USD 0,6 por acción.

## 7. Value triggers y qué vigilar
- **Impuestos (el trigger principal):** (a) decisión final de la DEA sobre el uso adulto en Schedule III; (b) guía del Tesoro/IRS sobre la 280E y el prorrateo médico/adulto, y si la transición aplica a todo 2026; (c) resolución de la UTP de USD 203 M (reversión = ganancia; reclamo = salida de caja).
- **Ventas:** comparables (vigilar si el +3% se sostiene), uso adulto en VA (jul-27), PA y FL, licencia de Texas, precio por gramo en IL/PA/NJ y competencia del cáñamo.
- **Costos:** fee de licencia (USD 70 M + 2×IPC) y su tratamiento tras la consolidación; SG&A (+13% a/a en el 3T por compensaciones).
- **Inversión:** capex contra D&A, M&A y recompras (USD 50 M disponibles).
- Datos que faltan: TTM del EBITDA normalizado (falta el 1T26 desagregado) y el impacto de la consolidación de RYM en el 4T26 (se reporta en feb-2027).

## 8. Fuentes
- Comunicado 3T26 (8-K ex. 99.1, 4-nov-2026): https://www.sec.gov/Archives/edgar/data/1795139/000119312526447207/gtbif-ex99_1.htm
- 10-Q al 30-sep-2026 (4-nov-2026): https://www.sec.gov/Archives/edgar/data/1795139/000119312526447252/gtbif-20260930.htm
- Comunicado 4T25/FY25 (8-K ex. 99.1, 25-feb-2026): https://www.sec.gov/Archives/edgar/data/1795139/000119312526071507/gtbif-ex99_1.htm
- SEC companyfacts XBRL (consultado 30-nov-2026): https://data.sec.gov/api/xbrl/companyfacts/CIK0001795139.json
- Reprogramación (DOJ, 23-abr-2026) y audiencia de la DEA: Foley Hoag (abr-2026) https://foleyhoag.com/news-and-insights/blogs/cannabis-and-the-law/2026/april/cannabis-rescheduling-doj-treasury-and-dea-updates-since-the-april-23-order/ ; ABA https://www.americanbar.org/groups/tort_trial_insurance_practice/resources/committee-articles/federal-cannabis-rescheduling-status-update/ ; Crowe https://www.crowe.com/insights/tax-news-highlights/medical-marijuana-rescheduling-and-section-280e
- Llamada del 3T26 (resumen secundario): https://www.earningswhispers.com/transcript/GTBIF/Q32026 ; https://www.cantechletter.com/2026/11/this-is-my-top-u-s-cannabis-stock-analyst-says/
- Precio: Yahoo Finance chart API (GTBIF, GTII.CN), cierre 30-nov-2026. Beta y market cap: data/tv_scan_2026-11-30.json [TV].
