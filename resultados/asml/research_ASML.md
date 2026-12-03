# ASML Holding N.V. (ASML): research para Expectations Investing

Fecha de corte: 3-dic-2026. Moneda de reporte: EUR (US GAAP). ADR = 1 acción ordinaria. Año fiscal = año calendario.
Convención: **[H]** = hecho con fuente y fecha; **[I]** = inferencia o estimación propia.
Fuentes principales: 6-K del 3T 2026 (14-oct-2026; nota de prensa EX-99.1, presentación y estados financieros US GAAP EX-99.3),
6-K del 2T 2026 (15-jul-2026; con el Statutory Interim Report EX-99.4), 6-K del 1T 2026 (15-abr-2026), 6-K del 4T 2025 (28-ene-2026),
20-F 2025 (25-feb-2026), Investor Day 2024 (6-K del 14 y 18-nov-2024), XBRL de la SEC (`data/sec/companyfacts_0000937966.json`),
TradingView (`data/tv_asml_2026-12-03.json`) y FRED (DEXUSEU, DGS10).

**Tipo de cambio.** Uso **EURUSD = 1,09** (FRED DEXUSEU, 1,0894 al 23-nov-2026, último dato disponible al corte) para pasar a USD
todo lo que el modelo proyecta (ventas base, EBIT, caja, deuda) [H/I]. TradingView convierte cada trimestre a su tipo medio
(implícito ~1,161 para el TTM: 45.829 / 39.474) y la caja al cierre del trimestre (~1,136). Medias de FRED: 2025 = 1,131; 4T25 = 1,164;
1T26 = 1,170; 2T26 = 1,163; 3T26 = 1,151; 4T26 a la fecha = 1,115 [H]. **Pasar el TTM a 1,09 en vez de ~1,16 baja las ventas base ~6%.**

---

## 0. Conclusión para el modelo

**El salto de las ventas es real y lo guía la gerencia; no es M&A ni un ítem no recurrente.** Las ventas pasaron de EUR 32.667 M (FY25) a un TTM de
**EUR 39.474 M** (4T25-3T26) y la guía de 2026 es de **EUR 44.000-45.000 M** (+36% interanual), con un 4T26 de EUR 14.200-15.200 M
(anualizado: ~EUR 58.000 M) [H, 6-K 14-oct-2026]. En enero la guía de 2026 era de EUR 34.000-39.000 M; se elevó tres veces (abril: 36-40;
julio: 43-45; octubre: 44-45) [H]. La causa es el capex para IA (lógica avanzada y DRAM/HBM): la gerencia dice que la oferta planeada para
**2027 y 2028 no alcanza a cubrir la demanda**, sube la capacidad 30% en 2027 (EUV Low-NA de ~65 a ~85 unidades; ArF inmersión de ~130 a ~170) y
estudia más de 30% adicional para 2028; algunos clientes quieren hacer pedidos para 2029-2030 [H]. La meta de 2030 del Investor Day 2024
(EUR 44.000-60.000 M) se alcanza en su piso **cuatro años antes** [I].

**La historia de márgenes subestima el nivel actual, pero el ciclo existe.** EBIT GAAP de 24-36% en 2016-2025 [H, XBRL]; TTM **38,6%**; 3T26 **44,4%**;
2026e ~41,7% [I]. El modelo financiero de 2030 de la propia compañía implica un EBIT de **~38% (escenario bajo) a ~45% (alto)** [I, calculado con
sus supuestos de margen bruto, I+D y SG&A]. Desde 2027 hay aumentos de precio "basados en valor" para los productos críticos [H, llamada del 3T].
Margen EBIT sostenible sugerido a 3-5 años: **33% / 42% / 47%** (bajista/base/alcista) [I].

**La inversión incremental es baja o negativa mientras los clientes paguen por adelantado.** Los pasivos contractuales (anticipos) son ~60% de las ventas
y financian el inventario; el FCF TTM fue de EUR 21.000 M, **más que el NOPAT** (~EUR 12.600 M) [H/I]. En una baja del ciclo eso se revierte (2023: FCO
de EUR 5.443 M contra utilidad neta de 7.839) [H]. Sugerido: **25% / 12% / 5%** de ΔVentas [I].

**Ventaja: monopolio en EUV con costos de cambio documentados, sin efecto de red en sentido estricto.** 100% de la cuota en EUV (supuesto de la propia
compañía para 2030; no hay ningún otro proveedor comercial), proveedor único y exclusivo de óptica (Carl Zeiss SMT, 24,9% de ASML), fuente de luz propia
(Cymer), base instalada con vida de más de 20 años y servicio/upgrades de ~27% de las ventas [H]. Clasificación sugerida para la regla de horizonte:
**ventaja larga (15-20 años) por costos de cambio + escala/know-how**, no por red [I]. La amenaza seria no es tecnológica a 5 años sino **el ciclo**
(concentración: 4 clientes = 61% de las ventas) y **la geopolítica** (China ~20% de las ventas de 2026; MATCH Act en el Congreso de EE.UU.) [H].

**Lectura de precio [I].** A US$1.363,67 (≈ EUR 1.251 a 1,09) y 385,4 M de acciones según TradingView (~381,5 M reales, ver sección 5), el EV es de
~US$489.000 M: **~29x el EBIT TTM** a 1,09 y ~22x el EBIT de 2027 del consenso. Con la convención del proyecto (beta 1,84 acotada a 1,8; Rf 5,06% al
1-dic-2026 ⇒ Ke ≈ 14,1%; casi sin deuda ⇒ WACC ≈ 14%) y residual sin crecimiento, el precio exige crecer bastante más que el consenso o márgenes en
la parte alta. No corrí el DCF; queda para el modelo.

