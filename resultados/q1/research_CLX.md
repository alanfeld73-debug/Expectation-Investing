# Clorox (CLX): research de normalización

Fecha: 30-nov-2026. Método: Expectations Investing. Convención: **[H]** = hecho con fuente y fecha; **[I]** = inferencia o cálculo propio.
Montos en millones de USD salvo aclaración. Ejercicio fiscal cerrado el 30 de junio (FY26 = jul-2025 a jun-2026). Clorox no informa "operating income": el EBIT GAAP es el que publica la compañía, igual a utilidad antes de impuestos + intereses pagados − intereses ganados (coincide con el que arma `pit.py`).

**Dato del screen (q1_sistematico.csv):** precio 111,26; mcap 13,5 mil M; margen TTM 14,2%; mediana 10 años 17,2% (p25 10,9%, p75 18,6%); consenso de ventas +13,7%; tasa de inversión 0,21; valor base 144,6; upside esperado 21%.

## Conclusión

- **La mediana de 10 años (17,2%) no sirve de guía, por dos motivos:**
  - *Es una mediana entre dos regímenes.* Los años pre-COVID (FY16-FY20) tuvieron EBIT de 18-19% con margen bruto de 44-45% y S&A de 13,7-14%. FY21-FY24 cayeron a 4-14% por deterioros (VMS, Argentina), el ciberataque y el ERP. La mediana cae justo entre ambos y no describe a la compañía actual.
  - *La estructura de costos cambió.* El S&A pasó a ~15,5% de las ventas (sistemas en la nube después del ERP, más el modelo B2B de GOJO). Se suma amortización de intangibles de GOJO. El margen bruto guiado para FY27 es 41,5%, por inflación de insumos unas 2,5 veces la normal **[H secundaria]**. La propia guía FY27 implica un EBIT GAAP de ~14,2-14,8% **[I]**.
- **Margen EBIT GAAP sostenible estimado: 15,5% (rango 14-17%)**, contra 17,2% de mediana **[I]**.
- **El consenso de +13,7% no es crecimiento orgánico, y el screen probablemente lo cuenta dos veces.** Es la guía FY27 (+13-14%), que incluye **~9,5 pp de la compra de GOJO** y **>3,5 pp por el rebote del ERP**. El crecimiento subyacente queda en ~0-1% **[H/I]**. Además, el TTM a sep-2026 (7.196) ya incluye dos trimestres de GOJO y el 1T27 recuperado. Si se le aplica +13,7%, las ventas del año 1 suben a ~8.180, contra la guía FY27 de ~7.600-7.660 (+~7%) **[I]**.
- **Hay cambios estructurales:**
  - Compra de GOJO/Purell por US$ 2.150 M, financiada con deuda. La deuda neta pasó de ~2,5 mil M a ~5,0 mil M y S&P bajó la calificación.
  - Compra del 20% de P&G en Glad por US$ 476 M.
  - El ERP quedó terminado.
  - Cambio de CEO: entra Fabian Garcia (de Unilever) el 5-ene-2027.
- **Con margen ~15,5% y la base de ventas corregida, el upside de ~21% desaparece. El valor queda probablemente por debajo del precio [I].** Veredicto preliminar: **no comprar con la mediana. Revaluar con un margen de 15-16% y ventas FY27 ≈ 7.630.**

---

## 1. Resultados FY2026 y TTM a sep-2026

