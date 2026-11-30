# MercadoLibre (MELI) — insumos para escenarios (Expectations Investing)

Fecha de corte: 30-nov-2026. Moneda: USD millones salvo indicación.
Convención: **[H]** = hecho con fuente y fecha; **[I]** = inferencia o estimación propia.

Precio de referencia: **USD 1.542,0** (Yahoo Finance, cierre 30-nov-2026) [H]. Acciones en circulación: **50.696.802** al 30-sep-2026 (10-Q Q3'26) [H]; no hay dilución relevante porque el LTRP se paga en efectivo. Capitalización ≈ **USD 78.200 M** [I].

---

## 1. Números del último ejercicio (FY2025) y TTM (4T25–3T26)

| Concepto | FY2025 | 9M25 | 9M26 | **TTM sep-26** | Fuente |
|---|---|---|---|---|---|
| Ingresos netos y financieros | 28.893 | 20.134 | 29.764 | **38.523** | 10-K 2025, 10-Q Q3'26 / XBRL [H] |
| EBIT GAAP (income from operations) | 3.201 | 2.312 | 1.970 | **2.859** | ídem [H] |
| Margen EBIT | 11,1% | 11,5% | 6,6% | **7,4%** | cálculo [H] |
| Utilidad neta | 1.997 | 1.438 | 1.331 | **1.890** | ídem [H] |
| Margen neto | 6,9% | 7,1% | 4,5% | **4,9%** | cálculo [H] |
| Flujo operativo (CFO) | 12.116 | 6.907 | 8.687 | 13.896 | ídem [H] |
| Capex (PP&E + intangibles) | 1.327 | 900 | 1.215 | **1.642** | comunicados de resultados [H] |
| D&A | 818 | 580 | 844 | 1.082 | comunicados [H] |
| **FCF ajustado (definición MELI)** | **1.481** | 718 | 443 | **1.206** | comunicados Q4'25 y Q3'26 [H] |
| Impuesto / resultado antes de impuestos | 845 / 2.842 (29,7%) | 620 / 2.058 | 455 / 1.786 | 680 / 2.570 (**26,5%**) | XBRL [H] |
| Cargo a incobrables (provision for doubtful accounts) | n.d. | 2.108 (10,5% de ventas) | 3.862 (**13,0%**) | — | 10-Q Q3'26 [H] |

- Q3'26 solo: ingresos 10.750 (+45% en USD, +41% FX-neutral), EBIT 676 (**6,3%**, contra 9,8% en Q3'25), utilidad neta 448 [H] (comunicado 4-nov-2026).
- Por qué el CFO es tan alto: el CFO de MELI incluye la variación de *funds payable to customers* y de cuentas por pagar de tarjetas, y el crecimiento de la cartera de crédito va en inversión. Por eso uso el **FCF ajustado de la compañía**, que resta capex y crecimiento neto de préstamos y suma el fondeo fintech, coherente con la consigna de tratar la deuda fintech como operativa [I].
- El FCF ajustado TTM (1.206) queda debajo del NOPAT TTM (≈2.060 con 28% de tasa) porque la cartera de crédito creció 62% a/a hasta casi USD 18.000 M [H].

## 2. Ítems no recurrentes en el TTM

| Ítem | Monto | Período | Tratamiento sugerido | Fuente |
|---|---|---|---|---|
| Créditos fiscales one-off en Brasil (casi todo en costo de ventas) | **+99** en EBIT | 4T25 | Restar del EBIT TTM → EBIT ajustado TTM ≈ **2.760 (7,2%)** | Comunicado Q4'25, 24-feb-2026 [H] |
| Reposición de terminales POS (presionó Q2, revirtió en Q3) | ≈30 pb de margen QoQ | 2T–3T26 | Neutro en el TTM | Carta Q3'26 [H] |
| Capacidad de fulfillment adelantada a la temporada alta (+~20% m² QoQ) y reclutamiento (+20 pb de G&A) | n.d. en USD | 3T26 | Recurrente-estacional; no ajustar [I] | Carta Q3'26 [H] |
| Pérdidas por tipo de cambio (debajo del EBIT) | −111 en 9M26 (−274 en 9M25) | — | No afectan el EBIT | 10-Q [H] |
| Resultado por derivados (no caja en el CFO) | 204 en 9M26 | — | Debajo del EBIT / no ajustar | 10-Q [H] |

No encontré deterioros, juicios ni reestructuraciones relevantes en el TTM [H, revisión de las cartas Q4'25–Q3'26].

## 3. Guía y metas

