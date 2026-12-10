# Micron Technology (MU): research para Expectations Investing

Fecha de corte: 10-dic-2026. Moneda: USD. Año fiscal: 52/53 semanas, termina el jueves más cercano al 31 de agosto
(FY26 = 29-ago-2025 a 3-sep-2026, **53 semanas**; 1T FY27 = 4-sep a ~3-dic-2026).
Convención: **[H]** = hecho con fuente y fecha; **[H-gerencia]** = lo dijo la gerencia (proyección u opinión, no auditado); **[I]** = inferencia o estimación propia.
Fuentes principales: 8-K de resultados del 4T FY26 (EX-99.1, 30-sep-2026), 10-K FY26 (9-oct-2026), XBRL de la SEC (companyfacts CIK 723125, bajado el
10-dic-2026), TradingView scanner (`data/tv_mu_2026-12-10.json`, 10-dic-2026), DGS10 (`data/rates/DGS10.csv`, 5,01% al 8-dic-2026) y resúmenes de búsqueda web
(no se pudieron abrir s25.q4cdn.com, trefis.com ni blocksandfiles.com: las cifras de terceros vienen de los resúmenes del buscador y van marcadas).

---

## 0. Lo esencial antes de modelar

1. **El 1T FY27 todavía no salió**: se reporta el **17-dic-2026** después del cierre [H, TradingView `earnings_release_next_date`; TIKR]. El último trimestre
   reportado es el **4T FY26** (cerrado el 3-sep-2026, publicado el 30-sep-2026).
2. **MU está en el pico más extremo de su historia**: ventas FY26 de **US$133.188 M (+256%)**, margen bruto GAAP de 80,7% y **margen EBIT GAAP de 74,6%**; el 4T solo
   facturó US$54.229 M con **EBIT GAAP de 80,7%** [H, 8-K 30-sep-2026]. En FY23 perdió US$5.745 M de EBIT (-37% de margen) [H, XBRL]. El EBIT TTM (US$99.340 M) **no sirve como
   base de margen de largo plazo**: es el techo del ciclo.
3. **El precio (US$741,12 al 10-dic-2026, TradingView)** equivale a **~4,2 veces la utilidad por acción de consenso FY27 (US$175)** y ~8 veces el EBIT TTM sobre valor empresa [I].
   El mercado no paga por el pico: paga ~2 años de ganancias extraordinarias más un residual modesto. La acción cayó ~41% desde el máximo de US$1.255 (junio-2026) por miedo a
   que el ciclo de precios gire en 2027-28 [H/I, sección 6].
4. **Novedad estructural: contratos estratégicos "take-or-pay"** con bandas de precio (piso y techo), depósitos de clientes de **US$12.895 M** (reembolsables en 2029-2031) y
   **obligaciones de desempeño remanentes de ~US$134.000 M** a ≤5 años (~1/4 en los próximos 12 meses) [H, 10-K nota 16]. La gerencia dice que **aun al precio piso** esos contratos dan
   márgenes brutos "significativamente por encima" del mejor trimestre de cualquier ciclo pasado [H-gerencia, 10-K MD&A]. Cubren una minoría de las ventas (~US$27-33 mil M/año vs.
   ~US$277 mil M de consenso FY27) [I].
5. **Con la convención del proyecto (WACC 13,8%, residual sin crecimiento)**: bajista ~US$280, **base ~US$490**, alcista ~US$985; **valor esperado ~US$515 (-30%)** (sección 7).
   Para justificar el precio con la trayectoria base hace falta un **margen EBIT de largo plazo de ~60%** (vs. 21% promedio FY14-25).

---

## 1. Último trimestre reportado: 4T FY26 (cerrado el 3-sep-2026; publicado el 30-sep-2026)

| USD M | 1T FY26 | 2T FY26 | 3T FY26 | **4T FY26** | 4T FY25 | **FY26** | FY25 |
|---|---|---|---|---|---|---|---|
| Ventas [H] | 13.643 | 23.860 | 41.456 | **54.229** | 11.315 | **133.188** | 37.378 |
| Crecimiento [H/I] | | | | **+379% interanual; +30,8% trimestral** | | **+256%** | +49% |
| Margen bruto GAAP [H/I] | 56,0% | 74,4% | 84,6% | **86,8%** | 44,7% | **80,7%** | 39,8% |
| **EBIT GAAP** [H] | 6.136 | 16.135 | 33.318 | **43.751** | 3.654 | **99.340** | 9.770 |
| Margen EBIT GAAP [I] | 45,0% | 67,6% | 80,4% | **80,7%** | 32,3% | **74,6%** | 26,1% |
| EBIT no-GAAP [H] | | | 33.681 | 44.636 (82,3%) | 3.955 | 101.191 (76,0%) | 10.846 |
| Utilidad neta GAAP [H] | | | 28.243 | **37.701** | 3.201 | **84.969** | 8.539 |
| EPS diluido GAAP / no-GAAP [H] | | | 24,67 / 25,11 | **32,87 / 33,42** | 2,83 / 3,03 | **74,33 / 75,52** | 7,59 / 8,29 |
| SBC (en el EBIT) [H] | | | 341 | **364** | 262 | **1.282** (flujo de caja: 1.333) | 975 |
| Flujo operativo [H] | | | 25.388 | **43.973** | 5.730 | **89.675** | 17.525 |
| Capex bruto (PP&E) [H] | | | 7.826 | **11.110** | 5.658 | **30.712** | 15.857 |
| Subsidios cobrados (CHIPS y otros) [H] | | | 733 | 327 | 711 | 3.316 | 2.005 |
| **FCF = FCO - capex bruto** [I] | | | 17.562 | **32.863** | 72 | **58.963** | 1.668 |
| FCF ajustado de la gerencia (neto de subsidios) [H] | | | 18.304 | 33.199 | 803 | 62.308 | 3.721 |
| Depreciación y amortización [H] | | | | | | 9.503 | 8.352 |