---

## 1. Ventas, EBIT y mezcla

### 1.1 Estado de resultados trimestral (EUR M, US GAAP) [H, EX-99.3 del 3T26]

| | FY24 | FY25 | 3T25 | 4T25 | 1T26 | 2T26 | 3T26 | **TTM** [I, suma] | 2026e [I] |
|---|---|---|---|---|---|---|---|---|---|
| Ventas de sistemas | 21.769 | 24.474 | 5.554 | 7.584 | 6.279 | 6.565 | 8.373 | 28.802 | ~32.300 |
| Installed Base Management (IBM: servicio + upgrades) | 6.494 | 8.193 | 1.962 | 2.134 | 2.488 | 2.762 | 3.289 | **10.672 (27%)** | ~12.240 |
| **Ventas totales** | 28.263 | 32.667 | 7.516 | 9.718 | 8.767 | 9.326 | 11.662 | **39.474** | 44.000-45.000 (guía) |
| Margen bruto | 51,3% | 52,8% | 51,6% | 52,2% | 53,0% | 54,0% | 57,5% | 54,3% | ~56% (guía) |
| I+D | 4.304 | 4.699 | 1.109 | 1.262 | 1.185 | 1.277 | 1.174 | 4.898 | ~4.840 |
| SG&A | ~1.166 | ~1.258 | 303 | 375 | 302 | 303 | 353 | 1.333 | ~1.360 |
| **EBIT GAAP** | 9.023 | **11.301** | 2.468 | 3.431 | 3.158 | 3.456 | 5.173 | **15.218** | ~18.570 |
| Margen EBIT | 31,9% | 34,6% | 32,8% | 35,3% | 36,0% | 37,1% | 44,4% | **38,6%** | ~41,7% |
| Utilidad neta | 7.572 | 9.609 | 2.125 | 2.840 | 2.757 | 2.918 | 4.960 | 13.475 | |
| Tasa efectiva | 18,6% | 17,7% | 17,8% | 18,0% | 17,1% | 17,5% | 16,1% | | ~17% (guía) |

- 2026e: 9M26 (ventas 29.755; EBIT 11.787) + 4T26 con el punto medio de la guía (ventas 14.700; margen bruto 57%; I+D 1.200; SG&A 400) [I].
- **En USD**: TTM a 1,09 ⇒ ventas **US$43.026 M**, EBIT **US$16.587 M**. TradingView (tipos medios): 45.829 y 17.658 [H]; FY25 a la media de 2025 (1,1306): 36.868 [H].
- **Ítem no recurrente bajo el EBIT**: ganancia de EUR 509,7 M por revaluación de inversiones de capital en el 3T26 (participación en Mistral AI) [H]. No afecta al EBIT, pero infla la utilidad neta TTM (US$15.630 M en TradingView).
- El I+D del 1S26 incluye costos estimados de la "transformación de Tecnología" (reestructuración anunciada en ene-2026); no hay monto separado en los estados US GAAP [H, Statutory Interim Report]. SBC: EUR 202 M en 2025 y 163 M en 9M26 (<0,5% de las ventas) ⇒ GAAP ≈ ajustado [H].

### 1.2 ¿Por qué el TTM saltó frente a FY25? [I]
1. **Volumen**: el 3T26 (EUR 11.662 M) fue +55% interanual; TTM en EUR +20,8% vs FY25. Los trimestres débiles de 2025 (1T-3T) salieron del TTM y entró el 3T26 récord.
2. **IBM**: +50% interanual en 2026 por upgrades de productividad (NXE:3800E y otros) [H, llamada]. IBM de 2026 (~EUR 12.200 M) ya está en la meta de 2030 (11.000-13.000) [I].
3. **Tipo de cambio**: FY25 en USD a 1,131 vs TTM a ~1,161 (+2,7%).
4. **No hay M&A** ni cambio de perímetro [H].

### 1.3 Mezcla de sistemas (EUR M; unidades entre paréntesis) [H, 20-F 2025 y Statutory Interim Report 1S26; presentación del 3T26]

| Tecnología | FY23 | FY24 | FY25 | 1S25 | 1S26 | 3T26 (% de sistemas) |
|---|---|---|---|---|---|---|
| EUV High-NA (EXE, 0,55 NA) | 0 | 465 (2) | 1.157 (4) | 274 (1) | 1.189 (3) | EUV total 49% ≈ 4.100 (17 unidades, incl. 1 EXE) [I] |
| EUV Low-NA (NXE, 0,33 NA) | 9.124 (53) | 7.856 (42) | 10.446 (44) | 5.593 (24) | 6.709 (29) | |
| ArF inmersión (NXT) | 9.017 (125) | 9.667 (129) | 10.311 (131) | 4.302 (56) | 3.332 (40) | 39% ≈ 3.270 (40) |
| ArF seco | 780 (32) | 774 (28) | 427 (16) | 193 | 367 | 3% (10) |
| KrF | 2.203 (184) | 1.991 (152) | 1.001 (78) | 496 | 773 | 5% (35) |
| i-line | 278 (55) | 369 (65) | 307 (54) | 158 | 113 | 1% (19) |
| Metrología e inspección | 536 (151) | 646 (165) | 825 (208) | 321 | 362 | 3% |
| **Total sistemas** | 21.939 | 21.769 | 24.474 | 11.337 | 12.844 | 8.373 |

