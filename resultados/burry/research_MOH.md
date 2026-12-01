# Molina Healthcare (MOH): research para Expectations Investing

Fecha de corte: 1-dic-2026. Moneda: USD (no hace falta conversión).
Convención: **[H]** = hecho con fuente y fecha; **[I]** = inferencia o estimación propia.
Fuente principal: 8-K del 3T26 (EX-99.1, 21-oct-2026), XBRL de la SEC (`data/sec/companyfacts_0001179929.json`), presentación del Investor Day (8-K del 8-may-2026, 76 láminas en imagen) y 8-K del 6-nov-2026.

---

## 0. Conclusión para el modelo (¿la historia de márgenes sirve de guía?)

**No.** La mediana de margen EBIT a 10 años de la SEC (~3,9%; ~4,9% en 2018-2024) describe un régimen que ya no existe:
la propia compañía fija como meta **2029 un margen antes de impuestos ajustado de 2-3%** (Investor Day, may-2026) [H],
frente a 4,2-4,6% de EBIT en 2023-2024 [H]. Después de las redeterminaciones de Medicaid quedó una población de mayor
acuidad (costos médicos por miembro +~20% desde la pandemia, según la compañía) [H] y la OBBBA agrega bajas de afiliados y
presión sobre los presupuestos estatales. Usar la mediana histórica le da al filtro un **+50-65% de upside** que desaparece
(-2% en el caso base) con un margen sostenible de 3,0%. Margen sugerido: **2,0% / 3,0% / 4,0%** (bajista/base/alcista) [I].

---

## 1. Cifras del último ejercicio y TTM

| Concepto (USD M) | FY2025 [H] | 9M 2026 [H] | TTM 4T25-3T26 [I, calculado] |
|---|---|---|---|
| Ingresos totales | 45.426 | 32.752 | 44.127 |
| de ello, ingresos por primas | ~43.000 (Investor Day) | 30.873 | ~41.500 |
| EBIT (resultado operativo GAAP) | 781 | 334 | 172 |
| EBIT antes de deterioro (93 en 2026) | 781 | 427 | 265 |
| Utilidad neta | 472 | 112 | -48 |
| Flujo de caja operativo | -535 | 629 | 331 |
| Capex (propiedad, equipo y software) | 101 | 94 | 93 |
| FCF (FCO - capex) | -636 | 535 | 238 |
| SBC | 47 | 85 | 105 |

- Márgenes [I]: EBIT FY25 1,72%; TTM 0,39% (0,60% antes del deterioro); neto FY25 1,04%; TTM -0,11%.
- El TTM incluye un 4T25 con pérdida: EBIT -162 y neto -160 (FY25 menos 9M25) [I, calculado de XBRL].
- Los ingresos incluyen ~2.000 M/año de impuesto sobre primas que se traslada (ingreso = gasto) [H: 1.509 en 9M26], lo que reduce el margen sobre ingresos totales.
- El EBIT incluye ~400 M/año de ingresos por inversiones del float (301 en 9M26) [H]. Para una aseguradora es parte del negocio, pero depende de las tasas.
- Acciones: **52,2 M** al 16-oct-2026 (portada del 10-Q) [H]; diluidas promedio 3T26: 51,5 M [H].
- Precio: **USD 202,23** (cierre en el archivo TradingView del proyecto, `data/tv_burry_2026-12-01.json`; 202,16 intradía el 1-dic) [H].
- **Market cap ≈ USD 10.560 M** [I: 202,23 x 52,2].
- Balance al 30-sep-2026 [H]: deuda de largo plazo 3.771; arrendamiento financiero 179; caja e inversiones de la controladora **608** (223 a dic-25); caja + inversiones consolidadas 8.579, que respaldan reservas reguladas (siniestros por pagar 4.988, montos adeudados a gobiernos 1.141) y **no** son caja libre; patrimonio 4.155; días de siniestros por pagar: 44.
- **Deuda neta corporativa ≈ USD 3.340 M** [I: 3.771 + 179 - 608].
- Historia de margen EBIT (XBRL) [H]: 2014 2,0% · 2015 2,7% · 2016 1,7% · 2017 -2,8% · 2018 6,0% · 2019 6,2% · 2020 5,6% · 2021 3,7% · 2022 3,7% · 2023 4,6% · 2024 4,2% · 2025 1,7%.
- EPS ajustado histórico (Investor Day, lámina 76) [H]: 2022 17,92 · 2023 20,88 · 2024 22,65 · 2025 11,03 · guía 2026 ≥5,25.

## 2. Ítems no recurrentes