Fuentes: 8-K EX-99.1 del 30-sep-2026 (4T, 3T, FY); 1T y 2T FY26 del XBRL (10-Q del 18-dic-2025 y 19-mar-2026) [H]. Márgenes de 1T-2T calculados con la utilidad bruta del XBRL [I].

**Ítems no recurrentes y ruido (USD M)** [H, conciliación GAAP/no-GAAP del 8-K]:

| Ítem | 4T FY26 | FY26 | ¿En el EBIT GAAP? | Tratamiento sugerido |
|---|---|---|---|---|
| SBC | 364 | 1.282 | Sí | **Gasto (convención): no se suma** |
| Cargo por licencia de patentes ("patent license charges") | 500 | 500 | Sí (otros gastos operativos) | No recurrente; se podría sumar (+0,4 pp del margen FY26). Inmaterial frente al ciclo: **no ajustar** |
| Otros | 21 | 69 | Sí | Inmaterial |
| Pérdida por prepago de deuda | 9 | 511 (325 en el 3T) | No (no operativo) | No afecta el EBIT |
| Tasa efectiva GAAP | 14,9% | **14,8%** (11,6% en FY25) | — | Pilar Dos de Singapur desde FY26 [H, 10-K] |

**Calidad del flujo de caja FY26** [H, estado de flujos; I interpretación]: el FCO de US$89.675 M incluye +US$9.633 M de "otros pasivos no corrientes" (sobre todo impuestos
mínimos de Pilar Dos devengados y no pagados) y +US$8.707 M de cuentas por pagar (impuestos y sueldos), contra -US$25.206 M de cuentas por cobrar. Los **depósitos de clientes
(US$12.747 M) van en financiamiento**, no en el FCO. El FCF de FY26 está algo inflado por impuestos diferidos [I].

**Desglose por producto** [H, 10-K FY26 Ítem 1 y MD&A]:

| USD M | FY24 | FY25 | **FY26** | % FY26 [I] | Motor FY26 [H] |
|---|---|---|---|---|---|
| DRAM | 17.600 | 28.580 | **100.680** | 75,6% | precio medio ~+180%, bits +~25% (mid-20s) |
| NAND | 7.230 | 8.500 | **31.790** | 23,9% | precio medio ~+200%, bits +~25% |
| Otros (NOR, etc.) [I, residual] | 281 | 298 | ~718 | 0,5% | |

- **4T FY26**: DRAM ~US$39.800 M (**73%**, +343% interanual, precio medio +"high-teens" trimestral) y NAND ~US$14.100 M (**26%**, bits +~10% trimestral; SSD de centro de datos
  "casi US$10.000 M", más de 2/3 de NAND) [H-gerencia, según resúmenes de búsqueda de la llamada del 30-sep-2026; no verificado contra las prepared remarks porque s25.q4cdn.com no abrió].
- **HBM**: Micron **no publica la venta de HBM en dólares**. En el 4T "creció más rápido que el total" [H-gerencia]. En FY26 la mayoría de los envíos fueron HBM3E 12-high; empezó la
  producción en volumen de **HBM4 36GB 12-high** (nodo 1β) y muestras de HBM4 48GB 16-high; **HBM4E** (nodo 1γ) entra en volumen en el año calendario 2027 [H, 10-K]. Ya había
  vendido "más de US$1.000 M" de HBM4 a mediados de 2026 [H-gerencia, resumen de búsqueda]. Estimación externa para FY26: ~US$13.200 M (S&P Global, marzo-2026) [H de terceros, estimación].
- **Concentración**: ~60% de las ventas a centros de datos; los 10 mayores clientes son más de la mitad [H, 10-K].

**Por unidad de negocio** [H, 8-K y 10-K]:

| USD M | 4T FY25 | 3T FY26 | **4T FY26** | Margen bruto / operativo 4T FY26 | FY25 | **FY26** |
|---|---|---|---|---|---|---|
| Cloud Memory (CMBU: HBM, DDR5 y LPDDR5 de nube) | 4.543 | 13.769 | **16.283** | 83% / 76% | 13.520 | **43.090** (+219%) |
| Core Data Center (CDBU: RDIMM, SSD de centro de datos) | 1.577 | 11.524 | **18.002** | 90% / 85% | 7.230 | **37.590** (+420%) |
| Mobile and Client (MCBU) | 3.760 | 11.521 | **13.114** | 90% / 88% | 11.860 | **36.600** (+209%) |
| Automotive and Embedded (AEBU) | 1.434 | 4.634 | **6.824** | 84% / 79% | 4.750 | **15.890** (+234%) |

Dato llamativo [I]: en el 4T el margen de CMBU (donde está HBM, 83%) es **menor** que el de DRAM/NAND estándar (88-90%): el precio de la memoria convencional subió más que el de HBM,
cuyo precio se fijó en contratos anuales. Eso explica que la gerencia diga que los precios de HBM 2027 "achican la brecha" con la DRAM convencional.

---

## 2. Guía y consenso

**Guía del 1T FY27** (trimestre al ~3-dic-2026) [H-gerencia, 8-K 30-sep-2026]:

| | GAAP | No-GAAP |
|---|---|---|
| Ventas | **US$61.500 M ± 1.500** (+13% trimestral; +351% interanual vs 13.643) | igual |
| Margen bruto | ~85,95% | ~86,25% |
| Gastos operativos | ~US$2.310 M | ~US$2.060 M |
| EPS diluido | **US$37,84 ± 1,00** | US$38,15 ± 1,00 |
| Acciones diluidas | ~1.150 M | |
| SBC implícita | US$427 M (174 costo + 166 I+D + 87 SG&A) | |
| EBIT GAAP implícito [I] | **~US$50.550 M (~82%)** = 61.500 x 85,95% - 2.310 | |

