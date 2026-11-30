# CVS Health (CVS): research para revisar el margen del screen

Fecha: 30-nov-2026. Convención: [H] = hecho con fuente y fecha; [I] = inferencia propia. Montos en millones de USD salvo aclaración.
Fuentes primarias: 8-K/10-Q/10-K en sec.gov y el XBRL local `data/sec/companyfacts_0000064803.json` (presentado hasta el 04-nov-2026).

## 0. Conclusión
- **Hecho nuevo y material** [H, 8-K 04-nov-2026]: CVS anunció que se separa en dos compañías cotizantes. Se espera completar la separación en el 1S28, libre de impuestos.
  - "CVS Health" (soluciones de salud): Aetna, Caremark, CVS Specialty, Oak Street y Signify.
  - "CVS Pharmacy": ~9.000 farmacias, farmacia por correo, MinuteClinic y Health100.
  - Las dos con grado de inversión y dividendo.
  - El horizonte de 3-5 años del método cruza la separación. Hay que modelar suma de partes, costos varados y dis-sinergias [I].
- **El margen mediano de 10 años (4,20%) es algo optimista, pero no absurdo** [I].
  - La serie mezcla tres compañías distintas: CVS antes de Aetna (2016-2017: 5,8% y 5,2%), CVS con Aetna en la era de márgenes altos de MA (2019-2021: 4,6%-5,2%) y años con deterioros y litigios grandes (2018: 2,1%; 2022: 2,5%; 2024: 2,3%; 2025: 1,2%).
  - TTM GAAP: 3,58%. TTM sin ítems especiales: 3,64%. La guía 2026 implica ~3,6% GAAP.
- **Margen EBIT GAAP sostenible estimado: 3,7% (rango 3,2%-4,1%)**, antes de ítems especiales y con amortización.
  - Con recuperación plena de Aetna hasta su margen objetivo, y la meta de BPA de "mid-teens" a 2028, podría llegar a ~4,0%-4,2%. Ese es el escenario alcista y no el base.

## 1. Cifras FY2025 y TTM a sep-2026

| Concepto | FY2025 | TTM sep-2026 | Fuente |
|---|---|---|---|
| Ventas totales | 402.067 | 420.614 | [H] XBRL; comunicados |
| EBIT GAAP | 4.660 (1,16%) | 15.061 (3,58%) | [H] XBRL |
| EBIT ajustado (sin amortización ni ítems especiales) | 14.443 (3,59%) | 17.098 (4,07%) | [H] comunicados 4T25 y 3T26 |
| Utilidad neta atribuible | 1.768 | 11.037 | [H] XBRL. El 4T25 incluye un beneficio fiscal de 1.928 por "worthless stock deduction" (Omnicare) |
| Utilidad neta TTM sin ese beneficio fiscal | — | ~9.110 | [I] |
| BPA GAAP / ajustado | 1,39 / 6,75 | 9M26: 6,29 / 7,24 | [H] |
| CFO | 10.639 | 18.708 | [H] XBRL |
| Capex | 2.832 | 3.141 | [H] XBRL |
| FCF (CFO - capex) | 7.807 | 15.567 | [I]. El TTM está inflado por capital de trabajo (+3.556 en 9M26) |

**Márgenes por segmento** (resultado operativo ajustado sobre ventas del segmento):

| Segmento | FY2025 | 9M2026 | 3T26 vs 3T25 |
|---|---|---|---|
| Health Care Benefits (Aetna) | 2.939 / 143.354 = 2,1%; MBR 91,2% | 6.379 / 110.364 = 5,8%; MBR 87,8% | 2,5% vs 0,9%; MBR 91,3% vs 92,8% |
| Health Services (Caremark, Oak Street, Signify) | 7.151; 3,8% | 5.328 / 153.996 = 3,5% | 3,9% vs 4,2% |
| Pharmacy & Consumer Wellness (farmacias) | 6.040; 4,3% | 4.307 / 101.303 = 4,3% | 4,6% vs 4,1% |
| Corporativo | -1.687 | -1.513 | |

[H] Comunicados 4T25 (10-feb-2026) y 3T26 (04-nov-2026). El MBR tiene estacionalidad: es bajo en el 1S y alto en el 4T por el rediseño de Part D de la IRA [H].

## 2. Ítems no recurrentes en el TTM (antes de impuestos)

