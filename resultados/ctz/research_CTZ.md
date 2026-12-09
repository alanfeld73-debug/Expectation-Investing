# NamSys Inc. (TSXV:CTZ; OTC: NMYSF): investigación para la ficha de Expectations Investing

Fecha: 2026-12-09. Marcas: [H] hecho con fuente · [I] inferencia propia · [TV] dato del scanner de TradingView (sin validar,
`data/tv_canada_2026-12-09.json`).

**Moneda:** NamSys reporta en **dólares canadienses (CAD)**: "All amounts referenced herein are in Canadian dollars"
[H: comunicados de resultados, Newswire/CNW 26-feb-2024 y Newsfile 2025-2026]. Más del 95% de las ventas está
facturado en USD [H: MD&A intermedio al 30-abr-2025, SEDAR+], así que el tipo de cambio USD/CAD mueve las ventas que se
reportan. **Año fiscal:** cierra el 31 de octubre.

---

## Límites de acceso (léase primero)

- **WebFetch no tuvo salida de red en esta sesión.** Fallaron namsys.com, stockanalysis.com y newsfilecorp.com
  (`ENOTFOUND`, fuera de los dominios permitidos). Por eso no pude leer en forma directa los estados financieros, el MD&A,
  SEDAR+ ni las presentaciones de la compañía.
- Todas las cifras [H] salen de **fragmentos de buscador** (WebSearch) de los comunicados oficiales y sus reproducciones
  (Newsfile, CNW/newswire.ca, GlobeNewswire, The Globe and Mail, Business Wire, Kalkine, capital.com, TipRanks) y de
  notas de estados financieros indexadas. Las cifras al dólar coinciden entre fuentes y cuadran con el TTM de TradingView
  (ver 1.3). Aun así, conviene **conciliar contra SEDAR+** antes de usarlas en la ficha final.
- **No encontré:** flujo operativo anual, capex y desarrollo capitalizado por año, gasto impositivo anual, desglose
  SaaS vs. licencias en pesos (solo el % recurrente), churn, cantidad de clientes, concentración de clientes de FY2025 y
  presentación de la asamblea 2026.
- Para completar: habilitar namsys.com, sedarplus.ca y newsfilecorp.com en la red de la sesión.

---

## 1. Cifras

### 1.1 Anuales (CAD; año fiscal al 31-oct)

| FY | Ventas | Crec. | Utilidad bruta | Margen bruto | EBIT | Margen EBIT | Utilidad neta | Caja neta (sin deuda) |
|---|---|---|---|---|---|---|---|---|
| 2019 | 4.118.500 [H1] | — | n/d | n/d | n/d | n/d | n/d | n/d |
| 2020 | 4.745.950 [H1] | +15,2% | n/d | n/d | n/d | n/d | 1.890.653 excl. bono [H1]; reportada: pérdida ~1,09 M [H2] | n/d |
| 2021 | 4.975.128 [H3] | +4,8% | n/d | n/d | n/d | n/d | ~1,27 M [H2] | n/d |
| 2022 | 5.394.781 [H3] | +8,4% | n/d | n/d | n/d | n/d | 1.394.440 [H4] (antes de imp. 1.898.682 [H3]) | 5.508.122 [H4] |
| 2023 | 6.093.020 [H5] | +12,9% | n/d | n/d | n/d | n/d | 1.614.875 [H4][H6] | 7.218.312 [H4] |
| 2024 | 6.840.146 [H6] | +12,3% | 4.269.368 [H7] | 62,4% | n/d | n/d | 2.090.475 [H6] | 8.047.351 [H6] |
| 2025 | 7.891.605 [H7] | +15,4% | 5.078.409 [H7] | 64,4% | ~3,146 M [TV][I] | ~39,9% | 2.486.109 [H7] | 10.175.672 [H7] |

- [I] El EBIT de FY2025 sale de TradingView (`oper_income_fy` = 3.146.476) y cuadra con la suma de los EBIT
  trimestrales reportados (Q1 805.015 + Q2 ≈ 821.800 + Q3 744.427 + Q4 ≈ 775.300 ≈ 3.146.500).
