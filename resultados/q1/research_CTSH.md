# CTSH — Cognizant Technology Solutions: research para normalización (Q1)

Fecha de corte: 30-nov-2026. Montos en US$ millones salvo indicación.
Convención: **[H]** = hecho con fuente y fecha; **[I]** = inferencia o cálculo propio.
Fuentes principales: comunicados de resultados 8-K (ex. 99.1) de 4T25 (4-feb-2026) y 3T26 (29-oct-2026), 10-Q 3T26
(29-oct-2026), 8-K del 18-may-2026 (recompras) y del 6-oct-2026 (crédito), XBRL companyfacts local
(`data/sec/companyfacts_0001058290.json`). Prensa solo para el contexto de mercado (venta masiva del sector, consenso).

## Conclusión en una línea
El **margen** histórico sí sirve de guía: la mediana de 10 años (15,3%) coincide con el margen GAAP TTM (15,7%) y con el
normalizado (~16,0%). El **crecimiento** histórico no: el crecimiento orgánico de servicios "core" en 2026 es ~1-1,5%
(4,0-4,4% en moneda constante, del que ~1,4 pp es M&A y ~1,7 pp reventa de productos de terceros de bajo margen), las
reservas del 3T26 cayeron 7% y el sector enfrenta deflación de precios por IA. El precio (US$63,6) ya descuenta
crecimiento ~0% (g implícito del screen: -0,2%), así que el upside del filtro no depende de crecimiento alto; depende de
que el margen ~15-16% aguante la deflación por IA. Veredicto: la historia es una guía razonable para el margen y
optimista para el crecimiento; el caso es "barato con riesgo estructural", no un error del filtro.

## 1. Ventas, EBIT, utilidad, FCF y márgenes

| Concepto | FY2025 (dic-25) | TTM (4T25 + 9M26) | 3T26 (trimestre) |
|---|---|---|---|
| Ventas | 21.108 [H] | 21.891 [I] | 5.664 [H] |
| EBIT GAAP (income from operations) | 3.389 [H] | 3.442 [I] | 872 [H] |
| Margen EBIT GAAP | 16,1% [H] | 15,7% [I] | 15,4% [H] |
| Utilidad neta | 2.230 [H] (incluye cargo fiscal único de 390 por OBBBA) | 2.573 [I] | 627 [H] |
| Flujo operativo | 2.883 [H] | 2.694 [I] | 1.004 [H] |
| Capex | 288 [H] | 331 [I] | 79 [H] |
| FCF (definición de la compañía: FCO - capex + venta de activos) | 2.665 [H] | 2.363 [I] | 925 [H] |
| Margen FCF | 12,6% [I] | 10,8% [I] | 16,3% [I] |
| Margen EBIT ajustado (no GAAP, compañía) | 15,8% [H] | ~16,0% [I] | 16,3% [H] |
| SBC (gasto, no se suma) | 181 [H] | 193 [I] | — |

- [H] FY2025 y 4T25: 8-K del 4-feb-2026 (ex. 99.1). 3T26 y 9M26: 8-K y 10-Q del 29-oct-2026. SBC: XBRL.
- [I] TTM = FY2025 - 9M25 + 9M26 (ventas 21.108 - 15.775 + 16.558; EBIT 3.389 - 2.536 + 2.589; FCF 2.665 - 1.884 + 1.582).
- [I] El FCF de 9M26 bajó (1.582 vs. 1.884) por más capital de trabajo (cuentas por cobrar +411 en 9M) y pagos de Project Leap.
- [H] Utilidad neta ajustada 9M26: 1.975; EPS ajustado 9M26: US$4,25 (+8%).

## 2. Ítems no recurrentes en el TTM (para normalizar el EBIT)