- EUV FY25 = EUR 11.603 M (47% de los sistemas, 36% del total); 9M26 ≈ EUR 12.000 M [I]. La gerencia espera que EUV crezca más de 45% en 2026 [H, resúmenes de la llamada del 3T].
- Uso final de los sistemas 3T26: lógica 54%, memoria 46% [H]. Ventas totales 9M26: memoria 10.300, lógica 11.000, IBM 8.500 [H].
- Parte del valor EUV se mueve de sistemas a IBM por upgrades en campo (NXE:3800E) [H, 20-F].

### 1.4 Reservas (bookings) y backlog
- **ASML dejó de publicar reservas trimestrales desde 2026** [H]. Último dato: reservas del 4T25 de **EUR 13.158 M** (EUV 7.400); 2025 total EUR 28.035 M (2024: 18.899) [H, 6-K 28-ene-2026].
- **Backlog al 31-dic-2025: EUR 38.800 M** [H]. La gerencia describe el momento de pedidos como creciente trimestre a trimestre en 2026 [H, 6-K 14-oct-2026].
- Indicador sustituto: pasivos contractuales (anticipos) de EUR 19.373 M (dic-25) a ~EUR 25.000 M+ en sep-26 (no corrientes 9.301 vs 3.366; los corrientes no se desglosan en US GAAP) [H/I]. El FCO del 3T26 fue de EUR 11.798 M, en buena parte por anticipos.

### 1.5 China y controles de exportación
| | 2023 | 2024 | 2025 | 1S26 | 3T26 |
|---|---|---|---|---|---|
| China, ventas totales (EUR M) [H] | 7.252 | 10.195 | 9.520 | 2.883 | n.d. |
| % de ventas totales [I] | 26% | 36% | 29% | 16% | ~20% guía 2026 |
| % de ventas de sistemas (por destino) [H] | | | | 2T26: 14% | 23% (3T25: 42%) |

- La gerencia mantiene que China será **~20% de las ventas totales de 2026** y dice que la demanda china de 2027 en adelante es "muy fuerte" [H, resúmenes de la llamada del 3T].
- Licencias ya exigidas: EUV prohibido a China desde 2019; licencias holandesas para NXT:2000i y posteriores; ampliación holandesa a metrología/inspección (15-ene-2025); regla de afiliadas de EE.UU. (50%) suspendida hasta el 10-nov-2026 por el acuerdo comercial EE.UU.-China [H, 20-F 2025].
- **MATCH Act** (proyecto en la Cámara de EE.UU. desde abr-2026, con un gemelo en el Senado): prohibiría exportar toda la inmersión DUV a China, nombra a SMIC, Huawei, CXMT, Hua Hong y YMTC y exigiría licencia de EE.UU. para reparar en fábricas cubiertas. Bernstein estima **~16% de las ventas en riesgo** con una prohibición total de inmersión a China. Se habla de una votación a mediados de diciembre (no confirmado). El gobierno holandés dice que decidirá en forma independiente [H, resúmenes de búsqueda de Bits&Chips, Asia Times, Hardware Busters, nov-2026]. La acción cayó ~6-7% el 25-nov-2026 por este tema [H, Invezz/TradingKey].

---

## 2. Guía de la gerencia, metas 2030 y consenso

**2026** [H, 6-K 14-oct-2026]: ventas EUR 44.000-45.000 M; margen bruto ~56%; tasa efectiva ~17%. 4T26: ventas 14.200-15.200; IBM ~3.700; margen bruto ~57%; I+D ~1.200; SG&A ~400.

**2027** [H]: no hay guía numérica. Se dará en enero de 2027 con el 4T26. La gerencia dijo: la oferta de 2027-2028 no alcanza a cubrir la demanda; capacidad +30% en Low-NA y en inmersión para 2027; precios más altos para los productos críticos desde 2027 (efecto completo en 2028), "definitivamente accretivos" para el margen bruto (CFO Dassen); los upgrades son el factor variable del margen en 2027. Nuevas plataformas EUV y DUV en 2027 (NXE:3800F/4200G). **Capital Markets Day el 10-jun-2027** con metas nuevas de largo plazo.

**Metas 2030 (Investor Day, 14-nov-2024)** [H, EX-99.7]:

| 2030 | Bajo | Moderado | Alto |
|---|---|---|---|
| Ventas EUV | 22 | 26 | 32 |
| Ventas no EUV (litografía + M&I) | 11 | 14 | 15 |
| IBM | 11 | 12 | 13 |
| **Ventas totales (EUR miles de M)** | **44** | **52** | **60** |
| Margen bruto | ~56% | ~58% | ~60% |
| I+D | ~6,0 | | ~6,6 |
| SG&A | ~1,7 | | ~1,9 |
| **EBIT implícito [I]** | **~16,9 (38%)** | ~22,2 (43%) | **~26,7 (45%)** |

Otros supuestos de 2030: capex ~EUR 2.500 M; ciclo de conversión de caja <200 días; tasa efectiva ~17%; cuota de mercado EUV 100%, ArF inmersión 90%, seco 65%; gasto en litografía EUV con CAGR 2025-30 de 10-20% (lógica) y 15-25% (DRAM); semiconductores >US$1 billón (CAGR ~9%) [H].
Puente de margen bruto 2025-2030: ~52% → ~58% (+4 pp EUV, +1 pp no EUV, +1 pp IBM); "el volumen de 0,55 NA tiene un pequeño efecto dilutivo" [H].

**Consenso** (las fuentes no coinciden en fecha ni moneda):

