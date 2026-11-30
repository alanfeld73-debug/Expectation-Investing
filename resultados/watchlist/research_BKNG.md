# Booking Holdings (BKNG): insumos para escenarios

Fecha de corte: 30-nov-2026. Cifras en millones de USD salvo aclaración. [H] = hecho con fuente; [I] = inferencia propia.
Precio de referencia: USD 149,80 (cierre intradía 30-nov-2026, Yahoo Finance chart API) [H]. Las acciones son post split 25:1 (2-abr-2026) [H, 8-K/10-Q].

## 1. Resultados FY2025 y TTM a sep-2026

| Concepto | FY2025 | TTM sep-2026 (4T25 + 9M26) | Fuente |
|---|---|---|---|
| Ventas GAAP | 26.917 | 28.126 (6.349 + 21.777) | [H] 10-K 2025 / 10-Q 3T26 (XBRL `Revenues`) |
| Ventas ajustadas (sin cargo FTC) | 26.917 | 29.026 | [H] comunicado 3T26 ("Adjusted Revenue") |
| EBIT GAAP | 8.825 | 9.219 (2.030 + 7.189) | [H] XBRL `OperatingIncomeLoss` |
| Margen EBIT GAAP | 32,8% | 32,8% s/ventas GAAP; 31,8% s/ventas ajustadas | [I] cálculo |
| Utilidad neta | 5.404 (20,1%) | 7.178 (1.428 + 5.750) | [H] |
| Flujo operativo | 9.409 | 9.561 | [H] |
| Capex | 322 | 324 | [H] |
| FCF (OCF − capex) | 9.086 (33,8%) | 9.236 | [H] comunicados 4T25 y 3T26 |
| SBC (gasto, incluido en EBIT) | 613 | 593 | [H] XBRL `AllocatedShareBasedCompensationExpense` |
| Amortización de intangibles (dentro del EBIT) | 204 | 207 | [H] conciliación ajustada |
| Gross bookings | 186.100 | ~202.300 (43,0 + 53,8 + 51,0 + 54,5 mil M) | [H] datos estadísticos 3T26 |
| Room nights (M) | 1.235 | 1.293 | [H] |

Acciones en circulación: 743,7 M al 21-oct-2026 (portada 10-Q 3T26, `dei:EntityCommonStockSharesOutstanding`) [H]; diluidas promedio 3T26: 753 M [H]. Un año antes había 805 M equivalentes post split (32,2 M × 25), o sea −7,6% interanual [I].
Capitalización a USD 149,80: ~111.400 M [I].

Nota: el FCF TTM todavía no refleja el pago del caso FTC (está devengado como pasivo, no pagado) [H, 10-Q nota 13]. Al pagarse, el FCF va a caer alrededor de 1.000 M una vez [I].

## 2. Ítems no recurrentes para normalizar el EBIT

| Ítem (dentro del EBIT) | Período | Monto | Tratamiento | Fuente |
|---|---|---|---|---|
| Caso FTC (Priceline): menor venta | 3T26 | −900 (ventas) | Sumar a ventas y EBIT | [H] 10-Q 3T26 nota 13 |
| Caso FTC: pérdida devengada en G&A | 3T26 | −100 | Sumar al EBIT | [H] ídem |
| Ganancia por acuerdos de litigios (BKNG como demandante) | 1T26 | +89 | Restar | [H] comunicado 3T26 nota (c) |
| Beneficio por derogación del impuesto digital de Canadá (2022-23) | 1T26 | +14 | Restar | [H] nota (l) |
| Costos del Transformation Program | 4T25 30; 9M26 78 | −108 TTM | Sumar (con criterio: ver abajo) | [H] |
| Deterioro de KAYAK (goodwill + intangibles) | 3T25 | −457 | Solo FY2025 | [H] |
| Fondo de pensiones de Holanda (reversión) | 2025 | +123 | Solo FY2025, restar | [H] |
| Impuestos indirectos | 3T25 | −45 | Solo FY2025, sumar | [H] |

Fuera del EBIT (no afectan el modelo, sí la utilidad neta): diferencias de cambio por deuda en euros (+655 en 9M26; −1.380 en FY2025), resultado de acciones (−150 en 9M26), bonos convertibles (−360 en 2025), partidas fiscales discretas (79 en 9M26) [H].

**EBIT normalizado** [I]:
- TTM: 9.219 + 1.000 − 89 − 14 + 108 = **10.224**, margen **35,2%** sobre ventas ajustadas de 29.026. Sin sumar el Transformation Program: 10.116 (34,9%).
- FY2025: 8.825 + 457 + 205 + 45 − 123 = **9.409**, margen **35,0%**.

**Corrección al screen** [I]: en `src/expectations_screen.py` el override de BKNG usa `adj_ebit=0.9e9`. El impacto del caso FTC en el EBIT es 1.000 (900 de ventas más 100 de G&A), y el ajuste neto con los demás ítems del TTM también da ~1.005. Sugiero `adj_rev=0.9e9, adj_ebit=1.0e9` y registrarlo en SUPUESTOS.md.
Riesgo de que no sea único: el 10-Q advierte que la FTC "may seek monetary penalties and restitution in excess of these amounts" y que podría haber reclamos parecidos en otras jurisdicciones [H].

