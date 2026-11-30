# V: Visa Inc. (NYSE:V)

Fecha: 30-nov-2026. Marcas: [H] hecho con fuente, [I] inferencia propia, [TV] dato del scanner de TradingView.
Ejercicio fiscal: cierra el 30 de septiembre. El último reportado es el **FY2026 (oct-25 a sep-26)**: 10-K presentado el 5-nov-2026. El TTM coincide con el FY2026, porque el 1T FY27 se publica a fines de enero de 2027.
Modelo: DCF de firma (FCF). NOPAT = EBIT GAAP x (1 - tasa), SBC como gasto, inversión = tasa x ΔVentas, 10 años, residual NOPAT/WACC.

## 1. Cifras financieras

| Concepto (USD M) | FY2025 | FY2026 = TTM | Fuente |
|---|---|---|---|
| Ingresos netos | 40.000 | 45.903 (+15%; +14% en moneda constante) | [H] comunicado 4T FY26 (27-oct-2026) y XBRL del 10-K |
| EBIT GAAP (resultado operativo) | 23.994 (60,0%) | 28.110 (61,2%) | [H] idem |
| Provisión por litigios (incluida en el EBIT) | 2.562 | 1.764 | [H] idem |
| Utilidad neta GAAP | 20.058 (50,1%) | 23.504 (51,2%) | [H] idem |
| Utilidad neta non-GAAP | 22.542 | 25.314 | [H] idem |
| EPS diluido GAAP / non-GAAP | 10,20 / 11,47 | 12,32 / 13,27 | [H] idem |
| Flujo operativo (CFO) | 23.059 | 23.728 | [H] idem |
| Capex | 1.482 | 1.671 | [H] idem |
| FCF (CFO - capex) | 21.577 (53,9%) | 22.057 (48,1%) | [I] cálculo. El CFO del FY26 incluye USD -2.040 M de pago de litigios acumulados |
| SBC (ya es gasto en el EBIT) | 897 | 928 | [H] idem |
| D&A | 1.220 | 1.403 | [H] idem |
| Tasa efectiva GAAP / non-GAAP | 17,1% / 17,7% | 16,3% / 17,9% | [H] idem. 4T26 non-GAAP: 18,4% |
| Gastos operativos non-GAAP | 12.906 | 14.919 (+16%) | [H] idem |

- Margen EBIT non-GAAP del FY26: (45.903 - 14.919) / 45.903 = **67,5%** [I].
- Margen EBIT GAAP histórico, FY19 a FY24: 65,3%, 64,5%, 65,6%, 64,2%, 64,3% y 65,7% [H] XBRL. Bajó a 60,0% en FY25 y a 61,2% en FY26 por litigios y severance.
- Drivers del FY26 [H]: volumen de pagos +9% (moneda constante), cross-border sin intra-Europa +12% (4T +14%), transacciones procesadas +9%. Data processing +17%, servicios +14%, internacional +8%, otros +40%. Los incentivos a clientes fueron USD 18.317 M (+16%).
- **Acciones** [H] 10-K, al 29-oct-2026: clase A 1.724.473.215; B-1 2,18 M (tasa de conversión 1,5400); B-2 0,49 M (1,4924); B-3 60,59 M (1,4773); C 9,08 M (x4). También hay preferidas convertibles.
  - Clase A as-converted sin preferidas ≈ 1.854 M [I]. Coincide con la market cap/precio de [TV].
  - Acciones diluidas promedio as-converted del 4T FY26: **1.882 M** [H]. Para el valor por acción recomiendo usar ~1.880 M.
- **Precio** USD 429,65 [TV, 30-nov-2026]. Market cap as-converted ≈ USD 808 bn [I]. EV ≈ USD 816 bn [I]. P/E GAAP 34,9x y non-GAAP 32,4x [I]. FCF yield 2,7% [I].

## 2. Ítems no recurrentes en el TTM (FY2026)
[H] según la conciliación non-GAAP del comunicado del 27-oct-2026:

| Ítem | Línea | Antes de impuestos (USD M) | Comentario |
|---|---|---|---|
| Provisión por litigios (MDL de interchange y otros) | Litigation provision | 1.724 (de 1.764 totales) | Gran parte es litigio "cubierto" por el plan de responsabilidad retrospectiva (RRP). Se financia con depósitos al escrow que bajan la conversión de las clases B (efecto económico equivalente a recomprar acciones A) |
| Severance | Personal | 563 | En FY25 fueron 213. Ya van dos años seguidos |
| Donación de inversiones a Visa Foundation | G&A | 282 | Sin efecto en caja |
| Costos de adquisición | Varias | 76 | Prisma/Newpay (Argentina), Featurespace y otras |
| Amortización de intangibles adquiridos | D&A | 229 | Es recurrente si siguen las compras. **No** recomiendo sumarla de vuelta |
| Ganancias en inversiones de capital | No operativo | 124 (ganancia) | No afecta el EBIT |
| Beneficio por impuesto diferido | Impuestos | 314 (beneficio) | Cambio en la tributación de EE.UU. sobre ganancias del exterior |

