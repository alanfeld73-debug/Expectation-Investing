# DaVita (DVA): verificación de la historia vs. el screen

Fecha: 30-nov-2026. Convención: **[H]** = hecho con fuente y fecha; **[I]** = inferencia propia.
Montos en US$ millones salvo indicación.

Fila del screen (q1_sistematico.csv): precio 164,49; mcap 10,35 mil M; modelo FCF; margen EBIT TTM 15,2%,
mediana 10 años 14,8% (p25 13,6%, p75 16,1%); consenso de ventas +4,1%; valor base 302; upside esperado 88%.

## Conclusión
La mediana de margen sirve de guía. El margen consolidado de 15% es estable y está en línea con la guía 2026.
Lo que cambió no es el margen sino **a quién le pertenece** y **cuánta deuda hay delante**:
1. Alrededor de US$ 300 M al año de utilidad operativa son de socios minoritarios (joint ventures con
   nefrólogos). El screen no descuenta ese interés minoritario (NCI): `expectations_screen.py` usa
   EV = mcap + deuda neta, sin NCI. El margen atribuible al accionista ronda el 13%, no el 15% [I].
2. La deuda neta es de US$ 10,3 mil M, el patrimonio contable es negativo y las recompras achicaron la
   base de acciones un 17% en un año. El equity es una opción apalancada sobre un negocio de volumen plano.
3. El volumen dejó de caer (+0,4% normalizado en 3T26), pero el crecimiento de ventas depende de precio y
   mezcla comercial, que está bajo presión por los subsidios del ACA.

## 1. Cifras FY2025 y TTM a sep-2026
| Concepto | FY2025 | TTM sep-26 | Fuente |
|---|---|---|---|
| Ventas | 13.643 | 14.168 | [H] XBRL 10-K 11-feb-26 y 10-Q 29-oct-26 (TTM = FY25 − 9M25 + 9M26) |
| EBIT GAAP (operating income) | 2.044 (15,0%) | 2.121 (15,0%) | [H] ídem |
| EBIT ajustado (compañía) | 2.094 (15,3%) | 2.208 (15,6%) | [H] comunicados 4T25 (2-feb-26) y 3T26 (29-oct-26) |
| Utilidad neta atribuible a DVA | 747 (722 de operaciones continuas) | 920 | [H] XBRL; comunicado 4T25 |
| Utilidad atribuible a minoritarios | 332 | 299 (≈333 sin el crédito por deterioro) | [H] XBRL `NetIncomeLossAttributableToNoncontrollingInterest` |
| FCF según la compañía (OCF − distribuciones a minoritarios − capex) | 1.024 | 980 | [H] comunicados 4T25 y 3T26 |
| OCF − capex (simple) | 1.311 | 1.293 | [H] XBRL (OCF 1.886/1.870; capex 576/577) |

Nota de datos [H]: en companyfacts, la DEF 14A (22-abr-26) etiqueta como `NetIncomeLoss` la utilidad
**incluidos minoritarios** (1.078,7 en 2025 y 1.250,7 en 2024). `fundamentals.py` filtra por 10-K/10-Q,
así que el pipeline no está afectado, pero conviene saberlo si alguien lee el JSON a mano.

## 2. Ítems no recurrentes en el TTM
- 3T26: deterioro de goodwill y otros activos en China por 62 en el EBIT. Neto de minoritarios (−34) e
  impuesto (−1), impacto de 27 en la utilidad neta [H] (comunicado 3T26).
- 4T25: ajustes de EBIT por 25 (586 ajustado vs. 561 GAAP), principalmente costos del incidente de
  ciberseguridad de 2025 [H] (comunicado 4T25). Mozarc: deterioro y reestructuración por 20,5 menos una
  ganancia de 12,6 por contraprestación contingente, ambos en "otros" (debajo del EBIT) [H]. Utilidad de
  operaciones discontinuadas por ≈25 en 4T25 (747 vs. 722) [H].
- EBIT TTM normalizado ≈ 2.121 + 62 + 25 ≈ 2.208 (15,6%), igual al ajustado de la compañía [I].
- Para el modelo: restar la parte de minoritarios. El NCI normal es ≈ 330/año, sin impuesto a nivel
  DVA (entidades pass-through) [H para el monto, I para el tratamiento].

## 3. Guía y metas
- Guía 2026 vigente (29-oct-26) [H]: EBIT ajustado 2.175-2.250 (antes 2.150-2.250; guía inicial de feb-26:
  2.085-2.235). BPA ajustado 14,30-15,20. FCF 1.000-1.250.
