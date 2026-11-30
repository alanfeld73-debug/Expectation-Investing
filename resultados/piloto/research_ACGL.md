# Arch Capital Group (ACGL): brief para escenarios de Expectations Investing

Fecha: 30-nov-2026. Precio de referencia: USD 110,33; capitalización USD 35,9 mil M (caché TradingView `data/tv_sp500_2026-11-30.json`).
Modelo previsto: EQUITY (utilidad neta normalizada que crece, con ROE sobre el capital incremental).

**Cómo leer este brief**
- **[H]** = hecho, con fuente y fecha. **[I]** = inferencia o cálculo mío.
- Fuente principal: los comunicados de resultados (8-K, Exhibit 99.1) y los suplementos financieros (Exhibit 99.2) de Arch en sec.gov. Los bajé con `curl` desde www.sec.gov/Archives, porque WebFetch no resolvía ese dominio. También usé el XBRL de data.sec.gov (companyfacts, CIK 0000947484) y los 8-K del período.
- Transcripciones de las llamadas: no pude abrirlas. La red bloqueó los sitios de transcripciones, archgroup.com y q4cdn.com. Lo que cito de las llamadas sale de resúmenes de prensa y lo marco **(secundaria)**.
- Montos en millones de USD salvo aclaración. "Utilidad operativa" = after-tax operating income available to common shareholders, la definición no GAAP de Arch.

---

## 1. Resultados recientes

### 1.1 Consolidado: FY2024, FY2025 y últimos 4 trimestres

| Período | Primas brutas emitidas (GPW) | Primas netas emitidas (NPW) | Primas netas devengadas (NPE) | Resultado técnico (UW income) | Combined ratio | CR sin cat ni PYD | Utilidad neta común | Utilidad operativa | ROE operativo (anualiz.) | BVPS al cierre |
|---|---|---|---|---|---|---|---|---|---|---|
| FY2024 | 21.511 | 15.732 | 15.100 | 2.661 | 82,5% | 78,6% | 4.272 | 3.542 | 18,9% | 53,11 |
| **FY2025** | **22.878** | **16.476** | **17.065** | **2.933** | **82,8%** | **80,4%** | **4.359** | **3.700** | **17,1%** | **65,11** |
| 3T25 | 5.410 | 3.964 | 4.285 | 871 | 79,8% | 80,5% | 1.340 | 1.042 | 18,5% | 62,32 |
| 4T25 | 4.809 | 3.649 | 4.255 | 827 | 80,6% | 79,5% | 1.228 | 1.092 | 18,9% | 65,11 |
| 1T26 | 6.425 | 4.348 | 3.986 | 728 | 81,7% | 82,3% | 1.037 | 901 | 15,4% | 66,19 |
| 2T26 | 6.126 | 4.049 | 3.985 | 657 | 83,5% | 82,5% | 1.047 | 893 | 15,3% | 68,04 |
| 3T26 | 5.391 | 3.845 | 4.014 | 702 | 82,5% | 81,2% | 1.025 | 910 | 16,0% | 67,90 |
| **TTM a sep-26** [I, suma 4T25-3T26] | **22.751** | **15.891** | **16.240** | **2.914** | **82,1%** [I] | ~81,4% [I] | **4.337** | **3.796** | **16,4%** [I] | 67,90 |
| 9M26 vs 9M25 | 17.942 vs 18.069 (-0,7%) | 12.242 vs 12.827 (-4,6%) | 11.985 vs 12.810 (-6,4%) | 2.087 vs 2.106 | 82,6% vs 83,6% | 82,0% vs 80,8% | 3.109 vs 3.131 | 2.704 vs 2.608 | 15,8% vs 16,2% | — |

Fuentes [H]: comunicados 3T25 (27-oct-2025), 4T25 (9-feb-2026), 1T26 (28-abr-2026), 2T26 (28-jul-2026) y 3T26 (27-oct-2026), y los suplementos financieros al 31-dic-2025 y al 30-sep-2026.
- [I] Calculé el CR del TTM como 1 - UW income / NPE (este método reproduce el 82,8% de FY2025). El ROE del TTM es 3.796 sobre el patrimonio común promedio de los 4 trimestres (23.115).
- [H] Utilidad operativa por acción: USD 9,84 en FY2025 (FY2024: 9,28). **TTM: USD 10,71** [I: 2,98 + 2,50 + 2,56 + 2,67]. Utilidad neta por acción: USD 11,60 en FY2025 y USD 8,89 en 9M26.
- [H] Ingreso neto por inversiones antes de impuestos: 1.625 en FY2025 (FY2024: 1.495) y 1.710 en el TTM [I]. Fue de 451 en el 3T26, con un rendimiento a costo amortizado de 4,09%.

### 1.2 Por segmento

**FY2025 vs FY2024** [H, suplemento 31-dic-2025, p. 11-12]

