# Southwest Airlines (LUV): brief para escenarios de Expectations Investing

Fecha de corte: 30-nov-2026. Analista: Claude (borrador para revisión).

**Cómo leer este brief**
- **[H]** = hecho, con fuente y fecha. **[I]** = inferencia o cálculo mío.
- Cifras GAAP anuales y trimestrales: XBRL de la SEC (companyfacts CIK 0000092380, caché local `data/sec/companyfacts_0000092380.json`, presentaciones hasta el 10-Q del 22-oct-2026). Es la fuente primaria y verificable de este documento.
- **Limitación de acceso:** desde esta sesión no se pudieron abrir directamente los comunicados en investors.southwest.com ni finviz.com (el host no resuelve). Los datos de los comunicados (no GAAP, guía, RASM/CASM, ítems especiales) vienen de extractos de búsqueda de esos comunicados y de prensa secundaria. Antes de usarlos en el modelo, conviene conciliarlos contra las tablas "Reconciliation of Reported Amounts to Non-GAAP Items" de cada EX-99.1.
- Montos en millones de USD salvo indicación.

---

## 1. Resultados recientes

### 1.1 Cifras GAAP (SEC XBRL) [H]

| Período | Ventas | EBIT GAAP (resultado operativo) | Margen operativo | Utilidad neta |
|---|---:|---:|---:|---:|
| FY2024 | 27.483 | 321 | 1,2% | 465 |
| **FY2025** | **28.063** | **428** | **1,5%** | **441** |
| 1T25 | 6.428 | -223 | -3,5% | -149 |
| 2T25 | 7.244 | 225 | 3,1% | 213 |
| 3T25 | 6.949 | 35 | 0,5% | 54 |
| 4T25 (FY menos 9M) | 7.442 | 391 | 5,3% | 323 |
| 1T26 | 7.249 | 330 | 4,6% | 227 |
| 2T26 | 8.432 | 285 | 3,4% | 233 |
| 3T26 | 8.422 | 379 | 4,5% | 270 |
| **TTM a sep-2026** [I, suma] | **31.545** | **1.385** | **4,4%** | **1.053** |

Otras líneas TTM a sep-2026 [I, suma de XBRL]:
- Combustible: 7.057 (22,4% de ventas), contra 5.240 en FY2025.
- Personal: 13.718 (43,5% de ventas).
- D&A: unos 1.590 (2025: 1.560).
- Acciones diluidas promedio: 494 millones en el 3T26, contra 643 millones en 2024.

### 1.2 Métricas no GAAP y unitarias (comunicados de resultados) [H]

| Período | Métricas |
|---|---|
| FY2025 | EBIT ajustado 574 (guía previa: 500). Utilidad neta ajustada 512 (USD 0,93 por acción). CASM-X +3,1%. Participación en utilidades: 97. Comunicado 4T25, 28-ene-2026. |
| 4T25 | EBIT ajustado 386. RASM -0,2% interanual, afectado por recortes de vuelos ordenados por la FAA. CASM-X +0,8%. Combustible USD 2,45/galón. |
| 1T26 | RASM +11,2% con capacidad +1,5%. CASM-X +2,3%. Margen operativo 4,6% (+8,1 pp; +6,6 pp ajustado). Combustible USD 2,73/galón. Comunicado del 22-abr-2026. |
| 2T26 | RASM +16,2% (ajustado +20,1%) con capacidad +0,2%. CASM-X +3,4%. Margen ajustado 6,7%. Utilidad neta ajustada 465 (USD 0,94). Gasto en combustible +889 interanual. Comunicado del 22-jul-2026. |
| 3T26 | Ventas récord de 8.422 (+21,2%). RASM récord, +21,6%, con capacidad -0,4%. CASM-X +3,8% (12,68 centavos según un blog secundario). Resultado operativo ajustado 452 (margen ajustado 5,4%, +4,8 pp). EPS ajustado USD 0,66. Combustible USD 3,92/galón; el sobrecosto frente a lo supuesto fue de unos 821 (USD 1,08 por acción). Comunicado del 21-oct-2026. |

### 1.3 Guía de la compañía [H]

**2026, en EPS ajustado:**
- Ene-2026: "al menos USD 4,00". Según el CFO, era el piso del pronóstico interno.
- Jul-2026: rango de USD 3,25 a 4,25.
- **21-oct-2026: rango de USD 2,60 a 2,85.** El recorte se explica por el combustible.