| Ítem (dentro del EBIT) | 4T25 | 9M26 | TTM | Fuente |
|---|---|---|---|---|
| Project Leap (reestructuración: indemnizaciones 102 + otros 33) | 0 | 135 | **+135** | [H] 8-K 3T26, conciliación no GAAP nota (a) |
| Reversión parcial del pasivo India Defined Contribution (2019) | 0 | (81) | **-81** | [H] ídem, nota (b); registrado en SG&A en 2T26 |
| Ganancia por venta de inmueble en India | 0 | 0 (fue 1T25: -62) | 0 | [H] ídem, nota (c) |
| Amortización de intangibles por compras | ~55 [I] | n.d. | **~240 [I]** | FY2025: 218 [H] XBRL; +~41/año por 3Cloud y Astreya (intangibles 383, vida 9,2 años) [I] |
| Litigios | — | — | no material | [H] 8-K 10-jul-2026: acuerdo de la acción derivada (Palempalli), sin monto material en resultados |

Fuera del EBIT: cargo fiscal único de 390 en 3T25 (baja del activo diferido por I+D tras la OBBBA) [H]; afecta la
utilidad neta FY2025 y la tasa efectiva de 2025 (36,2%), no el EBIT.

EBIT normalizado TTM [I]:
- EBIT GAAP 3.442 + Leap 135 - India 81 = **3.496 → 16,0%** (incluye amortización de compras, que es costo real del M&A).
- Sin amortización de compras: ~3.736 → ~17,1% (solo de referencia; la convención usa EBIT GAAP).

Advertencia [I]: la reestructuración **se repite**. Cargos de reestructuración: 2017: 72; 2018: 19; 2019: 217;
2020: 215; 2021-22: 0; 2023: 229; 2024: 134; 2025: 0; 2026e: 140-160 [H] XBRL y guía. Promedio 2017-2025 ≈ 100/año
(~0,5% de ventas). Recomiendo normalizar el margen GAAP en **~15,5%** (16,0% - 0,5 pp de reestructuración recurrente),
no en 16,0%.

Tasa impositiva [I]: la tasa de 5 años del screen (27,8%) está inflada por el cargo único de 2025. Tasa efectiva 9M26:
676 / 2.605 = 26,0% [H]; 2021-2024: 24,0-24,5% [H] XBRL. Sugerencia: 25-26%.

## 3. M&A reciente y efecto en ventas y consenso

| Adquisición | Cierre | Precio | Aporte | Fuente |
|---|---|---|---|---|
| Belcan (ingeniería, aeroespacial/defensa) | ago-2024 | pagos por compras 2024: 1.615 (incluye Thirdera) | +260 pb al crecimiento de 2025; +960 pb a Products & Resources | [H] 8-K 4T25 |
| 3Cloud (servicios Microsoft Azure/IA) | 1-ene-2026 | 728 | parte de +140 pb en 9M26 | [H] 10-Q 3T26 nota 3 |
| Astreya (servicios gestionados de IT "AI-first") | 22-jun-2026 | 670 (incluye 25 contingente) | parte de +210 pb en 3T26 (CMT +875 pb) | [H] 10-Q 3T26 nota 3; 8-K 18-may-2026 |
| DyFlex Solutions (SAP, Australia) | pendiente (acuerdo 21-oct-2026) | ~210 en efectivo | pequeño (<1%) [I] | [H] 10-Q 3T26 nota de hechos posteriores |

- [H] Las compras aportaron ~140 pb al crecimiento de 9M26 y ~210 pb al del 3T26 (8-K 3T26, nota b).
- [H] La reventa de productos de terceros ("integrated offerings") aportó ~170 pb en 9M26 y ~190 pb en 3T26 (nota c). Es ingreso de bajo margen.
- [I] Crecimiento orgánico de servicios propios 9M26 ≈ 4,3% (cc) - 1,4 (M&A) - 1,7 (terceros) ≈ **1,2%**. En 3T26: 4,8 - 2,1 - 1,9 ≈ **0,8%**.
- [I] El "consenso" del screen (4,7%) incluye M&A y reventa de terceros. Para el DCF con margen de 15-16% conviene usar
  crecimiento de servicios, o bien bajar el margen sobre la parte de terceros.