Otros comentarios de la llamada [H-gerencia, resúmenes de búsqueda]: FY27 será otro récord **con crecimiento secuencial de ventas todos los trimestres**; gastos operativos +~US$2.500 M en
el año; **tasa impositiva ~15,5%**; capex neto de subsidios ~US$11.500 M en el 1T, ~US$25.000 M en el 1S y "más alto" en el 2S (10-K, sección de liquidez) [H-gerencia]; >75% de la producción
FY27 ya comprometida [H-gerencia, Herald Corp]; la mayor parte del HBM del año calendario 2027 ya vendida "a precios bastante más altos que en 2026" [H-gerencia]. Oferta ajustada
"hasta 2028" (conferencia de UBS, 1-dic-2026) [H-gerencia, Stocktwits/Trefis].

**Consenso** (varía según proveedor; no son comparables exactos):

| | FY27 (sep-2027) | FY28 | Fuente y fecha |
|---|---|---|---|
| Ventas | **US$277.400 M** (+108%) | — | TradingView, 10-dic-2026 [H] |
| Ventas | US$276.100 M | **US$315.300 M** (+14%) | Yahoo Finance (resumen de búsqueda, dic-2026) [H] |
| Ventas | US$273.100 M | US$334.900 M | Zacks vía Globe and Mail [H] |
| EPS | **US$175,14** | — | TradingView, 10-dic-2026 [H] |
| EPS | US$175,08 / 176,50 / 176,61 | **US$204,56 / 206,85 / 213** (rango FY28: 128-336) | Yahoo / TIKR / Zacks [H] |
| Margen bruto (consenso) | 86,9% | → 76,3% en FY29 | resumen de búsqueda (Yahoo) [H] |
| Precio objetivo promedio | **US$1.515** (alto 3.000, bajo 760) | | TradingView, 10-dic-2026 [H] |
| Precio objetivo promedio | US$1.503 / US$1.562 (49 analistas) | | 24/7 Wall St. / TIKR [H] |

Recomendación media TradingView: 1,14 (escala 1 = compra fuerte) [H]. Recortes recientes: BNP Paribas a Neutral, objetivo US$775; Bernstein US$760 [H, resúmenes de búsqueda].
Ojo: TradingView muestra un consenso del 1T FY27 de US$51.300 M y EPS de US$31,77, **por debajo de la propia guía** (US$61.500 M / US$37,84): dato probablemente desactualizado [I].

---

## 3. Historia de 10+ años fiscales (XBRL de la SEC, 10-K) [H; márgenes y ratios I]

| FY (cierre ~ago/sep) | Ventas (USD M) | Crec. | EBIT GAAP | **Margen EBIT** | Capex bruto | Capex/ventas | D&A | D&A/ventas | Capex - D&A | SBC |
|---|---|---|---|---|---|---|---|---|---|---|
| 2014 | 16.358 | | 3.087 | 18,9% | 3.107 | 19,0% | 2.270 | 13,9% | 837 | 115 |
| 2015 | 16.192 | -1,0% | 2.998 | 18,5% | 4.021 | 24,8% | 2.805 | 17,3% | 1.216 | 168 |
| 2016 | 12.399 | -23,4% | 168 | 1,4% | 5.817 | 46,9% | 2.980 | 24,0% | 2.837 | 191 |
| **2017** | 20.322 | +63,9% | 5.868 | 28,9% | 4.734 | 23,3% | 3.861 | 19,0% | 873 | 215 |
| **2018** | 30.391 | +49,5% | 14.994 | **49,3%** | 8.879 | 29,2% | 4.759 | 15,7% | 4.120 | 198 |
| **2019** | 23.406 | -23,0% | 7.376 | 31,5% | 9.780 | 41,8% | 5.424 | 23,2% | 4.356 | 243 |
| **2020** | 21.435 | -8,4% | 3.003 | 14,0% | 8.223 | 38,4% | 5.650 | 26,4% | 2.573 | 328 |
| **2021** | 27.705 | +29,3% | 6.283 | 22,7% | 10.030 | 36,2% | 6.214 | 22,4% | 3.816 | 378 |
| **2022** | 30.758 | +11,0% | 9.702 | 31,5% | 12.067 | 39,2% | 7.116 | 23,1% | 4.951 | 514 |
| **2023** | 15.540 | **-49,5%** | **-5.745** | **-37,0%** | 7.676 | 49,4% | 7.756 | 49,9% | -80 | 596 |
| **2024** | 25.111 | +61,6% | 1.304 | 5,2% | 8.386 | 33,4% | 7.780 | 31,0% | 606 | 833 |
| **2025** | 37.378 | +48,9% | 9.770 | 26,1% | 15.857 | 42,4% | 8.352 | 22,3% | 7.505 | 972 |
| **2026** | 133.188 | **+256,3%** | 99.340 | **74,6%** | 30.712 | 23,1% | 9.503 | 7,1% | 21.209 | 1.333 |

Capex neto de subsidios (definición de la gerencia): FY25 US$13.804 M; FY26 US$27.367 M [H, 8-K].

**Promedios de margen EBIT GAAP** [I]:
- FY17-FY26 promedio simple: **24,7%**; ponderado por ventas: 41,6% (lo domina FY26).
- **FY17-FY25 (sin el superpico)**: simple 19,1%; **ponderado 22,6%**. FY14-FY25 ponderado: **21,2%**.
- Rango del ciclo: de **-37% (FY23)** a **+49% (FY18)** antes de FY26; FY26: 74,6%; 4T FY26: 80,7%.

**Intensidad de capital** [I]: capex/ventas FY17-25 ponderado **36,9%**; D&A/ventas ~24%. Capex - D&A acumulado FY17-25 = US$28.720 M contra un aumento de ventas FY16→FY25 de
US$24.979 M ⇒ **inversión neta en activo fijo de ~115% del ΔVentas** a lo largo de un ciclo completo (sin contar capital de trabajo). En memoria el capex sigue a los **bits**
(crecen 15-25% por año), no a las ventas (el precio por bit cae en tendencia), por eso la relación con ΔVentas es alta y ruidosa.

**Picos y valles de ventas** [H, XBRL; caídas I]:

| Ciclo | Pico (FY, ventas) | Valle (FY, ventas) | Caída | Margen EBIT pico → valle |
|---|---|---|---|---|
| 2011-2012 | FY11: 8.788 | FY12: 8.234 | -6% | 8,7% → -7,4% |
| 2014-2016 | FY14: 16.358 | FY16: 12.399 | -24% | 18,9% → 1,4% |
| 2018-2020 | FY18: 30.391 | FY20: 21.435 | -29% | 49,3% → 14,0% |
| 2022-2023 | FY22: 30.758 | FY23: 15.540 | **-49%** | 31,5% → -37,0% |
| 2026-? | FY26: 133.188 (y FY27e ~277.000) | ? | ? | 74,6% (4T: 80,7%) |

Cada valle duró 1-2 años fiscales; la recuperación al pico anterior tomó 2-3 años [I].

---

## 4. Balance y asignación de capital (al 3-sep-2026) [H, 8-K y 10-K]

| USD M | 3-sep-2026 | 28-may-2026 | 28-ago-2025 |
|---|---|---|---|
| Caja y equivalentes | 38.364 | 24.995 | 9.642 |
| Inversiones de corto plazo | 5.070 | 1.027 | 665 |
| Inversiones negociables de largo plazo | 30.019 | 4.106 | 1.629 |
| **Caja + inversiones** | **73.453** (73.480 con caja restringida) | 30.128 | 11.936 |
| Deuda corriente + largo plazo | **5.179** (491 + 4.688) | 5.722 | 14.577 |
| **Depósitos de clientes no corrientes** (contratos estratégicos) | **12.895** | 568 | 142 |
| Incentivos públicos no devengados (no corrientes) | 786 | 1.020 | 1.018 |
| Patrimonio | 138.378 | 100.724 | 54.165 |
| PP&E neto | 63.310 | 56.426 | 46.590 |

- **Deuda**: US$5.180 M de valor contable; en FY26 recompró/prepagó US$10.043 M (notas 2028, 2029 A/B, 2030, 2031 y el Term Loan A). Quedan: Green Bonds 2032 (2,703%), notas 2032,
  2033 A/B, 2035 A/B, 2041 y 2051; línea revolvente de US$2.000 M sin usar [H, 10-K].
- **Depósitos de clientes**: casi todos se devuelven entre 2029 y 2031 si el cliente cumple las compras mínimas [H, 10-K nota 16]. **Propuesta: tratarlos como deuda** en el puente al valor
  del capital (deuda total ajustada US$18.074 M) [I].
- **Caja neta**: US$73.453 - 5.179 = **US$68.274 M**; neta también de depósitos: **US$55.379 M** (~US$48 por acción) [I].
- **Acciones**: 1.131,4 M en circulación al 2-oct-2026 [H, portada del 10-K]; diluidas 1.147 M en el 4T y **~1.150 M** en la guía [H]. Dilución neta por SBC de ~0,5-1% por año [I].
- **Recompras**: FY26 US$650 M (2,5 M de acciones) + US$1.127 M de retenciones; FY25: 0. El directorio amplió la autorización a **US$35.160 M** (8-oct-2026), ejecutable **desde el 9-dic-2026**,
  cuando vence la restricción de dos años de los acuerdos CHIPS (después, sujeta a condiciones de FCF neto de subsidios y dividendos) [H, 10-K]. Melius estima que podría recomprar ~15% de
  su capitalización en un año [H de terceros, resumen de búsqueda]. No se encontró confirmación de recompras efectivas al 10-dic [I].
- **Dividendo**: US$0,15 por trimestre (US$0,60 anual; subió desde US$0,115 en el 3T FY26); FY26 pagó US$610 M [H]. Rinde ~0,08% [I].
- **Impuestos**: tasa efectiva 14,8% (FY26); incentivos de Singapur hasta 2034, compensados en gran parte por el impuesto mínimo de Pilar Dos (US$9.030 M en FY26); beneficio neto US$2.210 M
  [H, 10-K]. Crédito fiscal de 35% sobre inversión en fabs de EE.UU. (CHIPS) [H].

---

## 5. HBM, capacidad, subsidios y ciclo

**Participación en HBM** (por ingresos; las fuentes difieren mucho):

| Período | SK Hynix | Samsung | Micron | Fuente |
|---|---|---|---|---|
| 2T 2025 | 64% | | | Counterpoint (vía aistockwire) [H de terceros] |
| 1T 2026 | 58% | 21% | 21% | Counterpoint, 25-jun-2026 [H de terceros] |
| **2T 2026** | **50%** | **33%** | **18%** | Counterpoint, 2-sep-2026 [H de terceros] |
| 2T 2026 (alternativa) | 62% | 17% | 21% | Astute Group (no verificado) |
| HBM4 para Rubin de NVIDIA | ~60-70% | ~25-30% | resto (~5-20%) | UBS / sitios secundarios [H de terceros] |

Lectura [I]: Micron tiene ~18-21% de HBM, debajo de su ~23-25% de DRAM; Samsung recuperó terreno en 2026 con HBM4. Micron no es el líder en HBM4 para NVIDIA.

**Contratos y precios de HBM** [H-gerencia]: todo el HBM del año calendario 2026 (incluido HBM4) vendido con precio y volumen cerrados (llamada de dic-2025); "la gran mayoría" del HBM de
2027 acordado "con aumentos de precio significativos interanuales" (proxy DEF 14A del 24-nov-2026 y llamada del 30-sep-2026). TAM de HBM: de ~US$35.000 M (2025) a ~US$100.000 M en 2028
(dic-2025), luego adelantado a "más de US$100.000 M en 2027" por el CFO [H-gerencia, resúmenes de búsqueda; las fuentes no coinciden en el año].