- Escrow [H]: en FY26 Visa depositó USD 1,3 bn en el escrow de EE.UU. (USD 405 M el 18-sep-2026). Al 30-sep-2026 el saldo era USD 628 M y el litigio acumulado USD 990 M (USD 3.033 M al 30-sep-2025). Del acumulado, USD 623 M corresponden a comercios que salieron (opt-out) del acuerdo de la clase de daños. Ya se cerraron acuerdos por ~96% del volumen de esos opt-outs.
- Provisión por litigios, FY17 a FY26 [H] XBRL `LossContingencyLossInPeriod`: 19, 607, 400, 11, 3, 868, 927, 462, 2.562 y 1.764. El promedio de 10 años es ~USD 760 M, cerca del 1,5-2% de los ingresos actuales [I]. **El litigio es recurrente en Visa**, así que no lo sacaría entero.
- **Override que sugiero** [I]: `adj_ebit = +2,0e9`. Sale de sumar severance, donación y costos de adquisición (921) y de reemplazar la provisión de 1.764 por una normal de ~1,5% de las ventas (~690), lo que suma otros 1.074. Queda un EBIT normalizado de ~USD 30,1 bn (**65,6%**), en línea con los márgenes GAAP de FY19-FY24.

## 3. Guía 2026-2027 y metas
- FY2027, dada en la llamada del 27-oct-2026 por el CFO Chris Suh. Viene de fuentes secundarias (Zacks, American Banker, transcripciones): [H*]
  - Ingresos netos ajustados con crecimiento "low double digits". El 2T FY27 sería el punto más bajo.
  - Opex ajustado "low double digits", algo por debajo del crecimiento de ingresos. Implica una leve expansión del margen.
  - EPS ajustado: de "low double digits" a "low teens". 1T FY27: crecimiento del EPS en el extremo bajo de "mid-teens".
  - Servicios de valor agregado (VAS): +20-25% en moneda constante (~30% en FY26).
  - Supone una macro estable y un consumidor resiliente. En FY27 se comparan contra los ingresos de marketing del Mundial y los Juegos Olímpicos.
- [H] Compra de **BioCatch** por USD 2,4 bn en efectivo (anunciada el 3-ago-2026). Cerraría antes de que termine el 2T FY27. Impacto menor en ingresos y USD 2,4 bn de "inversión" en FY27.
- No hay metas de mediano plazo formales [I].

## 4. Estimaciones para el modelo [I]
- Ventas TTM base: USD 45,9 bn.
- Crecimiento año 1 (FY27): **base 11%** (punto medio de "low double digits"), **bajista 7%**, **alcista 13%**.
- Crecimiento año 10: **base 6%** (volumen nominal ≈ PIB nominal global + migración del efectivo y nuevos flujos, menos presión de precio), **bajista 4%**, **alcista 7,5%**. El base rate de la SEC para mega-caps con crecimiento previo de 10-12% da pocas compañías por encima de 10% de CAGR a 10 años, lo que apoya un fade marcado.
- Margen EBIT sostenible (GAAP, con litigio normal): **base 65%**, **bajista 61%** (más incentivos a clientes, regulación de interchange y ruteo, mezcla VAS, litigio alto persistente), **alcista 67%** (apalancamiento operativo con opex por debajo de ingresos).
- Tasa impositiva: **base 18%**, rango 17-20%. Non-GAAP de 17,7-17,9% en FY25-26 y 18,4% en el 4T. El impuesto mínimo global y los cambios en FDII/GILTI empujan al alza.
- Tasa de inversión (sobre ΔVentas): **base 15%**, **bajista 25%**, **alcista 8%**.
  - Orgánica: capex - D&A ≈ USD 0,3 bn/año sobre ~USD 5-6 bn de ΔVentas, ≈ 5%. A eso se suma el crecimiento de incentivos prepagados (activo de client incentives: 7,3 → 8,6 bn).
  - Capital invertido operativo (equity + deuda + litigio acumulado - caja - inversiones - escrow): de 43,1 a 44,4 bn en FY26, ΔIC ≈ 1,24 bn = **21% de ΔVentas** con M&A de 0,7 bn incluido.
  - Con BioCatch (2,4 bn) en FY27, el ritmo de compras justifica 15% en el promedio de 10 años. El 10% actual del modelo subestima el M&A.