- [H2] FY2020: el resultado reportado fue una **pérdida** por la cancelación del plan de bonos de largo plazo de los
  empleados. Sin ese costo, la utilidad fue de C$1,89 M [H1]. Es un ítem no recurrente.
- La caja neta es "net cash" según la compañía (caja más inversiones de corto plazo; NamSys no tiene deuda).

### 1.2 Trimestrales FY2026 (CAD)

| Trimestre | Ventas | a/a | Margen bruto | EBIT | Margen EBIT | Utilidad neta | Caja neta |
|---|---|---|---|---|---|---|---|
| Q4 FY25 (ago-oct 25) | ≈2.023.180 [I] | n/d | n/d | ≈775.255 [I] | ≈38% | ≈616.000 [I] | 10.175.672 [H7] |
| Q1 FY26 (nov-ene) | 2.133.875 [H8] | +10% | 64% (65%) | 941.293 [H8] | 44% (41%) | 657.012 [H8] | 11.187.120 [H8] |
| Q2 FY26 (feb-abr) | 2.133.531 [H9] | +6% | 61% (66%) | 838.266 [H9] | 39% (41%) | 655.052 [H9] | 7.366.047 [H9] (después del dividendo) |
| Q3 FY26 (may-jul) | 2.232.386 [H10] | +16% | 59% (64%) | 746.847 [H10] | 33% (39%) | 594.850 [H10] | 7.914.188 [H10] |

Entre paréntesis, el mismo trimestre del año anterior. Comparables del año anterior: Q1 FY25 ventas 1.941.613 y utilidad
neta 701.985; Q2 FY25 ventas 2.010.250 y utilidad neta 557.361; Q3 FY25 ventas 1.916.562 [H8-H10].
Q4 FY25 [I] = FY2025 menos los primeros nueve meses. El Q4 FY26 se publicaría hacia fines de febrero de 2027 (FY2025 se
publicó el 25-feb-2026 [H7]).

### 1.3 TTM al 31-jul-2026: conciliación con TradingView

| Concepto | Calculado con comunicados [I] | TradingView [TV] |
|---|---|---|
| Ventas TTM | 8.522.972 | 8.522.973 ✔ |
| EBIT TTM | 3.301.661 (38,7%) | 3.301.661 ✔ |
| Utilidad neta TTM | ≈2,52 M | 2.523.636 ✔ |
| Crecimiento de ventas TTM | +10,4% vs. TTM anterior | +10,36% ✔ |
| FCF TTM | n/d | 2.660.040 |
| EBITDA TTM | — | 3.309.310 (D&A de apenas ~C$8 mil) |
| Patrimonio | — | 8.653.991 |
| Deuda | 0 | 0 |

- [I] Los datos de TradingView cuadran con los comunicados. El margen EBIT TTM de 38,7% incluye un cargo único de SBC de
  C$150 mil en Q3 [H10]; sin él, sería de ~40,5%.
- [I] **Capex y desarrollo capitalizado:** el D&A TTM es de ~C$8 mil [TV] y el FCF (2,66 M) supera la utilidad neta
  (2,52 M), lo que indica capex casi nulo y desarrollo **llevado a gasto**, no capitalizado. No encontré la política
  contable ni el monto de capitalización: verificar en SEDAR+.
- Flujo operativo: un agregador muestra un FCO TTM de ~C$2,47 M (sin fuente primaria) y el MD&A dice que el FCO del
  primer semestre de FY2025 fue de C$1.223.129 [H11]. No hay serie anual.

### 1.4 Mezcla de ventas

- **Recurrente:** 99,6% de las ventas del Q2 FY2025 [H11]; 99,4% en el semestre a abr-2025 [H11]; "99% recurring" en
  la asamblea de 2025 [H12] y en la de 2023 [H13]; 98% en 2023 según una nota de terceros.