**Contratos estratégicos (toda la memoria)** [H, 10-K; H-gerencia]: take-or-pay plurianuales, la mayoría con bandas de precio; 26 acuerdos firmados al 30-sep-2026 con US$32.000 M de depósitos y otros
compromisos financieros (14 con compromiso mínimo acumulado de ~US$100.000 M); el 1-dic-2026 (conferencia UBS) dijo que sumó más, algunos **más allá de 2031** [H-gerencia, Stocktwits].
TrendForce lo resumió como "35% de las ventas asegurado hasta 2030" [H de terceros, titular]. RPO de US$134.000 M al 3-sep-2026 [H, 10-K].

**Capex y nuevas fábricas**:
- **Capex FY27**: neto de subsidios ~US$11.500 M en el 1T, ~US$25.000 M en el 1S, más alto en el 2S [H-gerencia, 10-K]; la mayor parte del aumento es construcción de salas limpias para fines
  de 2028 en adelante [H-gerencia]. Consenso de Wall Street: **~US$50.000-55.000 M** (vs US$27.400 M neto / US$30.700 M bruto en FY26) [H de terceros, TrendForce 2-dic-2026]. ≈19-20% de las ventas de
  consenso FY27 [I]. Además, Micron Research Labs: ~US$10.000 M en 10 años [H, 10-K].
- **Idaho (Boise) fab 1**: primera oblea de DRAM a **mediados de 2027**; **fab 2**: construcción iniciada en 2026, primera producción a **fines de 2028** [H, 10-K].
- **Nueva York (Clay)**: hasta 4 fabs en 20+ años; inicio de obra ene-2026, primer hormigonado jul-2026, **primera oblea en 2030** [H, 10-K].
- **Japón (Hiroshima)**: nueva sala limpia (obra desde jul-2026), producción a **fines de 2028**; subsidios de METI pendientes por hasta ¥536.000 M (~US$3.400 M) [H, 10-K].
- **Singapur**: planta de empaquetado avanzado de HBM con capacidad desde **inicios de 2027**; nueva fab de NAND desde el **2S 2028** [H, 10-K]. **Virginia (Manassas)**: DDR4 1α para autos/defensa.
- **Taiwán**: Bloomberg informó el 5-nov-2026 que Micron suspendió una planta de US$4.500 M [H de terceros, resumen de búsqueda].
- **CHIPS Act**: hasta **US$6.400 M** en subsidios directos (US$6.100 M para Idaho x2 y Nueva York; US$275 M para Manassas) + **crédito fiscal de 35%** sobre la inversión calificada en EE.UU.;
  Nueva York ofrece hasta US$5.500 M en 20 años (no vinculante) [H, 10-K]. Cobró US$3.316 M de incentivos en FY26 [H].

**Riesgo de sobreoferta y ciclo de precios**:
- TrendForce (27-nov-2026): los precios de contrato de DRAM convencional se aplanan en el **2S 2027** y **caen desde el 1T 2028** (escenario bajista: desde el 4T 2027); ingresos de DRAM de la
  industria 2027 recortados pero aún +69% vs 2026; clientes chinos de nube redujeron su demanda de DRAM de servidores para 2027 [H de terceros, resúmenes de búsqueda].
- TrendForce (nov-2026): oferta de bits de **NAND +25-30% en 2027** y precios de contrato de NAND **en baja desde el 1T 2027** [H de terceros].
- La nueva capacidad de los tres (Micron Idaho 2 / Hiroshima / Singapur, SK Hynix M15X y Yongin, Samsung P5) llega en su mayoría **desde fines de 2028** [H de terceros, TrendForce 6-oct-2026].
  SK Hynix dice que la escasez puede durar hasta 2030; KB Securities espera +40% de precio de DRAM en 2027 [H de terceros].
- El 10-K reconoce que en los últimos cinco años los precios medios anuales variaron entre **+200% y -50%** y que hubo períodos con precios debajo del costo [H, 10-K factores de riesgo].
- [I] El riesgo de sobreoferta se concentra en **FY29-FY30** (llegada simultánea de capacidad + posible pausa de la inversión en IA). Los contratos con piso amortiguan, pero cubren ~10-35% de las ventas.
  China (CXMT, YMTC) agrega oferta en DRAM/NAND convencional; Micron dice tener 2-3 nodos de ventaja [H-gerencia, TrendForce 2-dic-2026].

---

## 6. Precio y movimientos recientes

| Fecha | Precio | Evento | Fuente |
|---|---|---|---|
| Inicio de 2026 | ~US$295 | (YTD +151% al 10-dic) | TradingView [H/I] |
| 25-jun-2026 | **US$1.255** (máximo histórico) | resultados del 3T, contratos plurianuales | TradingView; 24/7 Wall St. [H] |
| 30-sep-2026 | US$1.065,11 | 4T récord y guía arriba del consenso; reacción plana/-3% por **aumento del capex** y posicionamiento | Stocktwits, 24/7 Wall St. [H] |
| 30-oct-2026 | US$884,74 | | Tickeron [H de terceros] |
| 3 a 5-nov-2026 | -17,5% el 5-nov | dudas sobre la duración del gasto en IA; suspensión de la planta de Taiwán | resúmenes de búsqueda [H de terceros] |
| 20-nov-2026 | -13,9% | TrendForce: NAND en baja desde el 1T27; clientes chinos recortan 2027 | 24/7 Wall St. [H de terceros] |
| 25-nov-2026 | **US$601,25** (mín. intradiario ~US$548) | BNP a Neutral (US$775), aranceles, venta masiva de memoria en Asia | Tickeron, JournalArta [H de terceros] |
| 1-dic-2026 | US$731,58 (+6%) | UBS: contratos más allá de 2031, piso de precios sobre márgenes pico, recompras desde el 9-dic | Stocktwits [H de terceros] |
| 8-dic-2026 | US$665,15 | | stockanalysis.com [H de terceros] |
| 9/10-dic-2026 | US$739-767 | rebote de ~+11% (posiblemente recompras); 10-dic intradiario US$767,22 | Investing.com, Cryptonomist [H de terceros] |
| **10-dic-2026** | **US$741,12** | cotización usada en esta ficha | TradingView scanner [H] |