| Ítem | Monto | Período | Fuente |
|---|---|---|---|
| Deterioro por la salida de MAPD (Medicare Advantage con medicamentos) en 2027 | 93 M (1,82/acción) | 1T26 | [H] 8-K 3T26 |
| Gastos de adquisiciones | 33 M (9M26); 46 M (9M25) | | [H] |
| Otros: indemnizaciones por despidos | 21 M | 9M26 | [H] |
| Amortización de intangibles adquiridos | 29 M (9M26); 73 M (9M25) | recurrente, pero se excluye del ajuste | [H] |
| Liberación favorable de reservas de años anteriores | **352 M** (9M26) vs 124 M (9M25) | infla el resultado de 2026 | [H] tabla de siniestros por pagar |
| Pérdida por la implementación del nuevo contrato de Medicaid de Florida | ~1,50/acción en el año (≈77 M después de impuestos) | 4T26 | [H] guía; en la llamada se habló de ~1 en el trimestre |
| Pérdidas de MAPD (producto que se abandona) | ~1,00/acción | 2026 | [H] |
| Sensibilidad del flujo de caja a liquidaciones con gobiernos | FCO -535 (2025) vs +629 (9M26) | timing | [H] |

Nota [I]: sin la liberación de reservas (≈ -0,8% de margen), el EBIT de 2026 sería prácticamente nulo. El "verdadero" margen de 2026 es ~0,5-1,0% antes de impuestos ajustado (guía de 0,8%).

## 3. Guía y metas

**2026** (reafirmada el 21-oct y el 6-nov-2026) [H]: primas ~42.000 M; EPS GAAP ≥2,38; EPS ajustado ≥5,25 (51,4 M acciones; tasa legal 25,5%).
MCR guiado en feb-2026: consolidado 92,6%; Medicaid 92,9%; Medicare 94,0%; Marketplace 85,5% [H, comunicado del 4T25 vía búsqueda].
MCR real del 3T26: consolidado 92,9%; Medicaid 93,0%; Medicare 93,0%; Marketplace 92,5% (9M: 92,1 / 92,6 / 91,2 / 88,3) [H].
Tendencia de costos médicos 2026 elevada de 5,0% a 5,5%; tarifas estatales 2026 de 4,0% a 4,5% [H, cobertura de la llamada del 3T26 (Earnings Whispers / Finviz)].

**2027** [H, llamada del 3T26 vía prensa]: primas ≥45.000 M (Investor Day: ~48.000; recortado por demoras en Georgia y Texas);
"bloques" de EPS 2027 **>9,50** (antes >10), sin suponer mejora en el MCR de Medicaid ni de Medicare heredados; cosecha de ganancias embebidas 4,00/acción (antes ~4,50);
borradores de tarifas de Medicaid a ene-2027 de ~7% sobre el 80% de la cohorte, contra una tendencia supuesta de 5,5-6%.
Investor Day: cada 100 pb de MCR de Medicaid heredado ≈ 5,00 de EPS [H].

**2029, Investor Day del 8-may-2026** (láminas 64-74) [H]: primas 64.000 M (TACC 15%: 12% orgánico + 3% M&A); MCR 91-92%;
G&A ajustado <6%; **margen antes de impuestos ajustado 2-3%**; EPS ajustado **~25** (TACC ~70%).
Metas por segmento para 2029: Medicaid MCR 91,5-92,5% (margen antes de impuestos de 1,2% en 2026 → 2,5%); Medicare (duales) 90-91%; Marketplace 80-85%.
Capital: 1.200-1.600 M de capital incremental para el crecimiento orgánico y 800-1.200 para M&A; deuda/capitalización ~45-48%; RBC promedio de las subsidiarias 311%.

**Medicaid: redeterminaciones y acuidad** [H, Investor Day]: inscripción nacional -~20% desde el pico; la mezcla de miembros de baja acuidad bajó ~5%; costo por miembro +~20%, con tendencia promedio de ~6,5%; los mercados de Medicaid de Molina están "subfinanciados en 300 pb".
Afiliación al 30-sep-2026 [H]: Medicaid 4.372k (4.639k un año antes), Medicare 222k, Marketplace 267k (713k), total 4.862k (5.628k).

**OBBBA** [H, prensa sobre la llamada del 3T26]: requisitos de trabajo para adultos de la expansión desde ~1-ene-2027 y renovación semestral; Molina estima una baja de ~260k miembros (~6% de Medicaid) en 2027; Nebraska (implementación temprana) muestra un impacto "moderado".
Recortes posteriores de la ley (límites al impuesto a proveedores y a los pagos dirigidos por los estados, desde 2028 en adelante) presionan los presupuestos estatales [H, Georgetown CCF / Health Affairs; impacto específico en MOH no cuantificado].
Marketplace: el fin de los subsidios ampliados redujo la exposición de forma deliberada (-2.300 M de primas en 2026) [H].

