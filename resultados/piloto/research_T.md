# AT&T (T) — Brief para escenarios de Expectations Investing

Fecha: 30-nov-2026. Precio de referencia: USD 23,21; capitalización USD 156,4 mil M (caché TradingView `data/tv_sp500_2026-11-30.json`).

**Cómo leer este brief**
- **[H]** = hecho, con fuente y fecha. **[I]** = inferencia o cálculo mío.
- Números contables (ventas, EBIT, utilidad, flujos, deuda): XBRL de los 10-K/10-Q de AT&T (CIK 0000732717), leído del caché local `data/sec/companyfacts_0000732717.json` (data.sec.gov; el 10-Q del 3T26 fue presentado el 21-oct-2026). Están en millones de USD salvo aclaración.
- Métricas no GAAP (EBITDA ajustado, EBIT ajustado, FCF, capex), guía y datos operativos: comunicados de resultados de AT&T. Los leí a través de resultados de búsqueda, porque en esta sesión no se pudo abrir about.att.com, finviz.com ni sec.gov directamente (bloqueo de red). Cuando el dato viene solo de prensa secundaria, lo marco **(secundaria)**.
- Para abrir los comunicados directamente, hay que habilitar about.att.com y sec.gov en la configuración de red de la sesión.

---

## 1. Resultados recientes

### 1.1 Estado de resultados GAAP (XBRL, 10-K 2025 y 10-Q 2026)

| Período | Ventas | EBIT GAAP | Margen EBIT | Utilidad neta atribuible | Margen neto |
|---|---|---|---|---|---|
| FY2024 | 122.336 | 19.049 | 15,6% | 10.948 | 8,9% |
| **FY2025** | **125.648** | **24.162** | **19,2%** | **21.953** | 17,5% (incluye ganancia DirecTV) |
| 4T25 | 33.466 | 5.788 | 17,3% | 3.788 | 11,3% |
| 1T26 | 31.506 | 6.658 | 21,1% | 3.829 | 12,2% |
| 2T26 | 31.558 | 7.038 | 22,3% | 4.627 | 14,7% |
| 3T26 | 32.322 | 4.095 | 12,7% | 891 | 2,8% |
| **TTM a sep-26** [I, suma de trimestres] | **128.852** | **23.579** | **18,3%** | **13.135** | 10,2% |

Notas:
- [H] Los datos del 4T25 salen de restar los 9 meses al año completo (10-K y 10-Q del 3T25). La utilidad neta incluyendo minoritarios fue de 23.386 en FY2025.
- [H] La utilidad del 3T26 cae por un deterioro no monetario de **USD 2,6 mil M** sobre el negocio móvil de México, clasificado como mantenido para la venta, más cargos por desvinculación de personal (comunicado 3T26, 21-oct-2026).
- [H] Depreciación y amortización: 20.886 en FY2025 y **20.038 en el TTM** [I]. Gasto por intereses: 6.804 en FY2025 y 7.466 en el TTM [I]. Sube por la deuda tomada para EchoStar y Lumen.
- [H] Otros ingresos no operativos: 7.754 en FY2025 (incluye la ganancia de DirecTV) y 2.158 en el TTM [I]. Lo que queda en el TTM son sobre todo créditos de planes de pensión.
- [I] Tasa impositiva efectiva: 13,4% en FY2025 (3.621 / 27.007, deprimida por la ganancia de DirecTV) y **19,0% en el TTM** (3.462 / 18.181).

### 1.2 Métricas ajustadas de la compañía [H, comunicados de resultados]

| Período | EBIT ajustado | EBITDA ajustado | FCF | Capex (inversión de capital) |
|---|---|---|---|---|
| FY2025 | 25,5 mil M | n/d (año) | **16,6 mil M** (2024: 15,3) | capex 20,8; inversión de capital 22,0 |
| 4T25 | 6,1 | 11,2 | 4,18 | capex 6,8; inversión 7,1 |
| 1T26 | 6,9 | 11,8 | 2,5 | — |
| 2T26 | 7,5 | ≈12,3 (margen 39,1%, +5,2%) | 4,7 | — |
| 3T26 | 7,6 | 12,5 (+5,4%) | 5,0 | capex 5,1; inversión 5,6 |
| **TTM** [I] | **≈28,1** | **≈47,8** | **≈16,4** | capex YTD-26 (XBRL): 15.638 |