- [I] La historia de 10 años también tiene M&A: compras por ~6.400 entre 2017 y 2025 [H] XBRL (pagos por compras netos).
  El CAGR 2016-2025 de 5,1% sobrestima el orgánico (~3% [I]).

## 4. Guía 2026-2027 y metas de mediano plazo

- [H] Guía 2026 (29-oct-2026): ventas 22.050-22.140 (+4,5% a +4,9%; +4,0% a +4,4% cc); margen ajustado ~16,1%;
  EPS ajustado US$5,72-5,79. 4T26: ventas 5.490-5.570 (+3,0% a +4,5%).
- [H] Evolución: guía inicial (4-feb-2026) 22.140-22.660 (+4,0% a +6,5% cc), margen ajustado 15,9-16,1%. Es decir, bajó el
  crecimiento y subió el margen (por los ahorros de Project Leap, ~200 en 2026).
- [H] Project Leap: costo total 180-250, 140-160 en 2026 y el resto hasta 1T27.
- [H] Recompras 2026: objetivo subido de 1.000 a 2.000 (8-K 18-may-2026), con 1.000 tomados del revolver.
- [H] No hay guía 2027 todavía; la guía inicial de 2027 se espera con los resultados del 4T26 (principios de feb-2027)
  [prensa, finsee.ai/webull, oct-2026].
- [H] Meta del Investor Day de 2025: estar entre las 4 primeras del grupo de servicios de IT indio para 2027; la compañía
  dice haberla alcanzado en 2025 (8-K 4T25).
- [I] Consenso (fuentes secundarias, sin verificar): ventas próximas ~22.400 (Seeking Alpha, año no indicado); serie de
  margen operativo de Chartmill 16,1% (2026), 16,5% (2027e), 17,0% (2028e). Revisiones de ventas del año próximo -0,3% a
  -0,4% en 1-3 meses.
- [H] Pares: Accenture guía +3% a +6% en moneda local para su FY27 (cierra en ago-2027); Infosys +1% a +2% para el año a mar-2027
  (resumen de prensa, oct-2026). La caída de Accenture del 18-jun-2026 (guía recortada, -18% en el día) arrastró a
  CTSH a su mínimo de 52 semanas (US$37) [H] Investing.com / Motley Fool, 19-21 jun-2026.

## 5. ¿Son representativos el margen y el crecimiento de 10 años? Estimación 2027-2030

Margen EBIT GAAP histórico [H] XBRL: 2016 17,0%; 2017 16,8%; 2018 17,4%; 2019 14,6%; 2020 12,7%; 2021 15,3%;
2022 15,3%; 2023 13,9%; 2024 14,7%; 2025 16,1%; TTM 15,7%. Mediana 2016-2025: **15,3%**.