| Ítem | 4T25 | 9M26 | TTM | ¿Dentro del EBIT? |
|---|---|---|---|---|
| Garantía Omnicare (contingencia con el DOJ) | — | 193 | 193 | Sí |
| Costos de integración (Signify, Oak Street) | 17 | 35 | 52 | Sí |
| Pérdidas (ganancias) de capital realizadas | -15 | 26 | 11 | Sí |
| **Subtotal de ítems especiales** | 2 | 254 | **256** | |
| Amortización de intangibles | 483 | 1.298 | 1.781 | Sí (recurrente, no caja) |
| Beneficio fiscal por "worthless stock" (Omnicare) | 1.928 | — | 1.928 | No (impuestos) |

[H] Conciliaciones de los comunicados.

**EBIT normalizado TTM** [I]:
- GAAP sin ítems especiales: 15.061 + 256 = **15.317 (3,64%)**.
- Sin ítems especiales ni amortización: 17.098 (4,07%).

Ajustes adicionales a considerar [I]:
- Desarrollo favorable de reservas de años previos en Aetna: **1.300 en 9M26** [H]. Una parte es normal en la industria, pero es alto. Si la mitad no se repite, el EBIT normalizado baja ~0,15 pp.
- FY2025 tuvo ítems grandes que no están en el TTM pero sí en la serie de 10 años:
  - Deterioro de goodwill de Health Care Delivery (Oak Street): 5.725.
  - Litigios heredados: 1.220.
  - Opioides: 320.
  - Pérdida en activos de Accountable Care: 288.
  - Cierre de clínicas: 83.
  - En 2024: reestructuración de 1.179 [H].
  - Son "no recurrentes" que se repiten casi todos los años.

## 3. Guía 2026-2027 y metas de mediano plazo
- **2026** (04-nov-2026) [H]:
  - Ventas ≥ USD 420 mil M.
  - BPA GAAP ≥ 6,98 (antes 6,84-7,04).
  - BPA ajustado ≥ 8,20 (antes 7,90-8,10).
  - CFO ≥ USD 15,5 mil M (antes ≥11,5).
  - La conciliación usa amortización de 1.730, garantía Omnicare de 193 e integración de 80. Utilidad neta GAAP ≥ 9.002; 1.289 M de acciones.
- **Guía inicial 2026** (Investor Day, 09-dic-2025) [H]:
  - Ventas ≥ 400 mil M; EBIT GAAP 13.260-13.600; EBIT ajustado 15.070-15.410.
  - BPA GAAP 5,94-6,14; BPA ajustado 7,00-7,20.
  - Se subió en cada trimestre.
- **Margen implícito 2026** [I]: utilidad neta ≥9,0 mil M / (1 - ~24,5%) + intereses ~3,0 mil M da un EBIT GAAP de ~14,9 mil M, **~3,55% sobre 420 mil M** (~3,6% sin la garantía Omnicare).
- **2027** [H, fuente secundaria, llamada del 3T26 del 04-nov-2026; verificar en la transcripción oficial]:
  - "Piso" de BPA ajustado de ~USD 8,65 (+5,5%), con recompras solo para compensar dilución.
  - Health Services toca piso en 2027.
  - 340B se estabiliza hacia fines de 2027.
- **Meta de mediano plazo** [H, 09-dic-2025]:
  - CAGR de BPA ajustado "mid-teens" hasta 2028, desde la base 2025 de USD 6,75, lo que da ~USD 10 en 2028 [I].
  - Componentes: Aetna vuelve a márgenes objetivo, Caremark mantiene márgenes atractivos, farmacia sostiene resultados y Health Care Delivery va hacia el equilibrio.

## 4. Cambios estructurales: ¿es representativo el margen de 10 años?

| Año | Ventas (mil M) | EBIT GAAP (mil M) | Margen GAAP | Nota |
|---|---|---|---|---|
| 2016 | 177,5 | 10,39 | 5,8% | antes de Aetna |
| 2017 | 184,8 | 9,54 | 5,2% | |
| 2018 | 194,6 | 4,02 | 2,1% | deterioro de goodwill de LTC/Omnicare [I: dato previo, no verificado aquí] |
| 2019 | 256,8 | 11,99 | 4,7% | primer año con Aetna |
| 2020 | 268,7 | 13,91 | 5,2% | baja utilización por COVID |
| 2021 | 292,1 | 13,31 | 4,6% | |
| 2022 | 322,5 | 7,95 | 2,5% | acuerdo por opioides |
| 2023 | 357,8 | 13,74 | 3,8% | adj ~4,9% [I] |
| 2024 | 372,8 | 8,52 | 2,3% | colapso del margen de MA; adj 3,2% |
| 2025 | 402,1 | 4,66 | 1,2% | goodwill de 5,7 mil M; adj 3,6% |