- [H] El EPS ajustado fue de USD 2,12 en FY2025, contra un EPS GAAP diluido de USD 3,04, de los cuales USD 0,80 corresponden a DirecTV. En el 3T26, el EPS ajustado fue USD 0,65 y el EPS de operaciones continuas USD 0,13.
- [H] Flujo operativo: 40.284 en FY2025 y 28.915 en 9M26 (operaciones continuas, XBRL).
- [I] En el TTM, el EBIT GAAP es unos USD 4,5 mil M menor que el ajustado (23,6 contra 28,1). TradingView reporta un EBIT TTM de 27.930, cercano al ajustado y no al GAAP. Hay que conciliar este dato antes de usarlo en el screen.

### 1.3 Guía de la compañía (2026-2028)

[H] El marco multianual se dio con los resultados del 4T25 (28-ene-2026), se reiteró en marzo y mayo de 2026 y se actualizó con el 3T26 (21-oct-2026):

| Métrica | Guía |
|---|---|
| Ventas de servicio de Advanced Connectivity | Crecimiento de un dígito medio por año; 2026: 5%+, de los cuales ~100 pb vienen de Lumen |
| EBITDA de Advanced Connectivity | Crecimiento de un dígito medio a alto por año; 2026: 6%+ |
| Ventas de servicio de Legacy | Caída de más de 20% en 2026; inmateriales hacia fines de 2029; EBITDA del segmento negativo después de 2027 |
| EBITDA ajustado consolidado | +3% a 4% en 2026, mejorando a 5% o más en 2028 |
| FCF | 18+ mil M en 2026, 19+ mil M en 2027 y **21+ mil M en 2028** (sin cambios en el 3T26) |
| Inversión de capital | 23 a 24 mil M en 2026. **Bajada en el 3T26 a 22-23 mil M por año en 2027-2028** (antes 23-24), por eficiencias de construcción y por dejar de invertir USD 300-400 M en México **(secundaria)** |
| EPS ajustado | 2026: guía original USD 2,25-2,35, **subida a ~USD 2,40** en el 3T26; CAGR de dos dígitos a 3 años hasta 2028 |
| Apalancamiento (deuda neta / EBITDA ajustado) | Volver a ~2,5x **durante 2029** (3T26). En el 2T26 se decía "~3 años después del cierre de EchoStar" |
| Retorno al accionista | USD 45+ mil M entre dividendos y recompras en 2026-2028. Dividendo de USD 1,11 por año sin cambios. Terminar la autorización de recompra vigente de 10 mil M antes de fines de 2026 y empezar otra de 10 mil M ya aprobada. Una fuente secundaria cita "USD 24+ mil M de recompras, ~10 mil M en 2026" |

- [H] No encontré un investor day posterior al de diciembre de 2024. El marco vigente es el de enero de 2026, con los ajustes del 3T26.
- [H] Jennifer Biry, CFO adjunta, reemplaza a Pascal Desroches como CFO después de año nuevo. El 3T26 fue la última conferencia de Desroches **(secundaria: transcripción de MarketBeat)**.

---

## 2. Ítems no recurrentes (para normalizar el EBIT)

