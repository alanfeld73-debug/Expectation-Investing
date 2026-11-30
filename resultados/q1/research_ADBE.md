# ADBE — Adobe Inc.: research para normalización (Q1)

Fecha de corte: 30-nov-2026. Montos en US$ millones salvo indicación.
Convención: **[H]** = hecho con fuente y fecha; **[I]** = inferencia o cálculo propio.
Ejercicio fiscal: cierra el viernes más cercano a fin de noviembre. El FY2026 cerró el 27-nov-2026 y sus resultados
(4T26 y guía FY2027) **todavía no se publicaron** (se esperan a mediados de dic-2026). El último dato reportado es el
3T26 (cerrado el 28-ago-2026).
Fuentes principales: comunicados 8-K (ex. 99.1) de 4T25 (10-dic-2025), 1T26 (12-mar-2026), 2T26 (11-jun-2026),
3T26 (10-sep-2026); 10-Q 3T26 (22-sep-2026); 8-K de recompras (21-abr-2026) y de sucesión del CEO (3-sep-2026);
XBRL local (`data/sec/companyfacts_0000796343.json`). Prensa solo para competencia y consenso.

## Conclusión en una línea
El **crecimiento** histórico no sirve de guía: el CAGR de 10 años (17%) incluye la transición a suscripción y compras;
el ARR orgánico se desacelera a ~8% (meta FY26 de +10,2% que incluye ~1,9 pp de Semrush) y el consenso FY27 es ~9%
con M&A. El **margen** histórico sí sirve, pero por razones distintas a las del filtro: la mediana de 10 años (32,2%)
está por debajo del margen GAAP actual (35,7% TTM; ~36,4% sin one-offs) porque incluye años de escala menor y la multa
de Figma de 2024; a la vez, el margen viene bajando (no GAAP 46,2% en FY25 → ~45% en FY26 → 44% guiado para el 4T26)
por costo de inferencia de IA y la estrategia freemium. Usar ~34% como margen sostenible y crecimiento de ~6-7% para
2027-2030. A US$228,6 (9,3x EPS no GAAP FY26) el precio descuenta crecimiento de ~4% (g implícito del screen) con
margen de 32%: el caso existe, pero el riesgo es de **sustitución estructural** de puestos creativos por IA, no de
normalización.

Alerta de insumo del modelo [I]: la tasa impositiva del screen (14,1%) es baja. La tasa GAAP guiada para FY26 es
~22,5% [H] y la de FY2021-2025 fue 15,5-20,8% [H] XBRL. Con 14% se sobrestima el NOPAT ~10%. Sugerencia: 20-21%.

## 1. Ventas, EBIT, utilidad, FCF y márgenes

| Concepto | FY2025 (cerrado 28-nov-2025) | TTM (4T25 + 9M26, a 28-ago-2026) | 3T26 (trimestre) |
|---|---|---|---|
| Ventas | 23.769 [H] | 25.970 [I] | 6.760 [H] (+13%; +12% cc) |
| EBIT GAAP | 8.706 [H] | 9.271 [I] | 2.354 [H] |
| Margen EBIT GAAP | 36,6% [I] | 35,7% [I] | 34,8% [I] |
| Utilidad neta | 7.130 [H] | 7.284 [I] | 1.827 [H] |
| Flujo operativo | 10.031 [H] | 10.806 [I] | 2.523 [H] |
| Capex | 179 [H] | 214 [I] | 85 [H] |
| FCF (FCO - capex) | 9.852 [I] | 10.592 [I] | 2.438 [I] |
| Margen FCF | 41,4% [I] | 40,8% [I] | 36,1% [I] |
| EBIT no GAAP (compañía) | 10.986 (46,2%) [H] | — | 2.974 (44,0%) [H] |
| SBC y compensación diferida (gasto, no se suma) | 1.973 [H] | ~2.115 [I] (8,1% de ventas) | 544 [H] |

- [H] FY2025: 8-K 10-dic-2025. 3T26/9M26: 8-K 10-sep-2026 y 10-Q 22-sep-2026. Series FCO/capex: XBRL.
- [I] TTM = FY2025 - 9M25 + 9M26 (ventas 23.769 - 17.575 + 19.776; EBIT 8.706 - 6.445 + 7.010; NI 7.130 - 5.274 + 5.428).
- [H] Margen bruto en retroceso: costo de suscripción del 3T26 633 (+24% interanual) vs. ventas de suscripción 6.582
  (+14%) (8-K 3T26). [I] Coherente con el mayor costo de cómputo de IA generativa (Firefly, agentes) y con freemium.