- 2027: todavía no hay guía formal; se espera con los resultados del 4T26 (feb-27) [H por omisión en el
  comunicado 3T26].
- Metas de largo plazo [H, fuente secundaria: resúmenes de llamadas]: crecimiento del EBIT ajustado de
  3-7% anual y del BPA ajustado de 8-14% anual. El BPA crece por recompras.
- Arancel Medicare 2027 (ESRD PPS, regla final CMS-1846-F del 28-oct-26) [H]: tarifa base de US$ 297,52
  (+15,81 vs. 281,71). De ese aumento, 12,85 corresponden a incorporar los quelantes de fósforo a la tarifa
  base (la tarifa sube, pero el costo también). CMS estima un aumento total de pagos de ≈2,7%, por encima
  del 1,1% de la regla propuesta.

## 4. Cambios estructurales
- **Volumen de pacientes** [H]: los tratamientos normalizados no adquiridos cayeron 0,6% en 4T25 y en
  2025 (−0,9% por día normalizado). Subieron 0,4% en 3T26 (YoY) y 0,3% en 2T26. En 3T26 hubo 92.780
  tratamientos por día, +1,2% interanual. Según la gerencia, la mejora viene de menor mortalidad y de
  pacientes transferidos por cierres de clínicas de Fresenius (llamada 1T26; fuente secundaria).
- **GLP-1** [H, secundaria]: la gerencia (Rodríguez, 2-feb-26) dice que los GLP-1 pueden reducir la
  mortalidad de pacientes en diálisis ("20% o más"). En la conferencia de BofA (may-26) se dijo que el
  efecto de frenar la progresión de la enfermedad renal y el de bajar la mortalidad "más o menos se
  compensan". Mi lectura [I]: en el horizonte de 3-5 años, el efecto neto sobre el número de pacientes
  es ≈0. El riesgo de menos ingresos nuevos aparece más allá de 2030. Hay un efecto chico en la mezcla
  comercial (≈3 pb/año, secundaria).
- **Reembolsos y mezcla comercial** [H 10-K y 10-Q]: los pagadores comerciales no hospitalarios son ≈26%
  de los ingresos por pacientes de diálisis en EE.UU. y ≈11% de los pacientes, y generan "casi toda" la
  ganancia. Que los créditos fiscales ampliados del ACA hayan vencido a fines de 2025 ya afecta la mezcla
  comercial y el ingreso por tratamiento (10-Q 3T26). Impacto estimado por la compañía [H secundaria]:
  ≈40 en 2026, ≈70 en 2027 y ≈10 en 2028 (≈120 acumulado). El ingreso por tratamiento cayó a 415,25 en
  3T26 desde 422,60 en 4T25. El costo de atención por tratamiento subió 3,0% en lo que va del año.
- **Apalancamiento y recompras con patrimonio negativo** [H]: el patrimonio de DVA fue −591 a sep-26
  (+121 a dic-24). La deuda total es de 10.832 y la neta de 10.337. El apalancamiento según el contrato de
  crédito es de 3,38x (máximo permitido 5,0x). La tasa promedio es 5,54%. Las recompras fueron de 1.308 en
  2025 más 485 a Berkshire, y de 863 en 9M26. Las acciones en circulación bajaron de 75,9 M (diluidas
  promedio 2025) a ≈62,9 M (27-oct-26). Por acuerdo, DVA recompra acciones a Berkshire para que su
  participación no pase del 45%. La deuda nueva de 2025 financió parte de las recompras (bonos 6,75% 2033,
  TLA-2 de 2.000) [H].
- **Margen sostenible (mi estimación)** [I]: EBIT GAAP consolidado de 14,5-15,5% (base 15%), consistente
  con la mediana de 10 años de 14,8%. El margen atribuible al accionista (neto de los ≈2,2 pp de
  minoritarios) es ≈12,8-13%. No veo motivos para un margen mayor: los costos laborales y de insumos
  crecen ≈3% anual y la tarifa Medicare ≈2-3%. La palanca de mejora es el volumen.

## 5. Posición competitiva
- Duopolio con Fresenius Medical Care [H 10-K: Fresenius es "nuestro mayor competidor", integrado con
  equipos e insumos]. DVA tiene 2.671 centros en EE.UU. y 598 en 14 países (≈298.100 pacientes) [H 3T26].