| Período | Ítem | Monto | Dónde impacta | Fuente |
|---|---|---|---|---|
| FY2025 | "Certain significant items" (sobre todo indemnizaciones por reestructuración) | **1.351** | EBIT (GAAP 24,2 contra ajustado 25,5) | [H] MD&A del 10-K 2025, vía búsqueda |
| FY2025 | Ganancia por la venta de la participación en DirecTV | **≈5.600** (5,5 mil M informados en el 3T25) | Debajo del EBIT (otros ingresos); USD 0,80 por acción | [H] Comunicado 4T25 y MD&A |
| FY2025 | Deterioros de un negocio mantenido para la venta y de la inversión en SKY México (método de participación) | Monto no encontrado | Parte no operativa (participación) | [H] MD&A 10-K 2025 |
| FY2025 | Resultado por participación (DirecTV hasta su venta) | 1.895 | Debajo del EBIT; desaparece en 2026 (TTM 2026 ≈ -80) | [H] XBRL |
| 4T25 | Ajustes al EBIT (GAAP 5,8 contra ajustado 6,1) | ≈300 [I] | EBIT | [H] Comunicado 4T25; detalle no encontrado |
| 1T26 | Ajustes al EBIT (6,7 contra 6,9) | ≈240 [I] | EBIT | [H] Comunicado 1T26 |
| 2T26 | Baja de activos por la repriorización de la estrategia de espectro, más gastos de transacción y legales (GAAP 7,0 contra ajustado 7,5) | ≈460 [I] | EBIT | [H] Comunicado 2T26; monto por línea no encontrado |
| 3T26 | **Deterioro de México (mantenido para la venta)** | **2.600** | EBIT | [H] Comunicado 3T26 |
| 3T26 | Indemnizaciones por desvinculación de personal y otros (GAAP 4,1 contra ajustado 7,6, menos México) | ≈900 [I] | EBIT | [H] Comunicado 3T26. Una fuente secundaria reparte el ajuste de EPS en USD 0,41 de México y USD 0,09 de separaciones |
| 3T26 | Costos de integración de adquisiciones | 44 | EBIT | [H] XBRL `BusinessCombinationIntegrationRelatedCosts` |
| 2026 | Compra de la fibra de Lumen (Mass Markets): USD 5,75 mil M en efectivo, cerrada el 2-feb-2026. Más de 1 M de suscriptores y más de 4 M de locaciones | Inversión, no gasto | Suma ventas de fibra en 2026 (~100 pb del crecimiento de servicio de AC); la compañía estimó ~USD 0,05 de dilución de EPS en 2026 entre integración e intereses | [H] Comunicados 2-feb-2026 y 4T25 |
| 2026 | Espectro de EchoStar (~30 MHz en 3,45 GHz y 20 MHz en 600 MHz): ~USD 23 mil M, cerrado el 28-jul-2026 | Inversión (licencias) | Deuda: el apalancamiento pasa de 2,68x a 3,13x | [H] Comunicado 28-jul-2026 y 3T26 |

- [H] XBRL 9M26: pagos por adquisiciones de negocios netos de USD 25.677 M (Lumen más EchoStar). Licencias de vida indefinida por USD 149.357 M al 30-sep-2026.

[I] Normalización sugerida:
- **EBIT TTM normalizado ≈ USD 28,0-28,1 mil M**, con margen de ~21,8%, sumando los ~4,5 mil M de ajustes.
- Si se toman como recurrentes las indemnizaciones (AT&T las registra todos los años: 1,35 mil M en 2025 y ~0,9 mil M en el 3T26), un criterio más conservador es sumar solo el deterioro de México (2,6 mil M) y la baja del 2T26: **EBIT ≈ USD 26,6-27,0 mil M** (margen ~20,8%).
- Recomiendo usar este rango conservador como base, porque la convención de usar EBIT GAAP penaliza los cargos que se repiten.
- México sigue consolidado en las ventas del TTM, con ~USD 4,65 mil M de ventas en 2025 según Reuters **(secundaria)**. Al cerrar la venta en el 1T27, las ventas consolidadas caen esa cantidad. Su margen es bajo, así que el efecto sobre el EBIT es menor (no cuantificado).

---

## 3. Segmentos

[H] Desde el 1T26, AT&T reporta tres segmentos: **Advanced Connectivity** (móvil, fibra, Internet Air y servicios de empresa en tecnología nueva), **Legacy** (cobre y servicios de empresa tradicionales) y Latinoamérica/México. Los datos de 2025 con la estructura vieja (Mobility, Business Wireline, Consumer Wireline) no son directamente comparables.