| Segmento | GPW 2025 | GPW 2024 | NPE 2025 | NPE 2024 | UW income 2025 | CR 2025 | CR 2024 | CR 2025 sin cat ni PYD [I] |
|---|---|---|---|---|---|---|---|---|
| Seguros | 10.435 | 9.053 | 7.771 | 6.627 | 375 | 95,2% | 94,8% | ~91,0% |
| Reaseguro | 11.149 | 11.112 | 8.122 | 7.242 | 1.558 | 80,8% | 83,2% | ~76,7% |
| Hipotecario (MI) | 1.305 | 1.351 | 1.172 | 1.231 | 1.000 | 14,6% | 12,6% | ~35,9% (sin PYD) |

[I] El CR sin cat ni PYD resulta de restar la carga cat y sumar el impacto del PYD (ambos en puntos de CR) del cuadro "Selected Information on Losses".
[H] En 2025 el segmento de seguros creció por la consolidación de los 12 meses del negocio MCE (Allianz), adquirido el 1-ago-2024. En 2024 había sumado solo 5 meses.

**Trimestres (4T25 a 3T26)** [H, comunicados trimestrales y suplemento 3T26]

| Segmento | Métrica | 4T25 | 1T26 | 2T26 | 3T26 | TTM [I] | 3T26 vs 3T25 |
|---|---|---|---|---|---|---|---|
| Seguros | GPW | 2.542 | 2.697 | 2.603 | 2.766 | 10.608 | +7,8% |
| | NPE | 1.973 | 1.871 | 1.880 | 1.937 | 7.661 | -1,6% |
| | CR | 94,0% | 96,5% | 98,5% | 94,4% | ~95,8% | +1,0 pp |
| | CR sin cat ni PYD | 90,8% | 92,7% | 91,6% | 89,2% | — | -2,1 pp |
| Reaseguro | GPW | 1.944 | 3.414 | 3.202 | 2.313 | 10.873 | -8,0% |
| | NPE | 1.992 | 1.831 | 1.820 | 1.807 | 7.450 | -10,3% |
| | CR | 77,0% | 75,9% | 77,5% | 78,3% | ~77,2% | +2,2 pp |
| | CR sin cat ni PYD | 74,9% | 78,1% | 79,9% | 78,4% | — | +1,6 pp |
| Hipotecario | GPW | 326 | 316 | 324 | 316 | 1.282 | -4,2% |
| | NPE | 290 | 284 | 285 | 270 | 1.129 | -10,3% |
| | CR | 13,7% | 22,3% | 22,8% | 25,5% | ~21,0% | +12,0 pp |
| | CR sin PYD | 34,0% | 42,2% | 39,8% | 41,6% | — | +8,9 pp |

- [H] Seguros, 3T26: ajustando por la no renovación de programas heredados de MCE, las NPW habrían crecido 5,8%, con fuerte crecimiento internacional. En el 2T26 habrían caído 1,8% y en el 1T26 habrían subido 1,1%.
- [H] Reaseguro, 2T26 y 3T26: las NPW cayeron 10,4% y 9,3% "en parte por no renovaciones y reducción de participaciones", más retrocesión adicional en el 2T26. En el 1T26 la caída de NPW (-6,0%) vino de un menor volumen de property cat suscripto al 1-ene.
- [H] Hipotecario, 3T26: las primas bajaron por menores primas mensuales de MI primario en EE.UU. y menos CRT, en parte compensadas por el negocio internacional. El gasto subió por menores comisiones de cesión.

### 1.3 Valor libro por acción (BVPS) y su crecimiento [H, suplemento 3T26, p. 34]

| Fecha | BVPS | BV tangible por acción | BV tangible ajustado (sin AOCI) | Acciones (M) | AOCI |
|---|---|---|---|---|---|
| 31-dic-2024 | 53,11 | — | — | 376,4 | — |
| 30-sep-2025 | 62,32 | 58,86 | 58,86 | 367,3 | 0 |
| 31-dic-2025 | 65,11 | 61,71 | 61,70 [I] | 359,0 | +5 |
| 31-mar-2026 | 66,19 | 62,82 | — | 352,9 | -333 |
| 30-jun-2026 | 68,04 | 64,62 | 65,84 | 341,0 | -413 |
| 30-sep-2026 | **67,90** | **64,43** | **67,72** | 326,4 | **-1.076** |

- [H] Crecimiento del BVPS: +22,6% en 2025 (+13,1% en 2024) y **+4,3% en lo que va de 2026** (9M). En el 3T26 bajó 0,2% por el alza de tasas: la variación de no realizadas de bonos AFS fue de -657 y el retorno total del portafolio, -0,42%.
- [I] Interanual, el BVPS pasó de 62,32 a 67,90 (+9,0%). El BV tangible sin AOCI pasó de 58,86 a 67,72 (**+15,0%**), que se acerca más al ROE económico. La AOCI negativa (-1.076) se recupera con el paso del tiempo (duración de 3,25 años) si las tasas no suben más.
- [H] Arch no paga dividendo ordinario. El BVPS más los dividendos acumulados creció 15,9% anual compuesto entre 2001 y 2025, según la presentación a inversores (resumen de Quartr, **secundaria**).

---

## 2. Ítems a normalizar

### 2.1 Pérdidas catastróficas (cat), antes de impuestos, netas de reaseguro y de primas de reinstalación [H, suplementos]