- **Margen**: representativo [I]. El rango 2021-2026 (13,9-16,1%) ya incluye reestructuraciones y la presión de salarios
  post-pandemia. A favor: mejora de la ingeniería de precios, Leap, productividad interna con IA (más de 50% del código
  asistido por IA [H] 8-K 3T26), ingreso y EBIT ajustado por empleado +3% y +5% [H] prensa del call 3T26. En contra:
  dilución por M&A, reventa de terceros de bajo margen y presión de precios por IA (los clientes piden que los ahorros de
  productividad se trasladen; la compañía lo reconoce como riesgo en el 10-Q 3T26, MD&A: "our ability to obtain
  favorable pricing ... may be diminished").
  **Estimación de margen EBIT GAAP sostenible 2027-2030: 15,0% (rango 14-16%)**. La mediana de 15,3% es razonable;
  yo descontaría 0,3-0,5 pp por reestructuración recurrente y deflación.
- **Crecimiento**: no representativo [I]. El CAGR 2015-2025 (5,5%) y 2016-2025 (5,1%) incluyen ~1-2 pp anuales de M&A y
  la década de oro del offshoring digital. El orgánico de 2023-2026 es ~0-2%. La IA generativa comprime los servicios
  basados en horas (mantenimiento de aplicaciones, testing, BPO), que son el núcleo de CTSH, mientras el gasto nuevo en
  IA todavía no compensa en ingresos.
  **Estimación de crecimiento de ventas 2027-2030: ~2% anual nominal (rango -1% a +4%)**, compuesto por ~1% orgánico
  + ~1% de M&A pequeño. Bajista: -1% a 0% si la deflación de precios por IA se acelera (como pasó con el traspaso del
  offshore en otros ciclos). Alcista: 4% si la ola de modernización de sistemas heredados con IA se convierte en
  proyectos grandes (las reservas TTM de 28.700, 1,3x book-to-bill, lo permiten).
- [I] Lectura para el DCF inverso: el precio descuenta ~0% de crecimiento con margen de ~15% (g implícito del screen -0,2%).
  Con 2% y 15% el valor está por encima del precio; con -1% y 14% está por debajo. El margen de seguridad depende casi
  todo del margen.

## 6. Posición competitiva frente a la IA

- [H] Estrategia "AI Builder": alianzas con Anthropic (Travelport, may-2026), Google Cloud (Gemini Frontier Capability
  Group con 18.000 asociados), OpenAI (hackatones de Codex), Cognition (Devin); más de 8.500 proyectos de IA; plataformas
  propias (TriZetto con agentes y servidores MCP, AI Nexus); 95.000 certificaciones de IA (8-K 3T26 y prensa del call).
- [H] Caso Odyssey Logistics: un equipo de 7 personas con Devin, +1/3 de productividad de entrega y 37% de ahorro neto de
  costo para el cliente (8-K 3T26). [I] Esto muestra la dualidad: CTSH gana el proyecto pero factura menos horas por el
  mismo alcance.
- [H] Segmentos 3T26 (cc): Financial Services +12,3%, CMT +10,7% (con M&A), Health Sciences -0,9%, Products & Resources
  -0,8%. El crecimiento depende de BFSI y de las compras.
- [H] Personal: 359.900 al 30-sep-2026 (+10.100 interanual). Rotación voluntaria 12,6% (8-K 3T26).
- [I] Ventajas: relación con clientes de salud y seguros (TriZetto), tamaño, costo offshore, balance limpio. Desventajas:
  modelo de precios por horas; poco software propio; diferenciación baja frente a Accenture, TCS, Infosys, HCL y frente a
  las propias herramientas de los hiperescaladores. Duración de ventaja competitiva: corta o media.

## 7. Deuda neta, caja y recompras

- [H] 30-sep-2026: caja e inversiones corto plazo 1.552; deuda de largo plazo 1.552 (revolver 1.000 + term loan); deuda corto 0.
  **Caja neta ≈ 0** (era ~1.340 de caja neta a dic-2025 sin contar los 733 en garantía para 3Cloud) [I].
- [H] Refinanciación del 5-oct-2026: term loan de 550 y revolver de 1.850 (se tomaron ~1.000), vencimiento 3-oct-2031,
  margen 0,875%, covenant de deuda/EBITDA ≤ 3,5x (8-K 6-oct-2026).
- [H] Recompras 9M26: 1.877 (incluye ASR de 500 en may-2026, 9,7 M de acciones a US$51,54); 3T26: 258 (4,9 M acciones).
  Autorización remanente 2.080 al 30-sep-2026. Dividendo US$0,33/trimestre (~600/año).
- [H] Acciones diluidas promedio: 450 M en 3T26 vs. 487 M en 3T25 (-7,6%).
- [H] Recompras históricas (XBRL): 2023: 1.064; 2024: 605; 2025: 1.378.
- [I] Pendiente: DyFlex (~210) en efectivo. Apalancamiento bajo (deuda/EBITDA ~0,4x), espacio para más M&A.

## 8. Value triggers y qué vigilar

| Trigger | Dirección probable | Qué mirar |
|---|---|---|
| Ventas: volumen | negativo o neutro | Reservas trimestrales (3T26: -7% interanual), book-to-bill TTM (1,3x), acuerdos grandes |
| Ventas: precio/mezcla | negativo | Deflación por IA en renovaciones; peso de los contratos por resultado; reventa de terceros (sube ventas, baja margen) |
| Costos: economías de escala y eficiencia | positivo | Ahorros de Leap (~200 en 2026), pirámide de personal, ingreso/empleado, utilización |
| Inversión | neutro | M&A pequeño y recurrente (~1.000/año de promedio histórico); capex bajo (~1,5% de ventas) |

Qué vigilar en los próximos 12 meses [I]:
1. Guía inicial 2027 (feb-2027): orgánico en cc ≤ 2% confirma la tesis de estancamiento; ≥ 4% la desafía al alza.
2. Health Sciences (28% de ventas) en terreno negativo: ¿pérdida de cuota o efecto de la IA en el mantenimiento de TriZetto?
3. Margen GAAP vs. ajustado: si aparecen "programas" de reestructuración todos los años, normalizar al GAAP.
4. Capital de trabajo: cuentas por cobrar subieron 411 en 9M26; vigilar días de cobranza y la conversión de FCF.
5. Visas H-1B y aranceles o tasas a servicios offshore (riesgo regulatorio en EE.UU., 75% de las ventas).
6. Accenture e Infosys como indicadores adelantados del sector.

## 9. Fuentes

Primarias (sec.gov, bajadas el 30-nov-2026):
- 8-K 29-oct-2026, ex. 99.1 "Cognizant Reports Third Quarter 2026 Results": https://www.sec.gov/Archives/edgar/data/1058290/000105829026000039/exhibit9919302026.htm
- 10-Q 3T26 (29-oct-2026): https://www.sec.gov/Archives/edgar/data/1058290/000105829026000041/ctsh-20260930.htm
- 8-K 4-feb-2026, ex. 99.1 "Fourth Quarter and Full-Year 2025 Results": https://www.sec.gov/Archives/edgar/data/1058290/000105829026000003/exhibit99112312025.htm
- 8-K 18-may-2026, ex. 99.1 (recompras +1.000, Astreya): https://www.sec.gov/Archives/edgar/data/1058290/000105829026000018/exhibit99151726.htm
- 8-K 6-oct-2026 (nuevo crédito): https://www.sec.gov/Archives/edgar/data/1058290/000105829026000033/ctsh-20261005.htm
- 8-K 10-jul-2026 (acuerdo de la acción derivada): https://www.sec.gov/Archives/edgar/data/1058290/000105829026000025/ctsh-20260630.htm
- XBRL companyfacts (local): data/sec/companyfacts_0001058290.json (series 2007-3T26).

Secundarias (contexto; no verificadas contra fuente primaria):
- Motley Fool, 21-jun-2026, venta masiva de servicios de IT: https://www.fool.com/investing/2026/06/21/wall-street-just-sold-off-these-it-services-stocks/
- Investing.com, jun-2026, Accenture recorta guía: https://www.investing.com/news/stock-market-news/it-services-stocks-fall-after-accenture-cuts-guidance-capgemini-drops-8-4749447
- Business Today, 19-jun-2026: https://www.businesstoday.in/markets/stocks/story/infosys-shares-fall-to-5-year-low-tcs-nears-6-year-low-accenture-impact-explained-537949-2026-06-19
- CRN Asia, oct-2026, call del 3T26: https://www.crnasia.com/india/news/2026/cognizant-q3-earnings-we-view-agentic-ai-as-the-most-significant-enterprise-opportunity-since-digitisation-ceo-says
- Finsee, revisión del 3T26: https://finsee.ai/earnings/ctsh/2026/q3/en/
- TIKR, oct-2026, reservas -7%: https://www.tikr.com/blog/cognizant-sinks-as-bookings-drop-7-and-ai-shifts-from-capability-to-value-realization
- Chartmill, estimaciones: https://www.chartmill.com/stock/quote/CTSH/estimates
- Precio: Yahoo Finance chart API, US$63,61 al 30-nov-2026 (rango 52 semanas 37,08-87,03).