- [H] Guía FY2026 (10-sep-2026): ventas 26.576-26.626 (+12%); EPS GAAP US$18,12-18,17; EPS no GAAP US$24,45-24,50;
  margen GAAP ~35,0%; margen no GAAP ~45,0%; 4T26 margen GAAP 34,0% y no GAAP 44,0%.

## 2. Ítems no recurrentes en el TTM (para normalizar el EBIT)

| Ítem (dentro del EBIT GAAP) | 4T25 | 9M26 | TTM | Fuente |
|---|---|---|---|---|
| Amortización de intangibles de compras (costo de ventas + gasto) | 61 | 143 | **204** | [H] conciliaciones no GAAP 8-K 4T25 y 10-Q 3T26 (nota de segmentos) |
| Contingencia por litigio: acuerdo con el DOJ/FTC (ROSCA, prácticas de cancelación de suscripciones), firmado el 12-mar-2026 | — | 92 (1T26: 62; 2T26: 30) | **92** | [H] 10-Q 3T26 (nota de litigios y tabla de segmentos) |
| Deterioro de goodwill (unidad Publishing & Advertising), 2T26 | — | 70 | **70** | [H] 8-K 2T26 y 10-Q 3T26 |
| Gastos de adquisición (Semrush) | 1 | 25 | **26** | [H] ídem |
| Total | 62 | 330 | **392** | [I] |

EBIT normalizado TTM [I]:
- Sin one-offs (contingencia + deterioro + gastos de adquisición = 188): 9.271 + 188 = **9.459 → 36,4%** (incluye amortización de compras).
- Sin one-offs ni amortización: 9.663 → 37,2% (solo de referencia).
- Historia de one-offs [H] (8-K 4T25): FY2024 incluye 1.000 de indemnización por la ruptura con Figma más 7 de gastos de
  adquisición, 100 de deterioro de arrendamientos y una reversión de contingencia de -44. Margen GAAP FY2024 31,3% →
  ~36,0% normalizado [I]. FY2025 casi sin one-offs (1).
- [I] La SBC (8% de ventas) es gasto y queda dentro. Es la mayor diferencia entre el margen GAAP (35%) y el no GAAP (45%).

## 3. M&A reciente y efecto en ventas y consenso

- [H] **Semrush** (SEO y optimización para motores generativos/agentes): cierre 28-abr-2026, precio 1.874 (casi todo en
  efectivo); intangibles 582 (tecnología 415 a 7 años; clientes 107 a 11 años; marcas 60), goodwill 1.251; caja adquirida
  262 (10-Q 3T26, nota 3). ARR aportado ~480 al cierre del 2T26; ~40 de ingreso por suscripción en el 2T26 (parcial)
  (8-K 2T26).
- [I] Aporte al crecimiento: ~120/trimestre de ingresos ≈ 2 pp en el 3T26 y ~1,2 pp en FY26 (7 meses). Crecimiento
  orgánico en cc del 3T26 ≈ 12% - 2% ≈ **~10%**.
- [I] La meta de ARR de FY26 (+10,2%, fijada en dic-2025 **sin** Semrush) se mantuvo después de sumar ~480 de Semrush
  (~1,9 pp sobre la base de 25.660). La meta orgánica implícita bajó a ~8,3%. BTIG leyó que la meta implica una caída
  de ~16% del ARR neto nuevo del 4T26 [prensa, Stocktwits, sep-2026].
- [H] ARR total: 25.660 al inicio de FY26 (revaluado); 26.060 (1T26); 27.100 (2T26, con Semrush); 27.500 (3T26), +11,2%
  interanual con Semrush (10-Q 3T26). ARR "AI-first" > 650 (+150% interanual) [H] 8-K 3T26 y prensa.
- [I] Consenso: el "consenso" del screen (11,9%) es el crecimiento de FY26 con Semrush. Para FY27 el consenso de prensa
  es ~+9% (US$28.900) y EPS no GAAP ~US$27,6 [TIKR, sep-2026, sin verificar]. Con Semrush entero en la base, el orgánico
  implícito del FY27 es ~8%.