| Período | Seguros | Reaseguro | Total | % de NPE total |
|---|---|---|---|---|
| FY2024 | 304 | 793 | 1.097 | 7,3% |
| FY2025 | 342 | 595 | 937 | 5,5% (1T25: 547 por los incendios de California) |
| 4T25 | 64 | 100 | 164 | 3,9% |
| 1T26 | 79 | 95 | 174 | 4,4% |
| 2T26 | 151 | 50 | 201 | 5,1% |
| 3T26 | 110 | 124 | 234 | 5,8% |
| **TTM** [I] | 404 | 369 | **773** | **4,8%** (5,1% de la NPE de P&C, 15.111) |

- [H] Las pérdidas cat de 2026 incluyen pérdidas por el **conflicto de Irán** (guerra y violencia política, en especial en Londres), clasificadas como cat de origen humano. Según el CFO, "la mayoría" de la cat de seguros del 2T26 vino de Irán (**secundaria**: Business Insurance y Nasdaq/GuruFocus). Arch no publicó el monto. El 3T26 tuvo además primas devengadas incrementales por el conflicto (comunicado 3T26).
- [H] No encontré una carga cat esperada ("cat load") publicada por Arch para 2026.
- [I] Como carga normal propongo **6,5% de la NPE de P&C**, entre el 7,3% de 2024 y el 5,5% de 2025. Para el TTM son unos 980, contra 773 reales: el TTM está **favorecido en unos 210 antes de impuestos (~175 después)**. Rango de sensibilidad: 5,5% a 7,5%.

### 2.2 Desarrollo favorable de reservas de años anteriores (PYD), impacto neto en el resultado técnico [H, suplementos]

| Período | Seguros | Reaseguro | Hipotecario | Total |
|---|---|---|---|---|
| FY2024 | 25 | 184 | 306 | 515 |
| FY2025 | 15 | 263 | 249 | 527 |
| 4T25 | 1 | 58 | 59 | 118 |
| 1T26 | 8 | 136 | 56 | 200 |
| 2T26 | 21 | 95 | 49 | 165 |
| 3T26 | 9 | 126 | 44 | 179 |
| **TTM** [I] | 39 | 415 | 208 | **662** (~4,1% de la NPE) |

- [H] En MI, el PYD viene de "tasas de cura mejores a lo esperado" y **va bajando**: 306 → 249 → 208 en el TTM. En reaseguro subió fuerte en 2026: 357 en 9M26 contra 205 en 9M25.
- [I] Arch tuvo PYD favorable todos los años del período revisado, así que una parte parece recurrente (reservas conservadoras). Pero el PYD del TTM está por encima de 2024-2025 y en el blando del ciclo tiende a achicarse. Como normalización base propongo **conservar un tercio (~220) y quitar ~440 antes de impuestos (~370 después)**.

### 2.3 Resultados de inversiones fuera de la utilidad operativa [H, conciliaciones]

| Ítem (antes de impuestos) | FY2024 | FY2025 | 4T25 | 1T26 | 2T26 | 3T26 | TTM [I] |
|---|---|---|---|---|---|---|---|
| Ganancias (pérdidas) realizadas netas, incluye cambios de valor razonable de acciones y derivados | 197 | 464 | 22 | -87 | -17 | -99 | **-181** |
| Participación en fondos por método de participación (equity method) | 580 | 504 | 155 | 160 | 196 | 224 | **735** |
| Diferencia de cambio | 75 | -128 | -6 | 21 | 10 | 18 | 43 |
| Costos de transacción y otros | -81 | -75 | -26 | -18 | -32 | -17 | -93 |

- [H] Las no realizadas de bonos AFS no pasan por resultados: van a la AOCI (-1.066 en 9M26; +629 en 9M25).
- [H] Arch excluye de la utilidad operativa el resultado por **método de participación**, pero según el suplemento son, en buena parte, fondos que invierten en renta fija. Los activos bajo ese método son 7.126 (14,5% de los activos invertibles al 30-sep-2026).
- [I] Para una utilidad "normal" en el modelo EQUITY conviene **sumar una parte de ese resultado**, porque es recurrente aunque volátil. Base: 600 antes de impuestos (~505 después), contra 735 en el TTM. Las realizadas y la diferencia de cambio se normalizan en cero.

### 2.4 Adquisiciones
- [H] **Corrección de fecha:** el negocio de Allianz en EE.UU. (U.S. MidCorp and Entertainment, "MCE") **se cerró el 1-ago-2024, no en 2025**, por USD 450 M en efectivo (10-Q; 8-K del 1-ago-2024). Al anunciarlo, Arch estimó unos USD 1,4 mil M anuales de primas devengadas incrementales; la GPW 2023 del negocio fue de USD 1,7 mil M (presentación a inversores, abr-2024).
- [H] Efectos contables de MCE:
  - Amortización de intangibles: 235 en FY2024, 193 en FY2025, y 30 en el 3T26 contra 49 en el 3T25. Va en baja. Está dentro de la utilidad operativa.
  - Costos de transacción: 81 en 2024, 75 en 2025 y 67 en 9M26. Están fuera de la utilidad operativa.
  - En el 4T24, la contabilidad de compra bajó el ratio de gastos de seguros unos 290 pb (no reconocimiento de DAC).
  - En 2026 Arch está dejando de renovar programas heredados de MCE, lo que resta 3 a 4 pp al crecimiento de NPW de seguros.
