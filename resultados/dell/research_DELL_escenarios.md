# Dell Technologies (DELL): turbina de value triggers, escenarios, base rates y opciones reales

Frente 3 de 3 (los números financieros detallados y la competencia están en los otros informes). Fecha: 2026-12-15. BORRADOR: no publicado
ni registrado en SUPUESTOS.md. Script de cálculo (scratchpad, no versionado):
`/tmp/claude-0/-home-user-expectation-investing/ca51f682-a392-5cbb-a11d-4845afbb7223/scratchpad/dell/dell_esc.py`.

Marcas: [H] hecho con fuente, [H-gerencia] dicho por la gerencia, [I] inferencia o supuesto propio.

## Fuentes (consultadas el 2026-12-15)

- **S1** SEC XBRL, companyfacts CIK 1571996 (10-K FY26 y 10-Q del 3T FY27, presentado el 2026-12-08), caché `data/sec/`.
- **S2** TradingView scanner (caché `data/tv_cadena_ia_2026-12-10.json` y `data/tv_sp500_metricas_2026-12-04.json`) y los datos de partida del pedido.
- **S3** Resultados del 3T FY27 (24-nov-2026), resúmenes secundarios: [Investing.com, slides](https://www.investing.com/news/company-news/dell-q3-fy27-slides-revenue-doubles-ai-backlog-hits-132b-93CH-5049313),
  [GuruFocus, highlights de la llamada](https://www.gurufocus.com/news/9218650/dell-technologies-inc-dell-q3-2027-earnings-call-highlights-record-549-billion-revenue-1323-billion-ai-backlog-and-a-25-billion-buyback-boost),
  [StorageNewsletter](https://www.storagenewsletter.com/2026/12/02/dell-technologies-fiscal-3q27-financial-results/),
  [Futurum](https://futurumgroup.com/insights/dell-q3-fy-2027-agentic-ai-creates-new-demand-for-cpu-servers/),
  [AI Weekly](https://aiweekly.co/alerts/dell-q3-revenue-doubles-to-549b-as-ai-server-backlog-hits-1323b-and-fy27),
  [Panabee](https://www.panabee.com/news/dell-earnings-q3-2027).
- **S4** Memoria y márgenes: [Finexus](https://api.finexus.net/api/news/earnings/135984/html), [Coinpaper (Barclays)](https://coinpaper.com/37372/dell-stock-plunges-11-as-barclays-warns-its-75-billion-ai-server-boom-may-be-weaker-than-it-appears),
  [Wiseek (escasez hasta 2028)](https://wiseek.ai/ticker/dell/news/dell-slides-11-8-as-ai-server-component-shortages-may-last-into-2028-ce742885150882192e7b79e2b0d20e6edf43b28e16690d252ed197d34b2270b0/),
  [Finimize (precios de memoria)](https://finimize.com/content/ais-memory-chip-boom-could-turn-into-a-price-slide).
- **S5** Ciclo: Apollo (vía Carnegie Endowment, jun-2026), citado en `src/strl.py`: capex de hiperescaladores 1,4% del PIB (2025) → 3,5% (2028-29).
- **S6** Base rates del proyecto (`src/baserates.py`, SEC frames 2015-2025) y `data/defaults_compania.csv`.

Limitación: el comunicado y las prepared remarks de Dell (investors.delltechnologies.com) y Next Platform no se pudieron abrir (host
bloqueado por la red de la sesión). Los datos de segmentos vienen de resúmenes secundarios; conviene conciliarlos con el 10-Q.

## 1. Punto de partida (datos que usa el modelo)

| Dato | Valor | Fuente |
|---|---|---|
| Precio | US$300,48 | [H] S2 |
| Acciones | 631 M (al 30-oct-2026; 667 M un año antes) | [H] S1 |
| Ventas TTM (al 3T FY27) | US$179.129 M (FY26: US$113.538 M; 3T FY27 US$54.937 M, +103%) | [H] S1 |
| EBIT GAAP TTM | US$19.575 M (10,9%); TradingView 20.236 (11,3%). 3T FY27: 13,5% | [H] S1/S2 |
| Margen bruto TTM / opex TTM | 20,0% / 9,1% de las ventas (FY26: 20,0% / 12,8%): el salto del margen es palanca operativa | [H] S1 |
| Deuda / caja | US$38.520 M / US$13.730 M (incluye la deuda de Dell Financial Services) | [H] S2 |
| Beta 5 años | 1,51 (dentro de 0,8-1,8; no aplica la beta de industria porque el CAP es 10) | [H] S2 |
| WACC | 11,17% (Ke 12,43% = 4,88% + 1,51 × 5%; Kd 6,13% × (1 − 19%); peso deuda 16,9%) | [I] convención |
| Tasa impositiva | 19% (TTM 18,3% = 3.462 / 18.965; default de la compañía 15,8%) | [H] S1 / [I] |
| Tasa de inversión incremental | 10% base (ver 2.3) | [I] |
| CAP (regla de ROIC, `v2_datos.cap_regla`) | **10 años**: ROIC mediano 8% (la plusvalía de EMC pesa) | [H] S1 |
| Intangibles (k_rd, k_sga) | 2,77% y 3,02% de las ventas | [H] S1 |

**Composición aproximada de las ventas TTM** [I] con datos de S3: servidores de IA ≈ US$64 mil M (36%; guía FY27 de US$78 mil M,
4T ≈ US$23,5 mil M), servidores tradicionales y redes ≈ US$45 mil M (25%; US$15 mil M en el 3T, +235%), almacenamiento ≈ US$19 mil M
(11%; récord de US$4,9 mil M en el 3T, +24%), CSG (PCs) ≈ US$51 mil M (28%; US$12,9 mil M en el 3T, +3%, consumo −15%).

**Márgenes por línea hoy** [H] S3 / [I]: ISG ganó US$7,1 mil M en el 3T (17%, +460 pb); la guía del 4T lo baja a ≈15% [H-gerencia]. CSG
5,5% (6,0% un año antes). La gerencia apunta a un margen operativo de **un dígito medio** en servidores de IA [H-gerencia]. Si la IA rinde
≈6%, servidores tradicionales y almacenamiento rinden ≈29% en el 3T [I]: muy por encima de la historia de ISG (12-15%). La explicación
más probable es la memoria: inventario comprado barato y precios de lista que suben con DRAM y NAND (hasta +400% desde 2024 según S4).
Ese margen es de pico y en buena parte transitorio [I].

**Backlog y guía** [H] S3: pedidos de IA de US$60,2 mil M en el trimestre; backlog de IA de US$132,3 mil M; guía FY27 de US$202 mil M de
ventas (sube US$10 mil M) y EPS non-GAAP ≈US$29,68; 4T ≈US$56,25 mil M. Recompra adicional autorizada de US$25 mil M. La gerencia espera
PCs flojas el año próximo (los clientes postergan la renovación por el precio de la memoria) [H-gerencia].

### 1.1 DCF inverso con la convención del proyecto

Crecimiento constante 10 años, inversión 10%, residual NOPAT/WACC, WACC 11,17% [I]:

| Margen EBIT GAAP de largo plazo | Crecimiento anual que descuenta el precio | P(base rate) (ventas > US$50 mil M, n=46) |
|---|---|---|
| 10,9% (TTM) | **+6,9%** | 28% |
| 8,5% | +11,1% | 7% |
| 7,0% | +14,4% | 4% |
| 4,5% (mediana de 10 años) | **+22,7%** | 0% |

Nota: con 4,5% coincido con el +22% del pedido. Con el margen TTM obtengo **+6,9%**, no −4%. La diferencia probablemente viene de otro
WACC o de un EBIT futuro como base: conviene revisar ese cálculo [I]. La mediana de crecimiento a 10 años de las compañías de este tamaño
es 3,9% (p75 7,6%, p90 9,9%) [H] S6.

**Lectura más útil: qué hay que creer para pagar US$300** [I] (modelo v2, CAP 10):
- Sin crecimiento y con el margen TTM de 10,9% para siempre: **US$186**.
- Ventas +32% el año 1 (≈ consenso FY28) y después **plano**, con margen de 10,9% para siempre: US$250.
- Ventas +32% el año 1, después **+3% anual para siempre** y margen de 10,9% para siempre: **US$303 ≈ precio**.
- Ventas +32% y +8%, después +3%, con margen de 9% en 4 años: US$260.

El precio descuenta que la utilidad de pico del FY28 no se revierte: ni las ventas ni el margen vuelven atrás. El P/E de 8,6x sobre el
EPS 2027E engaña. Ese EPS es ajustado (sin amortización ni SBC) y de pico de ciclo, y con WACC de 11,2% el múltiplo de equilibrio sin
crecimiento ya es ≈9x el NOPAT [I].

## 2. Turbina de value triggers

### 2.1 Ventas

| Trigger | Estado | Dirección |
|---|---|---|
| **Servidores de IA** (36% de las ventas) | Backlog de US$132 mil M ≈ 1,7 años de ventas de IA al ritmo del FY27 [H] S3; neoclouds, soberanos y empresas | Sube 1-2 años; después depende del capex de 2028-29 (pico de 3,5% del PIB, S5) |
| **Servidores tradicionales** (25%) | +235% en el 3T [H] S3: renovación, CPUs para IA agéntica (Futurum) e **inflación del precio de la memoria** trasladada al cliente (Barclays, S4) | La parte de precio se revierte cuando baje la memoria (Omdia: DRAM −12% en 2028 y −30% en 2029, S4) |
| **Almacenamiento** (11%) | +24%, récord, productos propios (PowerStore, PowerScale) [H] S3 | Estable y de mejor margen; la IA empresarial necesita datos on-premise |
| **PCs (CSG)** (28%) | +3%; consumo −15%; renovaciones postergadas por la memoria [H-gerencia] | Flojo en 2027; renovación posterior (fin de Windows 10, PCs con IA) |
| **Precio (memoria)** | Parte del crecimiento de las ventas es precio y no unidades [I] | Ventas infladas hoy; deflación en 2028-29 |

### 2.2 Costos

| Trigger | Estado | Efecto en el margen |
|---|---|---|
| **Mezcla de IA** (margen operativo de un dígito medio) | La IA pasa de ≈20% a ≈36-45% de las ventas [I] | Baja el margen consolidado al normalizarse los otros negocios |
| **Memoria** (DRAM/NAND) | Pedidos de IA con precio fijado meses atrás y memoria comprada más cara (S4); escasez hasta 2027-28 | Hoy suma en tradicionales (precio) y resta en IA; al bajar, se pierde la ganancia de inventario |
| **Escala en opex** | Opex de 12,8% → 9,1% de las ventas en un año [H] S1 | La palanca más firme: el opex creció 12% con ventas +58% |
| **Margen de ISG** | 17% en el 3T → ≈15% guía del 4T [H-gerencia] | Primer paso de la normalización |

**Margen EBIT GAAP de largo plazo por línea** [I] (año 10, después de ≈0,6% de costos corporativos: SBC ≈US$0,75 mil M, amortización e
ítems no asignados):

| Escenario | IA (peso; margen) | Tradicionales + almacenamiento | PCs (CSG) | Margen ponderado |
|---|---|---|---|---|
| Bajista | 35%; 3% | 27%; 9% | 38%; 4% | ≈4,4% → usado **4,5%** |
| Base | 42%; 5,5% | 28%; 12% | 30%; 5% | ≈6,6% → usado **7,5%** (+0,9 pp de escala de opex) |
| Alcista | 45%; 7% | 30%; 13,5% | 25%; 6% | ≈8,1% → usado **9,0%** (escala y software o servicios) |

Referencias [H] S1: margen EBIT GAAP de 5,6% (FY23), 5,9% (FY24), 6,5% (FY25), 7,2% (FY26), 10,9% (TTM); mediana de 10 años ≈4,4%
(con la amortización de EMC en los primeros años).

### 2.3 Inversión

- Capex TTM US$3.908 M contra D&A de US$3.061 M: capex neto US$0,85 mil M (≈1% del ΔVentas) [H] S1.
- Capital de trabajo operativo: inventario US$6,9 → 29,4 mil M; cuentas por cobrar 11,7 → 28,9; proveedores 23,8 → 57,8 (oct-25 → oct-26):
  Δ(inventario + cobrar − pagar) = +US$5,7 mil M, compensado por ingresos diferidos (+US$7,7 mil M) [H] S1.
- **Financiamiento a clientes** (DFS): cuentas por cobrar financieras de US$13,2 → 20,9 mil M en un año (+US$7,8 mil M) [H] S1. Es
  financiamiento de proveedor con riesgo de crédito de neoclouds; recuerda a Lucent y Nortel en 2000 [I].
- Con el flujo operativo (CFO TTM US$15,4 mil M contra NI + D&A + SBC ≈ US$19,1 mil M: consumo de capital de trabajo ≈US$3,7 mil M), la
  tasa TTM es ≈ (0,85 + 3,7) / 75 ≈ **6%** del ΔVentas [I]. El default de 5 años de la compañía es 21,5% (S6).
- Supuesto: **10% base**, 15% bajista (más inventario y financiamiento), 5% alcista, 12% pico temprano. Con ventas en baja, la tasa
  **libera** capital (inventario y cuentas por cobrar), como en el ciclo real del hardware [I].

### 2.4 ¿Qué trigger mueve más el valor? (escenario base, modelo v2)

| Shock sobre el base (US$177) | Valor | Cambio |
|---|---|---|
| **Margen LP ±1 pp** (8,5% / 6,5%) | US$201 / US$154 | **±13,4%** |
| Ventas: pico de IA +10% (años 1-3) | US$192 | +8,4% |
| Ventas +1 pp todos los años | US$190 | +7,4% |
| Normalización más dura (años 4-5, −5 pp extra cada uno) | US$164 | −7,5% |
| Margen llega en 2 años (normalización rápida por memoria y mezcla) | US$168 | −5,1% |
| Margen llega en 6 años (pico sostenido) | US$185 | +4,3% |
| Inversión +10 pp (20%) / 0% | US$168 / US$186 | −5,0% / +5,0% |
| Impuesto 23% | US$166 | −6,3% |
| Beta 1,31 (WACC 10,3%) | US$195 | +10% |

**El trigger dominante es el margen de largo plazo** (mezcla de IA y normalización de la memoria): 1 pp vale ≈US$24 por acción, el
doble que un pico de IA 10% más alto. Las ventas de IA mueven poco porque su margen es bajo: US$30 mil M más de IA con 5,5% de margen
valen ≈US$1,3 mil M de NOPAT anual [I]. El segundo trigger es la **duración del pico**: cuántos años se sostiene un margen de 10-13% antes
de converger.

## 3. Escenarios (año 1 ≈ nov-26 a oct-27 ≈ FY28; año 3 ≈ FY30 ≈ 2029, pico del capex)

**Parámetros comunes** [I]: base de ventas TTM US$179,1 mil M; margen inicial 10,9% que converge linealmente a la meta; impuesto 19%;
residual NOPAT/WACC sin crecimiento; CAP 10 (alcista 15, regla de `calcular_v2`).

| Escenario | Prob. | Trayectoria de ventas (10 tasas) | Ventas (US$ mil M): año 1 / pico / año 10 | Margen EBIT GAAP LP (años) | Inversión | Impuesto | Lógica |
|---|---|---|---|---|---|---|---|
| **Bajista** | 25% | +15, −10, −25, −15, 0, 2, 2, 2, 2, 2 | 206 / 206 / 130 (CAGR −3,1%) | **4,5%** (3) | 15% | 19% | El backlog se entrega en 2027, pero los pedidos caen: los neoclouds pierden financiamiento (las cuentas por cobrar de DFS se deterioran), los hiperescaladores recortan en 2028 y la memoria baja los precios. Los servidores de IA se vuelven commodity (Supermicro, ODM): margen de 3%. PCs flojas. Ventas al nivel de FY26 + 10%. |
| **Base** | 45% | +32, +8, +3, −12, −8, 3, 3, 3, 3, 3 | 236 / 263 / 247 (CAGR +3,3%) | **7,5%** (4) | 10% | 19% | Consenso del FY28 (≈US$236 mil M); pico en 2029 con el capex a 3,5% del PIB (S5); normalización de −19% en dos años (deflación de la memoria y menos capex, como Cisco en 2001-02) y +3% después. IA a margen de un dígito medio; tradicionales y almacenamiento vuelven a 12%. |
| **Alcista** | 20% | +38, +15, +8, 0, −3, 4, 4, 4, 3, 3 | 247 / 307 / 355 (CAGR +7,1%) | **9,0%** (5) | 5% | 19% | La IA empresarial y soberana on-premise toma el relevo de los hiperescaladores: inferencia y agentes en servidores tradicionales y almacenamiento propio. Hay escala de opex y el margen de la IA sube a ≈7%. |
| **Pico temprano** | 10% | +20, −15, −10, −5, 2, 2, 2, 2, 2, 2 | 215 / 215 / 176 (CAGR −0,2%) | **5,5%** (3) | 12% | 19% | El ciclo llega al pico en 2027 y no en 2028-29: se cancela parte del backlog (pedidos de neoclouds con financiamiento frágil) y la memoria corrige antes. |

**Justificación de las probabilidades** [I]:
- **Base rates** (ventas > US$50 mil M, n=46, S6): 93% de las compañías crece al menos −3,1% anual (el bajista exige estar en el 7% peor);
  59% llega a +3,3% (base) y 26% a +7,1% (alcista). Sin ajuste, el bajista tendría ≈10%.
- Se sube a 25% + 10% (pico temprano) porque **el punto de partida es un pico cíclico**: ventas TTM +58% y trimestre +103%, crecimiento
  financiado por proveedores y precios de memoria inflados. Los base rates (con sesgo de supervivencia) no distinguen el punto del ciclo.
  Antecedentes del hardware en un pico: Cisco −18% (FY02), Sun −30% en 2001-03, Lucent −50% y más, Supermicro en 2024-25.
- El alcista (20%) coincide con el base rate de crecer ≥7% (26%), con un descuento por la mezcla de bajo margen.
- Evidencia a favor del base y del alcista: backlog de US$132 mil M, escasez de memoria y componentes hasta 2027-28 y la gerencia confiada
  en el FY28 [H-gerencia].

## 4. Resultado del modelo (convención del proyecto, `ficha.calcular_v2`, Rf 4,88%, CAP 10)

| Escenario | Prob. | CAP | Valor v1 | **Valor v2** | vs precio |
|---|---|---|---|---|---|
| Bajista | 25% | 10 | US$56 | **US$57** | −81% |
| Base | 45% | 10 | US$173 | **US$177** | −41% |
| Alcista | 20% | 15 | US$294 | **US$313** | +4% |
| Pico temprano | 10% | 10 | US$85 | **US$87** | −71% |
| **Valor esperado** | | | US$159 | **US$165** | **−45%** |

- **Veredicto: SEGUIMIENTO** (lejos de COMPRA). Precio de entrada con margen de seguridad de 20%: **≈US$138**. MIFP: infinito (con la
  trayectoria del base ningún período de ventaja alcanza el precio).
- Turbina estándar de `calcular` (base, v1): ventas +1 pp +6,6%; margen +1 pp +16%; inversión +10 pp −5,1%; WACC −0,5 pp +5,7%.
- **Sensibilidad a las probabilidades**: (35/40/15/10) → US$147; (15/45/30/10) → US$191; (20/50/25/5) → US$183. Ni la combinación más
  optimista razonable se acerca a US$300: hace falta ≈100% de alcista.
- **Deuda de DFS** [I] (posible cambio de convención; preguntar antes): si las cuentas por cobrar financieras (US$20,9 mil M) se
  netearan contra la deuda como activo financiero, el valor sube ≈US$33 por acción, pero la tasa de inversión debería subir en la misma
  medida. No cambia la conclusión.

### 4.1 Sensibilidad a demoras (como `strl.py`)

Escenario base con las ventas corridas (el año 1 queda plano y el resto se mueve un año):

| Demora | Valor del base | Valor esperado | vs precio |
|---|---|---|---|
| 0 años | US$177 | US$165 | −45% |
| 1 año | US$169 | US$161 | −46% |
| 2 años | US$162 | US$158 | −47% |
| Pico 1 año después, al mismo nivel (estirado) | US$174 | US$164 | −45% |

Una demora cuesta ≈US$8 por acción y año en el base (≈5%). Para Dell una demora es menos grave que para STRL: el backlog no se pierde,
se corre. El riesgo real del ciclo no es la demora sino la **cancelación**, que es el escenario de pico temprano [I].

## 5. Opciones reales (para `src/opciones_reales.py`) y recompras

Black-Scholes con S = valor presente hoy de los flujos del proyecto, X = inversión, r = 4,88%, k = WACC 11,17% [I]:

| Opción | Qué es | Parámetros | Valor | Escenarios sin la opción |
|---|---|---|---|---|
| **IA empresarial on-premise** (AI Factory, inferencia privada, soberanos) por encima del base | US$30 mil M de ventas adicionales con margen de 8% (servidores + almacenamiento + servicios), 19% de impuesto | flujo US$1,94 mil M/año, 10 años; X = 10% del ΔVentas = US$3 mil M; T = 3; σ = 50% | US$5,8 mil M = **US$9,3/acción**; P(ejercer) 82% | Bajista, Base, Pico temprano |
| **Servicios y software de infraestructura** (gestión de AI Factory, APEX, almacenamiento propio) | US$5 mil M de ventas adicionales con margen de 20% | flujo US$0,81 mil M/año, 12 años; X = US$3 mil M; T = 3; σ = 40% | US$1,6 mil M = **US$2,5/acción**; 58% | Bajista, Base, Pico temprano |
| **Renovación de PCs con IA** por encima del base (2028-29) | US$10 mil M de ventas adicionales por 4 años con margen de 5% | flujo US$0,41 mil M/año; X = US$0,5 mil M; T = 1,5; σ = 35% | US$0,6 mil M = **US$1,0/acción**; 96% | Bajista, Base |
| **Financiamiento de neoclouds y soberanos (DFS)** | US$20 mil M de cartera adicional con spread neto de 2,5% | flujo US$0,41 mil M/año, 7 años; X = 10% de capital = US$2 mil M; T = 2; σ = 45% | US$0,3 mil M = **US$0,5/acción**; 28% | Todos (riesgo de crédito alto) |

**Suma de las opciones** ≈US$13 por acción. Ponderadas por los escenarios que no las incluyen, suman ≈US$10-11 al valor esperado, que
pasaría de US$165 a ≈US$176 (−41%). No cambian el veredicto [I].

**Recompras** [H] S1/S3: US$9,8 mil M en 9 meses del FY27 (acciones 667 M → 631 M en un año) y US$25 mil M nuevos autorizados. Valor
por acción remanente después de recomprar al precio actual, V' = (V·N − X) / (N − X/P) [I]:

| Valor intrínseco | Recompra de US$10 mil M (5,3% de las acciones) | Recompra de US$25 mil M (13,2%) |
|---|---|---|
| US$165 (valor esperado) | US$158 (**−US$7,5**) | US$145 (**−US$20,5**) |
| US$313 (alcista) | +US$0,7 | +US$1,9 |
| US$400 (precio necesario para que convenga) | +US$5,5 | +US$15 |

Con el valor esperado del modelo, recomprar a US$300 **destruye** valor para el accionista que se queda. Además se financia en parte con
deuda (la deuda pasó de US$31,2 a 38,5 mil M y el patrimonio es negativo, −US$0,46 mil M, S2). Solo suma si el alcista es el escenario
correcto [I].

## 6. Qué vigilar

1. **Margen de ISG**: guía del 4T ≈15% (3T 17%). Si en el FY28 baja de 12%, se confirma la normalización (base o bajista); si queda
   ≥14% con la IA en más de 50% de ISG, se acerca el alcista [H-gerencia]/[I].
2. **Pedidos de IA contra entregas** (book-to-bill): pedidos de US$60 mil M en el 3T. Dos trimestres seguidos con pedidos por debajo de
   las entregas anticipan el pico [I]. Backlog ≥ US$130 mil M.
3. **Precios de DRAM y NAND**: si bajan en 2028 (−12%) y 2029 (−30%, Omdia), caen las ventas de servidores tradicionales (por precio) y
   el margen se normaliza. Mirar los contratos trimestrales de Samsung, SK Hynix y Micron [H] S4.
4. **Financiamiento a clientes (DFS)**: cuentas por cobrar de US$20,9 mil M (+59%). Señal de alarma: crecen más rápido que las ventas
   de IA, hay previsiones o castigos, o se concentran en neoclouds [I].
5. **Capital de trabajo**: inventario de US$29,4 mil M (4x en un año) contra proveedores; un salto del inventario sin ventas sería la
   primera señal de cancelaciones [I].
6. **Capex de los hiperescaladores 2027-28** (guías de ene-feb-2027) y su trayectoria hacia 3,5% del PIB (S5).
7. **Mezcla de clientes de IA**: proporción de empresas y soberanos contra neoclouds. Más empresas valida la opción on-premise [I].
8. **CSG**: consumo −15%; ver si la renovación de PCs empresariales llega en el FY28 o se posterga otra vez por la memoria [H-gerencia].
9. **Recompras contra deuda**: recomprar a más de US$165 con deuda nueva resta valor según este modelo [I].
10. **Guía del FY28** (fines de feb-2027): ventas, margen non-GAAP y EPS contra el consenso (US$34,98) [H] S2.