**4T26:**
- EPS ajustado de USD 0,55 a 0,80.
- Capacidad (ASM) +3% a 4%, RASM +19% a 21%, CASM-X +4,0% a 4,5%.
- Combustible supuesto: unos USD 4,55/galón (curva al 15-oct).
- Capacidad 2026: alrededor de +1,2%.

**2027:**
- Sin guía numérica todavía.
- La gerencia ve un "camino a una expansión significativa de márgenes" aun con combustible alto. Espera que el crecimiento del CASM-X se modere desde el 1T27.
- Habrá más entregas y más retiros que en 2026.
- La guía detallada se dará en el **Capital Markets Day del 2-mar-2027 en Nueva York**.

**Metas del Investor Day (26-sep-2024):**
- Unos USD 4.000 millones de **contribución incremental acumulada de EBIT en 2027** (como run-rate sobre la base de negocio).
- Unos USD 500 millones de ahorro de costos en run-rate en 2027.
- ROIC después de impuestos ≥15% en 2027, y cubrir el WACC en 2026.
- Capex de aviones promedio de unos USD 500 millones hasta 2027. Esta meta quedó superada: el capex neto de 2026 se guió en USD 3.000 a 3.500 millones.

**Contribución por iniciativa:**
- Asientos asignados y extra legroom: más de USD 1.000 millones de EBIT incremental en 2026 y unos USD 1.500 millones de run-rate en 2027 (llamadas 3T25 y 4T25).
- Un resumen secundario de la conferencia Bernstein (mayo de 2025) menciona USD 4.300 millones de EBIT incremental "para 2026". No lo pude conciliar con la meta de USD 4.000 millones para 2027.
- La gerencia dijo que dejaría de reportar métricas por iniciativa (equipaje, asientos, tarjeta).

**Guía 2026 traducida a EBIT [I]:**
- EPS de USD 2,60 a 2,85 × unos 494 millones de acciones ≈ utilidad neta ajustada de USD 1.280 a 1.410 millones.
- Con una tasa de alrededor de 24% y un resultado no operativo neto chico (9M26: unos -48), el EBIT ajustado 2026 implícito es de unos **USD 1.700 a 1.900 millones (5,3% a 5,9% de unas ventas de unos USD 32.000 millones)**.
- **Incluye ganancias por venta de activos** (ver sección 2).

---

## 2. Ítems no recurrentes (para normalizar el EBIT)

| Período | Ítem | Monto (USD MM) | Efecto en EBIT GAAP | Fuente |
|---|---|---:|---|---|
| 1T25 | Cargo por reestructuración (despido del 15% del personal corporativo, unas 1.750 personas) | 62 (guía previa: 60 a 80) | Resta | XBRL `RestructuringCharges` (10-K 2025); comunicado de feb-2025 [H] |
| 4T24 (referencia) | Ganancia por sale-leaseback | 92 | Suma | Comunicado 3T25 [H] |
| 2025 | Partidas especiales netas: EBIT ajustado 574 frente a GAAP 428 | Diferencia neta 146 (ajustado mayor) | Neto resta | Comunicado 4T25 [H]; desglose no obtenido |
| 4T25 | GAAP 391 frente a ajustado 380 a 386 | Unos 5 a 11 (GAAP mayor) | Neto suma | Zacks / comunicado [H, secundario] |
| 2T26 | Reversión de breakage de créditos de vuelo sin vencimiento (reconocido entre 2022 y 2025) | **285** (menor ingreso) | **Resta** | Comunicado 2T26 [H] |
| 9M26 | Ganancia por venta de activos fijos (aviones y motores retirados) | **272** (3T26: 96) | **Suma**; la compañía **no** la excluye del ajustado | XBRL `GainLossOnSaleOfPropertyPlantEquipment` [H] |
| 3T26 | Ganancia por sale-leaseback | **118** | **Suma**; incluida en el ajustado | Comunicado 3T26, vía View from the Wing [H, secundario] |
| 3T26 | Otras partidas especiales netas: GAAP 379 frente a ajustado 452 | 73 (composición no obtenida) | Neto resta | Quartr [H, secundario] |
| 9M26 | Producido de ventas de activos fijos | 735 (caja) | — | XBRL [H] |