52 semanas: US$221,69 - US$1.255 [H, TradingView]. Capitalización ~US$838.500 M (1.131,4 M de acciones) o ~US$852.000 M diluida [I]. Valor empresa con depósitos como deuda ≈ US$797.000 M [I].
P/U TTM 10,0 (TradingView); **P/U consenso FY27 4,2 y FY28 3,6** [I]. Beta de 5 años: 2,46 [H, TradingView].

**Por qué se movió** [I]: (1) el mercado descuenta que FY27-28 es el pico y teme el giro de precios que proyecta TrendForce (NAND en 2027, DRAM en 2028); (2) el aumento del capex de toda la
industria revive el patrón de auge y sobreoferta; (3) dudas macro sobre la inversión en IA y aranceles; (4) contrapeso: contratos plurianuales con piso, recompras de hasta US$35.160 M
y la guía del 1T FY27 (17-dic) como próximo catalizador.

---

## 7. Implicancias para escenarios [I]

**Base del modelo**: ventas FY26 US$133.188 M; EBIT GAAP FY26 US$99.340 M (74,6%); deuda ajustada US$18.074 M (5.179 + 12.895 de depósitos); caja + inversiones US$73.453 M; **1.150 M de acciones
diluidas**; precio US$741,12; tasa 17%; **WACC 13,8%** (Rf 5,01% + beta 2,46 acotada a 1,8 x 5%; sin prima de país; la regla de beta de industria con CAP ≥ 20 no aplica: la memoria es una
industria de commodities sin ventaja documentada). Año 1 = FY27. Calculado con `ficha.calcular` (v1, residual NOPAT_10/WACC). Script:
`/tmp/claude-0/-home-user-expectation-investing/ca51f682-a392-5cbb-a11d-4845afbb7223/scratchpad/mu_scripts/mu_dcf.py`.

| | Bajista (35%) | **Base (45%)** | Alcista (20%) |
|---|---|---|---|
| Tesis | FY27 cumple la guía, pero en FY28 llegan el recorte de precios de NAND/DRAM y la pausa de la IA; la capacidad nueva de 2028-29 (los tres + China) genera una sobreoferta como la de FY23; los pisos de los contratos se renegocian | FY27 ≈ consenso; FY28 plano (precios estables, más bits); corrección de ciclo en FY29-30 más suave que las pasadas por los contratos y HBM; después crece con los bits de IA | El "superciclo" es estructural: HBM y contratos con piso sostienen precios; FY28 ≈ consenso (US$315.000-330.000 M); un solo año malo (FY30) |
| **Trayectoria de ventas, años 1-10 (FY27-FY36)** | **95, -20, -40, -10, 10, 8, 6, 5, 4, 4** | **105, 5, -30, -15, 8, 6, 6, 5, 5, 4** | **110, 18, 5, -10, 8, 8, 7, 6, 6, 5** |
| Ventas FY27 / FY28 / FY29 / FY36 (USD M) | 259.700 / 207.800 / 124.700 / 160.500 | 273.000 / 286.700 / 200.700 / 237.300 | 279.700 / 330.000 / 346.500 / 459.200 |
| **Margen EBIT GAAP de largo plazo (después de SBC)** | **20%** | **35%** | **48%** |
| Años para llegar (desde 74,6%) | 3 | 3 | 4 |
| **Inversión incremental (% de ΔVentas)** | **80%** | **60%** | **45%** |
| Tasa impositiva | 17% | **17%** | 17% |
| **Valor por acción (motor, v1)** | **~US$282** | **~US$489** | **~US$984** |
| vs precio de US$741,12 | -62% | **-34%** | +33% |

- **Valor esperado ponderado ≈ US$515 (-30%)**. Precio de entrada con margen de seguridad de 20%: ~US$430. Veredicto mecánico: **SEGUIMIENTO**.
- **DCF inverso**: con la trayectoria base, el precio exige un **margen EBIT de largo plazo de ~60%** (con la alcista, ~34%; con la bajista, 85%). Con crecimiento constante: **18,6% anual por 10 años con
  35% de margen** (12,8% con 48%; 30,9% con 20%). Con el margen actual de 74,6% fijo bastaría +5,3% anual (lo que muestra que el precio supone que el margen cae mucho, pero no tanto como la historia).
- **Probabilidades que justifican el precio**: hace falta ~50% de alcista (p. ej. 5/45/50 ⇒ ~US$726).
- Turbina (base): ventas +1 pp por año: +3,8%; margen +1 pp: +2,4%; inversión +10 pp: -1,5%; WACC -0,5 pp: +3,2%.
- Sensibilidad al WACC (bajista / base / alcista): 13% ⇒ 293 / 515 / 1.052; 12% ⇒ 308 / 553 / 1.146; 11% ⇒ 327 / 597 / 1.259; **10% ⇒ 348 / 651 / 1.396**. Aun con WACC de 10% el VE (~US$694) queda
  debajo del precio.
- **Variante con margen explícito año por año** (mismas fórmulas; FY27 80% / FY28 62% / FY29 30% / FY30 25% / luego 35% en el base; bajista 70/30/-10/5/15/20; alcista 82/75/60/45/48): bajista ~US$267,
  base ~US$529, alcista ~US$1.039. El motor lineal y el explícito dan casi lo mismo. **Los años FY27-28 solos valen ~US$168 por acción** en el base (VP del FCF).
- Ventas FY27 base (US$273.000 M): entre la guía anualizada (1T US$61.500 M + crecimiento secuencial ⇒ ~US$270.000-280.000 M) y el consenso (US$277.400 M).

**Justificación de los supuestos**:
1. **Trayectorias.** No uso la desaceleración lineal: en memoria el crecimiento es un ciclo. El año 1 (+95% a +110%) está anclado en la guía del 1T y el consenso de FY27, con >75% de la producción
   comprometida. El año 2 diverge: bajista -20% (NAND y DRAM en baja según TrendForce), base +5%, alcista +18% (consenso FY28 de US$315.000 M). La corrección de FY29-30 copia las caídas históricas
   (-24%, -29%, -49% pico a valle): bajista -46% acumulado (como FY23), base -41% en dos años, alcista -10%. Los años 5-10 crecen 4-10% (bits de IA +15-20% con precio por bit en baja de 8-12%).
   Ventas FY36 base: US$237.000 M (CAGR de 5,9% desde FY26, pero ~-1,5% anual desde el pico de FY28), que es ~6x el promedio FY22-25 y refleja que la IA cambió el tamaño del mercado.