## 4. Estimaciones sugeridas para el DCF de firma [I]

| Parámetro | Bajista | Base | Alcista | Razonamiento |
|---|---|---|---|---|
| Ventas base (2026E, ingresos totales) | 44.400 | 44.400 | 44.400 | primas 42.000 + impuesto sobre primas ~2.000 + inversiones ~400 |
| Crecimiento año 1 (2027) | 0% | **7%** | 12% | primas ≥45.000 (+7%); OBBBA -6% de afiliados compensado con Florida, Georgia y Texas y tarifas de ~7% |
| Crecimiento año 10 | 3% | **4%** | 5% | tarifas ≈ tendencia de costos; afiliación de Medicaid estancada o en baja |
| Margen EBIT sostenible | 2,0% | **3,0%** | 4,0% | meta de margen antes de impuestos de 2-3% + intereses ~0,4% de ventas ⇒ EBIT 2,4-3,4%; 4% exige volver al régimen 2018-24 |
| Trayectoria del margen | 1,2% → objetivo en 3 años | | | año 1 ≈ 1,8%, consistente con EPS 2027 >9,50 (EBIT ≈ 870 M sobre 47.500) |
| Tasa impositiva | 25% | **25%** | 25% | legal 25,5% (guía); efectiva 2019-24 ≈ 24-26% |
| Tasa de inversión (sobre ΔVentas) | 10% | **8%** | 6% | capital estatutario: 1.200-1.600 M para ~18.000 M de primas orgánicas adicionales ⇒ 7-9%; capex ≈ D&A |
| Período de ventaja | 5 | **7** | 10 años | márgenes regulados (piso actuarial); ventaja en costos de G&A y en ganar licitaciones, sin poder de precio |
| Deuda neta | 3.340 | 3.340 | 3.340 | deuda + arrendamientos - caja de la controladora; no se cuenta la caja regulada |
| WACC | 8,94% | | | Rf 4,94% (DGS10 al 27-nov-2026) + beta 0,75 → piso 0,8 x 5% |

DCF con estas cifras (script en el scratchpad, convención del proyecto) [I]: bajista ~77 · **base ~199 (-2%)** · alcista ~387 (+91%);
ponderado 25/50/25 ≈ **215 (+6%)**. Con la meta 2029 de la compañía al pie de la letra (crecimiento año 1 de 10%, margen de 3,1%) ≈ 238 (+18%).
Con la mediana histórica (3,9%) y 10 años de ventaja ≈ 305 (+51%): de ahí sale el upside del filtro.
Lectura de expectativas [I]: a USD 202 el precio descuenta ~3% de margen EBIT sostenido por ~7 años, es decir, aproximadamente la
meta 2029 de la gerencia. No hay margen de seguridad del 20% en el caso base. La asimetría depende de la recuperación del MCR de Medicaid
(100 pb ≈ 5 de EPS ≈ +0,9% de margen).

## 5. Posición competitiva y duración de la ventaja

- Pure play de Medicaid (Medicaid ~78% de las primas de 9M26: 24.175/30.873) [H]. Opera en 21 estados [H, Investor Day].
- Ventaja: la razón de G&A más baja del sector (6,3-6,8%) [H] y un historial de licitaciones de Medicaid (la compañía cita una tasa de éxito de 80% en RFP vs 33% supuesto) [H, Investor Day]. La tasa se fija sobre el costo de la población total del mercado, así que un MCR mejor que el promedio se traduce en margen [H, lámina 53].
- Límites: márgenes topados por la regulación (MLR mínimos, corredores de riesgo, reembolsos), contratos que se re-licitan cada 3-5 años (riesgo de perder estados, p. ej. las demoras en Georgia y Texas), dependencia de presupuestos estatales y de la política federal (OBBBA).
- Duración [I]: ventaja moderada, de **5-10 años (base 7)**. El ROIC sobre el capital estatutario es alto cuando el ciclo es normal (ROE de ~25% en 2023-24 [I]), pero el spread se reprecia en cada ciclo de tarifas; no es una franquicia de margen creciente.

## 6. Tesis pública de Michael Burry