- [I] En la práctica es casi todo suscripción SaaS más soporte recurrente de clientes con licencia antigua (los soportes de
  licencia se renuevan cada año, según un análisis de terceros [H14]). Los servicios y las licencias nuevas son menos
  del 1%. No encontré el monto separado de SaaS frente a soporte de licencias.
- Cirreon CIT (módulo para transportadoras de valores) pasó de ~9% de las ventas en FY2018 a ~23% en FY2025 (Substack
  de terceros, junio 2026 [H15]).

## 2. Balance y uso de la caja

- **Caja neta al 31-jul-2026:** C$7.914.188 (C$0,29 por acción diluida), sin deuda [H10]. Al 31-ene-2026 era de
  C$11,19 M (C$0,37/acción) [H8]. La baja se explica por el dividendo especial.
- **Acciones:** ~26,85 M básicas (cap. de C$31,95 M / C$1,19 [TV][I]). El NCIB de nov-2026 por 1.342.596 acciones
  equivale a "menos del 5%" [H16], es decir ~26,85 M. Hay ~27 M diluidas, implícitas en la caja por acción [I]. El plan
  de opciones reserva un máximo fijo de 2.500.000 acciones (9,3%) [H17]. No encontré cuántas opciones hay en circulación.
- **Dividendo especial:** C$0,15 por acción, declarado el 25-feb-2026 y pagado en marzo de 2026, por un total de
  C$4.027.790 [H9][H18]. Fue único, sin política de dividendos recurrente.
- **Recompras (NCIB):**
  - 30-ago-2023 a 30-ago-2024: 355.600 acciones canceladas [H6]. Otra fuente indica que en el NCIB que terminó el
    30-ago-2024 se compraron 422.600 acciones a C$0,94 promedio, por C$397.244 [H16]. Las fuentes no coinciden.
  - 27-mar-2025 a 26-mar-2026: 215.300 acciones a C$1,28 promedio [H16]; otra fuente dice 220.300 canceladas [H9].
  - Nuevo NCIB del 5-nov-2026 al 4-nov-2027: hasta 1.342.596 acciones, con un tope de 2% en 30 días [H16].
  - [I] Las recompras son chicas (~1% del capital por año), limitadas por la poca liquidez de la acción.
- **Adquisiciones:** no encontré ninguna en los últimos años.
- [I] La compañía acumula caja (~C$2 M por año) y la devuelve de forma esporádica. La caja equivale a ~25% de la
  capitalización.
- [I] Capital invertido operativo ≈ patrimonio 8,65 M − caja neta 7,91 M ≈ **C$0,74 M**. Es un negocio que casi no
  necesita capital (capital de trabajo negativo o nulo por facturación anticipada; no verificado).

## 3. Clientes

- **Concentración:** un cliente aportó el **20,0%** de las ventas de FY2024 (24,9% en FY2023). Tres clientes debían el
  54% de las cuentas por cobrar al 31-oct-2024 (67% un año antes) [H19: notas a los estados financieros FY2024]. No
  encontré el dato de FY2025.
- **Contratos:** suscripción con "$0 upfront and no long-term commitment" y meta de retención del 100% (sitio de la
  compañía, según un fragmento indexado [H20]). [I] No hay contratos plurianuales que fijen ingresos: la retención
  depende de los costos de cambio operativos, no de un contrato.
- **Churn:** no se publica. [I] El crecimiento ha sido constante (no hubo un año de caída de ventas desde 2019), lo que es
  compatible con un churn bajo, pero no lo demuestra.
- **Geografía:** el **77%** de las ventas es a EE.UU. (asamblea de abr-2025 [H12]). En 2018 era ~96% [H21]. Más del 95%
  se factura en USD [H11]. [I] Es una diferencia de definición: hay clientes canadienses que pagan en USD.