| Concepto | FY2025 [H] | FY2026 [H] | TTM 1T27 (oct-25 a sep-26) [I, suma de trimestres H] | 1T27 [H] | 1T26 [H] |
|---|---|---|---|---|---|
| Ventas | 7.104 | 6.720 (−5%) | 7.196 | 1.905 (+33%) | 1.429 |
| Margen bruto | 45,2% | 42,3% | ~41,8% [I] | 40,4% | 41,7% |
| EBIT GAAP (según la compañía) | 1.157 (16,3%) | 913 (13,6%) | 1.043 (14,5%) | 258 (13,5%) | 128 (9,0%) |
| EBIT ajustado | 1.316 (18,5%) | 1.030 (15,3%) | 1.154 (16,0%) | 284 (14,9%) | 160 (11,2%) |
| Utilidad neta atribuible | 810 | 587 | 677 | 170 | 80 |
| EPS diluido / ajustado | 6,52 / 7,72 | 4,81 / 5,53 | — | 1,39 / 1,55 | 0,65 / 0,85 |
| CFO | 981 | 612 | 662 | 143 | 93 |
| Capex | 220 (3,1%) | 207 (3,1%) | 209 (2,9%) | 38 | 36 |
| FCF (CFO − capex) | 761 (10,7%) | 405 (6,0%) | 453 (6,3%) | 105 | 57 |
| FCF ajustado (sin el pago a P&G por Glad) | 761 | 881 (13,1%) | 929 (12,9%) | 105 | 57 |
| D&A | 219 | ~240 [I] | ~257 [I] | 74 | 56 |

- EBIT GAAP trimestral **[H, suplemento 1T27]**:

| Trimestre | Ventas | EBIT | Margen |
|---|---|---|---|
| 1T26 | 1.429 | 128 | 9,0% |
| 2T26 | 1.673 | 239 | 14,3% |
| 3T26 | 1.670 | 279 | 16,7% |
| 4T26 | 1.948 | 267 | 13,7% |
| 1T27 | 1.905 | 258 | 13,5% |

- **El TTM está doblemente distorsionado [I]:**
  - El 4T25 (fuera del TTM) tuvo ventas anticipadas por el ERP (+3,5 pp de ventas FY25, ~US$ 0,90 de EPS). El FY26 absorbió la reducción de inventarios de los clientes (−7,5 pp, ~US$ 0,90 de EPS), concentrada en el 1T26 y el 4T26. El 1T26 ya salió del TTM; el 4T26 sigue dentro con la comparación desfavorable.
  - GOJO consolida desde el 1-abr-2026, así que el TTM tiene solo 6 de 12 meses. Ventas TTM pro forma con GOJO completo ≈ 7.600 **[I]** (GOJO ≈ 15 pp del 1T26 ≈ 215 por trimestre).
- Margen bruto histórico (XBRL) **[H]**: FY16 45,1%; FY17 44,7%; FY18 43,7%; FY19 43,9%; FY20 45,6%; FY21 43,6%; FY22 35,8%; FY23 39,4%; FY24 43,0%; FY25 45,2%; FY26 42,3%.
- S&A sobre ventas **[H]**: 13,6-14,4% en FY16-FY21, 16,0-16,5% en FY23-FY24 (con el ERP), 15,8% en FY25, 15,9% en FY26. Guía FY27: 15,5%.

## 2. Ítems no recurrentes en el TTM (para normalizar el EBIT)

| Ítem | Monto en el TTM (antes de impuestos) | Fuente |
|---|---|---|
| Inversión en capacidades digitales/ERP (2T26 17 + 3T26 10) | 27 | [H] suplemento 1T27. Programa de ~US$ 580 M en FY22-FY26, terminado en el 3T26 |
| Costos de adquisición e integración de GOJO, incluido el step-up de inventario (3T26 7 + 4T26 51 + 1T27 26) | 84 | [H] |
| **Total de ajustes de la compañía** | **111** | EBIT ajustado TTM 1.154 (16,0%) |
| Efecto del ERP: menos ventas en el 4T26 por la comparación con el 4T25 | no se ajusta en GAAP. ~1,5 pp de margen bruto en el 4T26 | [H] comunicado 4T26 |
| Step-up de inventario de GOJO | ~50 pb de margen bruto en el 1T27 y ~150 pb en el 4T26 (incluido arriba) | [H] |
| Ciberataque (ago-2023) | sin efecto en el TTM. Ganancia neta por seguros de 70 en FY25, fuera del TTM | [H] |
| Desinversiones | Better Health VMS vendido en sep-2024 (pérdida de 118 en FY25); Argentina vendida en mar-2024. Ninguna afecta el TTM | [H] 10-K FY26 |
| **Futuro:** costos de GOJO previstos para FY27 | ~46 (US$ 0,29 de EPS) | [H] guía |