| Fuente | Ventas 2026 | Ventas 2027 | Ventas 2028 | EPS 2027 | EPS 2028 |
|---|---|---|---|---|---|
| TradingView, 3-dic-2026 ("próximo FY" = FY26, aún no reportado) [H] | US$49.265 M (≈ EUR 44.500 a ~1,107) | | | | |
| Simply Wall St, 3-nov-2026 (35-38 analistas) [H, resumen de búsqueda] | | EUR 57.389 M | EUR 71.169 M | | |
| Chartmill (ASML.AS) [H, resumen] | | 56.776 | 68.606 | | |
| TipRanks, ~oct-2026 [H, resumen] | | | | EUR 56,55 | EUR 76,32 |
| 24/7 Wall St, 16-nov-2026 [H, resumen] | | | | US$56,43 (90 días antes: 51,09; 21 revisiones al alza y 0 a la baja en 30 días) | |
| Investing.com, ~oct-2026 [H, resumen] | | | | US$60,38 | |
| Bernstein (~jul-2026) [H, resumen] | | | | | EUR 75,3 (37% sobre el consenso de entonces) |

- **Ojo**: la cifra de TradingView de "consenso próximo FY" (US$49.265 M) es el **FY2026**, no el 2027 [I: coincide con el punto medio de la guía de 2026]. EPS FY26 de TradingView: US$45,94.
- Crecimiento implícito del consenso [I]: 2026 +36%; 2027 ~+28%; 2028 ~+22%. Ventas 2027 en USD a 1,09: ~US$62.000 M. EPS 2027 ~EUR 56,5 × 381 M ≈ utilidad de EUR 21.500 M.
- Precio objetivo promedio US$2.375 (TradingView) [H]; MarketBeat: "Moderate Buy" [H].

---

## 3. Margen EBIT sostenible

**Historia** [H, XBRL]: EBIT/ventas 2016 25,6%; 2017 27,2%; 2018 27,1%; 2019 23,6%; 2020 29,0%; 2021 36,3%; 2022 30,7%; 2023 32,8%; 2024 31,9%; 2025 34,6%. Mediana ~30%.
Margen bruto: 44% (2014) → 51-53% (2021-2025) → 57,5% (3T26) [H].

**Motores** [H/I]:
- **Mezcla EUV Low-NA**: margen sobre el promedio y en alza con productividad (NXE:3800E). Es la mayor fuente del puente al 58% [H, Investor Day].
- **High-NA (EXE)**: ~EUR 290-390 M por unidad (FY25: 1.157 / 4; 1S26: 1.189 / 3) [I]. Diluye el margen bruto mientras es de bajo volumen (lo dijo la gerencia en el Investor Day 2024 y en 2025) [H]. Con 4-6 exposiciones High-NA en lógica y 2-3 en DRAM para 2030 [H], la dilución pesa ~0,5-1,5 pp del margen bruto en 2027-2029 [I]. La iniciativa con TSMC de máscaras de 12 pulgadas (piloto en 2031, lista en 2033) promete +40% de productividad del EXE y mejora su economía a largo plazo [H, presentación del 3T26].
- **IBM**: 27% de las ventas TTM, margen alto en upgrades; el 3T26 superó la guía por "componentes de margen muy alto" en IBM [H]. Es la parte menos cíclica: la base instalada sigue usándose en las bajas.
- **DUV**: China pagaba precios altos por inmersión y KrF; con la caída de China (36% → ~20%) bajó el volumen de DUV, pero la capacidad de inmersión sube 30% en 2027 para clientes fuera de China [H/I].
- **Precios**: aumentos acordados para los productos críticos desde 2027 [H].
- **Apalancamiento operativo**: I+D ~EUR 4.800-5.000 M por año (11% de las ventas en 2026 vs 15% en 2024); SG&A ~3% [H/I]. En el 2030 alto, el I+D es de ~11% de las ventas [I].

**Sugerido (EBIT GAAP / ventas, a 3-5 años)** [I]:
- **Base 42%**: margen bruto ~57-58% (medio del rango de 2030), I+D ~11-12%, SG&A ~3-3,5%. Coincide con 2026e (~41,7%) y el medio del 2030 implícito (38-45%).
- **Bajista 33%**: baja del ciclo en 2028-2029 (volumen −15-25%), absorción de capacidad nueva, mayor dilución de High-NA, pérdida de inmersión en China. Es la parte alta de la historia de 2021-2025 (31-36%).
- **Alcista 47%**: margen bruto ~60% (techo de 2030) por precio y mezcla, I+D creciendo menos que las ventas.
- Años para llegar: 2-3 (el TTM ya es 38,6% y el 3T26, 44%).

---

## 4. Inversión incremental (capex, capital de trabajo)

| EUR M [H, XBRL y EX-99.3] | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | TTM 3T26 |
|---|---|---|---|---|---|---|---|
| Ventas | 13.978 | 18.611 | 21.173 | 27.558 | 28.263 | 32.667 | 39.474 |
| Capex (PP&E) | 962 | 901 | 1.282 | 2.156 | 2.067 | 1.574 | 1.563 |
| Compra de intangibles | | | | | | | 163 |
| D&A | 491 | 471 | 584 | 740 | 919 | 1.026 | 1.025 |
| PP&E neto | 2.470 | 2.983 | 3.944 | 5.493 | 6.847 | 7.894 | 8.077 |
| Inventarios | 4.569 | 5.179 | 7.200 | 8.851 | 10.892 | 11.429 | 11.907 |
| Pasivos contractuales (anticipos) | 5.594 | 11.161 | 17.751 | 16.266 | 18.196 | 19.373 | ~25.000+ [I] |
| FCO | 4.628 | 10.846 | 8.487 | 5.443 | 11.166 | 12.658 | 22.725 |
| FCF (FCO − PP&E − intangibles, definición de ASML) | | | | | | | **21.000** |