Contexto:
- 2024: ratificación de los contratos de pilotos (ene-2024) y tripulantes de cabina (abr-2024), con un pool de unos USD 364 millones para tripulantes. No obtuve los montos retroactivos contabilizados como ítem especial.
- Cobertura de combustible: la compañía discontinuó su programa de coberturas (comunicado 4T25). Eso elimina el ruido de mark-to-market a futuro, pero deja el EBIT expuesto al precio spot.

**Normalización sugerida del EBIT TTM [I]:**
- Partida: EBIT GAAP TTM de 1.385.
- Más 285 por la reversión de breakage. Fue un ajuste contable de ingresos de períodos anteriores, no un costo recurrente.
- Menos 272 por ganancias en ventas de activos de 9M26.
- Menos 118 por el sale-leaseback del 3T26 (puede haber más en 1T y 2T26; no se obtuvo).
- Menos las ganancias del 4T25 (no obtenidas, probablemente chicas).
- **EBIT normalizado TTM: unos 1.250 a 1.300 (4,0% a 4,1% de margen).**
- Ojo: un analista calcula que **sin las ganancias por ventas, el EBIT ajustado del 3T26 cae de 452 a 238**. El programa de retiro de 737-700 (unas 60 bajas por año) va a seguir generando ganancias por venta durante 2027 y 2028. Son recurrentes en el corto plazo, pero no forman parte del negocio de transporte. Recomiendo excluirlas del margen sostenible.

---

## 3. Plan de transformación ("Southwest. Even Better.")

| Iniciativa | Estado y cronograma | Contribución estimada |
|---|---|---|
| Cargo por equipaje (se terminan las "2 valijas gratis") | Vigente desde el 28-may-2025 | La compañía estimó en 2024 unos USD 1.500 millones/año de ingresos, con riesgo de perder hasta USD 1.800 millones en cuota de mercado. No reporta el dato real. Fitch advirtió sobre el riesgo para la demanda [H] |
| Tarifa básica | Vigente desde may-2025 | Lectura temprana negativa: RASM -0,5 pp en el primer mes según un analista (One Mile at a Time) [H, secundario] |
| Asientos asignados y extra legroom | Venta desde 2025; vuelos desde el **27-ene-2026** | Más de USD 1.000 millones de EBIT incremental en 2026 y unos USD 1.500 millones de run-rate en 2027 (gerencia). Reservas "en línea con lo esperado" [H] |
| Vuelos nocturnos (red-eyes) | Lanzados en 2025 (fecha no verificada en esta búsqueda) | Sin cifra pública obtenida |
| Alianzas | Interlíneas o socios: Icelandair, China Airlines, EVA Air, Philippine Airlines, Condor, Air Premia, LOT, TAP y **Turkish (desde ene-2026, sexto socio extranjero)**. Son acuerdos ligeros (interlínea, sin codeshare amplio) | Sin cifra; One Mile at a Time las considera de poca sustancia [H] |
| Rapid Rewards, tarjeta Chase y distribución en OTAs | Optimización en 2025. Rediseño del programa y salas VIP en 4 ciudades en 2027 | No se obtuvo el monto del nuevo acuerdo con Chase. View from the Wing atribuye buena parte de la mejora a la tarjeta y a las ventas de activos, no a los cargos [H, opinión de terceros] |
| Costos | Despidos corporativos (ahorro estimado de unos 210 en 2025 y unos 300 en 2026). Freno de contrataciones. Meta de 500 de run-rate en 2027. Un resumen secundario dice que se superó la meta de 2025 por más de 370 | [H, en parte secundario] |
| Agencia de viajes Getaways | No investigado en esta búsqueda | Sin dato |

**Elliott Management, directorio y gerencia [H]:**
- Jun-2024: Elliott toma una participación de unos USD 1.900 millones (unos 11%) y pide reemplazar al CEO Bob Jordan y al chairman Gary Kelly.
- 24-oct-2024: acuerdo. Kelly y seis directores se retiran el 1-nov-2024. Entran cinco directores propuestos por Elliott (Cush, Feinberg, Grissen, Saretsky y Watson) más Pierre Breber. Jordan sigue como CEO.
- Nov-2024: Rakesh Gangwal pasa a chairman independiente. Programa de recompras de USD 2.500 millones (Investor Day).
- 31-jul-2025: Gangwal deja la presidencia (sigue como director y encabeza un comité de flota). Lo reemplaza Doug Brooks.
- Sep-2025: Elliott llega a su máximo, unos 16% de interés económico. Dic-2025: 13,1%.
- Feb-2026: Elliott baja a unos 9%. **Cush y Saretsky dejan el directorio el 23-feb-2026**, que pasa de 13 a 11 miembros. Fuente: AirlineGeeks, 11-feb-2026.
- Según una fuente, el acuerdo de cooperación vence después del investor day de 2026/27.
- Jun-2026: Cranky Flier informa cambios en el plan de sucesión (se recortan responsabilidades de un ejecutivo visto como posible sucesor).
- No encontré anuncio de un nuevo CEO: Bob Jordan sigue en el cargo, según la información disponible.
- Un artículo de Stocktwits fechado en mar-2026 sobre una "carta abierta" de Elliott parece contenido de 2024 con fecha actualizada. **No lo tomo como hecho de 2026.**