2. **Margen de largo plazo (EBIT GAAP de ciclo medio, después de SBC).** Historia: 21-23% ponderado en FY14-25, con rango -37% a +49%. Base 35%: +12-14 pp sobre la historia por (a) industria de 3 jugadores con
   disciplina, (b) HBM consume 3x más oblea por bit y saca oferta de la DRAM convencional, (c) contratos con piso de precio que aseguran margen bruto >~60% en una parte de las ventas, (d) escala de
   gastos operativos (I+D 4% de ventas en FY26 vs 11-12% histórico). En contra: la D&A va a subir de US$9.500 M a ~US$25.000-35.000 M con capex de US$50.000 M+ por año (~10-15 pp de margen a ventas de ciclo
   medio) y China agrega oferta. Bajista 20%: la historia sin cambio estructural. Alcista 48%: el pico de FY18 sostenido como promedio (lo que la gerencia sugiere con los pisos de precio).
3. **Inversión incremental y el capex de mantenimiento.** En memoria el capex sigue a los bits, no a las ventas: FY17-25 la inversión neta en activo fijo (capex - D&A) fue ~115% del ΔVentas, y capex/ventas
   ~37% vs D&A ~24%. FY26: capex 30.712 - D&A 9.503 + capital de trabajo ~+15.000 (cobrar +25.206, inventario +2.017, pagar -8.707) ≈ US$36.000 M sobre ΔVentas de US$95.800 M ⇒ ~38%. FY27e: capex neto ~US$50.000 M -
   D&A ~US$12.500 M + capital de trabajo ~US$15.000 M ≈ US$52.000 M sobre ΔVentas de ~US$140.000 M ⇒ ~37%; FY28 con ventas planas y capex de US$50.000 M+ ⇒ inversión >300% del ΔVentas.
   **Propuesta**: (a) mantener la convención (EBIT ya descuenta D&A como mantenimiento; inversión = tasa x ΔVentas) con tasas **altas** (base 60%, bajista 80%, alcista 45%) que promedian el ~37% de los
   años de auge con el >100% de los de meseta; (b) usar trayectorias de ventas de ciclo y no cargar todo el ciclo en las ventas, porque el motor convierte las caídas de ventas en liberación de inversión
   (con caídas de -30%/-40% eso suma caja irreal). Prueba de robustez con inversión asimétrica (en las caídas solo se libera 20% de capital de trabajo): base 60% ⇒ US$503; 80% ⇒ US$475; **100% ⇒ US$447**;
   bajista 100% ⇒ US$190; alcista 60% ⇒ US$1.004. (c) **Para discutir (cambio de convención, no aplicado)**: si el capex de mantenimiento supera a la D&A en forma permanente (los nodos nuevos cuestan más
   por oblea y el residual supone bits creciendo con ventas planas), restar un cargo de capex excedente de ~5% de las ventas en el residual baja el base a ~US$482 (-4%). Efecto chico porque el
   residual pesa poco con WACC de 13,8%.
4. **Tasa impositiva 17%.** GAAP FY26 14,8%; guía FY27 ~15,5% [H-gerencia]. Largo plazo algo mayor: Pilar Dos fija un mínimo de 15% en Singapur/Taiwán/Japón, y la producción en EE.UU. (Idaho, Nueva
   York; 21% federal + estatal, compensado en parte por el crédito de 35% sobre la inversión, que reduce el activo y la D&A) gana peso desde 2027-2030.
5. **Probabilidades 35/45/20.** El patrón histórico (4 de 4 picos seguidos de caídas de 6-49%), la proyección de TrendForce de precios en baja (NAND 2027, DRAM 2028), la llegada simultánea de capacidad en
   2028-29 y la concentración en la inversión en IA justifican más peso en el bajista que en el alcista. El contrapeso (contratos con piso, HBM, oligopolio) es real pero nuevo y no probado en una baja.

## 8. Value triggers y qué vigilar

1. **1T FY27 (17-dic-2026)**: ventas vs US$61.500 M, margen bruto vs 85,95%, guía del 2T (¿sigue el crecimiento secuencial?), capex FY27 total (¿>US$50.000 M?).
2. **Precios de contrato** de DRAM y NAND (TrendForce mensual): primer trimestre con baja de NAND (1T 2027 según TrendForce) y aplanamiento de DRAM (2S 2027).
3. **Contratos estratégicos**: nuevos depósitos, RPO, duración (más allá de 2031) y el nivel de los pisos; si los clientes intentan renegociar cuando el spot baje del piso.
4. **HBM**: precios de 2027 y 2028, participación en HBM4/HBM4E para Rubin de NVIDIA, competencia de Samsung.
5. **Capex de la industria**: SK Hynix (M15X, Yongin), Samsung (P5), CXMT/YMTC; fechas de Idaho 1 (mediados de 2027), Idaho 2 y Hiroshima (fines de 2028), Nueva York (2030).
6. **Recompras** desde el 9-dic-2026 (autorización de US$35.160 M) y condiciones de la CHIPS Act.
7. **Demanda de IA**: capex de los hiperescaladores 2027-28, recortes de clientes chinos, aranceles y controles de exportación.
8. **Margen y D&A**: cuánto sube la depreciación con el capex nuevo (cada +US$10.000 M de D&A ≈ -4 pp de margen a ventas de ~US$240.000 M).

## 9. Fuentes