- [H] Otras compras históricas (XBRL): Magento + Marketo 2018 (6.314), Workfront 2021 (2.682). Figma (20.000) cancelada
  en dic-2023.

## 4. Guía 2026-2027 y metas de mediano plazo

- [H] Guía FY2026: ver sección 1. Evolución: dic-2025 ventas 25.900-26.100 y EPS no GAAP US$23,30-23,50 (sin
  Semrush) → jun-2026 26.500-26.600 → sep-2026 26.576-26.626 / US$24,45-24,50. Meta de ARR de +10,2% sin cambios en todo el año.
- [H] Sin guía FY2027 todavía: se publicará con el 4T26 (dic-2026), ya con el nuevo CEO.
- [H] Cambios de dirección: Shantanu Narayen anunció el 12-mar-2026 que deja el cargo de CEO; Anil Chakravarthy
  (presidente de Customer Experience Orchestration y de operaciones de campo) asume como CEO el **1-dic-2026** y Narayen
  pasa a presidente ejecutivo del directorio (8-K 3-sep-2026). El CFO Dan Durn se fue el 15-jun-2026 (Steve Day es CFO
  interino). David Wadhwani, presidente de Creativity & Productivity, renunció con efecto el 27-sep-2026.
- [H] Reportes: desde FY26 la guía es por grupo de clientes (Business Professionals & Consumers; Creative & Marketing
  Professionals) y ARR total (8-K 4T25).
- [H] Tasa no GAAP de largo plazo fija en 18% para FY2026-2028 (8-K 3T26).
- [I] No encontré metas de margen de mediano plazo publicadas en el Investor Session del 21-abr-2026 (Adobe Summit).
  La dirección habló de un giro a freemium (Acrobat, Firefly) que baja el crecimiento del ARR de suscriptores individuales
  en el 2S26 [prensa del call 2T26].

## 5. ¿Son representativos el margen y el crecimiento de 10 años? Estimación 2027-2030

Margen EBIT GAAP histórico [H] XBRL: 2016 25,5%; 2017 29,7%; 2018 31,5%; 2019 29,3%; 2020 32,9%; 2021 36,8%;
2022 34,6%; 2023 34,3%; 2024 31,3% (~36,0% sin Figma); 2025 36,6%; TTM 35,7%. Mediana 2016-2025: **32,2%**.
Ventas [H]: 2015 4.796 → 2025 23.769 (CAGR 17,4%); 2022-2025: +11%, +10%, +11%, +11%.

- **Margen**: la mediana subestima el nivel actual, pero la tendencia es a la baja [I]. Factores a la baja: costo de
  cómputo de IA (costo de suscripción +24% contra ventas +14%), freemium (más usuarios con menor ingreso por usuario),
  mayor inversión en I+D y ventas (gastos operativos del 3T26 +15%), amortización de Semrush. A la alza: recompras no
  afectan el margen; escala; precios de los planes con IA.
  **Estimación de margen EBIT GAAP sostenible 2027-2030: ~34% (rango 31-36%)**. La mediana de 32,2% queda en la parte
  conservadora del rango y es defendible como base de un caso prudente.
- **Crecimiento**: el historial no es representativo [I]. El ARR orgánico baja de 11,5% (FY25) a ~8% (FY26e) y el ARR neto
  nuevo cae. Los motores son Acrobat/Express (Business Professionals & Consumers +16%), los productos de marketing
  (GenStudio, AEM, Semrush) y el monetizar IA con créditos. Los riesgos son la sustitución de asientos de diseño y video
  por herramientas generativas (Canva, Figma, modelos de OpenAI y Google, y agentes que generan contenido sin abrir
  Photoshop), la presión de precios en el segmento de entrada y menos contrataciones de profesionales creativos.
  **Estimación de crecimiento de ventas 2027-2030: ~6,5% anual (rango 3% a 9%)**, con un perfil de ~8% en FY27 que baja a
  ~5% en FY30. Bajista: 2-3% con margen de 30% (sustitución acelerada en Creative Cloud individual y pymes). Alcista: 9-10%
  si el ARR de IA y Business Professionals & Consumers compensan.