- [H] **Nueva adquisición pendiente:** el 30-oct-2026 Arch Insurance North America firmó la compra de **Premier Dealer Services** (productos F&I para concesionarios de autos, Ohio). Precio no informado; cierre esperado para fin de 2026 (8-K del 30-oct-2026).
- [I] Por el tamaño probable, PDS no debería mover la utilidad consolidada. Es un negocio de servicios y comisiones con poca intensidad de capital.

### 2.5 Otros ítems
- [H] **Impuestos:** desde 2025 rige el impuesto corporativo de Bermudas (15%). Los créditos fiscales reembolsables de Bermudas (QRTC) se registran como menor gasto operativo: bajaron los ratios de gastos de reaseguro y seguros y los gastos corporativos (5 en el 3T26 contra 28 en el 3T25). La tasa efectiva sobre la utilidad operativa fue de 15,4% en el 4T25, 14,8% en el 1T26, 15,1% en el 2T26 y 15,8% en el 3T26.
- [H] **Intereses:** emisión de USD 2.000 M en jun-2026 (600 al 5,25% con vencimiento 2036 y 1.400 al 5,95% con vencimiento 2056). Con eso recompraron 418 de notas 2043/2046 y repagarán 500 de notas al 4,011% que vencen el 15-dic-2026. El gasto por intereses pasó de 37 en el 3T25 a **62 en el 3T26**.
- [I] El gasto por intereses quedaría en ~250 anuales, contra unos 180 en el TTM. Ajuste de unos -70 antes de impuestos.
- [H] **Afiliadas operativas** (Somers, Coface): 180 en FY2025 y 33 en el 3T26 (62 en el 3T25). Están dentro de la utilidad operativa.

### 2.6 Utilidad "normal" estimada [I, cálculo mío]

| Concepto (después de impuestos, tasa 15,8%) | Conservador | Base | Optimista |
|---|---|---|---|
| Utilidad operativa TTM | 3.796 | 3.796 | 3.796 |
| Carga cat normal (7,5% / 6,5% / 5,5% de la NPE de P&C, contra 773) | -303 | -176 | -49 |
| PYD (conservar 0 / 1/3 / 1/2 del TTM) | -557 | -372 | -279 |
| Resultado por método de participación (50% / 600 / 100% del TTM) | +309 | +505 | +619 |
| Intereses al ritmo actual | -57 | -57 | -57 |
| **Utilidad neta normal** | **~3.190** | **~3.700** | **~4.030** |
| ROE sobre el patrimonio común al 30-sep-26 (22.162) | 14,4% | 16,7% | 18,2% |
| Utilidad por acción (326,4 M de acciones) | 9,8 | 11,3 | 12,3 |

- [I] Esta es la utilidad normal **a primas y márgenes del TTM**. No incorpora lo que ya se ve hacia adelante: NPE cayendo ~6% anual y CR sin cat ni PYD 1 a 2 pp peor que un año atrás (ver sección 5).
- [I] **Qué descuenta el precio** (lectura del paso 1, simplificada). Costo del equipo según la convención del proyecto: Rf 4,91% (DGS10, 24-nov-2026) + beta acotada 0,8 × 5% = **8,9%**. La beta de 5 años de TradingView es 0,20, así que aplica el piso. Con cero crecimiento, el precio (capitalización de 35,9 mil M) equivale a una utilidad perpetua de ~3,2 mil M (~USD 9,8 por acción) o a un ROE sostenible de ~14,5% con P/B 1,62×. **Es decir, el mercado paga aproximadamente el escenario conservador.** P/U operativa TTM: 10,3×. P/BV tangible: 1,71×.

---

## 3. Ciclo de precios en P&C y reaseguro

**Reaseguro property cat**
- [H] Renovación al 1-ene-2026:
  - Índice global de rate-on-line de Guy Carpenter: **-12%** (EE.UU. -12%, Europa -15%).
  - Howden Re, ajustado por riesgo: **-14,7%** (contra -8% en 2025), la mayor baja anual desde 2014. Retro -16,5%.
  - Jefferies esperaba -15% a -20% (Artemis, Reinsurance News, Howden, ene-2026).
- [H] Renovaciones de mitad de año (1-jun y 1-jul de 2026):
  - Índice global de Guy Carpenter: **-16% en el año**. EE.UU. -16%, la mayor baja desde 2014; Asia-Pacífico -19%.
  - Aon: -15% a -25% ajustado por riesgo en EE.UU.
  - Gallagher Re: -20% a -25% o más en las mejores cuentas de Norteamérica.
  - Fitch: hasta -25% en cuentas sin siniestros; hasta -5% en cuentas con siniestros (Artemis, Insurance Journal, jul-2026).
  - El capital de reaseguro llegó a un récord de ~USD 790 mil M y el capital alternativo superó los 144 mil M (jun-2026).