- 8-K de resultados del 4T FY26 (30-sep-2026): https://www.sec.gov/Archives/edgar/data/723125/000072312526000018/a2026q4ex991-pressrelease.htm
- 10-K FY26 (9-oct-2026): https://www.sec.gov/Archives/edgar/data/723125/000072312526000023/mu-20260903.htm (Ítem 1: DRAM/NAND/unidades/HBM; MD&A: contratos estratégicos, liquidez, capex FY27, fabs, CHIPS;
  notas 9 deuda, 15 incentivos, 16 RPO y depósitos, impuestos)
- Proxy DEF 14A (24-nov-2026): https://www.sec.gov/Archives/edgar/data/0000723125/000072312526000034/mu-20261124.htm (HBM 2027)
- XBRL companyfacts (CIK 0000723125), bajado el 10-dic-2026; submissions de la SEC (lista de 8-K/10-Q/10-K).
- TradingView scanner, 10-dic-2026: `data/tv_mu_2026-12-10.json` (precio, beta, consenso FY27, precio objetivo, fecha de reporte). Cachés previas: `data/tv_sp500_2026-12-03.json`, `data/tv_sp500_metricas_2026-12-04.json`.
- DGS10: `data/rates/DGS10.csv` (5,01% al 8-dic-2026).
- Llamada del 4T FY26 y cobertura (resúmenes de búsqueda): https://finance.yahoo.com/markets/stocks/articles/micron-technology-inc-mu-q4-090022460.html ; https://stockanalysis.com/stocks/mu/transcripts/699706-q4-2026/ ;
  https://www.benzinga.com/news/26/09/62095451/transcript-micron-technology-q4-2026-earnings-conference-call ; https://www.investing.com/news/transcripts/earnings-call-transcript-micron-tops-q4-2026-estimates-as-demand-stays-hot-93CH-4925992 ;
  https://www.storagenewsletter.com/2026/10/02/micron-technology-fiscal-4q26-and-fy26-financial-results/ ; https://biz.heraldcorp.com/article/10890090 ; https://www.trendforce.com/news/2026-10-01/news-micron-fy2026-revenue-surges-256-to-133-2b-locks-in-35-of-revenue-through-2030/
- Precio y movimientos: https://stocktwits.com/news-articles/markets/equity/mu-sndk-skhy-micron-deals-2031-minimum-prices-beat-margin-highs/cN5TPWKR9Yh ; https://247wallst.com/investing/2026/10/01/micron-slips-3-despite-record-quarter-and-above-consensus-guidance-western-digital-dips-sk-hynix-drifts/ ;
  https://stockanalysis.com/news/micron-memory-stocks-plunge-ai-chip-selloff/ ; https://247wallst.com/investing/2026/11/20/micron-stock-plunges-13-as-barrons-calls-memory-stocks-agonizingly-cheap-western-digital-sandisk-and-seagate-sink-in-ai-chip-selloff/ ;
  https://247wallst.com/investing/2026/11/25/micron-falls-7-as-a-weaker-dram-outlook-and-new-tariffs-hit-memory-stocks-sandisk-drops-7-are-micron-and-memory-stocks-now-a-value-play/ ;
  https://tickeron.com/blogs/micron-technology-mu-stock-navigating-the-26-89-slide-in-a-volatile-memory-market-50915/ ; https://journalarta.com/en/2026/11/26/micron-stock-slides-to-594-37-as-bear-market-selloff-deepens/ ;
  https://en.cryptonomist.ch/2026/12/10/mu-micron-stock-analysis-trading-767/ ; https://www.investing.com/equities/micron-tech-historical-data ; https://www.tikr.com/blog/micron-is-up-138-in-2026-but-46-off-its-june-high-take-profits-or-buy-more
- Consenso y precios objetivo: https://finance.yahoo.com/quote/MU/analysis/ ; https://www.theglobeandmail.com/investing/markets/stocks/MU-Q/pressreleases/6197029/micron-may-become-a-safe-haven-investment-prospect-in-2027-and-beyond/ ;
  https://finance.yahoo.com/markets/stocks/articles/micron-126-sharp-rebound-where-160300209.html ; https://finance.yahoo.com/markets/stocks/articles/micron-205-bnp-paribas-says-210724476.html
- Recompras: https://longbridge.com/news/307463471 ; https://cryptobriefing.com/micron-buyback-15-percent-chips-act/
- HBM: https://aistockwire.com/blog/sk-hynix-hbm-share-50-percent-samsung-33-counterpoint-q2-september-2026 ; https://siliconanalysts.com/analysis/hbm4-market-share-race-2026 ; https://presenc.ai/research/hbm-market-share-samsung-skhynix-micron-2026 ;
  https://www.spglobal.com/market-intelligence/en/news-insights/research/2026/03/micron-rides-ai-memory-boom-as-pricing-power-lifts-forecasts1 ; https://www.fool.com/earnings/call-transcripts/2025/12/17/micron-mu-q1-2026-earnings-call-transcript/
- Ciclo y capacidad: https://hwbusters.com/news/trendforce-sees-dram-contract-prices-peaking-in-2027-and-falling-from-early-2028-or-sooner-if-servers-stall/ ; https://voltgridnews.com/story/trendforce-sees-nand-falling-in-1q27-dram-in-2028-kb-sees-40-rise ;
  https://www.trendforce.com/news/2026-10-06/news-micron-sees-tighter-memory-supply-through-fy28-when-will-the-big-threes-new-capacity-arrive/ ; https://www.trendforce.com/news/2026/12/02/news-micron-claims-2-3-node-dram-and-nand-lead-over-chinese-rivals-construction-to-near-half-of-fy27-capex/ ;
  https://zacks.com/stock/news/3036294/micron-s-higher-fy27-capex-can-supply-security-boost-its-growth-further ; https://www.tomshardware.com/pc-components/dram/micron-inks-long-term-supply-agreements-worth-usd100-billion-says-it-has-no-idea-when-ram-crisis-will-end
- No se pudieron abrir (dominios no habilitados en esta sesión): s25.q4cdn.com (prepared remarks del 4T FY26), www.trefis.com, www.blocksandfiles.com. Lo citado de terceros viene de resúmenes del buscador.