- [I] Lectura para el DCF inverso: el precio descuenta ~4% de crecimiento con margen de 32% (g implícito del screen 4,0%).
  Con la base (6,5% y 34%) el valor es mayor que el que estima el filtro, **siempre que** se corrija la tasa impositiva a
  ~20-21%, lo que resta valor. Los dos ajustes se compensan en parte; el upside de ~18% del filtro parece razonable en
  la base, con una cola bajista gruesa.

## 6. Posición competitiva frente a la IA

- [H] Métricas propias: más de 1.000 millones de usuarios activos mensuales en creatividad y productividad (8-K 3T26); ARR
  "AI-first" > 650 (+150% interanual); subscription revenue del 3T26: Business Professionals & Consumers +16%, Creative &
  Marketing Professionals +13% (con Semrush).
- [H] Competidores (prensa, 2026): Canva cerró 2025 con ~US$4.000 de ARR, 265 M de usuarios mensuales y 31 M de pagos; 2T26
  con ingresos de US$922 (+25%), y en ago-2026 recortó su crecimiento esperado de 2026 de 30% a 20% por el costo de
  servir IA (Fortune, 12-ago-2026). Figma: ingresos 2025 US$1.056 (+41%), guía 2026 ~US$1.370 (+30%); en el 2T26 creció
  48% pero su margen FCF cayó de 27% a 14% (resúmenes de prensa). Morgan Stanley bajó ADBE a Equal-Weight por la presión
  de Figma, Canva y modelos de IA (prensa, 2026).
- [I] Lectura: la IA reduce la barrera de habilidad que protegía a Photoshop, Illustrator y Premiere, y abre el mercado
  a jugadores nativos de IA. A la vez, el costo de inferencia golpea a todos (Canva y Figma también muestran presión de
  márgenes), lo que favorece a quien tiene escala y caja. Adobe conserva el flujo de trabajo profesional, Acrobat/PDF
  (estándar de facto), datos de entrenamiento con licencia (Firefly "comercialmente seguro") y la nube de marketing
  empresarial. Pierde poder de precio en el extremo bajo. Ventaja competitiva: sigue siendo larga en el segmento
  profesional y empresarial, pero más corta que la que reflejan 10 años de márgenes.
- [H] Riesgo reconocido en el 10-Q 3T26: competencia de "AI or cloud-native companies" y de soluciones "embedded within or
  operating across third-party AI platforms" (factores de riesgo).

## 7. Deuda neta, caja y recompras

- [H] 28-ago-2026: caja 4.359 + inversiones corto plazo 1.280 = 5.639; deuda corriente 1.597 (notas que vencen en
  feb y abr de 2027 por 1.349 + papel comercial 248) + deuda de largo plazo 4.766 = 6.363. **Deuda neta ≈ 724** (~0,07x
  EBITDA) [I]. Al cierre de FY25 había caja neta de ~385 [I].
- [H] Recompras: FY2024 9.500; FY2025 11.281; 9M26 6.821 (3T26: 2.232, ~9,5 M de acciones). Nueva autorización de 25.000
  hasta el 30-abr-2030 (8-K 21-abr-2026).
- [H] Acciones diluidas: 395 M en 3T26 vs. 424 M en 3T25 (-6,8%); guía 4T26 ~389 M.
- [I] Las recompras de 9M26 (6.821) equivalen al 91% del FCF del período (7.466 = FCO 7.646 - capex 180); con
  caja neta casi nula, el ritmo futuro debería acercarse al FCF (~10.000/año, ~11% de la capitalización actual de ~US$89.000).
- [H] Capitalización [I]: US$228,55 x ~389 M acciones = ~US$88.900. P/E no GAAP FY26 ~9,3x; P/E GAAP ~12,6x; rendimiento
  FCF TTM ~11,9% (~9,5% si se resta la SBC).

## 8. Value triggers y qué vigilar

| Trigger | Dirección probable | Qué mirar |
|---|---|---|
| Ventas: volumen | negativo a neutro | ARR neto nuevo trimestral; usuarios pagos vs. freemium; asientos de Creative Cloud individual y pymes |
| Ventas: precio/mezcla | mixto | Monetización de créditos de IA y planes premium; descuentos en el extremo bajo; peso de marketing empresarial y Semrush |
| Costos: escala | negativo | Margen bruto de suscripción (costo de inferencia); gasto en I+D y ventas |
| Inversión | neutro | M&A (Semrush; posibles compras de IA con el nuevo CEO); capex bajo (<1% de ventas) |