**Advanced Connectivity** (~90% de las ventas y ~95% del EBITDA ajustado en la reexpresión) [H]:
- 3T26: ventas +7,2%, ventas de servicio +6,1%, EBIT 7,6 mil M (+18,9%) y EBITDA 12,3 mil M (+7,3%).
- Ventas de servicio móvil del 3T26: 17.764 M (+5,0% contra 16.926).
- 1T26: EBITDA del segmento ≈11,6 mil M **(secundaria, Quartr)**.

**Móvil** [H]:

| | 1T26 | 2T26 | 3T26 |
|---|---|---|---|
| Altas netas postpago de teléfonos | 294k | 432k | 379k (3T25: 405k; consenso ~387k) |
| Churn postpago de teléfonos | — | 0,86% (contra 0,87%) | 0,92% |

- 3T26: ARPU postpago de teléfonos de USD 58,90 **(secundaria, The Desk)**; no encontré la variación interanual.
- Con la estructura vieja: Mobility tuvo un EBIT de 7,1 mil M en el 3T25, y en el 4T25 ventas de 24,35 mil M (+5,3%) y margen operativo de 26,3% **(secundaria)**.

**Fibra e Internet Air** [H]:
- Ventas de fibra 2025: 8,6 mil M (+17%). 4T25: 2,2 mil M (+13,6%).
- Altas netas de internet:

| | Total | Fibra | Fixed wireless (Internet Air) |
|---|---|---|---|
| 1T26 | 584k | 292k | 292k |
| 2T26 | 646k | — | — |
| 3T26 (récord) | 769k | 442k | 327k |

- Para el 3T26, MarketBeat cita 416k de fibra y 280k de Internet Air (las fuentes no coinciden). Prevalece el comunicado.
- ARPU de fibra del 3T26: **-4% interanual**, por promociones de entrada, descuentos de convergencia y los clientes de Lumen. Se espera una caída similar en el 4T26 (CFO en la conferencia del 3T26, **secundaria**).

**Legacy** [H]:

| | Ventas | Variación interanual |
|---|---|---|
| 1T26 | 1.768 | -25,3% (contra 2.368) |
| 2T26 | 1.632 | -25,9% (contra 2.202) |
| 3T26 | monto no encontrado | -24,5% |

- La compañía espera EBITDA negativo después de 2027 hasta eliminar los costos directos del cobre, y apagar la mayor parte del cobre hacia fines de 2029.
- Business Wireline (estructura vieja) cayó 7,5% en el 4T25 y tuvo un EBIT de -354 M en el 3T25.

**Latinoamérica (México)** [H]:
- Venta acordada en oct-2026 por USD 2 mil M en efectivo a un vehículo de Grupo Televisa y Fintech Holdings, 50% cada uno; cierre esperado en el 1T27.
- ~24,7 M de suscriptores y ventas 2025 de MXN 85,4 mil M **(secundaria, Reuters)**.

---

## 4. Posición competitiva

**Móvil** [H, resultados del 3T26 de cada compañía]:
- **Verizon:** 406k altas netas postpago de teléfonos (su mejor 3T en 5 años; 44k en el 3T25), churn de 0,94% y guía 2026 subida a 1,1-1,2 M de altas.
- **T-Mobile:** dejó de reportar altas de teléfonos. Tuvo 274k altas netas de cuentas postpago y churn de cuentas de 1,09% (0,97% un año antes), y espera más churn en el 4T. Subió su guía de EBITDA core a USD 37,35-37,45 mil M y su capex ronda los 10 mil M.
- **Cable:** Charter sumó 508k líneas móviles (13,5 M en total) y Comcast 368k (por debajo de lo esperado).
- [I] El mercado de altas postpago está más disputado en 2026: Verizon recuperó fuerza, y AT&T tiene el churn más bajo de los tres, aunque subió de 0,86% en el 2T a 0,92% en el 3T. Hay que vigilar la intensidad promocional (subsidios del iPhone 18 Pro mencionados por la prensa).