---

## 4. Historial de margen operativo (EBIT GAAP / ventas, SEC XBRL) [H, cálculo I]

| Año | Ventas | EBIT | Margen | Personal / ventas | Combustible / ventas |
|---|---:|---:|---:|---:|---:|
| 2012 | 17.088 | 623 | 3,6% | 27,8% | 35,8% |
| 2013 | 17.699 | 1.278 | 7,2% | 28,4% | 32,6% |
| 2014 | 18.605 | 2.225 | 12,0% | 29,2% | 28,4% |
| 2015 | 19.820 | 4.116 | 20,8% | 32,2% | 18,2% |
| 2016 | 20.425 | 3.522 | 17,2% | 33,2% | 18,6% |
| 2017 | 21.171 | 3.407 | 16,1% | 34,5% | 19,3% |
| 2018 | 21.965 | 3.206 | 14,6% | 34,8% | 21,0% |
| 2019 | 22.428 | 2.957 | 13,2% | 37,0% | 19,4% |
| 2020 | 9.048 | -3.816 | -42,2% | n.s. | n.s. |
| 2021 | 15.790 | 1.721 | 10,9%* | 49,0% | 21,0% |
| 2022 | 23.814 | 1.017 | 4,3% | 39,4% | 25,1% |
| 2023 | 26.091 | 224 | 0,9% | 42,7% | 23,8% |
| 2024 | 27.483 | 321 | 1,2% | 44,5% | 21,1% |
| 2025 | 28.063 | 428 | 1,5% | 46,2% | 18,7% |
| TTM 3T26 | 31.545 | 1.385 | 4,4% | 43,5% | 22,4% |

- \*2021 incluye las ayudas del Payroll Support Program (no recurrentes; monto no verificado en esta búsqueda).
- 2011: en el caché solo figura el EBIT de 9M (546, comunicado 3T11); no está el anual. 2011 tuvo además la integración de AirTran.
- Promedio 2014-2019: **15,6%**. Promedio 2012-2019: 13,1%.

**Estimación razonada de margen sostenible (EBIT GAAP, sin ganancias por ventas de activos) [I]:**

1. **Lo que cambió para mal:**
   - El costo laboral pasó de 37% de las ventas en 2019 a 44%-46%: unos 7 a 9 pp de margen. Los contratos de 2024 (pilotos +29% inmediato y +4% anual hasta 2027; tripulantes +22% y +3% anual) lo hacen estructural.
   - La ventaja de costo frente a Delta y United se achicó, y el modelo low-cost en general perdió ventaja (salarios, leasing y mantenimiento).
2. **Lo que cambió para bien:**
   - Nuevos ingresos: asientos (1.000 a 1.500 de EBIT, unos 3 a 5 pp sobre ventas de 31.000 a 32.000), equipaje y tarjeta.
   - Salida de Spirit (may-2026).
   - Disciplina de capacidad.
   - Ahorros corporativos (unos 300 a 500).
3. **Combustible:** en 2015-2016 fue de 18%-19% de las ventas con petróleo barato. Hoy (TTM) es 22,4% y en el 4T26 apunta a más (USD 4,55/galón).
4. **Conclusión:**
   - Margen operativo sostenible de mitad de ciclo de **7% a 9%** como caso base, con combustible normalizado en USD 2,60 a 3,00/galón y las iniciativas a run-rate.
   - Caso optimista de 10% a 12%. Es lo que hace falta para el ROIC ≥15% del Investor Day. Requiere que la tarjeta, los asientos premium y la red de alianzas rindan, y que la ventaja de costos se recupere.
   - Caso pesimista de 3% a 5%: combustible alto persistente, elasticidad de la demanda a los cargos y erosión de la lealtad.
   - Volver al 13%-16% pre-pandemia parece improbable sin una baja del costo laboral relativo.