[H] XBRL. Mediana = 4,20%, la misma del screen.

Factores:
1. **Medicare Advantage** [H]:
   - El MBR de Aetna fue 92,5% en 2024, 91,2% en 2025 y 87,8% en 9M26 (estacional).
   - Tarifa 2027 de CMS: +2,48% (+4,98% con tendencia de riesgo), muy por debajo del 4%-6% que esperaba la industria [H, CMS 06-abr-2026; Fierce, Yahoo].
   - **Estrellas 2027** (pagos 2028): 69% de los afiliados de MA en planes de 4 o más estrellas, contra 81% en la medición anterior [H, 10-Q]. Eso implica menos bonos de calidad en 2028 [I].
   - Afiliación en MA estable en ~4,23 M [H].
   - La tendencia de costo médico sigue elevada: la compañía mantiene una visión "cautelosa" [H].
2. **Salida del exchange individual (ACA) en 2026** [H]: las primas comerciales bajaron -20% en 9M26. En 2025 hubo una reserva por deficiencia de primas de 448 en el exchange y de 471 en Group MA [H, 10-Q].
3. **PBM (Caremark)** [H]:
   - "Mejoras de precio a clientes" continuas, compensadas por la economía de compras.
   - Reforma de PBM (Consolidated Appropriations Act 2026, firmada el 03-feb-2026): desvincula la remuneración en Part D desde el 01-ene-2028 y agrega transparencia para empleadores [H, AJMC / Mintz].
   - Juicio de la FTC por insulina: Caremark estaría en etapa de acuerdo propuesto [H, secundaria; verificar].
   - Inferencia: el margen del PBM sobre ventas no vuelve a los niveles de 2019-2023, y el piso de Health Services en 2027 lo confirma [I].
4. **Farmacia minorista** [H]:
   - Pasó a reembolso basado en costo (CostVantage) en todos los pagadores a fines de 2025.
   - Bajas de precio regulatorias (IRA) y presión de reembolso; las ventas del 3T26 cayeron -2%.
   - Ganó volumen con las recetas de Rite Aid (3T25).
   - Omnicare se desconsolidó en sep-2025 (Chapter 11).
   - Margen ajustado estable en ~4,3%.
5. **Health Care Delivery** [H]: Oak Street tuvo deterioro de goodwill de 5.725 en el 3T25 y cierres de clínicas en 2026. Venta de MSSP y salida de ACO REACH en 2025.
6. **Separación (1S28)** [H/I]: el "CVS Pharmacy" independiente pierde la integración vertical con Caremark y Aetna. Habrá costos varados y deuda a repartir.

**Estimación de margen EBIT GAAP sostenible** (antes de ítems especiales, con amortización de ~0,4 pp) [I]:
- Base de **3,7%**: 2026 ~3,6%, más una recuperación moderada de Aetna, menos el piso de Health Services en 2027, las estrellas en 2028 y el delinking en 2028.
- Rango de 3,2% a 4,1%.
- La mediana de 4,2% del screen equivale al escenario alcista (meta de 2028 cumplida). Usarla como base sobreestima el NOPAT en ~14% (4,2/3,7 - 1).
- Además, el screen debería restar un "no recurrente recurrente" (litigios, reestructuración) de ~0,1-0,2 pp, porque en 7 de los últimos 10 años hubo cargos grandes [I].

## 5. Posición competitiva y riesgos regulatorios
- **Posición** [H]:
  - Caremark es uno de los tres grandes PBM, con ~87 M de afiliados y 481,7 M de recetas procesadas en el 3T26 (+1,3%).
  - Aetna tiene 26,1 M de afiliados médicos (4,2 M en MA).
  - ~9.000 farmacias y >1.000 clínicas.
  - El cierre de Rite Aid (CVS compró archivos de recetas en el 3T25 [H]) y la reducción de tiendas de la competencia favorecen la participación de CVS en recetas [I].
- **Riesgos**:
  - Tarifas de MA y auditorías RADV de CMS.
  - Juicio del DOJ por comisiones a brokers de MA (US ex rel. Shea v. Aetna, may-2025) [H, 10-Q].
  - Opioides.
  - Omnicare: garantía para que el DOJ cobre al menos USD 440 M, con pago residual hasta el 31-mar-2028 [H].
  - FTC/insulina.
  - Reforma de PBM y leyes estatales.
  - Ejecución de la separación.