**Banda ancha** [H]:
- **Charter:** perdió 233k clientes de internet pro forma (legacy Charter más Cox) en el 3T26, contra 171k un año antes. Sus ventas cayeron 1,5%.
- **Comcast:** perdió 144k (91k un año antes). Culpa a la fibra con precios agresivos (gigabit a USD 30-40) y al FWA; los analistas señalan a AT&T como fuente principal de esa presión.
- **Verizon:** 314k altas de banda ancha (159k FWA, que caen 39%, y 155k fibra).
- **T-Mobile:** objetivos de 15 M de clientes de banda ancha 5G y 3-4 M de fibra en 2030.

**Despliegue de fibra** [H]:
- Más de 37 M de locaciones en el 1T26 (más de 4 M de Lumen) y más de 39 M en el 3T26.
- Objetivo: más de 40 M a fines de 2026 y **más de 60 M a fines de 2030**.
- Penetración: la economía de los proyectos supone 40% terminal; Stankey ve 50% alcanzable con convergencia (conferencia del 3T26, **secundaria**). No encontré la penetración actual reportada.
- JV mayorista: Gigapower y Forged Fiber 37 (que tiene la fibra de Lumen) se combinan con GIP (BlackRock) y CPP Investments. AT&T queda con 50% y recibe un monto no revelado al cierre, esperado en el 1S27 (anuncio del 6-oct-2026).

**Convergencia** [H]: ~350k relaciones convergentes nuevas en el 3T26 (móvil más fibra o Internet Air).

**Fixed wireless** [I]:
- Para AT&T, Internet Air es una herramienta (327k altas en el 3T26) para migrar a clientes del cobre y vender donde no hay fibra.
- La amenaza del FWA de T-Mobile y Verizon pesa más sobre el cable que sobre la fibra de AT&T.
- El FWA de Verizon desacelera (-39% interanual), lo que sugiere límites de capacidad o de demanda.

**Precios** [H/I]: el ARPU de fibra cae 4% por promociones y convergencia, y el ARPU móvil no tiene un dato comparable. [I] El crecimiento de servicio viene más por volumen que por precio, y la guerra de precios de fibra con el cable es un riesgo de margen.

---

## 5. Value triggers (magnitudes)

Las magnitudes son [I], calculadas sobre la base TTM: ventas de ~USD 129 mil M, EBIT normalizado de ~27 mil M y ~6.840 M de acciones diluidas.

**Ventas**
- **Arriba:**
  - Fibra hacia 60 M de locaciones con penetración de 40-50%.
  - Convergencia que baja el churn.
  - Ventas de servicio de Advanced Connectivity por encima de la guía de un dígito medio (5%+).
  - Cada punto extra de crecimiento de servicio de AC equivale a ~USD 1 mil M de ventas por año.
- **Abajo:**
  - Legacy cae más de 20% por año: sobre ~USD 7 mil M de ventas anualizadas (≈1,6-1,8 mil M por trimestre), resta ~USD 1,5 mil M por año.
  - La venta de México resta ~USD 4,6 mil M de ventas consolidadas desde 2027, con poco efecto en el EBIT.
  - Guerra de precios en móvil (Verizon agresivo, cable con más de 500k líneas por trimestre) o en fibra (ARPU de fibra -4%).

**Márgenes**
- **Arriba:**
  - El apagado del cobre elimina costos directos. La compañía dice que Legacy queda con EBITDA negativo después de 2027 "hasta" eliminarlos; el ahorro posterior es un trigger relevante.
  - Mezcla hacia fibra y convergencia: el EBITDA de AC crece 7,3% contra ventas +7,2% en el 3T26.
  - La guía de EBITDA consolidado de 5% o más en 2028 implica expansión de margen.
  - Cada 100 pb de margen EBIT equivalen a ~USD 1,3 mil M de EBIT.