- **MELI no publica guía cuantitativa** de ingresos ni margen [H] (ninguna de las cartas 2026 la incluye).
- Mensajes de la gerencia (carta Q3'26, 4-nov-2026) [H]:
  - "Estamos invirtiendo parte del margen de hoy" (umbral de envío gratis más bajo en Brasil, MELI+ en Argentina, emisión de tarjetas de crédito, afiliados en Brasil). Ese costo "llega a los márgenes reportados gradualmente, a medida que las inversiones maduran".
  - El margen neto de envíos cayó unos 200 pb sobre GMV desde Q1'25. El costo por envío en Brasil bajó 5% a/a en moneda local y 14% contra Q1'25. Los envíos gratis de R$19-79 tuvieron contribución variable positiva por primera vez en septiembre.
  - Tarjeta de crédito: inversión de casi USD 450 M en los últimos 12 meses. Las cohortes 2021-24 de Brasil tienen NIMAL positivo, la 2025 está en equilibrio y la 2026 todavía pierde. NIMAL consolidado 20,1% (−1 pp a/a). NPL 15-90 días 7,0%.
  - El G&A cayó 3 pp de ingresos en cinco años. Ningún comunicado da una meta numérica de margen de largo plazo.
- Consenso (secundario, sin verificar): recortes de precio objetivo tras el 3T. Benchmark USD 2.780 y Cantor USD 2.750 según Investing.com (fecha exacta no verificada) [H-secundario].

## 4. Estimaciones para el modelo (FCF o RAMP)

**Modelo recomendado: RAMP** (el margen converge a un objetivo). El margen actual (6-7%) está deprimido por inversión deliberada en envíos y crédito. El máximo reciente fue 12,7% en 2024 (2.631/20.777) y 14,6% en 2023 (2.207/15.107) [H, XBRL].

| Parámetro | Bajista | **Base** | Alcista | Razonamiento |
|---|---|---|---|---|
| Crecimiento de ventas, año 1 (12 meses fwd) | 20% | **28%** | 36% | El FX-neutral se desaceleró de 49% en Q3'25 a 41% en Q3'26 [H]. México se frena por la reforma fiscal (GMV +21% FX-neutral) [H]. Brasil ya absorbió el cambio de umbral [H]. Riesgo cambiario BRL/MXN [I] |
| Crecimiento año 10 | 5% | **7%** | 10% | PIB nominal regional en USD (~5-6%) más penetración del e-commerce y la banca digital [I] |
| Margen EBIT sostenible (objetivo RAMP, año 5-7) | 8% | **12%** | 16% | Bajista: la competencia (Shopee, Temu, Amazon, TikTok Shop, Nu) obliga a subsidiar para siempre. Base: vuelve cerca del rango 2024 (12,7%) con más publicidad (+51% FX-neutral) y crédito maduro, pero los incobrables siguen en ~12-13% de ventas. Alcista: escala logística y publicidad llevan el margen hacia 2023 (14,6%) y más [I] |
| Tasa impositiva | 30% | **28%** | 26% | Efectiva 2025 29,7%, TTM 26,5%, 9M26 25,5% [H]. Mezcla de Brasil 34%, México 30% y Argentina 35% con beneficios (ley de software en Argentina) [I] |
| Inversión incremental (% de ΔVentas) | 15% | **11%** | 8% | Histórico (NOPAT − FCF ajustado)/ΔVentas: 2024 ≈ 12% (1.894−1.215 sobre 5.670) y 2025 ≈ 10% (2.305−1.481 sobre 8.116) [I con datos H]. Supone que el *float* de clientes y el fondeo fintech siguen financiando la cartera |
| Probabilidad sugerida | 25% | **50%** | 25% | [I] |

Notas para el modelo [I]:
- Visión externa: con ventas de USD 38.500 M, un CAGR a 10 años de ~16-17% (el implícito en el escenario base) queda en la cola superior de los base rates para empresas grandes. Conviene correr `baserates.py` y mirar P(base rate) antes de darle peso al alcista.
- Residual de Rappaport (NOPAT/WACC sin crecimiento): castiga mucho a MELI si en el año 10 todavía crece 7%. Conviene mirar el MIFP (como con V y UBER).
- WACC: prima de riesgo país ~2,5% según la consigna.

## 5. Posición competitiva

- Líder de e-commerce en Brasil, México y Argentina. Ganó participación en los tres en Q3'26 [H, carta]. 128 M de compradores únicos en 9M26 y 12 compras por comprador al año [H].
- Ecosistema: los usuarios que compran y operan en Mercado Pago generan 70% más GMV y 90% más TPV, con ARPU 3-4x el de un usuario de una sola vertical [H]. 93 M de MAU fintech (+29%). Es el mayor banco digital de México por usuarios activos (más de 18 M de MAU) [H].
- Ventajas: red logística propia (13 centros "Metro" en 12 meses, robótica en Brasil y México), datos para originar crédito y para publicidad (retail media y alianzas de CTV con Netflix, Disney, Roku y HBO Max) [H].
- Amenazas [I]: Shopee y Temu en el segmento de bajo ticket en Brasil y México; Amazon; TikTok Shop; Nubank y bancos incumbentes en crédito; regulación (reforma fiscal en México, que las cartas Q1-Q3'26 citan como viento en contra [H]; tasas de importación).

## 6. Deuda, caja y retorno al accionista

| Concepto | 30-sep-2026 | Fuente |
|---|---|---|
| Deuda total según MELI (préstamos + arrendamientos operativos) | 16.154 | Comunicado Q3'26 [H] |
| Caja + inversiones disponibles (excluye restringidas) | 8.126 | [H] |
| **Deuda neta según la compañía** | **8.028** (4.682 a dic-25) | [H] |
| Notas corporativas (2031 3,125%, 2033 4,900%, 2036 5,850%) | ≈ 2.267 (537 + 742 + 974 no corrientes + 14 corrientes) | 10-Q nota 10 [H] |
| Préstamos de bancos de subsidiarias (Chile, Brasil, México): mezcla de comercio y fintech | ≈ 2.360 | 10-Q [H] |
| Securitizaciones, letras financieras y CDB (fondeo fintech) | ≈ 7.300 | 10-Q [H] |
| Arrendamientos operativos | 2.964 | [H] |
| Patrimonio neto | 8.200 | [H] |

- **Tratamiento sugerido [I]:** con la deuda fintech como operativa, la deuda financiera "corporativa" son las notas (~USD 2.270 M) más una parte de los préstamos bancarios de comercio (~USD 0,5-1.000 M). Supuesto prudente: no tratar caja como excedente, porque buena parte de los 8.126 respalda la operación de Mercado Pago. Eso da **deuda neta corporativa ≈ USD 2.300-3.300 M** (base 2.800). Las cuotas de arrendamiento ya están en el EBIT: no restarlos.
- Recompras: prácticamente nulas (USD 1 M en 9M26) [H]. No paga dividendos [H].
- En septiembre de 2026 emitió USD 1.000 M de bonos 2036 (segundo bono grado de inversión) [H].

## 7. Value triggers y qué vigilar

| Trigger | Indicador | Dirección del valor |
|---|---|---|
| Ventas | Crecimiento FX-neutral (41% en Q3'26), GMV de México (+21%), ítems por comprador, take rate | Desaceleración por debajo de 25-30% → bajista |
| Precio y mix | Margen neto de envíos (−200 pb sobre GMV desde Q1'25), AOV | Que se estabilice → alcista |
| Costos (incobrables) | NIMAL (20,1%), NPL 15-90 días (7,0%), provisión/ventas (13%) | NPL > 8% o NIMAL < 18% → bajista |
| Costos (escala) | Costo por envío en moneda local (−5% a/a en Brasil), G&A/ventas, hosting de IA | Apalancamiento → alcista |
| Ingresos de alto margen | Publicidad (+51% FX-neutral), comercio en medios | Alcista para el margen |
| Inversión | Capex 1.215 en 9M26 (+35%), crecimiento de cartera (+62%), capital regulatorio | Si la cartera crece más rápido que el fondeo → más inversión por dólar de venta |
| Macro / FX | BRL, MXN, ARS; tasa Selic (costo de fondeo) | — |

Qué vigilar en el 4T26 (feb-2027) [I]: margen de temporada alta, si el 6,3% fue el piso, y si la gerencia empieza a "dejar pasar" eficiencias al resultado (lo dice como dirección, sin fecha).

## 8. Fuentes

1. MercadoLibre, 8-K, Ex. 99.1 Q3'26 (carta a accionistas y estados), 4-nov-2026: https://www.sec.gov/Archives/edgar/data/1099590/000109959026000027/meli-20260930xex991.htm
2. MercadoLibre, 10-Q Q3'26, 5-nov-2026: https://www.sec.gov/Archives/edgar/data/1099590/000109959026000029/meli-20260930.htm
3. MercadoLibre, 8-K, Ex. 99.1 Q4'25/FY25, 24-feb-2026: https://www.sec.gov/Archives/edgar/data/1099590/000109959026000003/meli-20260224xex991.htm
4. MercadoLibre, 8-K, Ex. 99.1 Q1'26, 7-may-2026: https://www.sec.gov/Archives/edgar/data/1099590/000109959026000014/meli-20260507xex991.htm
5. MercadoLibre, 8-K, Ex. 99.1 Q2'26, 5-ago-2026: https://www.sec.gov/Archives/edgar/data/1099590/000109959026000021/meli-20260805xex991.htm
6. XBRL SEC companyfacts (CIK 0001099590), archivo local `data/sec/companyfacts_0001099590.json` (presentaciones hasta 5-nov-2026).
7. Precio: Yahoo Finance chart API, MELI, 30-nov-2026.
8. Secundarias (contexto de mercado, no verificadas contra primaria): Zacks, "MercadoLibre's growth strategy puts profit margins to the test" (nov-2026) https://zacks.com/stock/news/3026507/mercadolibre-s-growth-strategy-puts-profit-margins-to-the-test ; StockStory, análisis Q3'26 https://stockstory.org/us/stocks/nasdaq/meli/news/earnings-call/meli-q3-2026-deep-dive-margin-pressures-persist-despite-robust-e-commerce-and-fintech-growth ; Investing.com, Cantor recorta precio objetivo a USD 2.750 https://uk.investing.com/news/analyst-ratings/cantor-fitzgerald-lowers-mercadolibre-stock-price-target-to-2750-on-margin-pressure-93CH-4335780