---

## 5. Posición competitiva

- **Costos unitarios [H]:**
  - 1T26: CASM-X de Southwest +2,3%, contra +4,8% de Delta y +5,9% de United (tabla de industria de SWAPA, sindicato de pilotos).
  - 3T26: Southwest +3,8% con capacidad -0,4%. American +3,0% con capacidad +4,2% (blog secundario).
  - Southwest ya no lidera en control de costos. Su diferencial RASM menos CASM fue el más amplio del grupo en el 3T26.
- **Lectura [I]:** la ventaja de costo absoluta de Southwest frente a las legacy se achicó desde 2019 por salarios y menor utilización. Las legacy capturan además la demanda premium e internacional, donde Southwest recién entra (asientos extra legroom, salas en 2027).
- **Demanda y precios [H]:**
  - Las tarifas aéreas en EE.UU. subieron 22,4% interanual a octubre de 2026 (Fortune, 27-oct-2026). Las aerolíneas trasladan el combustible.
  - En el 4T26, Southwest tenía unos 65% de los ingresos del trimestre ya reservados y "demanda robusta".
- **Capacidad [H]:**
  - **Spirit cesó operaciones el 2-may-2026.** Se estima que salen 21,3 millones de asientos entre mayo y diciembre de 2026 (4,5% de la capacidad low-cost doméstica). Fitch lo ve como un beneficio "modesto" para las low-cost; Frontier espera +3% a 5% de RASM.
  - Southwest: capacidad 2026 de alrededor de +1,2%; 3T26 -0,4%; 4T26 +3% a 4%.
- **Boeing [H]:**
  - La FAA certificó el 737 MAX 7 el 3 o 4-ago-2026, tras años de demora (las previsiones pasaron de 2024 a 2025 y luego a 2026). Entrada en servicio prevista: mar-2027 (documento interno, sujeto a cambios).
  - 2026: 66 entregas de 737-8 (MAX 8) y 60 retiros (guía del 4T25).
  - Cartera pendiente: unos 240 MAX 7 y unos 201 MAX 8, más 130 opciones, hasta 2031.
  - Flota: 271 737-700 con unos 20 años de antigüedad promedio al 30-sep-2026.
- **Costos laborales [H]:**
  - Pilotos: +29,15% al ratificar, +4% en 2025, 2026 y 2027, +3,25% en 2028.
  - Tripulantes: +22% inicial, luego +3% anual, más un pool de unos 364.
  - Mecánicos (AMFA): contrato enmendable desde el 16-ago-2027.
  - Rampa (TWU 555): enmendable desde el 21-mar-2029.
- **Combustible [H]:**
  - La guerra con Irán y la disrupción en Ormuz llevaron el jet fuel de unos USD 2,50/galón antes de la guerra a unos USD 3,99 a mediados de marzo de 2026. IATA registró unos USD 209/barril en abril.
  - Precio promedio de Southwest: USD 2,73 en el 1T26, unos USD 3,92 en el 2T26 y el 3T26, y unos USD 4,55 supuestos para el 4T26.
  - **Sin coberturas.** Sensibilidad [I]: con unos 2.100 a 2.200 millones de galones al año (TTM: 7.057 de gasto a unos USD 3,3 promedio), cada USD 0,10/galón equivale a unos USD 210 a 220 millones de EBIT anual, alrededor de 0,7 pp de margen.

---

## 6. Value triggers (magnitudes [I] salvo indicación)