- **EBIT TTM normalizado ≈ 1.154 (16,0%)**. Si además se corrige la menor venta del 4T26 por el ERP (~+60-80 de EBIT, estimado), queda en ~16,8-17% **[I]**. **Pero eso no es el margen futuro:**
  - El margen bruto guiado baja a 41,5% por la inflación de insumos: ~US$ 240 M en FY27, ~2,5 veces el promedio histórico **[H secundaria, resumen de analista citado por la prensa, nov-2026]**.
  - La guía FY27 (EPS GAAP 5,41-5,71) implica un EBIT GAAP de ~1.080-1.130 sobre ventas de ~7.630, es decir **14,2-14,8%**, o ~14,8-15,4% ajustado **[I]**. Cálculo: EPS × 122 M de acciones / (1 − 23%) + participaciones minoritarias ~15 + intereses ~210 (52 en el 1T27 × 4).
- La amortización de intangibles va en "other (income) expense" (dentro del EBIT): 12 en el 1T27 contra 5 en el 1T26, por GOJO **[H 10-Q]**. Es recurrente (~50 por año) y no se ajusta.

## 3. M&A y desinversiones

| Operación | Fecha | Efecto | Fuente |
|---|---|---|---|
| **Compra de GOJO Industries (Purell)** | Anunciada el 22-ene-2026, cerrada el 1-abr-2026 | Precio de caja 2.147 (valor anunciado US$ 2,25 mil M, o 1,92 mil M neto de ~330 de beneficios fiscales). GOJO vende ~US$ 800 M, con CAGR de 5% en 3 años y >80% en B2B. 11,9x el EBITDA ajustado (neto de beneficios fiscales; EBITDA ≈ 160, ~20% de margen [I]); 9,1x con sinergias de ≥50 de costos. Neutral para el EPS el primer año, acretivo el segundo | [H] 8-K 22-ene-2026; 10-Q 1T27 |
| Compra del 20% de P&G en Glad (venció el JV) | 2-mar-2026 | Pago en efectivo de 476 (en el CFO del FY26). Clorox queda con el 100% de Glad, conserva las licencias de PI de P&G sin regalías y pierde el apoyo de I+D de P&G. El 10-Q agrega como riesgo "la operación continuada del negocio de Glad" | [H] 10-K FY26, 10-Q 1T27 |
| Venta de Better Health (VMS) | sep-2024 | Pérdida de 118 en FY25. Restó ~3 pp de ventas en la comparación de FY26 | [H] |
| Venta de Argentina | mar-2024 | Pérdida registrada en FY24, fuera de la ventana | [H] 10-K FY26 |

- **Ventas:** GOJO suma ~9,5 pp en FY27 (~US$ 640 M incrementales sobre FY26, que ya tenía 3 meses) **[H guía / I]**. El "health & hygiene" pasa a ser más de la mitad de las ventas **[H]**.
- **Deuda:**
  - Deuda total de 5.158 a sep-2026, contra 2.703 a sep-2025 **[H]**: papeles comerciales por 1.175, notas por 3.982 y vencimientos corrientes por 1.
  - En may-2026 emitió notas por US$ 1.500 M (4,70% a 2031, 4,95% a 2033 y 5,25% a 2036) **[H 8-K 11-may-2026]**.
  - Los intereses pagados pasaron de ~22 a ~52-55 por trimestre **[H]**.
- **Consenso:** el +13,7% del screen coincide con la guía y es casi todo inorgánico o mecánico (9,5 pp de GOJO y >3,5 pp del rebote del ERP) **[I]**.

## 4. Guía FY2027 (jul-2026 a jun-2027) y metas

**Guía del 2-nov-2026, que mantiene la del 3-ago-2026 salvo margen y S&A [H]:**
- Ventas +13-14%: orgánico +3,5-4,5%, que incluye >3,5 pp del rebote del ERP.
- Margen bruto ~41,5% (antes ~42%). Incluye −20 pb por el step-up de GOJO.
- S&A ~15,5% de las ventas (antes ~16%). Incluye 40 pb de costos de GOJO.
- Publicidad ~10% de las ventas (~12% en el negocio retail).
- Tasa impositiva ~23%.
- EPS GAAP 5,41-5,71. EPS ajustado 5,70-6,00, "más cerca del extremo bajo".
- Consumo retail en EE.UU.: plano en el 1S y levemente positivo en el 2S **[H secundaria, llamada del 1T27]**.