- **Tipo de clientes:** transportadoras de valores (CIT) independientes, bóvedas de efectivo, bancos y cooperativas,
  monitoreo de cajas inteligentes (smart safes) y retail [H15][H22]. La gerencia dice que su software corre en ~8% de los
  vehículos CIT de EE.UU., en 35 estados, y que atiende a una pequeña mayoría de las CIT independientes. Brink's, Loomis
  y GardaWorld tienen ~3/4 del mercado [H15]. Clientes mencionados: Davis Bancorp y Burroughs [H23].
- **Dependencia del efectivo físico:** el riesgo secular más citado es que el manejo de efectivo es una industria en
  declive [H24]. [I] Hay factores a favor: (a) las smart safes en retail ganan adopción (menos robo, menos mano de obra,
  acreditación al día siguiente) [H15]; (b) los proveedores antiguos de software de bóveda se retiran (CPS quebró a
  comienzos de 2023) [H23], lo que empuja clientes a soluciones en la nube; (c) NamSys gana participación en un nicho que
  se achica. Su crecimiento de 10-15% anual pese a la caída del efectivo indica que hoy domina la ganancia de
  participación, no el volumen. Ese colchón se termina cuando ya no quedan clientes por convertir.

## 4. Ítems no recurrentes en el TTM y SBC

- **SBC:** cargo único no monetario de **C$150.000 en Q3 FY26** [H10], que bajó el margen bruto (59%) y el operativo (33%).
  [I] Por la convención del modelo, la SBC es gasto. Como fue un otorgamiento puntual, el SBC recurrente parece bajo
  (<1% de las ventas). Con 2,5 M de acciones reservadas, puede haber más otorgamientos.
- **Margen bruto en baja:** de 65-66% a 61% (Q2) y 59% (Q3) [H8-H10]. La compañía solo explicó el efecto de la SBC en Q3.
  [I] Q2 cayó sin SBC informada: puede ser más personal o infraestructura en la nube. Hay que vigilarlo.
- **Impuestos:** en Q2 FY25 hubo retenciones de un cliente extranjero [H11]. Eso deprimió la utilidad neta de Q2 FY25 y
  explica que la de Q2 FY26 suba 18% con un EBIT +2%. [I] Distorsiona la comparación a/a, no el TTM.
- **Intereses:** [I] la caja (~C$8-11 M) genera ingresos financieros que están en la utilidad neta pero no en el EBIT.
  En la ficha, se separan y la caja se suma aparte.
- **Moneda:** [I] con más del 95% en USD, la suba del USD/CAD infla las ventas en CAD. No encontré el efecto cambiario
  cuantificado.
- Históricos: en FY2020, la cancelación del plan de bonos de largo plazo (pérdida reportada) [H1][H2]. En FY2021, el
  beneficio por la ausencia de ese devengamiento [H1].

## 5. Historia: ROIC, márgenes y crecimiento

- **CAGR de ventas:** FY2019-FY2025: 11,5% [I] (4,12 → 7,89 M). FY2021-FY2025: 12,2% [I]. TTM: +10,4%.
- **Utilidad neta:** FY2021-FY2025: 1,27 → 2,49 M, un CAGR de ~18% [I]. Un agregador informa un crecimiento del BPA a
  5 años de 17,6%.
- **Margen neto:** 25,5% (FY21) → 25,8% (FY22) → 26,5% (FY23) → 30,6% (FY24) → 31,5% (FY25) → 29,6% (TTM) [I].
- **Margen EBIT:** ~39% en Q3 FY25 [H25]; ~40% en FY2025 [I]; 38,7% TTM. Trimestral: 41% → 44% (Q1 FY26) → 39% → 33%.
- **ROIC:** TradingView da 27% [TV], pero ese número es igual al ROE porque divide por un patrimonio que es mayormente
  caja. [I] Sin la caja, con NOPAT TTM ≈ 3,30 × (1 − 0,265) ≈ C$2,43 M sobre un capital operativo de ~C$0,74 M, el
  ROIC operativo supera el 200%. Un Substack habla de "100%+ ROIC" [H26]. La conclusión: el negocio no necesita capital.
  El ROIC relevante para el modelo es el incremental, y es muy alto.

## 6. Competencia y ventaja