| Trigger | Al alza | A la baja |
|---|---|---|
| **Ventas (volumen y precio)** | Las iniciativas llegan a run-rate: asientos a 1.500 en 2027 (+500 frente a 2026, gerencia) más equipaje y tarjeta. Captura de la demanda de Spirit. RASM del 4T26 de +19% a 21% sostenido si el combustible baja más lento que las tarifas. El crecimiento de capacidad se reanuda en 2027 con los MAX 7 | Elasticidad: los cargos erosionan la diferenciación. La tarifa básica diluye el RASM. Recesión o demanda doméstica débil con tarifas +22%. Caída de tarifas más rápida que la del combustible |
| **Margen operativo** | Combustible de vuelta a USD 2,50 a 3,00: unos 1.500 a 2.000 menos de costo sobre la base del 4T26 (5 a 6 pp). CASM-X que se modera en 2027 (gerencia). Ahorros de 500 de run-rate | Combustible de USD 4,50 o más persistente: cada USD 0,10 equivale a unos -0,7 pp. Escaladores laborales del 3% al 4% anual. Renegociación con AMFA desde ago-2027. Fin de las ganancias por ventas de activos (unos 300 a 400 por año en 2026) |
| **Inversión (capex de flota)** | Retiros de 737-700 más rápidos con MAX 7, con más eficiencia (unos 15% a 20% menos de consumo por asiento según Boeing; no verificado aquí) | Capex neto de 3.000 a 3.500 (2026), contra unos 500 de capex de aviones prometido en 2024. Con D&A de unos 1.600, la inversión neta ronda 1.500 a 1.900 por año con capacidad casi plana: es **capex de reemplazo, no de crecimiento**. Para el modelo, la "tasa de inversión incremental sobre ΔVentas" va a salir alta en 2026-2027 |
| **Capital y gobierno** | Capital Markets Day (2-mar-2027) con metas creíbles de margen y ROIC. Recompras retomadas | Fitch y S&P con perspectiva negativa. Recompras financiadas con caja reducen la liquidez. Inestabilidad en la gerencia y la sucesión |

Escenarios de margen para la turbina [I]:
- Pesimista: 3% a 5%.
- Base: 7% a 9%.
- Optimista: 10% a 12%.

En los tres casos, sobre ventas 2027 de unos 32.000 a 34.000 y sin ganancias por ventas de activos.

---

## 7. Asignación de capital [H, XBRL salvo indicación]

- **Capex** (`PaymentsToAcquireProductiveAssets`):
  - Historia: 2022: 3.924; 2023: 3.520; 2024: 2.054; 2025: 2.673.
  - 9M26: 2.454; TTM: unos 3.205.
  - Guía 2026: capex neto de 3.000 a 3.500, "hacia el extremo inferior o por debajo" (comunicado 2T26).
  - 2027: sin guía; más entregas que en 2026.
- **Recompras:**
  - Historia: 2024: 250; **2025: 2.550**; 1T26: 1.250; 2T26 y 3T26: 0.
  - Quedan unos 450 bajo la autorización de 2.000 (comunicado 3T26).
  - Acciones diluidas: 643 millones (2024) → 494 millones (3T26), unos -23%.
- **Dividendos:**
  - 2023: 428; 2024: 430; 2025: 399. 9M26: 357.
  - La caída acompaña la baja en la cantidad de acciones. No se obtuvo el dividendo por acción vigente.
- **Deuda y liquidez:**
  - Deuda de largo plazo: 6.697 (dic-2024) → 4.929 (dic-2025). La porción no corriente fue de 3.734 al 30-sep-2026.
  - Caja: 3.624 al 30-sep-2026, contra 7.509 más 1.216 de inversiones de corto plazo a dic-2024. **La caja neta de la compañía se consumió con recompras.**
  - Liquidez de unos 5.600, que incluye un revolver de 2.000. Apalancamiento bruto de 1,9x (comunicado 3T26).
  - Patrimonio neto: 7.329 (sep-2026), contra 10.350 (dic-2024).
- **Rating [H]:**
  - Moody's: Baa2, estable (bajó desde Baa1 en may-2025). Su umbral es deuda/EBITDA por debajo de 2,5x.
  - Fitch: BBB+, perspectiva negativa (reafirmado en may-2026 según un brief secundario). Le preocupa una política financiera "menos conservadora".
  - S&P: BBB, negativa, según fuentes secundarias. **No verificado con fuente primaria.**
- **Lectura [I]:** Southwest pasó de un balance con caja neta (el más fuerte de la industria) a uno con deuda neta modesta, para financiar recompras durante un año de márgenes de 1% a 4%. El margen de maniobra frente a otro shock (combustible o demanda) es menor que antes de 2025.

---

## 8. Qué vigilar en los próximos 12 meses