## 6. Balance y retorno al accionista (30-sep-2026)
- **Deuda** [H, comunicado 3T26]: corriente 3.457 y largo plazo 57.223, total **60.680**. Caja 11.738 e inversiones de corto plazo 3.149.
- **Deuda neta ~45.800** [I] (~48.900 contando solo caja). No incluye ~14.600 de pasivos por arrendamientos operativos.
- La deuda bajó desde 64.570 a fines de 2025 por repago de 4.057 [H]. Glenview dijo en ago-2026 que el balance está "fully repaired" [H, 8-K 17-ago-2026, cita de L. Robbins].
- **Recompras** [H]: USD 3.023 M en 2024; **cero en 2025 y 9M26**. Quedan autorizados USD 11,5 mil M. Para 2027, recompras solo antidilutivas [H, secundaria].
- **Dividendo** [I]: pagó USD 2.578 M en 9M26, ~USD 0,665 por trimestre (~2,66 por año), ~3,2% al precio del screen de USD 82,61.

## 7. Value triggers y qué vigilar
- **Ventas**:
  - Afiliación en MA para 2027 (temporada AEP, dato en el 4T26/1T27).
  - Ganancia y retención de clientes de Caremark para 2027.
  - Crecimiento de recetas en farmacias.
  - Biosimilares e inflación de marcas.
- **Margen y costos**:
  - MBR de Aetna en 2027 frente a su margen objetivo.
  - Impacto de las estrellas en 2028.
  - Piso de Health Services en 2027.
  - Reembolso de farmacias bajo CostVantage.
  - Equilibrio de Oak Street.
- **Inversión**: capex ~0,75% de las ventas. El CFO de 2026 está inflado por capital de trabajo; normalizar a ~11-13 mil M [I].
- **Eventos**:
  - Guía 2027 en feb-2027.
  - Form 10 y perfiles financieros separados de las dos compañías (asignación de deuda y dividendos).
  - Reglas de CMS para el delinking de Part D.
  - Aviso de tarifas de MA 2028 (ene-abr 2027).
  - Liberaciones de reservas de años previos.

## 8. Fuentes
- [H] Comunicado 3T26, 8-K Ex. 99.1, 04-nov-2026: https://www.sec.gov/Archives/edgar/data/64803/000006480326000107/cvs_ex99x1q3-26.htm
- [H] Anuncio de separación, 8-K Ex. 99.1, 04-nov-2026: https://www.sec.gov/Archives/edgar/data/64803/000119312526446150/d148827dex991.htm
- [H] 10-Q 3T26, 04-nov-2026: https://www.sec.gov/Archives/edgar/data/64803/000006480326000108/cvs-20260930.htm
- [H] Comunicado 4T25, 10-feb-2026: https://www.sec.gov/Archives/edgar/data/64803/000006480326000009/cvs_ex99x1q4-25.htm
- [H] Investor Day 2025 y guía 2026, 09-dic-2025: https://www.sec.gov/Archives/edgar/data/64803/000006480325000082/cvs_ex99x1investorday2025.htm
- [H] Cambios en el directorio (Glenview), 17-ago-2026: https://www.sec.gov/Archives/edgar/data/64803/000119312526354096/d129035dex991.htm
- [H] XBRL local: `data/sec/companyfacts_0000064803.json`
- [H] CMS, tarifas de MA 2027, 06-abr-2026: https://www.cms.gov/newsroom/fact-sheets/2027-medicare-advantage-part-d-rate-announcement ; Fierce Healthcare: https://www.fiercehealthcare.com/regulatory/cms-gives-medicare-advantage-rates-248-bump-2027-plan-year-final-rule
- [H, secundaria] Llamada del 3T26 (piso 2027 de USD 8,65, Health Services en 2027): 24/7 Wall St https://247wallst.com/cards/cvs-health-q3-2026-earnings-cvs-01m6k5f04826s9mm2y63w9c7m8 ; Fortune/Quartr https://fortune.com/company/cvs-health/earnings/q3-2026-investor-update/ . La transcripción oficial (q4cdn.com) no fue accesible desde esta sesión.
- [H, secundaria] Reforma de PBM: AJMC https://www.ajmc.com/view/pbm-reforms-signed-into-law-reshaping-medicare-part-d-drug-pricing-transparency ; Mintz https://www.mintz.com/insights-center/viewpoints/2146/2026-02-06-congress-passes-landmark-pbm-reform-2026-spending-bill