**Metas de largo plazo:**
- Crecimiento de ventas de 3-5% (citado en el anuncio de GOJO). GOJO "apoya" la meta **[H 8-K 22-ene-2026]**.
- Sinergias de costos de GOJO: ≥US$ 50 M de run-rate **[H]**.
- No hay meta explícita de margen EBIT en las fuentes revisadas. La estrategia IGNITE apuntaba a expansión del margen EBITDA ajustado **[I, sin cifra verificada en esta revisión]**.

**Cambio de liderazgo [H]:**
- Linda Rendle anunció su salida el 28-may-2026, por razones de salud.
- El 17-jun-2026 se simplificó la estructura: Chris Hyder pasó a COO.
- Fabian Garcia (presidente de Unilever Personal Care, ex-CEO de Revlon, ex-Colgate y P&G) asume como CEO el 5-ene-2027.
- Un CEO nuevo suele revisar la guía y la cartera (por ejemplo, Glad o Kingsford) **[I]**.

## 5. ¿Son representativos el margen y el crecimiento de 10 años?

**Margen EBIT GAAP (XBRL / compañía) [H]:**

| FY16 | FY17 | FY18 | FY19 | FY20 | FY21 | FY22 | FY23 | FY24 | FY25 | FY26 |
|---|---|---|---|---|---|---|---|---|---|---|
| 18,6% | 18,8% | 18,6% | 18,0% | 19,1% | 13,6% | 10,0% | 4,4% | 6,9% | 16,4% | 13,6% |

- La mediana de FY16-FY25 es 17,2% (la del screen). Combina el régimen pre-COVID (18-19%) con años de deterioros, el ciberataque y el ERP (4-14%).
- **Por qué no vuelven los 18-19% [I]:**
  1. **Margen bruto.** FY25 llegó a 45,2%, pero con las ventas anticipadas del ERP: subyacente ~44%. El FY27 guiado es 41,5%, con inflación de insumos excepcional (resina, celulosa y logística; conflicto en Medio Oriente según los factores de riesgo). Normalizado, veo ~43%: los ahorros de costos (récord en el 1T27) compensan parte y GOJO tiene margen bruto parecido o algo menor.
  2. **S&A.** Pasó de ~13,8% pre-COVID a ~15,1% subyacente en la guía FY27 (sin GOJO). Influyen la operación en la nube después del ERP, la inflación salarial y el modelo B2B de GOJO, que tiene más fuerza de ventas. El ERP debería dar eficiencias, pero no hay evidencia todavía.
  3. **Publicidad.** Se mantiene en ~10% (11-12% en retail) para recuperar participación frente a marcas propias y a competidores que promocionan.
  4. **Amortización de GOJO.** ~0,5-0,7 pp.
- Con margen bruto 43% − S&A 15% − publicidad 10% − I+D 1,6% − otros ~0,6% ≈ **15,8%**. FY27 queda en ~14,5% por la inflación.
- **Estimación de margen EBIT GAAP sostenible para 2027-2030: 15,5% (rango 14-17%). FY27 ≈ 14,5%; FY28-FY30 ≈ 15-16%** **[I]**. El escenario alcista (17%) exige margen bruto de 44-45% con sinergias y eficiencias del ERP; el bajista (13-14%), inflación persistente y pérdida de participación.

**Crecimiento de ventas:**
- CAGR FY16-FY26 de 1,5%: de 5.761 a 6.720 **[H/I]**. El orgánico promedio fue de ~2% con el pico del COVID.
- **Estimación [I]:**
  - FY27: +13,5% (guía), a ~7.630.
  - FY28-FY30: **+2,5-3% anual**, con orgánico de la base ~1,5-2% y GOJO creciendo a un dígito medio (~11% de las ventas).
  - CAGR 2027-2030 sobre la base de FY26: ~5,5% por la compra. Sobre la base pro forma: ~2,5-3%.
  - La meta de la compañía (3-5%) me parece optimista, dados el consumo plano y la presión de las marcas propias.