- **Capex**: ~5-8% de las ventas en 2020-2025; 4% en el TTM. La meta de 2030 es de ~EUR 2.500 M (~4-6% de las ventas) [H]. La expansión de 30% de la capacidad en 2027 se hace con fábricas y proveedores existentes (la mayor parte del costo de los sistemas es comprado: ~78% de materiales en 2023) [H, Investor Day]; se espera que el capex suba, pero no hay guía numérica de 2026-2027 [I].
- **Capital de trabajo**: el inventario es enorme (~30-36% de las ventas), pero los anticipos de los clientes (~50-60% de las ventas) lo financian por completo. Capital de trabajo operativo neto ≈ **−EUR 8.000 M** a dic-2025 (vs ≈ −1.000 M en 2020) [I].
- **Ciclo 2020-2025** [I]: ΔVentas = 18.700. ΔPP&E neto = +5.400 (29% de ΔVentas); Δcapital de trabajo ≈ −7.400 (−40%) ⇒ inversión neta ≈ **−11% de ΔVentas**. Equivalente: NOPAT acumulado 2021-25 ≈ 35.600 vs FCF ≈ 40.000.
- **El costado negativo es cíclico**: en 2023 los anticipos cayeron (17.751 → 16.266) y el FCO bajó a 5.443 contra utilidad neta de 7.839 [H]. Una baja larga revierte parte del financiamiento de los clientes.
- **Sugerido (% de ΔVentas)** [I]: **bajista 25%** (anticipos vuelven a ~40% de las ventas; capital de trabajo neutro o en contra; PP&E ~20-25% de las ventas), **base 12%** (PP&E ~20% de ΔVentas, capital de trabajo levemente favorable), **alcista 5%**. El TTM real es negativo (anticipos récord).

---

## 5. Balance, acciones, recompras y tasa

**Al 27-sep-2026** [H, EX-99.3]:
- Caja 8.031 + inversiones de corto plazo 4.704 = **EUR 12.735 M** (US$13.881 M a 1,09; TradingView US$14.465 M a ~1,136).
- Deuda: deuda de largo plazo no corriente **1.963**. La porción corriente no se desglosa en el resumen US GAAP: al 28-jun-2026 era de 1.735 (IFRS, "préstamos de corto plazo y porción corriente") y en el 3T26 se repagaron 1.000 ⇒ ~**735** [I]. **Deuda financiera ≈ EUR 2.700 M** (Eurobonos; la emisión de papel comercial de 693 M de dic-2025 se pagó en el 1T26) [H/I]. Arrendamientos ≈ 320 (derecho de uso) [I]. **Deuda total con arrendamientos ≈ EUR 3.020 M = US$3.290 M** a 1,09. TradingView (US$2.230 M) solo toma la deuda no corriente [I].
- **Caja neta ≈ EUR 9.700 M** (US$10.600 M) [I].
- **Activos no operativos** (no están en la caja): inversiones de capital EUR 2.239 M (incluye Mistral AI, revaluada en el 3T26), método de participación 1.129 (24,9% de Carl Zeiss SMT Holding), préstamos a cobrar 2.086 (sobre todo a Carl Zeiss SMT) [H]. Total ~EUR 5.450 M (US$5.900 M). Sumarlos al valor del equity es opcional [I].
- Patrimonio 22.064; activos 58.981 [H]. Línea comprometida de EUR 1.500 M sin usar [H].

**Recompras y dividendos** [H]:
- Programa 2026-2028 de hasta **EUR 12.000 M** (anunciado el 28-ene-2026). Usados: 1T26 1.000; 2T26 1.078; 3T26 4.071 (~2,8 M de acciones a ~EUR 1.460 cada una) ⇒ ~EUR 6.150 M en 9 meses; quedan ~5.850 [H/I]. El programa 2022-2025 recompró 7.600 de 12.000.
- Dividendo 2025: EUR 7,50; 2026: dividendos interinos trimestrales de EUR 1,88 [H].

**Acciones** [H/I]: 385,42 M en circulación al 31-dic-2025 (portada del 20-F; es la cifra de TradingView). Promedio básico del 3T26: 383,1 M; diluido 383,5 M. Con 2,8 M recompradas en el 3T26 ⇒ **~381,5 M al cierre de sep-2026** [I] y algo menos a dic-2026 si siguió recomprando. Usar **381,5 M** (diluidas ~382 M).

**Tasa impositiva** [H]: efectiva de 13,7% (2020), 15,2% (2021), 15,0% (2022), 15,8% (2023), 18,6% (2024, con una corrección de una posición histórica), 17,7% (2025), 16,7% (9M26); guía de ~17% para 2026; ~17% en el modelo de 2030. **Innovation box** holandés: la renta calificada de I+D tributa al 9%, con acuerdo con el fisco para 2024-2028 (beneficio de EUR 825 M en 2025, −9,1 pp de la tasa) [H, 20-F nota de impuestos]. La tasa legal holandesa es de 25,8% y el mínimo global (Pillar Two) es de 15% [I]. **Sugerido: 17%** [I]; riesgo al alza si el innovation box no se renueva después de 2028.

**ROIC** [I]: mediano de 36% en 10 años (dato del usuario). Hoy el capital invertido operativo es chico (patrimonio 22,1 + deuda 3,0 − caja 12,7 − activos no operativos 5,5 ≈ EUR 6.900 M, con goodwill de 4.589) contra un NOPAT TTM de ~EUR 12.600 M ⇒ ROIC >150% gracias a los anticipos. Sobre capital tangible sin anticipos (PP&E + inventario + cuentas por cobrar ≈ 29.000) ⇒ ~43%.

---

## 6. Ventaja competitiva y monopolio