- **Abajo:**
  - Indemnizaciones recurrentes (1,35 mil M en 2025).
  - Costos promocionales y de adquisición de clientes.
  - Pérdidas del EBITDA de Legacy después de 2027 si el apagado se demora (aprobaciones de la FCC y de reguladores estatales; ver la de California).
  - Subida de la tasa impositiva (19% en el TTM).

**Inversión**
- **Arriba (menos inversión):**
  - Capex 2027-28 bajado a 22-23 mil M, ~1 mil M por año menos que antes.
  - Monetizaciones: México (2 mil M), JV de fibra (monto no revelado) y venta de cobre/inmuebles.
  - [I] Con D&A de ~20 mil M, la inversión neta en activo fijo ronda 2-3 mil M por año, a lo que se suman espectro (EchoStar 23 mil M en 2026) y adquisiciones.
- **Abajo:**
  - Nuevas subastas de espectro.
  - Más adquisiciones de fibra.
  - Ritmo de construcción por encima de 4 M de locaciones por año.
  - [I] En el modelo FCF del screen, la tasa de inversión incremental sobre ΔVentas es muy sensible a si se incluye el espectro: con EchoStar, la inversión de 2026 es de ~USD 50 mil M (capex más adquisiciones) contra ΔVentas de ~4 mil M.

**Costo de capital y estructura** (no son triggers operativos, pero afectan el valor por acción):
- Deuda neta de USD 149,8 mil M (3,13x) contra 2,5x en 2029.
- Las recompras de ~10 mil M en 2026 equivalen a ~6% de la capitalización actual [I].

---

## 6. Asignación de capital

| Ítem | FY2025 | 9M26 | Guía o meta |
|---|---|---|---|
| Capex | 20,8 mil M (inversión de capital 22,0) | 15.638 M (XBRL) | 23-24 mil M en 2026; 22-23 mil M por año en 2027-28 |
| Adquisiciones | 379 M | 25.677 M (Lumen más EchoStar) | JV de fibra: AT&T recibe fondos en el 1S27 |
| Dividendos | 8.180 M | 5.923 M | USD 1,11 por acción por año, sin cambios (USD 0,2775 por trimestre) |
| Recompras | 4.500 M | 7.472 M (2,8 mil M en el 3T26) | ~10 mil M en 2026; nueva autorización de 10 mil M; USD 45+ mil M de retorno total en 2026-28 |
| Deuda total / deuda neta | LT 134,7 mil M y CP 9,0 mil M al 31-dic-25; caja 18,2 mil M | Total 159,6 mil M; neta **149,8 mil M** (comunicado). XBRL: 150.144 de deuda LP más leasing, 9.483 de CP y 10.767 de caja | ~2,5x durante 2029 (hoy 3,13x; 2,68x en el 2T26) |
| Emisión neta de deuda | — | +35,9 mil M emitidos y -10,2 mil M pagados (XBRL) | Pagar deuda con FCF, México y la JV |

[I] Usos frente a fuentes: el FCF de 2026 (18+ mil M) cubre los dividendos (~7,8 mil M) y una parte de las recompras (~10 mil M). El desapalancamiento hacia 2,5x depende del crecimiento del EBITDA y de las monetizaciones. Queda poco margen para nueva M&A sin retrasar la meta.

---

## 7. Qué vigilar en los próximos 12 meses

1. **Resultados del 4T26 y guía 2027 (fines de enero de 2027):**
   - ¿Se confirman el FCF de 19+ mil M y la inversión de 22-23 mil M?
   - ¿Hay guía de EBITDA o de EPS para 2027?
   - Será el primer reporte con la nueva CFO (Biry).
2. **Cierre de la venta de México (1T27)** y su efecto en ventas, EBITDA y deuda. También los posibles ajustes adicionales al deterioro.
3. **JV de fibra con GIP y CPP (1S27):** monto recibido y tratamiento contable (desconsolidación de Gigapower y Forged Fiber 37). Puede cambiar las ventas de fibra y las altas reportadas.
4. **Altas y churn en móvil:**
   - Churn de 0,92% con tendencia en alza.
   - Promociones de Verizon (que viene de 406k altas) y de T-Mobile, que espera más churn.
   - Cable con más de 500k líneas por trimestre.