- **Nicho:** software en la nube para toda la cadena del efectivo físico: Currency Controller (bóveda), Cirreon CIT
  (rutas y logística), monitoreo de smart safes, retail, pronóstico y facturación en una sola plataforma. Tiene
  certificación ISO 27001 y SOC 2 [H22].
- **Competidores:** Giesecke+Devrient y Glory en bóvedas; Fiserv en smart safes; Descartes en CIT; software interno de las
  grandes CIT [H21][H23][H15]. El análisis de junio de 2026 dice que la ventaja es "fuerte dentro del nicho, débil frente
  a los tres gigantes", que las grandes transportadoras desarrollan plataformas propias y que los proveedores antiguos se
  retiran [H15].
- **Costos de cambio:** [I] el software corre la operación diaria de bóvedas y rutas (conciliación, auditoría y facturación
  a los bancos). Migrar exige reentrenar a la gente y supone riesgo operativo y regulatorio. La retención se apoya en eso,
  no en contratos (no hay compromiso de largo plazo [H20]). Además, la escala mínima es chica (pocas decenas de empleados)
  y un mercado así no atrae a competidores grandes.
- [I] Ventaja: nicho chico, sin rivales especializados en la nube y con costos de cambio altos. El techo lo ponen el
  tamaño del mercado (CIT independientes y bóvedas regionales en EE.UU.) y la integración vertical de las grandes CIT.
  Para la regla de CAP, una ventaja de 7-10 años parece razonable, pero no está documentada como franquicia (no aplicar
  CAP ≥ 20).

## 7. Gerencia, controlantes, insiders y liquidez

- **CEO:** Jason Siemens, en el cargo desde 2021 [H27]. Tiene ~688.670 acciones (2,56%), según MarketScreener [H28].
- **Presidenta del directorio:** Nicole Sparks, hija del fundador y presidente anterior K. Barry Sparks, que se retiró el
  31-oct-2024 [H27]. TipRanks menciona su fallecimiento, pero la compañía solo informó el retiro. Michael Robb entró al
  directorio en sep-2024 en reemplazo de Joe Prodan [H27].
- **Controlantes (en transición en 2026):**
  - Antes de la distribución, el patrimonio sucesorio de K. Barry Sparks tenía 8.042.080 acciones (~29,91%) a través de
    Ashley Park Enterprises ULC [H29].
  - 26-ago-2026: transferencia de 2.846.000 acciones a Nicole Sparks (~10,58%) [H29].
  - Stephanie Sparks: vendió 290.900 acciones el 17-sep-2026, le quedan 2.537.400 (~9,44%) y dejó de ser insider [H29].
  - [I] El bloque familiar pasó de ~30% concentrado a participaciones repartidas. Hubo ventas públicas del patrimonio
    sucesorio y de Stephanie, una **oferta sobrante** que pudo pesar sobre el precio en 2026.
- **Topline Capital Management:** tenía ~18%. El 6-feb-2026 anunció la venta de toda su posición. Simply Wall St dice que
  un comprador no revelado tomó un 14%; otra fuente menciona 1,06 M de acciones remanentes (4%) [H30]. Las fuentes no
  coinciden.
- **Liquidez:** volumen promedio de ~9.755 acciones por día (30 días), unos **C$11,6 mil por día** [TV]. El rango de 52
  semanas fue de ~C$0,97 a C$1,65-1,68 [H30]. [I] Armar una posición de C$100 mil llevaría unas 9 ruedas completas de
  volumen. Hace falta un descuento por iliquidez y un tamaño de posición acotado.

## 8. Riesgos, catalizadores y qué vigilar

**Riesgos**
1. Declive secular del efectivo en EE.UU. y Canadá, sobre todo en la parte de bancos y bóvedas [H24].
2. Concentración: un cliente es ~20% de las ventas [H19]. Si lo compra una de las grandes CIT o lo internaliza, las
   ventas caen ~20% de golpe.