### 6.1 Evidencia
- **Cuota de 100% en EUV** [H]: ASML es el único proveedor comercial de escáneres EUV (Low-NA y High-NA) y lo usa como supuesto en su modelo de 2030 (EUV 100%, ArF inmersión 90%, seco 65%; Investor Day 2024). El 20-F nombra competidores solo en DUV (Canon y Nikon) y aplicaciones (Applied Materials, KLA); no nombra ninguno en EUV.
- **Cadena exclusiva** [H, 20-F 2025]: Carl Zeiss SMT es el "proveedor único" de lentes, espejos, iluminadores y colectores, con un acuerdo exclusivo; "si Zeiss dejara de proveer, en la práctica dejaríamos de poder operar". ASML tiene 24,9% de Carl Zeiss SMT Holding (compra de EUR 1.000 M en 2016) y le presta dinero para capex e I+D. Cymer (fuente de luz EUV y láseres DUV) es subsidiaria desde 2013 (goodwill y unidad de reporte propia). El láser de CO2 que excita el plasma lo provee Trumpf (proveedor único, conocimiento general) [I].
- **Décadas de I+D** [H]: I+D acumulado de 2014-2024 ≈ EUR 25.000 M más los aportes al capex de Zeiss; I+D de EUR 4.700 M en 2025. High-NA llevó "casi 10 años" (carta del CEO, 20-F 2025). La hoja de ruta se extiende a la década siguiente (máscaras de 12 pulgadas para 2033, Hyper-NA).
- **Costos de cambio documentados** [H/I]:
  - Las fábricas califican procesos (recetas, modelos de litografía computacional, metrología, máscaras y resinas) sobre las herramientas de ASML. Cambiar de proveedor en un nodo exige recalificar; en EUV no hay alternativa.
  - La base instalada tiene vida de **más de 20 años** con servicio y upgrades (Investor Day 2024: "a lo largo de una vida de más de 20 años"). IBM = 27% de las ventas TTM, con ~10.000 empleados de soporte al cliente [H, 20-F]. Los upgrades de productividad (p.ej. NXE:3800E en campo) crean capacidad sin comprar herramientas nuevas: el cliente queda atado a la plataforma.
  - "Litografía holística": metrología YieldStar, inspección e-beam (HMI) y software integrados con el escáner [H].
  - Los clientes financian a ASML: anticipos de ~EUR 19.000-25.000 M y, en 2012, el Customer Co-Investment Program (Intel, TSMC y Samsung compraron acciones y financiaron el I+D de EUV) [I, conocimiento general].
- **Efecto de red** [I]: **no en sentido estricto** (el valor de una herramienta para un cliente no crece con el número de otros usuarios). Sí hay economías de ecosistema y aprendizaje del lado de la oferta: proveedores de máscaras, películas y resinas, imec y los tres líderes optimizan sobre la plataforma de ASML; los datos de la base instalada mejoran la productividad. Es escala más know-how, no red.

### 6.2 Clasificación para la regla de horizonte de ventaja [I]
- **Fuente principal**: monopolio tecnológico (know-how acumulado + cadena exclusiva) con **costos de cambio altos y documentados** (procesos calificados, base instalada de más de 20 años, servicio). Secundaria: escala en I+D (un rival debe gastar decenas de miles de millones y una década para alcanzar el EUV de 2020).
- **Sin efecto de red.**
- **Horizonte sugerido: largo, 15-20 años para EUV** (10 años para DUV, donde Canon, Nikon y China compiten). Coincide con un ROIC sostenido muy por encima del WACC durante una década.
- **Matiz**: el monopolio no evita la **ciclicidad**. Lo que limita el valor no es la competencia sino el volumen (capex de los clientes) y la política.

### 6.3 Amenazas
| Amenaza | Evidencia | Evaluación [I] |
|---|---|---|
| **Nanoimpresión de Canon** | FPA-1200NZ2C; ventas desde oct-2023; primera entrega a TIE (Texas, consorcio de I+D, sep-2024); meta de 10-20 unidades por año en 3-5 años; pruebas con Kioxia [H, búsqueda]. No encontré pedidos de producción en volumen en 2026. | Nicho (NAND y algunas capas); baja amenaza para lógica y DRAM avanzadas a 5 años. |
| **EUV chino (Huawei, SMEE, SiCarrier)** | Reuters (dic-2025): prototipo en Shenzhen terminado en ene-2025 que genera luz EUV (fuente LDP de ~100-150 W a mediados de 2025), con óptica muy inferior y sin chips funcionales; meta del gobierno: chips en ~2028; plazo realista ~2030 [H, resúmenes de búsqueda; The Diplomat, jul-2026]. | Amenaza para la cuota en China (DUV y, a largo plazo, EUV) después de 2030; no para TSMC, Samsung, Intel, SK Hynix ni Micron. |
| **Alternativas a la litografía** | Multipatrón DUV (lo usa China: CXMT "No EUV? Use DUV"), haz de electrones directo, autoensamblado dirigido, empaquetado 3D (ASML entra con el XT:260) [H/I]. | Bajo; el 3D/empaquetado sube la cantidad de pasos de litografía en vez de reducirla. |
| **Ciclicidad del capex de semiconductores** | Ventas planas en 2023-2024 (27,6 → 28,3); 2019 con EBIT de 23,6%; anticipos que se revierten (2023) [H]. La acción cayó ~17% en 3 meses por dudas sobre el gasto en IA (nov-2026) [H, 24/7 Wall St]. | **Riesgo principal**. Los años de oferta escasa (2027-2028) suelen anticipar sobreinversión. |
| **Concentración de clientes** | 4 clientes >10% cada uno = EUR 20.000 M (61,2% de 2025); el mayor 23,9% (EUR 7.797 M); los dos mayores 38% [H, 20-F]. Taiwán 8.338 y Corea 8.160 en 2025; Corea 7.086 en 1S26 (DRAM/HBM) [H]. | Alto poder de compra del cliente en teoría, pero sin alternativa en EUV. El riesgo es el retraso de pedidos (Intel, Samsung foundry). |
| **Geopolítica** | China 29% (2025) → ~20% (2026); MATCH Act (inmersión y servicio en China); tierras raras (suspendidas hasta el 10-nov-2026); aranceles [H]. | Bernstein: ~16% de las ventas en riesgo con una prohibición total de inmersión a China [H]. El servicio en China también estaría expuesto. |
| **Dependencia de Zeiss** | Proveedor único; limita cuántos sistemas puede producir ASML [H, 20-F]. | Riesgo operativo, no competitivo; mitigado por la participación de 24,9%. |