- [H] Hacia 2027, Fitch mantiene la perspectiva "deteriorating": espera más bajas de property cat en 2027, aunque menores que en 2026, y condiciones más laxas (límites, definiciones de evento, agregados). Hannover Re anticipa una desaceleración de las bajas al 1-ene-2027 (Fitch y Reinsurance News, ago/sep-2026).

**Seguro comercial (primario)**
- [H] Marsh Global Insurance Market Index, 3T26:
  - Compuesto: **-5%**, noveno trimestre seguido de baja.
  - Property: **-10%** global (-12% en el 2T, -9% en el 1T). EE.UU. -10%.
  - Casualty: **+1%** global, con EE.UU. **+6%** (+7% en el 2T).
  - Cyber: -4%. Financial & professional lines: -3%.
  - Marsh ve "señales tempranas de estabilización" (Marsh, oct-2026).

**Lo que dice Arch** (**secundaria** salvo indicación)
- [H] En el comunicado del 3T26 el CEO describe un "mercado en transición, con condiciones cada vez más desparejas".
- [H] En la llamada del 2T26:
  - Property cat de mitad de año con bajas "de mediados de la decena".
  - Property de middle market aguanta mejor; property grande y E&S, con bajas de dos dígitos.
  - Casualty y middle market con aumentos de tarifa todavía. Crecimiento en E&S casualty, construcción y national accounts.
  - Casualty de reaseguro atractivo en nichos, con términos más difíciles (Nasdaq y GuruFocus, jul-2026).
- [H] En la llamada del 3T26: la abundancia de capacidad y la baja de tarifas de property reinsurance limitan el crecimiento; el pricing de casualty de seguros sigue atractivo; ven el conflicto de Irán como oportunidad en guerra marítima y terrestre (Business Insurance, Insurance Business y Quartr, oct-2026).
- [H] No encontré una guía cuantitativa de crecimiento de primas para 2027.

**Crecimiento de primas esperado** [I]
- Reaseguro: con property cat a -15% o -20% acumulado y Arch reduciendo participaciones, una NPE de reaseguro **-5% a -10% en 2027** parece razonable si no hay un gran evento.
- Seguros: +0% a +5%, con casualty de EE.UU. e internacional compensando property y el run-off de programas MCE.
- MI: plano a levemente negativo.
- Consolidado: NPE 2027 entre -5% y +1%, contra 16.240 en el TTM. Consenso de ventas del próximo año fiscal en TradingView: ~16,2 mil M (caché `tv_sp500_2026-11-30`).

---

## 4. Posición competitiva

- **Disciplina de suscripción / gestión del ciclo** [H]:
  - Arch creció fuerte en el mercado duro: GPW de 18.403 (2023) a 22.878 (2025).
  - Ahora achica reaseguro y retrocede más: NPW/GPW de 68,2% en 9M26 contra 71,0% en 9M25.
  - El CEO repite que prioriza "retornos ajustados por riesgo de largo plazo" sobre volumen.
  - La presentación a inversores dice que Arch genera "2x la creación de valor promedio de sus pares con 83% de la volatilidad" y que USD 100 invertidos en 2001 eran 3.526 a 2025, por encima del S&P 500 y del índice P&C del S&P 500 (**secundaria**, Quartr).
- **Combined ratio frente a pares** (FY2025, **secundaria** salvo Arch) [H]:

| Compañía | CR 2025 |
|---|---|
| Arch | 82,8% (seguros 95,2%, reaseguro 80,8%) |
| W. R. Berkley | 90,7% |
| RenaissanceRe | 87,2% (15,3 pp de eventos grandes) |
| Everest | 98,6% (fortalecimiento de reservas) |

  - No encontré una serie de 10 años de CR frente a pares de fuente primaria.
  - [I] El CR consolidado de Arch está distorsionado a la baja por el MI (CR 15-25%). El segmento de seguros (95-96%) **no es mejor que Berkley**; la ventaja está en reaseguro y en MI.
- **Segmento hipotecario (MI)** [H, suplemento 3T26]:
  - Exposición:
    - Seguro en vigor (IIF) primario en EE.UU.: 285,5 mil M.
    - Riesgo en vigor (RIF): 73,6 mil M, contra 75,0 mil M en sep-2025. FICO ponderado 751; LTV ponderado 93,2%.
    - Pólizas en vigor: 1,027 M, contra 1,067 M un año antes, en baja.
  - Producción:
    - NIW: 13,6 mil M en el 3T26 (15,6 en el 2T26; 13,0 en el 3T25), 95% compras.
  - Morosidad:
    - Tasa de mora: **2,20%** al 30-sep-2026, contra 2,07% en jun-2026 y 2,17% en dic-2025.
    - Préstamos en mora: 22.608, contra 21.821 en sep-2025.
    - Las cosechas 2022-2024 muestran moras de 1,7% a 2,4%, por encima de dic-2025.
    - Reservas netas de MI: 346.
  - El PYD de MI se achica y el CR sin PYD subió de 32,7% a 41,6% interanual.
  - Arch cita tasas hipotecarias por encima de 7% que frenan originaciones (**secundaria**).
  - Pares 3T26: MGIC con NIW de 17,1 mil M; NMI con persistencia de 80,8% (**secundaria**).
  - [I] El MI sigue muy rentable (UW income TTM 892, ~23% del resultado técnico), pero está en una fase de normalización: más mora, menos liberación de reservas y menos volumen. Es el segmento más expuesto a una recesión con desempleo.