## 3. Guía y metas

- **Ambición de largo plazo** [H, comunicado 4T25 y llamada 18-feb-2026]: ≥8% de crecimiento de gross bookings, ≥8% de ventas y ≥15% de EPS ajustado, en moneda constante. Son metas, no proyecciones.
- **Guía 2026 inicial** (18-feb-2026) [H]: crecimiento de ventas y bookings ~100 pb por encima del 8% (el "9/9/15" del CFO), EBITDA ajustado creciendo más rápido que las ventas, EPS ajustado "mid-teens".
- **Guía actualizada** (3-nov-2026) [H, comunicado 3T26]:
  - 4T26: room nights +1-3%, bookings +2-4% (+4-6% en moneda constante), ventas ajustadas +0-2% (+2-4% en moneda constante), EBITDA ajustado "about flat".
  - FY2026: bookings, ventas ajustadas y EBITDA ajustado "high single digits"; EPS ajustado "low to mid-teens".
  - Motivo: la demanda se moderó al cierre del 3T26, con disrupciones en Medio Oriente, pasajes aéreos más caros y disturbios en ciudades europeas. La guía supone que esos efectos siguen hasta fin de año.
- **2027**: el CFO no dio guía y la remite al 4T26 (feb-2027). Anticipó más inversión en IA, nuevas categorías e infraestructura en el 4T26 [H, cobertura de la llamada en PhocusWire y MarketBeat].
- **Transformation Program**: ~550 M de ahorros anuales recurrentes habilitados, a realizarse a fin de 2026 [H, comunicado 4T25].
- **Márgenes reportados** [H]: EBITDA ajustado de 36,9% en FY2025 (35,0% en 2024); en 3T26 47,0% sobre ventas ajustadas, sin cambio interanual. Marketing en 4,8% de bookings en 3T26 (4,7% un año antes).

## 4. Estimaciones para el modelo (FCF estándar) [I]

Base de ventas: ventas ajustadas TTM de 29.026 (sin el cargo FTC).

| Supuesto | Bajista | Base | Alcista | Razonamiento |
|---|---|---|---|---|
| Crecimiento de ventas, año 1 (2027) | 3% | 7% | 9% | La salida del 4T26 es débil (+2-4% en moneda constante) y Medio Oriente sigue. La meta es 8%. El base supone que 2027 arranca flojo y se normaliza. |
| Crecimiento de ventas, año 10 | 2% | 4% | 5% | Viajes globales a ~nominal PIB + algo de penetración. El base rate de una compañía de este tamaño con crecimiento previo de un dígito alto da una mediana de un dígito medio. |
| Margen EBIT GAAP sostenible | 28% | 34% | 37% | Normalizado actual 35%. Bajista: agentes de IA o Google cobran el acceso (más marketing por booking, presión en la comisión) y el mix merchant (con costos de pago) diluye margen. Alcista: más canal directo, ahorros del programa y apalancamiento de costos fijos. |
| Tasa impositiva efectiva | 23% | 22% | 21% | ETR 20,9% en FY2025 y 22,1% en 9M26. Innovation box holandés más Pilar 2. |
| Tasa de inversión (Δcapital / Δventas) | +5% | 0% | −3% | Capex (~320) por debajo de la depreciación sin intangibles (~360-430). Capital de trabajo negativo que crece con el negocio merchant (las reservas cobradas por adelantado pasaron de 4.031 a 6.450 en 21 meses). Bajista: M&A o inversión en IA y fintech. |
| WACC (referencia del screen) | — | ~9,8% | — | Screen del 26-nov-2026: Rf 4,91% (DGS10). |

Probabilidades sugeridas: bajista 30% / base 50% / alcista 20%. La cola bajista (desintermediación por IA) es más gruesa que la alcista.

Contexto [H, screen 26-nov-2026]: crecimiento implícito por el precio 4,8%, crecimiento histórico 3 años 16,3% (con FX y la recuperación post-COVID), ss_share 72%. El mercado ya descuenta poco crecimiento [I].

## 5. Posición competitiva

- **Escala y red** [H]: 1.293 M de room nights TTM; Booking.com conecta 4,4 M propiedades en tiempo real (CFO, 4T25). Alojamientos alternativos +7% en 3T26.
- **Canal directo** [H]: "mid-fifties" por ciento de room nights en los últimos 4 trimestres, estable interanual (3T26). El resto depende de canales pagos, sobre todo Google. El 10-Q dice que el marketing de performance es "primarily" Google, afiliados, metabuscadores y redes.
- **IA y desintermediación**:
  - [H] El tráfico desde plataformas de IA externas (ChatGPT y similares) es "very small", según cobertura de la llamada "significantly less than 1%" de room nights, aunque se aceleró con modelos nuevos de ChatGPT.
  - [H] Fogel (3-nov-2026): la adopción de agentes personales horizontales "may be much slower than is anticipated" en partes del mundo, por regulación europea de datos y por las reglas que separan publicidad de comercio (DMA).
  - [H] Herramientas propias: los usuarios de Penny (Priceline) y del asistente de Agoda convierten ~2x, y en Agoda el valor por reserva es ~20% mayor. El costo de servicio por booking bajó ~10% con agentes de IA.
  - [H] El CFO dice que Google afirmó públicamente que no planea ser OTA ni merchant of record.
  - [H] El 10-Q menciona como riesgo de deterioro de goodwill que "generative AI better enabling or offering alternatives for travel service providers to reach consumers". El gasto de IT sube por costos de IA generativa.
  - [I] El riesgo concreto no es que desaparezca la reserva, sino un nuevo peaje: si el descubrimiento pasa a agentes (Gemini, ChatGPT), BKNG compite por la "última milla" de la transacción. Su ventaja está en el inventario, la confianza, el servicio y el pago. El margen bajista de 28% modela ese peaje.