---

## 7. Escenarios sugeridos para el modelo [I]

Base: ventas TTM EUR 39.474 M = **US$43.026 M** (1,09); EBIT GAAP TTM EUR 15.218 M = **US$16.587 M (38,6%)**; tasa 17%; deuda con arrendamientos US$3.290 M;
caja e inversiones CP US$13.881 M; 381,5 M de acciones. Crecimiento en EUR = crecimiento en USD (tipo de cambio constante).
El año 1 (4T26-3T27) ya está bastante fijado: 4T26 guiado en ~EUR 14.700 M y la capacidad de 2027 vendida ⇒ ~EUR 54.000-56.000 M (+38-42% sobre el TTM).
Uso **trayectorias explícitas**, porque la desaceleración lineal no captura el ciclo.

| | Bajista (25%) | **Base (50%)** | Alcista (25%) |
|---|---|---|---|
| Tesis | Se entrega 2027, pero el capex para IA se corta en 2028-29 (exceso de capacidad de memoria/lógica), la MATCH Act frena la inmersión en China y la capacidad nueva queda ociosa; ASML vuelve a márgenes de 2021-2025 | Se cumple la oferta de 2027-28 (consenso con un año de pausa en 2029-30) y ventas de ~EUR 66.000 M en 2030 (sobre el techo de las metas de 2024), con un EBIT de ~42% | La IA sostiene el capex de lógica y DRAM toda la década, High-NA entra en volumen desde 2028, los precios suben y se cumple el margen bruto de ~60% de 2030 |
| Crecimiento año 1 | 30% | **38%** | 42% |
| Trayectoria años 1-10 (%) | 30, 2, −15, −10, 8, 6, 5, 4, 3, 3 | **38, 18, 8, −5, 5, 7, 6, 5, 4, 4** | 42, 22, 15, 8, 6, 6, 5, 5, 4, 4 |
| g1 / g10 | 30% / 3% | **38% / 4%** | 42% / 4% |
| CAGR 10 años | 3,0% | **8,5%** | 11,2% |
| Ventas año 10 (US$ M; EUR M) | ~57.900 (53.100) | **~97.200 (89.200)** | ~124.000 (113.800) |
| Margen EBIT GAAP objetivo | 33% | **42%** | 47% |
| Años para llegar | 2 | **2** | 3 |
| Inversión incremental (% de ΔVentas) | 25% | **12%** | 5% |
| Tasa | 17% | 17% | 17% |
| Horizonte de ventaja (si se usa CAP v2) | 10 | **15** | 20 |

- Probabilidades: 25/50/25. El bajista tiene años negativos (−15% y −10%: la caída de 2023-24 fue ~0%, pero el ciclo 2001-2002 y 2009 fue de −30-50% en equipos) [I]. Una caída de dos años del 25% acumulado, con el piso en el nivel de ventas de 2026, es un bajista moderado.
- Comparación [I]: la base lleva las ventas de 2030 (año ~4) a ~EUR 66.000 M (meta de 2024: 44.000-60.000) y del año 2 (~2028) a ~EUR 64.000 M (consenso 2028: 69.000-71.000). La base queda **por debajo del consenso** en 2028 a propósito (incluye el ciclo).
- Sensibilidades a mirar en el modelo: margen ±5 pp; año de la caída (2028 vs 2030); WACC (beta 1,84 ⇒ Ke ~14%; con beta 1,2 ⇒ ~11%); tipo de cambio (1,09 vs 1,16 = ±6% en todo).

---

## 8. Value triggers y qué vigilar

1. **Guía de 2027 (fines de ene-2027, con el 4T26)**: ventas y margen bruto. El consenso espera ~EUR 57.000 M. Cada 1 pp de margen bruto ≈ EUR 570 M de EBIT.
2. **Capital Markets Day (10-jun-2027)**: metas nuevas de 2030+ (las de 2024 ya quedaron chicas).
3. **MATCH Act y controles holandeses**: votación en diciembre de 2026 (no confirmada); servicio en China; fin de la tregua EE.UU.-China (regla de afiliadas y tierras raras vencían el 10-nov-2026: verificar si se prorrogaron).
4. **Capex de los clientes**: TSMC, Samsung, SK Hynix, Micron, Intel; hyperscalers (la acción cayó en noviembre por dudas sobre el gasto en IA y la salida del CEO de NVIDIA, 12-nov-2026 [H, resumen de búsqueda; no verificado en fuente primaria]).
5. **Capacidad**: si se confirma +30% adicional para 2028 y si Zeiss acompaña.
6. **High-NA**: unidades por trimestre (3 en 1S26, 1 en el 3T26), adopción en producción (Intel 14A, TSMC A14/A10, DRAM) y su dilución del margen.
7. **IBM**: ~EUR 3.700 M en el 4T26; los upgrades son el factor variable del margen de 2027.
8. **Anticipos y FCF**: pasivos contractuales (~EUR 25.000 M); si caen, viene la baja del ciclo.
9. **Precio y recompras**: quedan ~EUR 5.850 M del programa 2026-28. La acción cotiza ~15% por debajo del precio medio de la recompra del 3T26 (~EUR 1.460 vs ~EUR 1.251 hoy) [I].
10. **Tipo de cambio**: la caída de EURUSD de 1,17 a 1,09 en 2026 reduce las cifras en USD aunque el negocio no cambie.