5. **ARPU de fibra** (-4% interanual) y precios del cable (gigabit a USD 30-40). ¿Se estabiliza en 2027?
6. **Ritmo de fibra:** más de 40 M de locaciones a fines de 2026 y penetración de las cohortes de Lumen.
7. **Apagado del cobre:** aprobaciones de la FCC y de los estados (CPUC en California), ritmo de caída de Legacy (-24% a -26% por trimestre) y momento en que el EBITDA de Legacy se vuelve negativo.
8. **Apalancamiento:** de 3,13x hacia 2,5x; calificación crediticia; costo de refinanciación (intereses TTM ~7,5 mil M y en alza).
9. **Ítems no recurrentes:** frecuencia de indemnizaciones y bajas de activos. Si siguen apareciendo cada trimestre, tratarlas como recurrentes en el EBIT normalizado.
10. **Espectro:** nuevas subastas de la FCC (la autoridad de subastas fue renovada en 2025, dato no verificado en esta sesión) e integración del espectro de EchoStar (3,45 GHz y 600 MHz).

---

## 8. Fuentes

Primarias (contables) y caché local:
- SEC companyfacts AT&T, CIK 0000732717 (10-K FY2025 presentado el 9-feb-2026; 10-Q 1T26, 2T26 y 3T26 presentados el 27-abr, 22-jul y 21-oct-2026): https://data.sec.gov/api/xbrl/companyfacts/CIK0000732717.json (caché `data/sec/companyfacts_0000732717.json`, descargado el 26-nov-2026)
- TradingView (precio y capitalización), caché `data/tv_sp500_2026-11-30.json`

Comunicados y documentos de AT&T (vistos a través de buscadores; no se pudieron abrir en esta sesión):
- Resultados 4T25 y FY2025 (28-ene-2026): https://about.att.com/story/2026/4q-earnings-2025.html ; 8-K Ex. 99.1: https://www.sec.gov/Archives/edgar/data/732717/000073271726000047/t-4q2025exhibit991.htm ; copia: https://www.nasdaq.com/press-release/att-reports-strong-fourth-quarter-and-full-year-2025-financial-performance-driven
- Resultados 1T26 (22-abr-2026): https://about.att.com/story/2026/1q-earnings.html ; 8-K Ex. 99.1: https://www.sec.gov/Archives/edgar/data/0000732717/000073271726000203/t-1q2026exhibit991.htm
- Resultados 2T26 (22-jul-2026): https://about.att.com/story/2026/2q-earnings.html ; 8-K Ex. 99.1: https://www.sec.gov/Archives/edgar/data/0000732717/000073271726000294/t-2q2026exhibit991.htm ; Ex. 99.3: https://www.sec.gov/Archives/edgar/data/0000732717/000073271726000294/t-2q2026exhibit993.htm
- Resultados 3T26 (21-oct-2026): https://about.att.com/story/2026/3q-earnings.html ; copia: https://finviz.com/news/405039/att-delivers-strong-third-quarter-2026-results-with-its-best-consolidated-service-revenue-growth-in-more-than-four-years
- Cierre de Lumen (2-feb-2026): https://about.att.com/story/2026/att-lumen-deal-close.html ; https://investors.att.com/financial-reports/att-lumen-transaction
- Cierre del espectro de EchoStar (28-jul-2026): https://about.att.com/story/2026/echostar-spectrum.html
- JV Gigapower / Forged Fiber 37 (6-oct-2026): https://about.att.com/story/2026/forged-fiber-37-gigapower-joint-venture.html
- Conferencias con inversores: Deutsche Bank (8-mar-2026) https://about.att.com/story/2026/desroches-deutsche-bank-conference.html ; Morgan Stanley (2-mar-2026) https://about.att.com/story/2026/mcelfresh-morgan-stanley.html ; Goldman Sachs Communacopia (8-sep-2026) https://about.att.com/story/2026/stankey-goldman-sachs-communacopia.html ; actualización a accionistas (18-may-2026) https://about.att.com/story/2026/john-stankey-to-update-shareholders.html
- MD&A 10-K 2025 (copia): https://pubt.io/view/8EC2F6FAA2F1DA3FF74DEFDC6CB9E2AAD462ADE3