1. **Resultados 4T26 (fines de ene-2027):** si se cumple el EPS de USD 0,55 a 0,80 y el RASM de +19% a 21% con combustible de unos USD 4,55. Guía preliminar 2027.
2. **Capital Markets Day del 2-mar-2027:** metas de margen y ROIC para 2027-2028, capex de flota, política de recompras y deuda. Contrastar con las metas de 2024 (4.000 de EBIT incremental; ROIC ≥15%).
3. **Combustible:** evolución del conflicto con Irán y Ormuz y de la curva de jet fuel. Es la variable dominante del EBIT 2027 porque Southwest no tiene coberturas.
4. **Calidad del EBIT:** separar las ganancias por ventas y sale-leasebacks del EBIT ajustado en cada trimestre. Seguir la evolución del breakage y del programa Rapid Rewards.
5. **Entrada en servicio del MAX 7 (mar-2027)** y ritmo de entregas de Boeing. Más el número de retiros de 737-700.
6. **Elasticidad de la demanda:** reacción del load factor y del RASM cuando bajen las tarifas de la industria. Cuota en aeropuertos de Spirit.
7. **Laboral:** apertura de negociación con AMFA (mecánicos, ago-2027) y presión salarial de grupos con escaladores.
8. **Gobierno corporativo:** posición residual de Elliott (13D), sucesión del CEO y vencimiento del acuerdo de cooperación.
9. **Rating:** decisiones de Fitch y S&P (perspectivas negativas). Una baja a BBB- encarece el financiamiento de la flota.

---

## 9. Fuentes

**Primarias (SEC / compañía):**
- SEC XBRL companyfacts LUV (CIK 0000092380), 10-K 2025 (presentado el 05-feb-2026) y 10-Q 1T/2T/3T 2026 (23-abr, 23-jul y 22-oct-2026): https://data.sec.gov/api/xbrl/companyfacts/CIK0000092380.json (caché local `data/sec/companyfacts_0000092380.json`)
- Comunicado 4T25 / FY2025 (EX-99.1), 28-ene-2026: https://www.southwestairlinesinvestorrelations.com/sec-filings/all-sec-filings/content/0000092380-26-000002/er-12312025xerdoc.htm
- Comunicado 4T25 (IR): https://www.southwestairlinesinvestorrelations.com/news-events/press-releases/detail/1914/
- Comunicado 1T26 (EX-99.1), 22-abr-2026: https://www.southwestairlinesinvestorrelations.com/sec-filings/all-sec-filings/content/0000092380-26-000044/er-3312026xerdoc.htm
- Comunicado 2T26, 22-jul-2026: https://www.southwestairlinesinvestorrelations.com/news-events/press-releases/detail/1935/southwest-airlines-reports-second-quarter-2026-results-earnings-power-on-full-display
- Comunicado 2T26 (PDF 8-K): https://www.southwestairlinesinvestorrelations.com/sec-filings/all-sec-filings/content/0000092380-26-000074/0000092380-26-000074.pdf
- Comunicado 3T26, 21-oct-2026 (copias): https://finviz.com/news/405898/southwest-airlines-reports-third-quarter-2026-results-record-revenue-performance-drives-year-over-year-margin-expansion ; https://www.ariva.de/news/southwest-airlines-reports-third-quarter-2026-results-12177110 ; 8-K: https://last10k.com/sec-filings/luv/0000092380-26-000104.htm
- Comunicado 3T25 (EX-99.1): https://investors.southwest.com/sec-filings/all-sec-filings/content/0000092380-25-000138/er-9302025xerdoc.htm
- Investor Day, 26-sep-2024: https://investors.southwest.com/news-events/press-releases/detail/30/southwest-airlines-unveils-its-southwest-even-better-transformational-plan-at-investor-day
- Acuerdo con Turkish Airlines: https://investors.southwest.com/news-events/press-releases/detail/1911/southwest-airlines-and-turkish-airlines-to-partner-in-transatlantic-travel-beginning-in-january-2026
- Socios: https://www.southwest.com/airline-partners/
- Tabla de industria de SWAPA, 1T26: https://www.swapa.org/globalassets/external-assets/efa/2026.q1-industry-financials.pdf

**Transcripciones y resúmenes de llamadas:**
- Llamada 3T26: https://fortune.com/company/southwest-airlines/earnings/q3-2026/ ; https://www.benzinga.com/node/62532593 ; https://quartr.com/events/southwest-airlines-co-luv-q3-2026_3e9aLg1e
- Llamada 4T25: https://finance.yahoo.com/news/southwest-airlines-q4-earnings-call-044128213.html
- Conferencia Bernstein: https://ng.investing.com/news/transcripts/southwest-airlines-at-bernstein-conference-strategic-initiatives-unveiled-93CH-1944145
- Meta de EBIT de asientos: https://seekingalpha.com/news/4507831-southwest-targets-1b-incremental-ebit-from-extra-legroom-seating-in-2026-as-transformation