## 9. Fuentes

- 6-K del 3T26 (14-oct-2026): nota de prensa https://www.sec.gov/Archives/edgar/data/937966/000162828026065813/pressreleasefinancialresul.htm ; estados US GAAP (EX-99.3, imágenes) https://www.sec.gov/Archives/edgar/data/937966/000162828026065813/financial_statementsxusx.htm ; presentación https://www.sec.gov/Archives/edgar/data/937966/000162828026065813/a2026_10x14xpresentation.htm
- 6-K del 2T26 (15-jul-2026): https://www.sec.gov/Archives/edgar/data/937966/000162828026048235/pressreleasefinancialresul.htm ; Statutory Interim Report (mezcla por tecnología, geografía, deuda IFRS) https://www.sec.gov/Archives/edgar/data/937966/000162828026048235/statutoryinterimreport20.htm
- 6-K del 1T26 (15-abr-2026): https://www.sec.gov/Archives/edgar/data/937966/000162828026025147/pressreleasefinancialresul.htm
- 6-K del 4T25 (28-ene-2026; reservas, backlog, recompra de EUR 12.000 M): https://www.sec.gov/Archives/edgar/data/937966/000162828026003701/pressreleasefinancialresul.htm
- 20-F 2025 (25-feb-2026): https://www.sec.gov/Archives/edgar/data/937966/000162828026011378/asml-20251231.htm (mezcla por tecnología, geografía, concentración de clientes, Zeiss, competencia, innovation box, Eurobonos, controles de exportación)
- Investor Day 2024: https://www.sec.gov/Archives/edgar/data/937966/000093796624000024/pressreleaseinvestorday2024.htm ; presentación del CFO (modelo 2030) https://www.sec.gov/Archives/edgar/data/937966/000093796624000026/exhibit997.htm
- XBRL de la SEC: `data/sec/companyfacts_0000937966.json`; submissions https://data.sec.gov/submissions/CIK0000937966.json ; TradingView `data/tv_asml_2026-12-03.json`; FRED DEXUSEU https://fred.stlouisfed.org/series/DEXUSEU ; DGS10 `data/rates/DGS10.csv` (5,06% al 1-dic-2026).
- Llamada del 3T26 y cobertura (resúmenes de búsqueda): https://www.gurufocus.com/news/9124907/asml-holding-nv-asml-q3-2026-earnings-call-highlights-record-eur117-billion-sales-demand-outpacing-supply-through-2028 ; https://www.investing.com/news/transcripts/earnings-call-transcript-asml-tops-q3-2026-estimates-but-shares-fall-93CH-4948118 ; https://www.fool.com/investing/2026/10/16/asml-cant-keep-up-with-2027-or-2028-demand-is-it-t/ ; https://techwireasia.com/2026/10/asml-china-sales-q3-2026/ ; https://www.stocktitan.net/articles/asml-q3-2026-earnings-ai-chip-machine-demand ; https://www.techpowerup.com/353702/asml-shipments-to-china-surge-to-23-of-system-sales-in-q3-2026 ; https://news.bgov.com/artificial-intelligence/asml-struggles-to-lift-capacity-to-keep-up-with-torrid-ai-demand
- Consenso: https://simplywall.st/stocks/nl/semiconductors/ams-asml/asml-holding-shares/future ; https://www.chartmill.com/stock/quote/ASML.AS/estimates ; https://www.tipranks.com/news/asml-has-a-problem-every-company-would-love-to-have ; https://247wallst.com/investing/2026/11/16/asml-plunged-17-lower-over-3-months-this-wall-street-desk-expects-88-gains-over-the-next-12/ ; https://parameter.io/asml-asml-stock-surges-as-bernstein-issues-record-breaking-price-target/
- Controles de exportación: https://bits-chips.com/article/us-bill-targets-asmls-immersion-business-in-china-with-expanded-export-curbs/ ; https://asiatimes.com/2026/11/us-match-act-may-idle-asmls-duv-machines-in-china/ ; https://hwbusters.com/news/match-act-asml-could-lose-the-right-to-service-the-machines-it-already-sold-china/ ; https://invezz.com/za/news/2026/11/25/asml-stock-falls-6percent-as-dutch-lawmakers-oppose-us-chip-export-curbs/
- Competencia: https://thediplomat.com/2026/07/chinas-euv-lithography-progress-parsing-signal-from-noise/ ; https://asiatimes.com/2025/12/made-in-china-euv-machine-targets-ai-chip-output-by-2028/ ; https://www.techspot.com/news/104915-canon-ships-first-nanoimprint-lithography-machinery-us-consortium.html ; https://economy.ac/news/2026/09/202609295716
- Movimientos de la acción en nov-2026: https://www.tradingkey.com/news/market-movers/262322354-market-movers-asml-20261125 ; https://www.marketbeat.com/instant-alerts/price-asml-nasdaq-asml-shares-down-6-time-to-sell-2026-11-16/
- No se pudieron abrir con WebFetch (dominios no habilitados en esta sesión): gurufocus.com, investing.com, asiatimes.com. Lo citado de terceros viene de los resúmenes de búsqueda; las cifras de la compañía vienen de los documentos de la SEC (www.sec.gov respondió normalmente).