Qué vigilar [I]:
1. **Resultados 4T26 y guía FY2027 (mediados de dic-2026)**, la primera del CEO Chakravarthy: meta de ARR orgánico (< 8% confirma
   desaceleración estructural); margen no GAAP guiado (< 44% indica que el costo de IA es permanente).
2. Posible "reset" de expectativas por el CEO nuevo (reestructuración, cambio de reportes o metas): riesgo de evento.
3. CFO permanente (vacante desde jun-2026).
4. Canva: crecimiento y márgenes, posible salida a bolsa (comparables públicos). Figma: crecimiento en el segmento de diseño.
5. Business Professionals & Consumers (+16%): es el motor actual; vigilar Acrobat frente a asistentes de IA que leen y
   editan PDF (ChatGPT, Gemini, Copilot).
6. Tasa impositiva GAAP (~22,5% en FY26 vs. 18,4% en FY25) por cambios regulatorios: afecta el NOPAT.

## 9. Fuentes

Primarias (sec.gov, bajadas el 30-nov-2026):
- 8-K 10-sep-2026, ex. 99.1 "Adobe Reports Record Q3 Results": https://www.sec.gov/Archives/edgar/data/796343/000079634326000147/adbeex991q326.htm
- 10-Q 3T26 (22-sep-2026): https://www.sec.gov/Archives/edgar/data/796343/000079634326000156/adbe-20260828.htm
- 8-K 11-jun-2026, ex. 99.1 (2T26, Semrush, salida del CFO): https://www.sec.gov/Archives/edgar/data/796343/000079634326000109/adbeex991q226.htm
- 8-K 12-mar-2026, ex. 99.1-99.3 (1T26 y transición del CEO): https://www.sec.gov/Archives/edgar/data/796343/000079634326000048/adbeex991q126.htm y https://www.sec.gov/Archives/edgar/data/796343/000079634326000048/adbeex992q126.htm
- 8-K 10-dic-2025, ex. 99.1 (4T25 y FY2025, guía FY26): https://www.sec.gov/Archives/edgar/data/796343/000079634325000135/adbeex991q425.htm
- 8-K 21-abr-2026 (recompra de 25.000): https://www.sec.gov/Archives/edgar/data/796343/000079634326000101/ex9918-k42126.htm
- 8-K 3-sep-2026 (Chakravarthy CEO desde 1-dic-2026; salida de Wadhwani): https://www.sec.gov/Archives/edgar/data/796343/000079634326000144/adbe-20260902.htm
- XBRL companyfacts (local): data/sec/companyfacts_0000796343.json (series 2007-3T26).

Secundarias (contexto; no verificadas contra fuente primaria):
- Stocktwits, sep-2026, Jefferies/Citi/BTIG sobre el 3T26: https://stocktwits.com/news-articles/markets/equity/adobe-q3-uneventful-even-as-ai-arr-tops-650-m-jefferies-says-citi-flags-slowing-growth/cZtXhW6RBGk
- TIKR, 2026, consenso FY2027: https://www.tikr.com/blog/adobe-stock-prediction-where-analysts-see-the-stock-going-by-2027
- Motley Fool, 14-sep-2026: https://www.fool.com/investing/2026/09/14/why-it-may-finally-be-time-to-buy-adobe-stock/
- Stocktwits, competencia de Figma y modelos de IA: https://stocktwits.com/news-articles/markets/equity/adobe-now-tested-by-ai-upstarts-and-a-figma-sized-shadow/cLIxdFgREVC
- CO/AI, Morgan Stanley baja el precio objetivo: https://getcoai.com/news/morgan-stanley-slashes-adobe-price-target-as-ai-competitors-threaten-market-share/
- Fortune, 12-ago-2026, Canva recorta su previsión por costos de IA: https://fortune.com/2026/08/12/canva-startup-growth-ai-costs-revenue-forecast-by-third/
- SaaStr, Canva US$4.000 de ARR: https://www.saastr.com/canva-crosses-a-stunning-4b-arr/
- Diginomica, Figma supera US$1.000 de ingresos: https://diginomica.com/figma-crosses-1-billion-revenue-its-whos-doing-designing-matters
- Precio: Yahoo Finance chart API, US$228,55 al 30-nov-2026 (rango 52 semanas 190,12-362,71).