- Escenarios y probabilidades:

| Escenario | Prob. | g año 1 | g año 10 | Margen EBIT | Tasa | Inversión | Narrativa |
|---|---|---|---|---|---|---|---|
| Bajista | 25% | 7% | 4% | 61% | 20% | 25% | CCCA o remedios en el caso DOJ de débito. Stablecoins/A2A le sacan cross-border y B2B. Litigio sigue en 1,5-2,5 bn/año |
| Base | 50% | 11% | 6% | 65% | 18% | 15% | Guía FY27. VAS +20%. Litigio normal |
| Alcista | 25% | 13% | 7,5% | 67% | 18% | 8% | VAS y Visa Direct aceleran. Commerce agéntico y stablecoins pasan por Visa (tokenización). Opex por debajo de ingresos |

- El screen del 26-nov daba g implícita 14,4% con margen GAAP de 61,2%. Con margen normalizado de ~65,6%, la g implícita bajaría unos 1,5-2 pp [I, estimación no corrida]. Recomiendo volver a correr el modelo con `adj_ebit`.

## 5. Posición competitiva
- **Escala** [H, 10-K]: USD 18 trillones de volumen total en FY26, más de 5.000 millones de credenciales y más de 14.000 instituciones financieras.
- **Stablecoins**:
  - [H] El 10-K FY26 suma como riesgo que el GENIUS Act (jul-2025) y MiCA dan certeza regulatoria a las stablecoins, que "podrían disrumpir las redes existentes, en particular en cross-border, B2B y mercados con monedas inestables".
  - [H] Visa ya liquida en stablecoins. Run-rate anualizado por encima de USD 20 bn (+15x a/a) según el anuncio del 8-sep-2026 (The Block y comunicado de Visa). Medios secundarios citan más de USD 25 bn en la llamada del 4T. Más de 160 programas de tarjetas vinculadas a stablecoins.
  - [H] Visa es validador en algunas blockchains y se sumó a Open Standard (Open USD).
  - [I] USD 25 bn ≈ 0,14% del volumen de Visa. Por ahora es más opción que amenaza: Visa se posiciona como capa de orquestación y tokenización. El riesgo real está en cross-border (USD 15,3 bn de ingresos internacionales: ~24% del ingreso bruto antes de incentivos, o el equivalente a ~33% del neto) y en B2B.