Secundarias (resultados de AT&T y transcripciones):
- RTTNews 3T26 (21-oct-2026): https://rttnews.com/3701170/at-t-shares-drop-on-weak-q3-profit-despite-positive-outlook.aspx
- Communications Today 3T26: https://www.communicationstoday.co.in/?p=426245
- EarningsWhispers 3T26: https://www.earningswhispers.com/epsdetails/T/202609
- beancount.io, análisis del 3T26 (21-oct-2026): https://beancount.io/blog/2026/10/21/att-fy2026-q3-earnings-analysis
- MarketBeat, transcripción del 3T26 (21-oct-2026): https://www.marketbeat.com/instant-alerts/transcript-what-att-t-said-on-its-q3-earnings-call-2026-10-21/
- The Desk 3T26: https://thedesk.net/2026/10/att-q3-2026-earnings-report/
- Nasdaq/Zacks 4T25: https://www.nasdaq.com/articles/att-beats-q4-earnings-estimates-solid-wireless-fiber-demand
- Nasdaq, highlights de la conferencia del 2T26: https://www.nasdaq.com/articles/att-q2-earnings-call-highlights
- Venta de México: Light Reading https://www.lightreading.com/finance/at-t-follows-telef-nica-out-of-mexico-with-2b-sale ; Devdiscourse/Reuters https://www.devdiscourse.com/article/international/3991833-att-sells-mexico-unit-to-televisa-fintech-for-2-billion ; Mobile World Live https://www.mobileworldlive.com/att/att-strikes-2b-sale-to-exit-mexico/
- Lumen: Fierce Network https://www.fierce-network.com/broadband/atts-575b-lumen-deal-now-complete
- EchoStar: Light Reading https://www.lightreading.com/5g/echostar-closes-at-t-spectrum-deal-but-wrinkles-remain

Secundarias (competencia, resultados del 3T26 publicados a fines de octubre de 2026):
- Verizon 8-K Ex. 99: https://www.sec.gov/Archives/edgar/data/0000732712/000073271226000049/a2026q3exhibit99.htm ; TelecomLead: https://telecomlead.com/5g/verizon-q3-2026-results-revenue-hits-34-3-billion-fiber-subscribers-jump-44-capex-at-16-16-5-billion-128387?amp=1
- T-Mobile: https://www.t-mobile.com/news/business/t-mobile-q3-2026-earnings ; Fierce: https://www.fierce-network.com/wireless/t-mobile-raises-profit-adds-274k-accounts-q3
- Charter: https://finviz.com/news/418256/charter-announces-third-quarter-2026-results-and-launches-new-operating-model ; Cord Cutters News: https://cordcuttersnews.com/spectrum-loses-233000-internet-and-77000-tv-customers-in-third-quarter-as-cord-cutting-2-0-grows/?amp=1
- Comcast: Broadband Breakfast https://broadbandbreakfast.com/comcast-loses-144-000-broadband-subscribers-in-third-quarter.md ; Light Reading https://lightreading.com/cable-technology/comcast-drops-more-broadband-subs-as-restructuring-and-layoffs-loom

**Datos no encontrados en esta sesión:**
- Detalle por línea de los ajustes del 4T25, 1T26 y 2T26.
- Monto de los deterioros de 2025 (negocio mantenido para la venta y SKY México).
- Ventas de Legacy del 3T26 en USD.
- Ventas y EBITDA por segmento de FY2025 con la nueva estructura.
- Penetración actual de la fibra.
- Monto que AT&T recibirá de la JV de fibra.
- Apalancamiento al cierre de 2025.
- FCF acumulado de 9M26 según la compañía (por suma de trimestres da ~12,2 mil M [I]).