## 6. Posición competitiva

- **Fortalezas [H]:**
  - Más del 80% de las ventas proviene de marcas n.º 1 o n.º 2 en su categoría: Clorox, Pine-Sol, Glad, Kingsford, Fresh Step, Hidden Valley, Brita, Burt's Bees y Purell.
  - Purell es n.º 1 en sanitizante de manos, tanto en B2B como en retail. GOJO tiene ~20 millones de dispensadores instalados que generan demanda recurrente.
- **Participación de mercado [H secundaria, llamada del 1T27]:** Home Care ganó >0,5 pp y Hidden Valley ~2 pp. Cat litter sigue débil.
- **Marcas propias y canales [H 10-K, factores de riesgo]:**
  - Los clientes grandes (Walmart y otros) empujan marcas propias y piden precio.
  - Crecen los hard discounters, el e-commerce y los marketplaces con IA.
  - Las categorías de Clorox son de baja diferenciación técnica (bolsas, carbón, aderezos) y vulnerables cuando el consumidor busca precio.
  - En el 1T27, precio/mix aportó +2 pp y volumen +31 pp, casi todo por el rebote. El poder de precio está limitado en un contexto de consumo plano **[I]**.
- **Glad independiente:** sin el apoyo de I+D de P&G. Es un negocio commodity, con margen bajo y sensible a la resina. Candidato a desinversión **[I]**.
- **Ventaja competitiva [I]:** marcas fuertes con escala en distribución, pero con una duración de ventaja menor que en la década pasada. El ciberataque de 2023 y el ERP costaron participación y relación con los retailers. Con GOJO, el negocio se mueve hacia B2B, más recurrente y de mejor crecimiento.

## 7. Deuda, dividendos y recompras

| Concepto | Valor | Fuente |
|---|---|---|
| Deuda total (sep-2026) | 5.158 (CP y préstamos 1.175 + largo plazo 3.982 + corriente 1) | [H] 10-Q 1T27 |
| Caja | 184 | [H] |
| **Deuda neta** | **~4.974** | [I] |
| EBITDA ajustado TTM | ~1.410 (EBIT ajustado 1.154 + D&A ~257) | [I] |
| **Deuda neta / EBITDA** | **~3,5x** (pro forma con 12 meses de GOJO, ~3,3x) | [I] |
| Covenant | EBITDA/intereses ≥ 4,0x | [H] 10-Q |
| Calificación | S&P bajó la calificación de largo plazo (nivel no verificado en esta revisión) | [H] 10-Q, factores de riesgo |
| Patrimonio neto de Clorox | −39 (sep-2026) | [H] |
| Dividendos | 602 pagados en FY26. +1% en jul-2026. 151 en el 1T27 (≈ US$ 1,24 por trimestre; rendimiento ~4,5% al precio de 111 [I]) | [H] 10-K, XBRL |
| Payout | ~85% del EPS ajustado FY27 [I] | |
| Recompras | 332 en FY25; 256 en 9M26; **0 en el 1T27**. Prioridad declarada: bajar deuda después de GOJO y Glad | [H] XBRL, 10-K |

- **[I]** La subida del dividendo de solo 1% y la pausa en las recompras indican poco margen financiero. El dividendo no corre riesgo inmediato (FCF ajustado ~900 contra dividendos ~605), pero el desapalancamiento absorbe el resto del FCF por 2-3 años.

## 8. Value triggers y qué vigilar