3. Integración vertical y software propio de Brink's, Loomis y Garda [H15]. Consolidación de las CIT independientes.
4. Compresión de márgenes: el margen bruto pasó de 66% a 59% en tres trimestres [H8-H10].
5. Gobierno corporativo: sucesión de la familia Sparks, ventas de bloques y microcap en la TSXV con muy poca liquidez.
6. Tipo de cambio: más del 95% de las ventas en USD [H11]. Una apreciación del CAD reduce las ventas reportadas.

**Catalizadores**
1. Resultados de FY2026 (~feb-2027) y posible repetición del dividendo especial o de recompras más grandes (NCIB de
   nov-2026 [H16]).
2. Absorción de la oferta de la familia Sparks y Topline. Entrada de nuevos holders de largo plazo.
3. Expansión con Cirreon CIT y smart safes (venta cruzada en la plataforma) y uso de IA para ganar eficiencia [H8].
4. Opción de venta de la compañía: [I] con caja de C$8 M, sin deuda y un EV de ~C$24 M, es una adquisición fácil para un
   consolidador de software vertical (Constellation u otro).

**Tres cosas a vigilar**
1. **Margen bruto trimestral**: ¿vuelve a 63-65% o se queda cerca de 60%?
2. **Crecimiento orgánico en USD** (sin tipo de cambio) y concentración del cliente principal en el MD&A de FY2026.
3. **Asignación de la caja**: dividendos y recompras frente a acumulación, y cambios en la tenencia de insiders y de la
   familia Sparks.

## 9. Escenarios a 10 años

### 9.1 Parámetros comunes

- **Ventas base:** TTM C$8,52 M (jul-2026) [H/TV].
- **Tasa impositiva:** **26,5%** [I]. Es la tasa combinada general federal más Ontario (sede en Toronto). Hay activos por
  impuesto diferido de solo C$10 mil [H11], así que **no hay pérdidas fiscales relevantes para usar**. La compañía paga
  impuestos y soporta retenciones de clientes extranjeros [H11]. El cociente utilidad neta/EBIT es de ~0,76-0,79,
  coherente con una tasa de 25-29% una vez sumados los ingresos por intereses [I]. Si es CCPC no aplica (cotiza en
  bolsa), así que no hay tasa de pequeña empresa.
- **WACC:** el screen canadiense usa 9,01% (beta acotada a 0,8, Rf 5,01%) [archivo `data/canada_screen.csv`]. [I]
  Propongo además una sensibilidad a 11-12% por tamaño e iliquidez.
- **Caja neta:** ~C$7,9 M; acciones: ~26,9 M. Residual: NOPAT_10 / WACC, sin crecimiento (convención v1).
- **Tasa de inversión incremental (inversión neta/ΔVentas):** el negocio casi no usa capital (D&A ≈ 0, FCF ≥ NOPAT). Uso
  10% (bajista y base) y 15% en el alcista (más producto y ventas) [I].

### 9.2 Escenarios propuestos [I]

| | Bajista | Base | Alcista |
|---|---|---|---|
| Probabilidad | 25% | 50% | 25% |
| Tesis | El efectivo se achica, el cliente principal se va o lo absorbe una CIT grande, y el nicho se encoge. | Sigue ganando participación con CIT y smart safes y frena a medida que se agota la conversión. | La plataforma integrada se vuelve el estándar de las CIT independientes y retail, con venta cruzada y quizás algo de expansión internacional. |
| Crecimiento de ventas, años 1-10 | +3, **−12**, +2, +1, 0, −1, −2, −3, −3, −3 | +10, +9, +8, +8, +7, +6, +5, +4, +3, +3 | +15, +14, +13, +12, +11, +10, +9, +8, +7, +6 |
| Ventas año 10 (C$ M) | 7,05 | 15,66 | 23,05 |
| Margen EBIT sostenible | 32% | 39% | 43% |
| Inversión neta/ΔVentas | 10% | 10% | 15% |
| Valor/acción, WACC 9,0% | C$1,02 | C$1,90 | C$2,67 |
| Valor/acción, WACC 11% | C$0,90 | C$1,58 | C$2,17 |
| Valor/acción, WACC 12% | C$0,85 | C$1,46 | C$1,98 |