- La escala da ventaja de costos y de negociación con pagadores comerciales, pero el precio lo fija
  Medicare (≈90% de los pacientes son gubernamentales o Medicare Advantage) [I sobre el 10-K]. Es una
  ventaja de escala defendible con crecimiento bajo. Cuidados integrados (IKC): 80.800 pacientes en
  contratos con riesgo, ≈6,4 mil M de gasto médico [H]; todavía con margen cercano a cero.

## 6. Deuda neta, recompras, dividendo
- Deuda neta 10.337 [H 3T26]. Más arrendamientos operativos de ≈2.601 (425 corrientes + 2.176 no
  corrientes a dic-25; la porción corriente era 438 a sep-26) [H]. Más NCI redimibles con put a valor libro de 1.532 (dic-25) [H].
- Recompras de 863 en 9M26 más 87 hasta el 27-oct-26 a ≈US$ 180 [H]. No paga dividendo [H].
- Para el screen [I]: restar el NCI a valor de mercado (≈10-12x la utilidad de minoritarios ≈ 3.300-4.000
  ≈ US$ 50-60 por acción) o calcular el NOPAT neto de minoritarios. Con eso, el upside de 88% baja de
  forma sustancial.

## 7. Value triggers y qué vigilar
- Ventas: tratamientos por día normalizados (gatillo: >+1% sostenido) y mezcla comercial / ingreso por
  tratamiento (ACA: 70 de impacto en 2027). Arancel ESRD 2028 (propuesta en jun-27).
- Costos: costo de atención por tratamiento vs. ingreso por tratamiento (brecha de ≈+1-2 pp en contra
  en 2026). Gastos generales y de TI.
- Inversión: capex de mantenimiento ≈420/año, debajo de la depreciación (≈700) [H].
- Riesgos: legislación sobre asistencia caritativa de primas (AKF), ventas de Berkshire, refinanciación
  con tasas altas, competidores nuevos o tecnologías de diálisis domiciliaria, y que la mortalidad vuelva
  a subir.
- Guía 2027 (feb-27): el consenso implica +4% de ventas. El EBIT ajustado tendría que crecer 3-7% para
  validar la historia.

## 8. Fuentes
- Comunicado 3T26 (8-K, 29-oct-26): https://www.sec.gov/Archives/edgar/data/927066/000092706626000132/dva93026ex991.htm
- 10-Q 3T26 (29-oct-26): https://www.sec.gov/Archives/edgar/data/927066/000092706626000134/dva-20260930.htm
- Comunicado 4T25 (8-K, 2-feb-26): https://www.sec.gov/Archives/edgar/data/927066/000092706626000004/dva-123125ex991.htm
- 10-K 2025 (11-feb-26): https://www.sec.gov/Archives/edgar/data/927066/000092706626000012/dva-20251231.htm
- XBRL companyfacts CIK 0000927066 (descargado 26-nov-26): data/sec/companyfacts_0000927066.json
- CMS, regla final ESRD PPS 2027 (28-oct-26): https://www.cms.gov/newsroom/fact-sheets/calendar-year-cy-2027-end-stage-renal-disease-esrd-prospective-payment-system-final-rule-cms-1846-f
- Healthcare Finance News (oct-26): https://www.healthcarefinancenews.com/news/cms-more-doubles-dialysis-payment-increase-2027
- Transcripción de la llamada 4T25 (2-feb-26, GLP-1, ACA): https://www.aol.com/articles/davita-dva-q4-2025-earnings-132343504.html
- Resumen de la llamada 4T25 (Barchart): https://www.barchart.com/story/news/2466/dva-q4-deep-dive-clinical-initiatives-and-integrated-care-drive-outlook-amid-margin-compression
- Resumen 1T26: https://finance.yahoo.com/sectors/healthcare/articles/davita-q1-earnings-call-highlights-101207327.html
- Conferencia BofA 2026 (Quartr): https://quartr.com/events/davita-inc-dva-bank-of-america-global-healthcare-conference-2026_33rmesm0
- Resumen 3T26 (Quartr): https://quartr.com/events/davita-inc-dva-q3-2026_33rmeIlY
- Barclays (Berkshire 45%, metas de largo plazo): https://ng.investing.com/news/transcripts/davita-at-barclays-healthcare-conference-strategic-insights-amid-challenges-93CH-1808573
- Llamada 3T25 (perfil de impacto del ACA 40/70/10): https://www.fool.com/earnings/call-transcripts/2025/10/30/davita-dva-q3-2025-earnings-call-transcript