- 3T25: Scion reveló una posición nueva en MOH (125.000 acciones; Burry aclaró que valía USD 9,2 M, no 912 M) [H, cobertura de prensa del 13F, nov-2025: Benzinga, 24/7 Wall St].
- Dic-2025, Substack "Cassandra Unchained": "Molina Healthcare: Ghosts of GEICO Past". Compara con la compra de GEICO por Buffett en 1976: el gasto administrativo más bajo de la industria, foco en un cliente que conoce bien y rentabilidad en Medicaid mientras sufren los competidores. Dijo que compraría la compañía entera si tuviera la caja y que podría ser una "generational buy" si caía más [H, Yahoo Finance / Business Insider, dic-2025; no leímos el texto completo, que es pago].
- X: "Long MOH stock and Long PLTR puts, like peanut butter and bananas" [H, Stocktwits / Asianet, nov-2025].
- 11-ago-2026 (Substack): compró más MOH a USD 198 y la llevó de nuevo al tamaño de sus mayores posiciones [H, Stocktwits / TipRanks].
- Nov-2026: los trackers la ubican en un segundo nivel (~9%) o en el grupo de 3-6%; las fuentes no coinciden. Scion se desregistró (nov-2025), así que no hay 13F para verificar [H, BurryTracker en X; TipRanks, 30-nov-2026].
- Contraste [I]: la tesis GEICO supone que el bajo costo se traduce en márgenes de 2018-24; la gerencia misma guía a 2-3% antes de impuestos en 2029.

## 7. Value triggers y qué vigilar

1. **MCR de Medicaid** (trigger principal: ventas x costos): tarifas efectivas 2027 (~7% en borrador) vs tendencia (5,5-6%). Cada 100 pb ≈ 5/acción.
2. **Bajas por OBBBA** (volumen y acuidad): ¿~6% o más? ¿Los estados ajustan la tarifa por acuidad? Datos mensuales de Nebraska y de los estados con inicio en ene-2027.
3. **Florida** (contrato nuevo desde el 4T26): pérdida de arranque de 1-1,5/acción; vigilar si converge al margen objetivo en 2027.
4. **Georgia y Texas**: demoras hacia fines de 2027-2028 (riesgo para las primas de 2027).
5. **Liberaciones de reservas** (352 M en 9M26): si se agotan, el margen reportado cae.
6. **Guía 2027** (feb-2027): EPS ≥9,50 vs consenso. Recompras (la controladora tiene 608 M de caja).
7. **Riesgo político**: presupuestos estatales de 2027-28, límites al impuesto a proveedores y licitaciones perdidas.

## 8. Fuentes

- 8-K del 3T26, EX-99.1, 21-oct-2026: https://www.sec.gov/Archives/edgar/data/1179929/000117992926000042/moh3q26_er.htm
- 8-K del 6-nov-2026 (reafirma la guía, conferencia de UBS): https://www.sec.gov/Archives/edgar/data/1179929/000143774926035576/moh20261106_8k.htm
- Investor Day, 8-K del 8-may-2026 (láminas 49-76): https://www.sec.gov/Archives/edgar/data/1179929/000143774926015766/0001437749-26-015766-index.html
- XBRL de la SEC: `data/sec/companyfacts_0001179929.json` (10-K FY25 presentado el 10-feb-2026; 10-Q del 3T26 presentado el 22-oct-2026)
- Llamada del 3T26 (2027 >9,50; ganancias embebidas de 4; tarifas de ~7%; OBBBA ~260k): https://www.earningswhispers.com/article/MOH/r237 ; https://finviz.com/news/406620/molina-healthcare-beats-a-lowered-bar-and-signals-a-medicaid-turn-but-trims-its-2027-bridge ; https://www.fiercehealthcare.com/payers/molina-healthcare-highlights-medicaid-bright-spots-q3 (oct-2026)
- OBBBA y Medicaid: https://ccf.georgetown.edu/2025/07/18/medicaid-managed-care-headwinds-for-the-big-five-in-the-budget-reconciliation-law/ ; https://ccf.georgetown.edu/2026/08/13/medicaid-managed-care-the-big-five-in-q2-2026/
- Burry: https://finance.yahoo.com/news/big-short-michael-burry-compares-211402140.html (dic-2025); https://www.benzinga.com/markets/equities/25/11/48916326/big-short-michael-burry-reaffirms-his-long-moh-short-pltr-stance-days-after-de-registering-fund- (nov-2025); https://www.tipranks.com/news/michael-burry-ditches-nasdaq-puts-and-goes-mostly-long-but-eyes-200-nvidia-short (nov-2026); https://x.com/burrytracker/status/2108601785275351192 ; https://247wallst.com/investing/2026/06/18/michael-burry-called-the-2008-crash-now-hes-shorting-nvidia-to-buy-this-boring-healthcare-stock/
- Precio, beta y acciones: TradingView scanner (1-dic-2026); DGS10: `data/rates/DGS10.csv` (4,94% al 27-nov-2026).
- No se pudieron abrir con WebFetch (dominios bloqueados en esta sesión): finviz.com, healthcaredive.com. Lo citado de esas páginas viene de los resúmenes de búsqueda.