- **Ingresos por inversiones según tasas** [H]:
  - Activos invertibles: 49.208 al 30-sep-2026. Renta fija 67,6%, AA-/Aa3, duración 3,25 años.
  - Rendimiento a costo amortizado: 4,09% en el 3T26 (4,22% en el 4T25; 3,91% en el 2T26).
  - El ingreso neto por inversiones creció por mayores activos (flujo operativo de 6.172 en 2025 y 4.269 en 9M26).
  - [I] Con Rf a 10 años en ~4,9%, la reinversión se hace por encima del rendimiento en libros, un leve viento a favor. Pero los activos dejan de crecer si las recompras superan la utilidad y las primas caen.

---

## 5. Value triggers: qué puede revisar las expectativas [I, magnitudes mías salvo indicación]

Base de cálculo: NPE de P&C TTM de 15.111; NPE total de 16.240; patrimonio común de 22.162; tasa impositiva de 15,8%.

| Trigger | Hacia arriba | Hacia abajo | Sensibilidad aproximada |
|---|---|---|---|
| **Crecimiento de primas** | Un gran evento cat (huracán de USD 60-100 mil M o más de pérdida de mercado) endurece property cat al 1-ene/1-jun-2027; casualty de EE.UU. sigue a +6% | Property cat -10% a -15% más en 2027; la NPE de reaseguro cae 10% o más | 1% de NPE a margen técnico ~18% ≈ +/-30 después de impuestos (0,1 pp de ROE). El efecto volumen es chico; pesa más el margen |
| **CR sin cat ni PYD** | Se estabiliza en ~81% | Sigue empeorando ~1,5 pp por año (81,2-82,5% en 2026 contra 79,5-80,9% en 2025) hasta ~85% en 2028 | 1 pp de CR en P&C ≈ 151 antes / 127 después de impuestos ≈ **0,6 pp de ROE** |
| **Cat** | Otro año con carga menor a 5% | Año pesado (2017/2024): 9-10% de la NPE de P&C | Cada 1 pp de carga cat ≈ 127 después de impuestos |
| **PYD** | Reaseguro sigue liberando ~400 por año | El PYD se va a cero (las cosechas blandas 2026-2027 no tendrán colchón) | Hasta -557 después de impuestos ≈ **-2,5 pp de ROE** |
| **MI** | Mora estable, cura alta | Recesión: mora a 3-4%, CR de MI a 50-60% | CR de MI de 21% a 50% ≈ -330 antes / -275 después de impuestos |
| **Tasas** | Rf sube y se sostiene: +100 pb sobre ~49 mil M ≈ +490 antes de impuestos en régimen (~1/3 por año por la duración de 3,25 años) | Bajan las tasas | +/-100 pb ≈ **+/-1,9 pp de ROE** en régimen. Pérdida de AOCI de corto plazo: ~1.000-1.100 por cada +100 pb (duración 3,25 × 33 mil M), ~0,7% del BV |
| **ROE incremental** | Arch reinvierte en casualty y E&S a ROE ≥ 15% | Recompra a P/B 1,6-1,7×: ROE efectivo de la recompra = ROE ÷ P/B ≈ 10% con ROE de 16,5% | Clave para el modelo EQUITY: el capital incremental "rinde" el ROE de la recompra |

[I] **Lectura**: el precio (ROE implícito de ~14,5% sin crecimiento) ya descuenta una baja del ROE operativo desde el ~16% actual. Para que las expectativas suban hace falta que el blando sea corto o que una cat grande endurezca precios. Para que bajen, que el CR sin cat ni PYD empeore más de 3 pp y que el PYD desaparezca a la vez.

---

## 6. Asignación de capital [H]

| Concepto | 2024 | 2025 | 9M26 | TTM [I] |
|---|---|---|---|---|
| Recompras | 24 | 1.889 | **3.382** | **4.180** (~110% de la utilidad operativa TTM) |
| Precio promedio de recompra | — | 88-90 | 94-97 | — |
| Dividendo común | **USD 5/acción especial (1.881), 4T24** | 0 | 0 | 0 |
| Acciones al cierre (M) | 376,4 | 359,0 | 326,4 | -11,1% interanual |

Fuentes: suplementos 31-dic-2025 y 30-sep-2026, y 8-Ks.

- [H] El XBRL del 10-K 2025 etiqueta un dividendo de USD 5 en 2025, pero el suplemento muestra cero dividendos comunes en 2025. Parece un error de etiquetado: el único dividendo especial fue el de dic-2024.
- [H] Autorizaciones de recompra:
  - 19-abr-2026: +3.000 (quedaban ~3.100 disponibles).
  - 5-nov-2026: otros +3.000, con **~3.600 disponibles** a esa fecha.
  - Al 30-sep-2026 quedaban 725 (8-Ks del 20-abr-2026 y del 5-nov-2026).
  - Las acciones en circulación eran 325,5 M al 29-oct-2026 (portada del 10-Q).