- **Pagos cuenta a cuenta (A2A)** [H, 10-K]: Visa nombra como competencia los RTP, ACH/débito directo, P2P y redes nacionales (Pix en Brasil, UPI en India). Visa Direct y la compra de Newpay (red de pagos en tiempo real y Banelco en Argentina) son su respuesta [H]. [I] Pix y UPI ya muestran que el A2A con impulso estatal le quita débito doméstico. En EE.UU. el riesgo es menor en el corto plazo.
- **Regulación de interchange**:
  - [H] Regulation II (tope al interchange de débito de bancos grandes): el 26-oct-2026 el 8.º Circuito confirmó la anulación del tope de 21 centavos (Corner Post) porque la metodología de la Fed incluía costos no permitidos. El tope sigue vigente mientras la Fed reescribe la regla. Hay división con el 6.º Circuito (Linney's Pizza). La Fed también propuso bajar el tope con ajustes bienales.
  - [I] El efecto directo sobre los ingresos de red es acotado: el interchange va al emisor. El riesgo de segundo orden es el ruteo y los incentivos a emisores.
  - [H] Credit Card Competition Act reintroducida. El 10-K dice que no está claro que avance.
  - [H] Leyes estatales (Illinois) sobre interchange y uso de datos.
  - [H] El acuerdo con la Comisión Europea (2019) que limita el interchange cross-border en el EEE se extendió hasta 2029.
- **Litigios y antimonopolio** [H, 10-K]:
  - MDL 1720, clase de alivio cautelar (Injunctive Relief Class): hay acuerdo enmendado del 10-nov-2025 con aprobación preliminar del 9-jun-2026. Se pidió la aprobación final el 15-jul-2026.
  - Tres comercios atacaron el release prospectivo del acuerdo de daños. La corte lo declaró válido el 29-sep-2026 y hubo apelación el 1-oct-2026.
  - DOJ contra Visa por monopolización del débito (demanda del 24-sep-2024; moción de desestimación rechazada el 23-jun-2025): sigue en curso. Hay además class actions de débito.
  - La acción colectiva de accionistas fue desestimada sin opción a enmendar el 29-jun-2026.
- **Otros riesgos** [H]: el Banco Central de Brasil exige requisitos prudenciales (absorber pérdidas de liquidación de ciertos comercios).

## 6. Deuda neta, recompras y dividendos
- [H] Deuda: USD 22.071 M (2.716 corriente y 19.355 de largo plazo). Caja USD 12.938 M e inversiones USD 1.239 M (1.145 corrientes y 94 no corrientes). Escrow restringido USD 628 M (no lo cuento como caja libre). **Deuda neta ≈ USD 7,9 bn** [I], 0,26x EBITDA.
- [H] FY26: recompras por USD 20.451 M (~61 M de acciones a USD 335,49 promedio; 4T: 11 M a USD 369,12) y dividendos por USD 5.112 M. En total, retorno de USD 25,6 bn ≈ 109% del FCF [I]. Quedaban USD 24,4 bn autorizados al 30-sep-2026.
- [H] Dividendo trimestral subido 16% a USD 0,780 (pago 1-dic-2026). Yield ~0,7% [I].
- [H] En FY26 emitió USD 3,0 bn en bonos y repagó USD 5,6 bn.
- [I] La recompra neta, incluido el efecto "recompra" de los depósitos al escrow, baja el as-converted ~2-3% por año.
- [H] 8-K del 23-nov-2026: opción de performance al CEO por ~USD 50 M (378.940 acciones), con vallas de precio.

## 7. Value triggers y qué vigilar
- **Ventas**: volumen de pagos (9% cc), cross-border sin intra-Europa (14% en el 4T: lo más sensible a viajes y FX), VAS (guía +20-25%), crecimiento de incentivos a clientes vs. bruto (16% vs. ~15%).
- **Costos**: opex ajustado por debajo de ingresos (guía). Severance recurrente (dos años seguidos). Marketing (+37% en FY26).
- **Inversión**: M&A (BioCatch 2,4 bn; Prisma/Newpay; Featurespace, Pismo). Si el ritmo sigue en ≥2 bn/año, subir la tasa de inversión.
- **Catalizadores negativos**: remedios en el caso DOJ de débito; avance del CCCA; nueva regla de la Fed (Reg II) con tope más bajo y ruteo en e-commerce; litigio MDL residual; stablecoins en remesas y B2B.
- **Catalizadores positivos**: aprobación final del acuerdo de la clase de alivio cautelar (baja la incertidumbre); tokenización y commerce agéntico; liquidación en stablecoins que pase por Visa.
- **Señal de ruptura del supuesto base**: dos trimestres con cross-border < 8% y opex por encima de ingresos.

## 8. Fuentes
- Visa, comunicado de resultados del 4T y año fiscal 2026 (Ex. 99.1 del 8-K), 27-oct-2026: https://www.sec.gov/Archives/edgar/data/1403161/000140316126000126/q42026earningsrelease.htm
- Visa, 10-K FY2026, 5-nov-2026: https://www.sec.gov/Archives/edgar/data/1403161/000140316126000134/v-20260930.htm (portada con acciones, nota 5 sobre los RRP, nota 20 de asuntos legales, riesgos de stablecoins y regulación)
- Visa, 8-K del depósito al escrow (USD 405 M, nuevas tasas de conversión), 23-sep-2026: https://www.sec.gov/Archives/edgar/data/1403161/000140316126000121/v-20260918.htm
- Visa, 8-K de la opción de performance al CEO, 23-nov-2026: https://www.sec.gov/Archives/edgar/data/1403161/000140316126000143/v-20261118.htm
- SEC XBRL companyfacts (local): data/sec/companyfacts_0001403161.json (series de ingresos, EBIT y provisión por litigios FY17-26)
- Guía FY27 (secundaria): Zacks, "Visa Q4 earnings call highlights: FY27 outlook", oct-2026: https://www.zacks.com/stock/news/3017664/visa-q4-earnings-call-highlights-fy27-outlook-and-growth-priorities ; American Banker, oct-2026: https://www.americanbanker.com/payments/news/visa-says-you-can-thank-the-labor-market-for-strong-spending
- Stablecoins: The Block, 8-sep-2026: https://theblock.co/news/business/2026-09-08-visa-stablecoin-settlement-tops-20-billion-annualized-run-rate-up-more-than-15x-year-over-year-413749 ; Visa IR: https://investor.visa.com/news/news-details/2026/Visa-Accelerates-Stablecoin-Momentum-Adding-Five-Blockchains-for-Settlement/default.aspx
- Regulation II: Venable, nov-2026: https://www.venable.com/insights/publications/2026/11/eighth-circuit-vacates-federal-reserves-debit-card ; ABA Banking Journal, oct-2026: https://bankingjournal.aba.com/2026/10/federal-appeals-court-strikes-down-the-feds-debit-card-fee-cap/
- Precio: TradingView scanner (NYSE:V), 30-nov-2026.
