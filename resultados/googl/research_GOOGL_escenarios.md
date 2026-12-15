# Alphabet (GOOGL): turbina de value triggers, escenarios, base rates y opciones reales

Frente 3 de 3 de la investigación profunda (15-dic-2026). Los números financieros detallados y la competencia están en los otros
frentes; acá se arman los escenarios. Marcas: [H] hecho con fuente (S#), [H-gerencia] dicho por la compañía, [I] inferencia propia.
Script de cálculo (borrador, no publicado): `/tmp/claude-0/-home-user-expectation-investing/ca51f682-a392-5cbb-a11d-4845afbb7223/scratchpad/googl/googl_escenarios.py`
y `extra.py`, que usan el motor del proyecto (`ficha.calcular`, `ficha.calcular_v2`/`valor_v2`, `baserates.prob`, `opciones_reales.bs_call`).

## 0. Corrección previa: el DCF inverso de partida está mal por la cantidad de acciones

- TradingView da `total_shares_outstanding` = 5.868 M de acciones para NASDAQ:GOOGL: **solo la Clase A** [H] S12. El market cap
  (US$3.210 mil M) corresponde a ≈12.150 M de acciones (A + B + C) [H] S12. `src/implicito_ia.py` usa la cantidad de acciones de
  TradingView, así que **`data/implicito_ia.csv` mide a GOOGL con la mitad de su capitalización**. De ahí sale el "~3% anual" [I].
- Con las acciones correctas (12.146 M), Rf 4,88%, beta 1,196 (WACC 10,63%), caja y deuda del 10-Q, el DCF inverso del proyecto da [I]:

| Margen EBIT | Inversión 70% | Inversión 90% | Inversión 120% |
|---|---|---|---|
| 33% (TTM) | **16,6%** anual por 10 años (P base rate 4%) | 17,6% (4%) | 19,3% (2%) |
| 31% | 17,8% (4%) | 18,9% (2%) | 20,9% (2%) |
| 26% | 21,4% (0%) | 22,9% (0%) | 25,9% (0%) |

  Con la regla v2 (CAP 15, intangibles a nivel de mantenimiento en el residual) el precio pide **≈12-13% anual por 10 años** con margen
  31-33% e inversión 90%. El mismo error afecta a toda compañía con varias clases de acciones (p.ej. GOOGL o BRK):
  conviene revisar `implicito_ia.py` (usar `market_cap_basic / close`). No lo toqué.

## 1. Punto de partida

- Ventas TTM al 3T26: **US$471,1 mil M** (+22%); 3T26 US$127,6 mil M (+24,7%) [H] S1. EBIT GAAP TTM US$157,0 mil M (**33,3%**) [H] S1.
  Margen trimestral: 36,1% (1T26), 34,0% (2T26), 31,8% (3T26): la depreciación de la IA ya come margen [H] S1, [I].
- 3T26 por segmento [H] S3, S4: Search & other US$63,35 mil M (+12%, el menor crecimiento desde el 2T25, aun con el mayor crecimiento de
  consultas en 5 años; menor monetización de AI Mode y tipo de cambio); YouTube ads US$11,2 mil M (+9%); suscripciones, plataformas y
  dispositivos US$14,29 mil M (+11%); **Google Cloud US$30,7 mil M (+103%)** con margen operativo de 36,2%; Other Bets US$0,37 mil M de
  ventas y **−US$2,05 mil M** de resultado (−US$1,43 mil M un año antes); Network ≈US$7,4 mil M por diferencia [I]. TAC US$16,37 mil M
  (+10%) [H] S4.
- Backlog de Cloud **US$561 mil M** (US$514 mil M en el 2T); ≈55% se reconoce en 24 meses (≈US$154 mil M por año) [H-gerencia] S3. RPO
  total US$567,7 mil M [H] S1.
- Capex: 2025 US$91,4 mil M; 9M26 **US$132,0 mil M** (3T26 US$51,4 mil M); guía 2026 US$195-205 mil M y 2027 "significativamente"
  mayor [H-gerencia] S3 (la cifra de "más de US$300 mil M" circula en la prensa sin confirmar). Depreciación 9M26 US$22,0 mil M
  (3T26 US$8,4 mil M, +18% t/t) [H] S1. FCF del 3T26 −US$9,1 mil M, segundo trimestre negativo [H] S3. **Recompras 9M26: cero**
  (US$45,7 mil M en 2025) [H] S1. Deuda US$127,5 mil M (US$49,1 mil M en dic-25) [H] S1.
- SBC TTM ≈US$30,4 mil M (6,5% de las ventas), ya restada en el EBIT GAAP [H] S1. Tasa efectiva 2025: 16,8% [H] S2.
- Inversión incremental (capex − depreciación)/ΔVentas: 2022 71%, 2023 83%, 2024 87%, 2025 133%, **TTM 154%** [I] con S1-S2. El
  default de la compañía en `data/defaults_compania.csv` es 71% (promedio histórico): ya no representa el ciclo actual.
- Activos no operativos al 30-sep-26 [H] S1: caja US$56,3 mil M + títulos de deuda US$118,4 mil M; títulos de renta variable cotizados
  ≈US$90 mil M por diferencia (sobre todo SpaceX) [I]; participaciones no cotizadas US$128,2 mil M (sobre todo Anthropic) [H] S1, S6.
- Precio US$264,06, −24% en 3 meses y −35% desde el máximo de 52 semanas (US$408,61) [H] S12. Caídas atribuidas al costo de la IA,
  FCF negativo, el informe de que OpenAI factura menos de lo previsto y la pausa de un centro de datos ligado a Anthropic [H] S11.

## 2. Turbina de value triggers

### 2.1 Ventas (volumen, precio y mezcla)

| Segmento (3T26 anualizado) | Volumen | Precio | Mezcla | Lectura |
|---|---|---|---|---|
| Search ≈US$253 mil M (50%) | Consultas al mayor ritmo en 5 años [H] S4 | **Baja**: AI Mode monetiza menos por consulta [H] S4 | Pasa de links a respuestas; más inventario en AI Overviews [I] | El trigger es el precio por consulta: si AI Mode iguala la monetización clásica, Search vuelve a +12-14%; si no, +5-8% [I]. |
| Cloud ≈US$123 mil M (24%) | Backlog US$561 mil M, TPU para Anthropic (3,5 GW desde 2027) [H] S3, S8 | Precios firmes por escasez de capacidad [I] | Más infraestructura y capacidad de terceros (menor margen en el corto plazo) [H-gerencia] S3 | Es el motor del crecimiento de los años 1-3; casi todo depende de cuánta capacidad entre [I]. |
| Suscripciones ≈US$57 mil M (11%) | >150 M de suscriptores de YouTube Music/Premium [H] S4; Gemini/Google One | Escalones de IA (AI Pro/Ultra) [I] | Hardware de bajo margen [I] | +10-12% estable [I]. |
| YouTube ads ≈US$45 mil M (9%) | Horas de TV conectada | Débil (+9%, debajo del consenso) [H] S4 | Shorts monetiza menos [I] | +7-10% [I]. |
| Network ≈US$30 mil M (6%) | En caída secular | — | Remedios de ad tech (Prebid, datos) [H] S10 | −2% a −5% anual [I]. |

Año 1 del escenario base (+19% sobre el TTM) ≈ Search +10%, YouTube +8%, suscripciones +11%, Network −3% y **Cloud +50-55%** (mitad del
backlog a 24 meses) [I]. El consenso de EPS (2027 +20%, 2028 +22%) y JPMorgan (+31% de ventas en 2027) [H] S11 son coherentes con esto.

### 2.2 Costos
- **Depreciación de la IA** (el trigger de costo más grande): pasa de ≈7% de las ventas (TTM US$28 mil M) a ≈12-15% hacia 2028-29 con
  capex de US$200-300 mil M por año y servidores a 6 años [I]. Cálculo propio [I]: depreciación ≈US$58 mil M en los próximos 12 meses,
  ≈US$94 mil M en el año 2 y ≈US$130 mil M en el año 3. Sin palanca operativa, eso son −6 a −8 pp de margen; con palanca en personal,
  TAC y G&A se compensa la mitad: **margen GAAP de ≈31% en el base** [I]. Si la vida útil de los servidores vuelve de 6 a 5 años
  (≈−3 pp de margen), el valor del base cae ≈US$18 por acción [I].
- **TAC**: 23% de los ingresos publicitarios de Search + Network [I] con S4. El fallo de Mehta (sept-2025) prohíbe la exclusividad pero
  permite pagar a Apple y Samsung [H] S13; si el TAC sube 1 pp de los ingresos de Search, el margen cae ≈0,5 pp (≈US$3 por acción) [I].
- **Costo de servir IA** (inferencia en AI Overviews, AI Mode y Gemini): baja con los TPU propios (ventaja frente a quien compra GPU) [I].
- **Other Bets**: −US$8,2 mil M anualizados (≈1,7 pp de margen), casi todo Waymo [H] S4, [I]. Los escenarios lo dejan dentro del margen:
  la opción de Waymo (sección 6) es lo que excede eso.

### 2.3 Inversión
- La convención del proyecto pone la inversión como tasa constante × ΔVentas. El ciclo actual es una **joroba**: la inversión neta en
  PP&E de los próximos 3 años (≈US$240, 230 y 200 mil M en el base) construye capacidad para ventas de ≈US$1 billón [I]. PP&E neto /
  ventas: 0,52 en 2019, 0,79 hoy y ≈1,5 en el año 3 del base, contra ≈1 en AWS [I].
- Para medirlo armé una variante explícita [I]: años 1-3 con la inversión neta de la tabla; desde el año 4 el PP&E converge a 0,90-1,00 ×
  ventas, con capex ≥ depreciación. La tasa constante equivalente es **141% en el base** (177% en el bajista y 120% en el alcista), contra
  90% de la convención. El retorno incremental implícito es **ROIC ≈18% en el base** (margen 31% × 0,83 / 1,41), por encima del WACC
  (10,6%) pero lejos del ROIC histórico de ≈30% (`v2_datos.metricas`: mediano de 10 años 29,8%).

### 2.4 ¿Qué trigger mueve más el valor? (base, v2 con CAP 15, US$168,5 por acción) [I]

| Shock | US$ por acción | % |
|---|---|---|
| Ventas ±1 pp por año (10 años) | +13,4 / −12,0 | ±7-8% |
| WACC ∓0,5 pp | +11,3 / −10,1 | ±6-7% |
| Margen objetivo ±1 pp | ±5,9 | ±3,5% |
| Vida útil de servidores 6 → 5 años (−3 pp de margen) | −17,7 | −10% |
| Capex explícito (joroba 2027-29) vs. convención | −16,4 | −10% |
| Inversión +10 pp / +50 pp | −3,7 / −18,7 | −2% / −11% |
| Impuesto +2 pp | −4,8 | −3% |

Por unidad, el trigger de mayor palanca es el **crecimiento de ventas** (sobre todo Cloud y precio por consulta en Search). Por rango
probable, el que más mueve es la **intensidad de capital**: capex y depreciación juntos (−US$16 a −US$35 por acción si la joroba no se
traduce en ventas) [I].

## 3. Base rates (`src/baserates.py`, SEC frames, 10 años)

| Grupo | n | Mediana CAGR | P(≥5%) | P(≥8%) | P(≥10%) | P(≥12%) |
|---|---|---|---|---|---|---|
| Ventas ≥US$50 mil M (lo que usa `prob`) | 46 | 3,9% | 41% | 24% | 11% | 4% |
| Ventas ≥US$100 mil M | 17 | 5,8% | 53% | 35% | 18% | 6% |
| ≥US$10 mil M con crecimiento previo 10-20% | 20 | 6,5% | 75% | 35% | 25% | 5% |
| ≥US$10 mil M con crecimiento previo ≥20% | 16 | 8,0% | 62% | 50% | 31% | 31% |

(Alphabet: crecimiento de 3 años ≈16,6% TTM y 12,5% fiscal 2022-25; +25% el último trimestre.) Muestras chicas y con sesgo de
supervivencia [I]. Lo que el precio descuenta (≈16-18% por 10 años; 12-13% con CAP 15) está en el 2-5% superior de la distribución.

## 4. Escenarios

**Parámetros comunes** [I]: modelo FCF; ventas TTM US$471,1 mil M; margen inicial 33,3%; deuda US$131,2 mil M (incluye leasing financiero)
y caja US$174,7 mil M (caja + títulos de deuda; SpaceX y Anthropic van aparte, sección 6); 12.146 M de acciones; beta 1,196 (dentro de
0,8-1,8) → Ke 10,86%, **WACC 10,63%**. CAP de la regla v2: ROIC mediano 29,8% → **15** (le falta 0,2 pp para 20 con efecto de red; en ese
caso se usaría la beta de la industria). k_rd 15,2% y k_sga 3,7% (`v2_datos`).

| Escenario | Prob. | Trayectoria de ventas 2027→2036 (crecimiento %) | Ventas año 10 (US$ mil M) | CAGR 10a | P(base rate) | Margen EBIT GAAP (años) | Inversión conv. / joroba años 1-3 (US$ mil M) | Impuesto |
|---|---|---|---|---|---|---|---|---|
| **Disrupción IA** | 10% | 12, 5, 2, 1, 1, 1, 1, 1, 1, 1 | 606 | 2,6% | 67% | 20% (5) | 100% / 220, 100, 40 | 19% |
| **Bajista** | 25% | 15, 9, 7, 6, 5, 4, 4, 4, 3, 3 | 839 | 5,9% | 35% | 26% (4) | 90% / 230, 170, 110 | 18% |
| **Base** | 45% | 19, 14, 11, 9, 8, 7, 6, 5, 5, 4 | 1.086 | 8,7% | 20% | 31% (3) | 90% / 238, 230, 200 | 17% |
| **Alcista** | 20% | 23, 18, 15, 12, 10, 9, 8, 7, 6, 5 | 1.358 | 11,2% | 7% | 34% (3) | 85% / 245, 270, 260 | 16,5% |

Ventas año por año (US$ mil M) [I]: Disrupción 528, 554, 565, 571, 576, 582, 588, 594, 600, 606. Bajista 542, 591, 632, 670, 703, 731,
761, 791, 815, 839. Base 561, 639, 709, 773, 835, 894, 947, 995, 1.044, 1.086. Alcista 579, 684, 786, 881, 969, 1.056, 1.140, 1.220,
1.293, 1.358.

**Lógica** [I]:
- **Disrupción IA (10%)**: los asistentes (ChatGPT, Claude, Meta AI) se llevan las consultas comerciales; el precio por consulta de AI
  Mode no se recupera y Search cae en términos reales desde 2028. El backlog sostiene 2027, pero hay sobreoferta de cómputo
  (neoclouds, GPU baratas), los precios de Cloud bajan y la capacidad queda ociosa. Margen de 20%: depreciación de US$100 mil M+
  sobre ventas planas. La inversión de los años 1-3 ya está comprometida (contratos de energía, centros de datos).
- **Bajista (25%)**: Search crece 4-6% (más volumen y menos precio), YouTube 6%, Cloud converge a +15-20% desde 2028 porque los clientes
  de IA (Anthropic, Meta) diversifican proveedores y los precios por token caen más rápido que el costo. La depreciación pesa más que
  la palanca: margen de 26%. Incluye un remedio regulatorio más duro (UE, DMA) sin desinversión.
- **Base (45%)**: el backlog se convierte en ≈55% a 24 meses (Cloud +50% en 2027, +30% en 2028) y Search sostiene +8-10% porque AI Mode
  alcanza paridad de monetización hacia 2028. Margen de 31% (la depreciación sube ≈7 pp y la palanca operativa devuelve ≈5 pp). En línea
  con el consenso de 2027-28.
- **Alcista (20%)**: TPU como segundo estándar de cómputo (ventas a terceros vía Cloud, 3-4 GW por año en 2027-28, según Morgan Stanley
  S8), Gemini con suscripciones y agentes con ingresos propios, Search +10%. Margen de 34%: el costo por token del TPU sostiene la
  ventaja y la depreciación crece menos que las ventas.
- **Desinversión regulatoria**: no la incluyo como escenario. AdX y Chrome se quedan (Brinkema 2-sep-2026 y Mehta sept-2025) [H] S10,
  S13; las apelaciones siguen, pero una venta forzada en 3-5 años tiene una probabilidad menor a 5% [I]. Además, una desinversión de
  Network/AdX (≈6% de las ventas, margen bajo) casi no cambia el valor.

**Justificación de las probabilidades** [I]:
- El CAGR ponderado de los cuatro escenarios es **7,9%**: igual a la mediana del grupo "≥US$10 mil M con crecimiento previo ≥20%" (8,0%)
  y arriba del grupo de 10-20% (6,5%). El sesgo hacia arriba se justifica por el backlog contratado (US$561 mil M) [H] S3, que asegura
  los años 1-2 y suma ≈1,5 pp al CAGR de 10 años.
- P(CAGR ≥ 8,7%) = 65% en los escenarios contra 35-50% en los base rates comparables: es la apuesta más optimista de la ficha y por eso
  muestro la sensibilidad con probabilidades pegadas al base rate (15/35/40/10).
- Alcista 20%: el base rate para ≥11% está entre 7% (por tamaño) y 31% (con crecimiento previo ≥20%, n = 16). La evidencia de TPU y
  backlog lo acerca al extremo alto.
- Disrupción 10%: un tercio de las compañías grandes crece menos de 3%, pero el backlog y la cuota de Search hacen improbable una caída
  real en 2027-28. La evidencia en contra (Search +12% con consultas récord: el precio ya está cayendo) [H] S4 impide bajarla de 10%.

## 5. Resultado con el modelo del proyecto (US$ por acción; precio US$264,06) [I]

| Escenario | Prob. | v1 (CAP 10) | v2 (CAP 10/10/15/20) | v2 con capex explícito |
|---|---|---|---|---|
| Disrupción IA | 10% | 76,4 | 77,1 | 59,2 |
| Bajista | 25% | 111,2 | 114,1 | 93,8 |
| Base | 45% | 155,6 | 168,5 | 152,1 |
| Alcista | 20% | 202,7 | 238,1 | 221,6 |
| **Valor esperado** | | **146,0 (−45%)** | **159,6 (−40%)** | **142,1 (−46%)** |

- Más activos no operativos (sección 6): +US$15,1 (SpaceX US$5,9 y no cotizadas US$9,2, netos del impuesto sobre la ganancia) y opciones
  reales +US$3,7. **Valor esperado total ≈US$178 (v2) o ≈US$161 (v2 con capex explícito)**, 33-39% debajo del precio. Precio de entrada
  con margen de 20%: **≈US$135-150**. Veredicto: **SEGUIMIENTO**.
- Sensibilidad a las probabilidades (v2): pegadas al base rate (15/35/40/10) US$142,7; las de la ficha US$159,6; más optimistas
  (5/20/50/25) US$170,4. Con CAP 20 en el base (si el ROIC llegara a 30%): US$174,3; con CAP 40, US$185,8.
- ¿Qué hace falta para justificar US$264 (sin activos no operativos ≈US$249)? Cualquiera de estas [I]: WACC de **7,6%** en el base (beta
  ≈0,55, fuera del rango 0,8-1,8); margen de **37%** en el alcista con CAP 20; o crecimiento de **12-13% anual por 10 años** con margen
  31-33% (P base rate 4-5%). El precio descuenta en la práctica el escenario alcista con un margen mayor al actual, aun después de la
  caída de 24%.
- Advertencia: el WACC de 10,6% (beta 1,2 × 5% de ERP) es alto para una compañía con caja neta y AA+; el mercado usa ≈8-9%. Es la
  convención del proyecto y se aplica igual a todas las fichas, pero explica buena parte de la brecha.

**Para la ficha formal** (`src/individual.py`) [I]: en `Ficha`, usar `acciones=12.146e9` (no la Clase A de TradingView), `caja=174.7e9`,
`deuda=131.2e9`, `beta=1.196`, `tasa=0.17`, `inv=0.90`; la joroba del capex como `extra` por escenario (−17,2; −17,3; −16,4; −15,8 US$
por acción) y SpaceX/Anthropic como `extra` común (+15,1). Ojo: `calcular_v2` asigna el CAP por índice (0→10, 1→CAP, 2→CAP+5); con
cuatro escenarios el alcista (índice 3) recibe CAP 15 y el base 20. Ordenar los escenarios o ajustar `caps` antes de publicar. Registrar
en SUPUESTOS.md la tasa de inversión (90% contra el 71% histórico) y la corrección de acciones.

## 6. Opciones reales y activos no operativos (para `src/opciones_reales.py`)

| Opción | Qué es | S (VP hoy) | X | T | σ | Valor | Escenarios sin la opción |
|---|---|---|---|---|---|---|---|
| **Waymo a escala** | Robotaxi en 20+ ciudades y licencias: US$40 mil M de ventas a mediados de los 30, margen EBIT 25%, impuesto 21% (US$7,9 mil M por año), 20 años al 12% | US$37,5 mil M | US$25 mil M (flota y expansión) | 4 | 60% | **US$22,9 mil M = US$1,9/acc.** N(d2) 0,46 | Disrupción, Bajista, Base |
| **TPU a terceros** (más allá del backlog) | Venta o alquiler de TPU fuera de Google Cloud (p.ej., Meta on-prem): US$30 mil M de ventas, margen 30%, impuesto 17%, 8 años al WACC | US$31,8 mil M | US$20 mil M (capacidad y cadena con Broadcom) | 2 | 50% | **US$15,7 mil M = US$1,3/acc.** N(d2) 0,67 | Disrupción, Bajista, Base (el Alcista la incluye) |
| **Isomorphic Labs** | 2 fármacos aprobados y regalías: US$3 mil M de NOPAT por año, 12 años al 12% | US$8,8 mil M | US$5 mil M | 5 | 80% | **US$6,7 mil M = US$0,55/acc.** N(d2) 0,33 | Todos |

Supuestos y hechos [H]/[I]:
- Waymo: ronda de US$16 mil M a US$126 mil M post-money (feb-2026), ≈400 mil viajes pagos por semana entonces y meta de >1 M a fines
  de 2026; ingresos no publicados (≈US$350 M anualizados según Sacra) [H] S7. Alphabet es el accionista mayoritario (porcentaje no
  publicado) [H] S7. Lectura alternativa: a la valuación de la ronda, la parte de Alphabet valdría ≈US$6-8 por acción [I]; el Black-Scholes
  (US$1,9) es más conservador porque las pérdidas de Other Bets ya están dentro del margen de todos los escenarios.
- TPU: Anthropic contrató ≈3,5 GW de TPU desde 2027 (con Broadcom) [H] S8. Morgan Stanley estima 3,2 GW en 2027 y 4,2 GW en 2028 (US$84
  y US$108 mil M de ingresos de Cloud ligados a TPU); TD Cowen, hasta US$138 mil M en 2028 [H] S8. La parte contratada ya está en el
  backlog y en el base; la opción cubre solo la venta a terceros fuera de Cloud.
- Isomorphic: Serie B de US$2,1 mil M (may-2026) y Serie C de US$5 mil M (nov-2026), con una valuación de hasta US$50 mil M según la
  prensa; primeros ensayos en humanos esperados a fines de 2026, ninguno dosificado todavía [H] S9. La participación de Alphabet se
  diluyó y no está publicada [I].

**Activos no operativos (no son opciones; se suman al valor)**:
- **SpaceX**: US$94,1 mil M tras la OPV de jun-2026 (valuación de US$1,77 billones), US$80 mil M con restricciones de venta de corto plazo;
  participación de ≈4,9-6,1% [H] S5. Al 30-sep ≈US$90 mil M (pérdida de US$8,7 mil M en renta variable en el 3T) [H] S1, [I]. Neto del
  impuesto de 21% sobre la ganancia (costo ≈US$0,9 mil M): **US$71,6 mil M = US$5,9 por acción** [I].
- **Anthropic y otras no cotizadas**: valor contable de US$128,2 mil M (ajustes al alza acumulados de US$88,8 mil M, a la baja de US$9,2 mil M)
  [H] S1; la mayor parte es Anthropic (≈14% según documentos judiciales de 2025; Serie H a US$965 mil M) [H] S6. Neto del impuesto
  sobre la ganancia: **US$111,5 mil M = US$9,2 por acción** [I]. Riesgo: valuación privada de un cliente que a la vez compra TPU y nube
  a Google (concentración circular) [I].
- Nota: la utilidad neta TTM (US$235,7 mil M en TradingView) incluye ≈US$128 mil M de ganancias de renta variable [H] S1, S12: el P/E
  TTM de ≈13,6x es engañoso. Usar EBIT o el EPS ajustado.

## 7. Qué vigilar

1. **Capex 2027 y depreciación**: la guía del 4T26 (feb-2027). Por encima de US$300 mil M sin una suba equivalente del backlog → bajista;
   la vida útil de los servidores (6 años) y la depreciación trimestral (US$8,4 mil M en el 3T26).
2. **Conversión del backlog**: crecimiento de Cloud (+103%) y margen de Cloud (36%) mientras entra la capacidad de terceros; backlog
   ≥US$600 mil M en el 4T26 sostiene el base.
3. **Precio por consulta en Search**: crecimiento de Search contra el de las consultas; la monetización de AI Mode. Search debajo de +8%
   dos trimestres seguidos acerca el bajista.
4. **FCF y retorno al accionista**: FCF negativo y recompras en cero; más deuda (US$127,5 mil M). Si vuelven las recompras, la gerencia ve
  la joroba terminada.
5. **Clientes de IA concentrados**: Anthropic (cliente, socio y participación), Meta y OpenAI; noticias como la pausa de Nscale o el
   menor ingreso de OpenAI pegan en el backlog y en el valor de Anthropic al mismo tiempo.
6. **TAC y acuerdos con Apple/Samsung** bajo el fallo de Mehta (renovación anual, sin exclusividad); apelaciones de ad tech y la DMA en
   la UE (provisión de contingencias US$13,8 mil M) [H] S1.
7. **Waymo** (viajes por semana, ciudades, pérdida de Other Bets) e **Isomorphic** (primer paciente dosificado).
8. **SpaceX y Anthropic**: el fin de las restricciones de venta de SpaceX y la próxima ronda u OPV de Anthropic (US$15 por acción en juego).
9. **ROIC**: si el ROIC mediano de 10 años cruza 30%, la regla v2 da CAP 20 (+US$6 en el base). Con la joroba, lo más probable es que baje.

## 8. Fuentes

- S1: SEC, 10-Q del 3T26 (presentado el 29-oct-2026) y 10-Q del 1T y 2T26, XBRL (companyfacts, CIK 1652044), vía `src/sec.py`.
- S2: SEC, 10-K 2025 (presentado el 5-feb-2026), XBRL.
- S3: Resultados del 3T26: [aiweekly.co](https://aiweekly.co/alerts/alphabet-posts-1276b-q3-with-google-cloud-up-103-to-307b-as-2027-capex-set-to),
  [unite.ai](https://www.unite.ai/alphabet-posts-25-revenue-growth-as-google-cloud-jumps-103/),
  [fourweekmba](https://fourweekmba.com/ai-google-cloud-revenue-doubles-to-30-7b-as-capex-hits-51-4b/),
  [MarketBeat, resumen de la llamada](https://marketbeat.com/instant-alerts/transcript-alphabet-q3-earnings-call-highlights-2026-10-29/).
- S4: Segmentos y TAC: [MediaPost](https://www.mediapost.com/publications/article/419068/google-ad-growth-slows-missing-wall-street-estima.html),
  [Nasdaq/Zacks](https://www.nasdaq.com/articles/alphabets-q3-earnings-beat-estimates-revenues-increase-y-y),
  [TheDesk](https://thedesk.net/2026/10/alphabet-google-youtube-q3-2026-earnings-report/).
- S5: SpaceX: [Bloomberg](https://www.bloomberg.com/news/articles/2026-04-15/alphabet-poised-for-100-billion-windfall-on-spacex-investment),
  [The Next Web](https://thenextweb.com/news/google-94-billion-spacex-shares-ipo-stake),
  [Motley Fool](https://fool.com/investing/2026/08/13/googl-just-revealed-how-many-spacex-shares-it-owns).
- S6: Anthropic: [Motley Fool](https://www.fool.com/investing/2026/07/27/googl-stake-spacex-941-billion-anthropic-even-more/),
  [Crunchbase, Serie H](https://news.crunchbase.com/ai/anthropic-nears-1t-valuation-65b-seriesh/),
  [DCD, 14%](https://datacenterdynamics.com/en/news/google-owns-14-percent-of-generative-ai-business-anthropic).
- S7: Waymo: [blog de Waymo](https://waymo.com/blog/2026/02/waymo-raises-usd16-billion-investment-round),
  [Yahoo Finance](https://finance.yahoo.com/news/waymo-valued-126-billion-latest-221100561.html), [TTNews](https://www.ttnews.com/articles/waymo-eyes-1-million-rides),
  [Sacra](https://sacra.com/c/waymo/).
- S8: TPU: [Yahoo Finance, Anthropic-Google-Broadcom](https://finance.yahoo.com/sectors/technology/articles/anthropic-google-broadcom-tpu-deal-113234906.html),
  [ITPro](https://www.itpro.com/uk/infrastructure/anthropic-pens-multi-gigawatt-tpu-deal-with-google-and-broadcom-as-claude-demand-picks-up),
  [SemiAnalysis](https://newsletter.semianalysis.com/i/180102610/googles-big-tpu-externalization-push-and-the-anthropic-deal),
  [ComSoc](https://techblog.comsoc.org/?p=1077182) (estimaciones de Morgan Stanley y TD Cowen).
- S9: Isomorphic: [HPCwire, Serie C](https://www.hpcwire.com/aiwire/2026/11/17/isomorphic-labs-announces-5b-series-c-funding/),
  [TechRepublic](https://www.techrepublic.com/article/news-isomorphic-labs-5-billion-ai-drug-discovery/).
- S10: Ad tech: [National Law Review](https://natlawreview.com/article/google-keeps-adx-court-orders-behavioral-remedies-ad-tech-antitrust-case),
  [AdExchanger](https://www.adexchanger.com/platforms/the-court-just-unsealed-judge-brinkemas-remedies-decision-in-the-google-ad-tech-antitrust-case-heres-your-tldr/).
- S11: Movimientos de la acción: [Motley Fool 25-nov-2026](https://www.fool.com/investing/2026/11/25/why-alphabet-stock-fell-today/),
  [Gotrade 4-dic](https://www.heygotrade.com/en/news/google-googl-stock-news-december-7-2026/),
  [TradingKey 10-dic](https://www.tradingkey.com/news/market-movers/262344334-market-movers-googl-20261210).
- S12: TradingView scanner (15-dic-2026): precio, market cap, acciones Clase A, beta de 5 años, máximo de 52 semanas, utilidad TTM.
- S13: Fallo de remedios de Search (juez Mehta, 2-sep-2025): sin venta de Chrome; prohíbe contratos exclusivos y permite los pagos por
  distribución (conocimiento previo; verificar contra el fallo si se cita en la ficha).