**Prensa y análisis (secundarias):**
- Skift, 21-oct-2026 (recorte de guía): https://skift.com/2026/10/21/southwest-slashes-2026-profit-guidance-on-higher-fuel-bills/
- View from the Wing (ventas de activos y tarjeta), oct-2026: https://viewfromthewing.com/southwest-touts-its-transformation-but-asset-sales-and-credit-card-drive-most-of-its-profit/
- View from the Wing (plan del MAX 7): https://viewfromthewing.com/leaked-southwest-737-max-7-plan-targets-march-2027-flights-150-seats-starlink-and-bigger-overhead-bins/
- CAPA (certificación del MAX 7), ago-2026: https://centreforaviation.com/news/southwest-airlines-737-max-7-to-enter-service-in-the-coming-months-following-certification-1368597
- Zacks (4T25): https://www.zacks.com/stock/news/2825596/southwest-airlines-q4-earnings-beat-estimates-revenues-lag
- AirlineGeeks (Elliott, 11-feb-2026): https://airlinegeeks.com/2026/02/11/activist-investor-pulls-back-from-southwest/
- Cranky Flier (Elliott vende, dic-2025): https://crankyflier.com/2025/12/18/elliott-starts-to-sell-southwest-stake/
- Cranky Flier (sucesión, 1-jun-2026): https://crankyflier.com/2026/06/01/southwest-quietly-blows-up-its-succession-plan/
- Fortune (acuerdo con Elliott, 24-oct-2024): https://fortune.com/2024/10/24/southwest-strikes-deal-elliott-adds-six-new-board-members/
- Gangwal (CBS / Motley Fool): https://www.cbsnews.com/texas/news/southwest-airlines-names-new-board-members ; https://www.fool.com/investing/2025/08/01/why-southwest-airlines-stock-dived-by-nearly-4-on
- Despidos (Fortune, 18-feb-2025): https://fortune.com/2025/02/18/southwest-cut-15-percent-corporate-jobs-first-ever-layoffs/
- Contratos laborales (AP vía WSVN): https://wsvn.com/news/us-world/pilots-at-southwest-ratify-a-contract-that-will-boost-their-pay-raises-by-nearly-50-by-2028/ ; https://wsvn.com/news/us-world/southwest-airlines-flight-attendants-ratify-a-contract-that-will-raise-pay-about-33-over-4-years/
- Moody's Baa2 (may-2025): https://ng.investing.com/news/stock-market-news/southwest-airlines-rating-downgraded-by-moodys-to-baa2-outlook-stable-93CH-1918615
- Fitch BBB+, negativa: https://tradersunion.com/news/financial-news/show/1990813-southwest-airlines-bbb-rating-fitch/
- Combustible: Fortune, 14-mar-2026: https://fortune.com/2026/03/14/jet-fuel-prices-oil-iran-war-airlines-fare-increases-fuel-surcharges/ ; Fortune, 27-oct-2026: https://fortune.com/2026/10/27/airlines-nearly-23-prices-empty-jet-fuel-90-iran-war/ ; Leeham, 24-sep-2026: https://leehamnews.com/2026/09/24/how-do-doubled-jet-fuel-prices-hit-airlines/
- Spirit: Aviation Week: https://aviationweek.com/air-transport/airlines-lessors/spirit-airlines-shuts-down-after-rescue-talks-collapse ; Axios, 2-may-2026: https://axios.com/2026/05/02/spirit-airlines-shutdown ; capacidad: https://travelweekly.com.au/spirit-airlines-collapse-will-wipe-21-million-seats-from-us-skies/
- Tarifa básica y equipaje: https://onemileatatime.com/news/southwest-bag-fee-success-basic-economy-woes/ ; Skift, 28-ene-2026: https://skift.com/2026/01/28/southwest-expects-boost-from-bag-fees-assigned-seating/

**Datos no encontrados o no verificados:**
- Desglose completo de ítems especiales de FY2025 y 1T26.
- Ganancias por sale-leaseback de 1T y 2T26.
- Monto del acuerdo con Chase.
- Ingresos reales por equipaje.
- Rating de S&P con fuente primaria.
- Precio de la acción al 30-nov-2026.
- EBIT de 2011.
- Fecha de lanzamiento de los vuelos nocturnos.
- Contribución de Getaways.