- **Valor esperado:** C$1,87 a WACC 9%, C$1,56 a 11% y C$1,44 a 12%, contra un precio de C$1,19. Margen de 57%, 31% y
  21%, respectivamente [I; cálculo propio con la convención FCF del proyecto].
- **Lectura del DCF inverso:** con EV ≈ C$24,0 M y NOPAT TTM ≈ C$2,43 M, el precio equivale a ~9,9x NOPAT. A WACC 9% sin
  crecimiento, el valor ya es de ~C$1,30. El precio descuenta crecimiento cero o levemente negativo (el screen dio
  g implícito de −1,75% [`data/canada_screen.csv`]), a pesar de 6 años de ~11-12% anual.
- Faltan dos descuentos que no están en el modelo: por iliquidez (~C$12 mil por día) y por la sobreoferta de la familia
  Sparks. El margen de seguridad del 20% sigue en pie incluso con WACC 12%, pero apenas.

---

## Fuentes (todas consultadas vía buscador el 2026-12-09)

- [H1] Business Wire, "NamSys Reports Results of Operations for Fiscal 2020", 25-feb-2021. https://www.businesswire.com/news/home/20210225006131/en/
  y "NamSys Terminates Employee Long Term Bonus Plan", 15-ene-2021. https://www.businesswire.com/news/home/20210115005444/en/
- [H2] MarketScreener, "NamSys Inc Reports Earnings Results for the Full Year Ended October 31 2021". https://ca.marketscreener.com/quote/stock/NAMSYS-INC-49479293/news/NamSys-Inc-Reports-Earnings-Results-for-the-Full-Year-Ended-October-31-2021-39513919/
- [H3] newswire.ca, "NamSys Reports Results of Operations for Fiscal 2022". https://www.newswire.ca/news-releases/namsys-reports-results-of-operations-for-fiscal-2022-820307153.html
- [H4] newswire.ca (CNW), "NamSys Reports Results of Operations for Fiscal 2023", 26-feb-2024. https://www.newswire.ca/news-releases/namsys-reports-results-of-operations-for-fiscal-2023-811526599.html
- [H5] Motley Fool, ficha TSXV:CTZ (ventas FY2023). https://www.fool.com/quote/tsxv/ctz/
- [H6] GlobeNewswire, "NamSys Reports Results of Operations for Fiscal 2024", 19-feb-2025. https://www.globenewswire.com/news-release/2025/02/19/3029223/0/en/NamSys-Reports-Results-of-Operations-for-Fiscal-2024.html
- [H7] Newsfile / The Globe and Mail, "NamSys Reports Results of Operations for Fiscal 2025", 25-feb-2026. https://www.newsfilecorp.com/release/285196/NamSys-Reports-Results-of-Operations-for-Fiscal-2025
- [H8] Newsfile, "NamSys Reports First Quarter Results", 27-mar-2026. https://www.newsfilecorp.com/release/290288/NamSys-Reports-First-Quarter-Results
- [H9] The Globe and Mail / Newsfile, "NamSys Reports Second Quarter Results", 26-jun-2026. https://www.theglobeandmail.com/investing/markets/stocks/CTZ-X/pressreleases/3007014/namsys-reports-second-quarter-results/
- [H10] Newsfile, "NamSys Reports Third Quarter Results", 24-sep-2026. https://www.newsfilecorp.com/release/268005/NamSys-Reports-Third-Quarter-Results ;
  Kalkine. https://kalkine.ca/news/announcements/namsys-ctz-posts-16-revenue-growth-in-q3-fiscal-2026-despite-margin-compression-from-share-based-expense ;
  capital.com. https://capital.com/en-int/news/namsys-q3-fy26-net-income-slips-2-to-cad-594-850