| Trigger | Dirección | Comentario |
|---|---|---|
| Ventas: volumen orgánico después del rebote del ERP (FY28 en adelante) | Clave | Si el orgánico queda en ≤1%, el CAGR implícito del screen no se sostiene |
| Ventas: participación frente a marcas propias (cat litter, bolsas) | Riesgo | Datos de Circana/Nielsen por trimestre |
| Costos: margen bruto (inflación de insumos de ~240 en FY27) | Riesgo de corto plazo | Mirar resina, celulosa y flete. Cada 100 pb de margen bruto ≈ US$ 76 M de EBIT |
| Costos: ahorros y eficiencias del ERP | Alcista | Comprobar si el S&A baja de 15% |
| Sinergias de GOJO (≥50) y crecimiento de Purell en retail | Alcista | Acretivo al EPS desde FY28 |
| Inversión: capex ~3% de las ventas y capital de trabajo después del ERP | Neutro | |
| CEO nuevo (ene-2027): reset de guía, venta de activos (Glad, Kingsford) | Incierto | El primer "investor day" del nuevo CEO es un evento clave |
| Apalancamiento ~3,5x y calificación | Riesgo | Sin recompras hasta bajar de ~2,5x [I] |
| Deterioro de Burt's Bees o de los intangibles de GOJO | Riesgo contable | Burt's Bees figura como riesgo de deterioro en el 10-Q |

**Para el modelo [I]:**
- Ventas año 1 (FY27) = 7.630, no TTM × 1,137.
- Margen 14,5% en FY27, con convergencia a 15,5% (modelo RAMP, rango 14-17%).
- Crecimiento de 2,5-3% en FY28-FY30.
- La tasa de inversión del screen (0,21) parece razonable para la base orgánica, pero no captura los 2,6 mil M invertidos en GOJO y Glad. El ROIC incremental de esa compra es bajo: NOPAT de GOJO ~110-130 con sinergias, sobre 2,15 mil M (~5-6%).

## 9. Fuentes

- Comunicado 1T FY27 (8-K, 2-nov-2026), ex. 99.1 y 99.2: https://www.sec.gov/Archives/edgar/data/21076/000002107626000044/ex991-pressreleasedatednov.htm y .../ex992-supplementalinformat.htm
- Comunicado 4T y FY26 (8-K, 3-ago-2026), ex. 99.1 y 99.2: https://www.sec.gov/Archives/edgar/data/21076/000002107626000028/ex991-pressreleasedatedaug.htm y .../ex992-supplementalinformat.htm
- 10-K FY26 (presentado el 7-ago-2026): https://www.sec.gov/Archives/edgar/data/21076/000002107626000034/clx-20260630.htm
- 10-Q 1T FY27 (2-nov-2026): https://www.sec.gov/Archives/edgar/data/21076/000002107626000046/clx-20260930.htm
- Anuncio de la compra de GOJO (8-K, 22-ene-2026): https://www.sec.gov/Archives/edgar/data/21076/000120677426000048/clx4585201-ex991.htm
- Créditos puente para GOJO (8-K, 10-mar-2026): https://www.sec.gov/Archives/edgar/data/21076/000120677426000133/clx4605211-8k.htm
- Emisión de notas por US$ 1,5 mil M (8-K, 11-may-2026): https://www.sec.gov/Archives/edgar/data/21076/000119312526216807/clx-20260506.htm
- Búsqueda de CEO (8-K, 28-may-2026): https://www.sec.gov/Archives/edgar/data/21076/000120677426000296/clx4644261-ex991.htm
- Estructura simplificada (8-K, 17-jun-2026): https://www.sec.gov/Archives/edgar/data/21076/000120677426000333/clx4653041-ex991.htm
- Nombramiento de Fabian Garcia (8-K, 29-oct-2026): https://www.sec.gov/Archives/edgar/data/21076/000120677426000586/clx4708451-ex991.htm
- XBRL companyfacts (CIK 0000021076): márgenes históricos FY14-FY25, dividendos, recompras y D&A. Caché local en data/sec y descarga del 30-nov-2026. La caché local no tiene los valores anuales FY26.
- Secundarias (llamada del 1T27; participación, consumo e inflación de ~240): https://zacks.com/stock/news/3021835/clx-q1-earnings-call-highlights-inflation-and-margin-pressures ; https://www.marketbeat.com/instant-alerts/transcript-clorox-q1-earnings-call-highlights-2026-11-02/ (nov-2026; no verificadas contra la transcripción).