- **Regulación** [H]: el caso FTC por prácticas de Priceline incluye un compromiso probable de cambiar prácticas comerciales, y la DMA de la UE designó a Booking como gatekeeper (10-K). En 2024 hubo multa en España (ajustada).

## 6. Deuda neta y recompras (30-sep-2026)

- Deuda: 1.987 corto plazo + 18.074 largo plazo = **20.061** [H]. Caja: **15.814**. Inversiones de largo plazo (acciones): 435 [H].
- **Deuda neta ≈ 3.800-4.250** [I]. Si se suma el pasivo FTC devengado (~1.000), da ~4.800-5.250.
- [I] Parte de la caja es float de clientes (reservas merchant diferidas de 6.450). No conviene tratarla como 100% excedente.
- Nov-2026: emisión de €3.550 M (€1.250 M al 2029, €800 M al 2032, €750 M al 2035, €750 M al 2038), aprox. USD 4.100 M [H, 8-K 9 y 13-nov-2026]. Vencimientos de 2.000 en los próximos 12 meses [H].
- Patrimonio negativo (−10.407) por las recompras [H].
- Recompras: 9.900 en 9M26 (2.100 en 3T26), 6.440 en FY2025; autorización remanente 12.400 [H]. Dividendo 0,42/acción trimestral (~1.250/año) [H].
- [I] Retorno al accionista ≈ 10-11% del market cap anual al ritmo de 2026, financiado en parte con deuda.

## 7. Value triggers y qué vigilar

**Ventas**
- Room nights y bookings en moneda constante. La guía del 4T26 de +1-3% es la peor desde 2020 (excluyendo COVID). Una recuperación a ≥6% en 1S27 valida el base.
- Comisión (ventas ajustadas / bookings): mix merchant y pagos.
- Guía 2027 (feb-2027): confirma o no el algoritmo 8/8/15.
- Monto final del caso FTC y cambios de prácticas en Priceline (EE.UU.).

**Costos**
- Marketing / bookings: subió de 4,2-4,5% a 4,8%. Si sigue subiendo con IA, es la señal bajista principal.
- Ahorros del Transformation Program (550 M) contra la reinversión en IA.

**Inversión**: capital de trabajo de las reservas merchant y posibles adquisiciones en IA.

**Competencia y IA**: participación de agentes de IA en reservas, acuerdos con OpenAI, Google y Perplexity, cambios en el ranking de Google (AI Mode) y evolución del canal directo (hoy en los mid-50s %).

**Macro**: Medio Oriente, pasajes aéreos, EUR/USD (~la mitad de las ventas en euros).

## 8. Fuentes

- Comunicado 3T26, 8-K del 3-nov-2026: https://www.sec.gov/Archives/edgar/data/1075531/000107553126000044/q3-26bkngearningsrelease.htm
- 10-Q 3T26 (nota 13, FTC), 3-nov-2026: https://www.sec.gov/Archives/edgar/data/1075531/000107553126000045/bkng-20260930.htm
- Comunicado 4T25 / FY2025, 8-K del 18-feb-2026: https://www.sec.gov/Archives/edgar/data/1075531/000107553126000008/q4-25bkngearningsrelease.htm
- 8-K de emisión de bonos en euros, 13-nov-2026: https://www.sec.gov/Archives/edgar/data/1075531/000110465926127223/tm2629703d1_8k.htm
- XBRL companyfacts (CIK 0001075531), caché local `data/sec/companyfacts_0001075531.json` (descargado 26-nov-2026, con datos hasta el 10-Q presentado el 3-nov-2026)
- Llamada 4T25, 18-feb-2026 (algoritmo 8/8/15, "9/9/15"): https://www.fool.com/earnings/call-transcripts/2026/02/18/booking-holdings-bkng-earnings-transcript ; https://finance.yahoo.com/news/booking-cfo-touts-9-9-233553480.html
- Llamada 3T26, 3-nov-2026 (IA, agentes, 2027): https://www.phocuswire.com/news/finance/booking-holdings-q3-2026-earnings ; https://www.marketbeat.com/instant-alerts/transcript-booking-q3-earnings-call-highlights-2026-11-03/
- Precio: Yahoo Finance chart API, 30-nov-2026
- No accesible desde este entorno: Prepared Remarks 3T26 (s25.q4cdn.com, dominio bloqueado por la red de la sesión)