- [H11] SEDAR+, estados financieros y MD&A intermedios al 30-abr-2025. https://www.sedarplus.ca/csa-party/records/document.html?id=f0ffd2856e97c435cead76b062455ed64c7de342dcdf2bf79d24eb7087508d6c
- [H12] Presentación y transcripción de la asamblea del 23-abr-2025. https://namsys.com/files/misc/2025-Annual-Meeting-presentation.pdf y https://namsys.com/files/misc/2025-Annual-Meeting-transcript.pdf
- [H13] Presentación de la asamblea del 12-may-2023. https://namsys.com/files/misc/2023-Annual-Meeting-presentation.pdf
- [H14] 50yearportfolio (Substack), "NamSys Inc.: 15%+ EPS Growth at 12x P/E". https://50yearportfolio.substack.com/p/namsys-inc-15-rev-growth-at-12x-pe
- [H15] thestockstories (Substack), "Cloud software for the business of physical cash", ~jun-2026. https://thestockstories.substack.com/p/cloud-software-for-the-business-of
- [H16] Comunicados de NCIB (nov-2026, 2025 y 2024): https://stockanalysis.com/news/pr/336211-namsys-announces-normal-course-issuer-bid/ ;
  https://newswire.ca/news-releases/namsys-inc-announces-normal-course-issuer-bid-886162620.html
- [H17] Newsfile, "NamSys Announces Updates to its Stock Option Plan", may-2025. https://www.newsfilecorp.com/release/252997/NamSys-Announces-Updates-to-its-Stock-Option-Plan
- [H18] Newsfile, "NamSys Inc. Announces Special Dividend", feb-2026. https://www.newsfilecorp.com/release/285333/NamSys-Inc.-Announces-Special-Dividend
- [H19] Estados financieros FY2024 (notas de riesgo de crédito y concentración). https://news.futunn.com/resource/10518822
- [H20] namsys.com, "Why NamSys". https://namsys.com/why-namsys/
- [H21] Transcripción de la actualización a inversores de 2018. https://namsys.com/files/misc/namsys-2018-investor-update-transcript.pdf
- [H22] namsys.com, Solutions. https://namsys.com/solutions/
- [H23] The Superinvestors of Augustusville (Substack), "Namsys Inc". https://augustusville.substack.com/p/namsys-inc
- [H24] easyvalue (Substack), "Fast-Growing Software Company, 9x FCF, Buying Back Shares". https://easyvalue.substack.com/p/fast-growing-software-company-9x
- [H25] Comunicado del Q3 FY2025, 25-sep-2025 (margen operativo de 39%, caja de 9.545.050), vía buscador.
- [H26] 50yearportfolio, página principal. https://50yearportfolio.substack.com/
- [H27] GlobeNewswire, "NamSys Inc. Announces Chairman's Retirement", 31-oct-2024. https://www.globenewswire.com/news-release/2024/10/31/2973092/0/en/NamSys-Inc-Announces-Chairman-s-Retirement.html ;
  newswire.ca, "Announces Board Changes". https://www.newswire.ca/news-releases/namsys-inc-announces-board-changes-830837375.html
- [H28] MarketScreener, accionistas. https://www.marketscreener.com/quote/stock/NAMSYS-INC-49479293/company-shareholders/
- [H29] Comunicados de alerta temprana (Early Warning) de 2026: https://www.accessnewswire.com/newsroom/en/business-and-professional-services/early-warning-press-release-dispositions-by-the-estate-of-kennet-1208532 ;
  http://www.torontotelegraph.com/news/279268620/early-warning-press-release-transfer-of-common-shares-in-namsys-inc-by-the-estate-of-kenneth-barry-sparks-to-nicole-sparks ;
  https://faqsir.com/news/stephanie-sparks-disposes-of-290900-namsys-shares
- [H30] Topline: https://finanzwire.com/article/topline-capital-management-cve-ctz-topline-capital-management-reduces-stake-in-namsys-inc-S3NETqX2nb4 ;
  rango de 52 semanas: https://simplywall.st/stocks/ca/software/tsxv-ctz/namsys-shares