- [H] Política declarada (**secundaria**, llamada del 2T26: Coverager, GuruFocus): las recompras son la vía preferida; Arch "podría devolver toda la utilidad si el crecimiento es limitado"; el M&A "es caro en este mercado" y solo se considera si es estratégico.
- [H] Capital y deuda:
  - Capital total: 27.278 al 30-sep-2026.
  - Deuda/capital: 15,7%, contra 10,1% a fin de 2025, por la emisión de jun-2026. Bajará a ~14% al repagar 500 en dic-2026 [I].
  - Preferidas: 830.
- [H] Arch no publica cifras de capital excedente en los comunicados; no encontré un monto oficial.
- [I] Que recompre más que la utilidad, se endeude más y achique reaseguro indica capital excedente relevante. Con utilidad normal de ~3,2-4,0 mil M y crecimiento casi nulo, **la recompra podría seguir en 3-4 mil M por año**, o 9-11% de la capitalización al precio actual.

---

## 7. Qué vigilar en los próximos 12 meses

1. **Renovación de reaseguro al 1-ene-2027** (datos de Guy Carpenter y Howden la primera semana de enero; GPW de reaseguro del 1T27, publicado a fines de abril). Señal: ¿bajas de un dígito, por debajo de las de 2026, o un nuevo -15%?
2. **CR sin cat ni PYD trimestral**. Señal de alarma: consolidado por encima de 83-84%, o seguros por encima de 92%.
3. **PYD en reaseguro y MI**. Si el PYD trimestral cae por debajo de ~100, la utilidad reportada converge al escenario conservador.
4. **Mora de MI** (2,20% en sep-2026) y desempleo en EE.UU. Atención al CR sin PYD de MI por encima de 45%.
5. **Temporada de huracanes 2027** y siniestros de guerra (Irán, guerra marítima).
6. **Tasas largas**: un Rf de 4,9-5,1% sostiene el ingreso por inversiones pero castiga la AOCI y el BVPS de corto plazo.
7. **Ritmo de recompras frente al precio**: con 3.600 de autorización, ¿siguen ~1.000-1.400 por trimestre? A P/B por encima de 1,7× la recompra rinde menos.
8. **Cierre de PDS** y cualquier M&A adicional; **integración de liderazgo**: desde jun-2026 Maamoun Rajeh es el único President (seguros, reaseguro y MI) y David Gansberg dejó la compañía.
9. **Resultados del 4T26 y año 2026** (aprox. feb-2027) y 10-K 2026: carga cat esperada, desarrollo de reservas por cosecha en el triángulo, comentarios de guía.

---

## 8. Fuentes

**Primarias (sec.gov / data.sec.gov)**. Las bajé el 30-nov-2026.
- Comunicado 3T25, 27-oct-2025: https://www.sec.gov/Archives/edgar/data/947484/000094748425000076/ex-991release93025.htm
- Comunicado 4T25 y FY2025, 9-feb-2026: https://www.sec.gov/Archives/edgar/data/947484/000094748426000010/ex-991release123125.htm
- Suplemento financiero al 31-dic-2025: https://www.sec.gov/Archives/edgar/data/947484/000094748426000010/ex-992supplement123125.htm
- Comunicado 1T26, 28-abr-2026: https://www.sec.gov/Archives/edgar/data/947484/000094748426000051/ex-991release33126.htm
- Comunicado 2T26, 28-jul-2026: https://www.sec.gov/Archives/edgar/data/947484/000094748426000118/ex-991release63026.htm
- Comunicado 3T26, 27-oct-2026: https://www.sec.gov/Archives/edgar/data/947484/000094748426000128/ex-991release93026.htm
- Suplemento financiero al 30-sep-2026: https://www.sec.gov/Archives/edgar/data/947484/000094748426000128/ex-992supplement93026.htm
- 8-K de ampliación de recompra, 19/20-abr-2026: https://www.sec.gov/Archives/edgar/data/947484/000094748426000044/acgl-20260419.htm
- 8-K de emisión de notas por USD 2.000 M, 2-jun-2026: https://www.sec.gov/Archives/edgar/data/947484/000094748426000090/ex991pressreleasepricing.htm
- 8-K de tender offers, 2/15/16-jun-2026: https://www.sec.gov/Archives/edgar/data/947484/000094748426000075/ex991pressrelease.htm y https://www.sec.gov/Archives/edgar/data/947484/000094748426000114/ex992pressrelease61626.htm
- 8-K de cambio de liderazgo, 3-jun-2026: https://www.sec.gov/Archives/edgar/data/947484/000094748426000094/exhibit991pressrelease6326.htm
- 8-K de la adquisición de Premier Dealer Services, 30-oct-2026: https://www.sec.gov/Archives/edgar/data/947484/000094748426000140/ex991103026.htm
- 8-K de la carta de crédito con Lloyds, 28-oct-2026: https://www.sec.gov/Archives/edgar/data/947484/000094748426000138/acgl-20261028.htm
- 8-K de la recompra de 3.000 adicionales, 5-nov-2026: https://www.sec.gov/Archives/edgar/data/947484/000094748426000159/acgl-20261105.htm
- 8-K del cierre de la adquisición MCE (Allianz), 1-ago-2024 (visto por búsqueda): https://www.sec.gov/Archives/edgar/data/947484/000094748424000099/exhibit9918124pressrelease.htm
- 10-Q 3T26, 4-nov-2026 (precio de MCE de USD 450 M; acciones en circulación): https://www.sec.gov/Archives/edgar/data/0000947484/000094748426000152/acgl-20260930.htm
- XBRL companyfacts: https://data.sec.gov/api/xbrl/companyfacts/CIK0000947484.json
- Precio y beta: caché local `data/tv_sp500_2026-11-30.json` (TradingView). Rf: `data/rates/DGS10.csv` (FRED, 24-nov-2026).

**Secundarias (leídas vía resultados de búsqueda)**
- Business Insurance, "Arch profits fall as Iran war adds to catastrophe losses" (oct-2026): https://www.businessinsurance.com/arch-profits-fall-as-iran-war-adds-to-catastrophe-losses/
- Business Insurance, "Arch cat losses rise on Iran conflict" (jul-2026): https://www.businessinsurance.com/arch-cat-losses-rise-on-iran-conflict/
- Insurance Business, "Arch grows primary insurance internationally while cutting reinsurance exposure" (oct-2026): https://www.insurancebusinessmag.com/us/news/breaking-news/arch-grows-primary-insurance-internationally-while-cutting-reinsurance-exposure-595248.aspx
- Quartr, resumen de resultados del 3T26: https://quartr.com/events/arch-capital-group-ltd-acgl-q3-2026_o0FsKMvd. Resumen de la presentación a inversores: https://quartr.com/events/arch-capital-group-ltd-acgl-investor-presentation_o0FsyNJb
- Nasdaq, "Arch Capital Group Q2 earnings call highlights" (jul-2026): https://www.nasdaq.com/articles/arch-capital-group-q2-earnings-call-highlights
- GuruFocus, Q2 2026 call highlights: https://www.gurufocus.com/news/8987671/arch-capital-group-ltd-acgl-q2-2026-earnings-call-highlights-strong-earnings-amid-competitive-market-challenges
- Coverager, "Arch favors buybacks over expensive M&A" (2026): https://coverager.com/arch-favors-buybacks-over-expensive-ma/
- Marsh, Global Insurance Market Index 3T26 (oct-2026): https://www.marsh.com/en/about/media/global-commercial-insurance-falls-5-percent-q3-2026.html
- Artemis / Guy Carpenter, renovaciones al 1-ene-2026: https://www.artemis.bm/news/january-reinsurance-renewal-accelerated-softening-drives-double-digit-declines-guy-carpenter
- Artemis / Howden Re, 1-ene-2026: https://www.artemis.bm/news/property-cat-reinsurance-down-14-7-retrocession-down-16-5-at-jan-2026-renewals-howden-re
- Artemis / Guy Carpenter, renovaciones de julio de 2026: https://www.artemis.bm/news/global-and-us-property-cat-rates-down-16-apac-19-after-july-renewals-in-2026-guy-carpenter/
- Insurance Journal, renovaciones de mitad de año 2026 (jul-2026): https://www.insurancejournal.com/news/international/2026/07/02/876137.htm
- Reinsurance News / Fitch, property cat 2027: https://www.reinsurancene.ws/property-cat-reinsurance-rates-set-to-soften-further-in-2027-fitch/
- Insurance Business, "Fitch keeps 'deteriorating' call on reinsurance for 2027" (sep-2026): https://www.insurancebusinessmag.com/reinsurance/news/breaking-news/fitch-keeps-deteriorating-call-on-reinsurance-for-2027-588680.aspx
- W. R. Berkley, resultados FY2025 (26-ene-2026): https://www.businesswire.com/news/home/20260126383511/en/w.-r.-berkley-corporation-reports-fourth-quarter-and-full-year-2025-results/
- Insurance Business, RenaissanceRe FY2025: https://www.insurancebusinessmag.com/reinsurance/news/breaking-news/renaissancere-caps-threeyear-run-with-25-9-roe-doubles-book-value-564521.aspx
- Insurance Business, Everest FY2025: https://www.insurancebusinessmag.com/us/news/breaking-news/everest-sees-yearonyear-slump-in-insurance-and-reinsurance-but-q4-turnaround-564524.aspx
- MGIC, resultados 3T26 (4-nov-2026): https://finviz.com/news/415831/mgic-investment-corporation-reports-third-quarter-2026-results
- NMI Holdings, transcripción del 3T26: https://www.webull.com/news/15873652889707520

**Lo que no encontré o no pude verificar**
- Transcripciones completas de las llamadas del 2T26 y 3T26 (sitios bloqueados): las citas de la gerencia son de prensa.
- Monto de las pérdidas por el conflicto de Irán.
- Carga cat esperada oficial para 2026/2027.
- Guía de crecimiento de primas para 2027.
- Capital excedente cuantificado.
- Serie histórica de CR frente a pares de fuente primaria.
- Precio de compra de Premier Dealer Services.
