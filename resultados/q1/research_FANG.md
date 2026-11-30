# Diamondback Energy (FANG): datos para valuar a precio de ciclo medio

Fecha de corte: 30-nov-2026. Notación: **[H]** hecho con fuente y fecha; **[I]** inferencia o cálculo propio.
Montos en millones de USD salvo que se indique otra cosa. El TTM va de oct-2025 a sep-2026 (4T25 + 9M26).

## 0. Contexto de precios (común a las tres compañías)
| Período | WTI (USD/bbl) | Brent | Henry Hub NYMEX (USD/MMBtu) |
|---|---|---|---|
| FY2025 | 64,81 | 68,18 | 3,55 |
| 4T25 | 59,14 | 63,09 | 3,61 |
| 1T26 | 71,93 | 77,93 | 3,93 |
| 2T26 | 92,79 | 97,06 | 2,89 |
| 3T26 | 85,79 | 91,62 | 2,97 |
| TTM sep-26 (promedio simple de los trimestres) | **77,41** [I] | 82,43 [I] | 3,35 [I] |

- [H] Precios índice por trimestre: OXY, comunicado del 3T26, Schedule 8 (sec.gov, 9-nov-2026). COP publica los mismos WTI y un HH "first of month" de 3,43 para FY25 y de 5,05/2,90/2,96 para 1T-3T26.
- [H] En 2026 el precio se disparó por el conflicto de Medio Oriente e Irán y las disrupciones en Ormuz. Hacia mediados de noviembre los flujos por Ormuz volvieron a niveles cercanos a los de antes de la guerra, y la IEA proyecta un excedente de 1,7 mb/d en el 4T26 (prensa, 16 y 17-nov-2026).
- [H] Curva de futuros NYMEX al 30-nov-2026 (TradingView): CL ene-27 84,15; dic-27 72,82; dic-28 68,30. HH dic-27 3,90. Brent primer mes 91,92. La curva está en fuerte backwardation: el mercado ya descuenta una normalización hacia USD 68-73.
- [I] Conclusión: el TTM (WTI de USD 77) y el consenso 2026-27 están inflados por un shock transitorio. El FY2025 (WTI de USD 65) es la mejor referencia de "ciclo medio bajo".

## 1. Resultados FY2025 y TTM a sep-2026
| Concepto | FY2025 | TTM sep-26 | Fuente |
|---|---|---|---|
| Ventas totales | 15.026 | 18.609 | [H] 10-K 2025 / 10-Q 3T26, XBRL `Revenues` |
| De las cuales: venta de crudo comprado (pass-through, margen ~0) | 1.476 | 1.968 | [H] comunicados 4T25 y 3T26 |
| Ventas de hidrocarburos propios + otros | 13.550 | 16.641 | [I] |
| EBIT GAAP (Income from operations) | 1.266 | 2.346 | [H] XBRL `OperatingIncomeLoss` |
| Deterioro full-cost incluido | 3.652 (4T25) | 5.052 (4T25 + 1.400 en 1T26) | [H] |
| **EBIT sin deterioros** | **4.918** | **7.398** | [I] |
| Utilidad neta atribuible a FANG | 1.664 | 2.052 | [H] comunicados 4T25 y 3T26 |
| Utilidad neta consolidada (incluye Viper) | 1.547 | 2.204 | [H] |
| CFO GAAP | 8.758 | 10.359 | [H] |
| Capex (Additions to O&G properties) | 3.523 | 3.898 | [H] |
| FCF GAAP (CFO − capex) | 5.235 | 6.461 | [I] |
| FCF de la compañía (CFO antes de capital de trabajo − capex) | 5.549 (ajustado: 5.892) | 7.185 (1.002 + 6.183) | [H] |
| Producción (MBOE/d / MBO/d) | 921,0 / 497,2 | ~1.000 / ~517 | [H] / [I] |

Precios realizados (sin coberturas) [H] (comunicados de FANG):
| | FY2025 | 4T25 | 1T26 | 2T26 | 3T26 | TTM [I] |
|---|---|---|---|---|---|---|
| Petróleo (USD/bbl) | 64,04 | 58,00 | 73,47 | 96,82 | 87,30 | ~78,9 |
| Gas (USD/Mcf, Waha) | 0,89 | 0,03 | 0,18 | −2,15 | 1,12 | ~−0,2 |
| NGL (USD/bbl) | 17,88 | 13,51 | 16,68 | 18,56 | 20,02 | ~17,2 |
| Combinado (USD/BOE) | 40,02 | 34,02 | 43,40 | 51,68 | 51,03 | ~45,0 |

- [I] El petróleo de FANG se realiza aproximadamente a WTI (−0,3 a +1,5). El gas en Waha vale casi cero o negativo, así que el valor depende de petróleo y NGL. El gas cubierto rindió USD 1,84/Mcf en FY25 gracias a los collars.

## 2. Ítems no recurrentes en el TTM (para normalizar el EBIT)
| Ítem | Monto | Dónde impacta | Fuente |
|---|---|---|---|
| Deterioro full-cost (ceiling test con precio SEC de 12 meses) | 3.652 en 4T25 + 1.400 en 1T26 = **5.052** | EBIT | [H] 10-K 2025 y 10-Q 1T26 |
| Pérdida (ganancia) por derivados | TTM ≈ +176 de ganancia (FY25 +341; 9M26 −16) | Debajo del EBIT | [H] XBRL |
| Ganancia por recompra de deuda bajo la par | 9M26 +137; 4T25 +33 | Debajo del EBIT | [H] |
| Otros ingresos (ventas de EDS y EPIC en 4T25) | 4T25 otros ingresos +302 | Debajo del EBIT | [H] |
| Gastos de fusión | 8 en 9M26 | Menor | [H] |
| Venta de crudo comprado | 1.968 de ventas sin margen | Ventas (infla la base y diluye el margen) | [H] |
- [H] Según la compañía, el deterioro "no fue resultado de otra cosa que el impacto de precios". Las compras grandes (Endeavor) se registraron con precios ~19% más altos que los usados en las reservas de fin de 2025 (carta a accionistas, 23-feb-2026).
- [I] Consecuencia: la depreciación por BOE (13,9 USD/BOE en 3T26, contra 14,8 en 3T25) bajó después de los deterioros. El EBIT futuro sale "mejor" que el histórico con el mismo precio.

## 3. Fusiones y adquisiciones, y cómo distorsionan la comparación
| Operación | Fecha | Monto / efecto | Fuente |
|---|---|---|---|
| Endeavor Energy | Cierre 10-sep-2024 | ~USD 26.000 M (≈117 M acciones + USD 8.000 M cash). Duplicó la escala | [H, de memoria; verificar en el 8-K del 10-sep-2024] |
| Double Eagle IV | Abr-2025 | ~USD 4.100 M (≈6,9 M acciones + USD 3.000 M) | [H, de memoria; verificar] |
| Viper–Sitio (subsidiaria consolidada) | 2025 | Compra all-stock de minerales; agranda el interés minoritario | [H] menciones en el 10-Q 3T26 |
| Ventas de activos: EDS (Deep Blue) USD 694 M; EPIC Crude; Viper no-Permian USD 617 M | 4T25-1T26 | ~USD 1.800 M de entradas | [H] carta del 4T25 |
| "2026 Drop Down" a Viper; compras de Viper (Riverbend, McElroy Ranch) | 2026 | Compra de propiedades por 1.909 en 9M26 | [H] 10-Q 3T26 |
| **Double Eagle (Spanish Peak + Lone Peak + DE West Texas), pendiente** | Firmado 13-nov-2026; cierre esperado 21-dic-2026 | USD 2.150 M cash + 15,56 M acciones (≈USD 2.860 M a 184 USD) ≈ **USD 5.000 M**; ~176k acres netos; ~35 MBO/d (92 MBOE/d, 38% petróleo) en 2027; 495 locaciones netas; ~4,0x EBITDA 2027; "leverage neutral" | [H] 8-K y comunicado del 16-nov-2026 |
- [I] Ventas 2024 → 2025: +36%, casi todo por M&A (Endeavor un año completo más Double Eagle IV) y no orgánico. La CAGR de 10 años de FANG se compone de adquisiciones con acciones: la "base rate" de crecimiento propio es mucho menor.
- [I] Consenso: TradingView muestra ventas FY2027 de 18.766 M y EPS FY2027 de 23,2 USD [H, TradingView, 30-nov-2026, no validado]. Ese EPS es coherente con un WTI de USD 80-85 y no con USD 65-75. Las ventas incluyen crudo comprado y quizás aún no incluyen la nueva compra a Double Eagle.
- [I] La mediana de margen EBIT de 10 años del screen (46%) mezcla 2021-23 (WTI de USD 68-95) con una base de activos pre-Endeavor de menor DD&A. A USD 65 el margen normalizado da ~30% sobre ventas totales (~34% sin crudo comprado).

## 4. Producción, guía, capex, breakeven y sensibilidad
- [H] 3T26: 525 MBO/d y 1.034 MBOE/d. Guía FY2026: ~524 MBO/d y ~1.015 MBOE/d. 4T26: 518-528 MBO/d (1.025-1.045 MBOE/d) (comunicado del 2-nov-2026).
- [H] Capex 2026: USD 3.950-4.000 M (desde ~3.900). 4T26: USD 1.000-1.050 M.
- [H] Plan original 2026: actividad y producción **planas** con capex de USD 3.600-3.900 M para 500-510 MBO/d (carta del 4T25, 23-feb-2026). Es la mejor referencia de **capex de mantenimiento**: ~USD 3.750 M por ~505 MBO/d.
- [H] 2027: sin guía formal (llega en febrero). Plan con 5 flotas eléctricas de simulfrac y ~19-20 equipos; los pies completados serían "relativamente planos" (resúmenes de la llamada del 3-nov-2026, fuentes secundarias). Double Eagle "no requiere agregar un equipo".
- [I] Capex de mantenimiento pro forma 2027 con Double Eagle: ~USD 4.200-4.400 M, más una posible inflación de servicios (la compañía la advierte si el WTI sigue en tres dígitos).
- [H] Breakeven: el dividendo base está "protegido por debajo de USD 40/bbl a niveles de producción de mantenimiento" (carta del 1T26, may-2026, cuando el dividendo era de 4,40 USD).
- [I] Breakeven recalculado con el dividendo de 4,72 USD, ~295 M acciones pro forma, capex de mantenimiento de USD 4.300 M y distribuciones de Viper a minoritarios: **WTI de ~USD 41-43** para capex más dividendo; **~USD 33-35** solo para capex de mantenimiento.
- [I] Sensibilidad: una regresión del EBIT trimestral sin deterioros contra el WTI (1T25-3T26) da **~USD 208 M anuales de EBIT por cada USD 1 de WTI** con la escala actual. Pro forma con Double Eagle son ~USD 215-220 M antes de impuestos y ~USD 170 M de CFO.
- [H] Coberturas: puts de WTI y Brent a USD 50-55 por ~260 kb/d en 4T26, que bajan a ~50 kb/d en 4T27; collars de HH en 2027 por 720 MMBtu/d con piso de 2,88 y techo de 6,37 (comunicado del 3T26). Protegen a la baja y no limitan el petróleo al alza.

## 5. EBIT y FCF estimados a WTI de USD 65 y USD 75 (ciclo medio)
Supuestos [I]: petróleo realizado = WTI; NGL al 26% del WTI; gas Waha a USD 1,0-1,25/Mcf. Costos en efectivo de ~USD 10,9/BOE (LOE de 6,05; GP&T de 1,4; impuestos a la producción del 6,5% de las ventas; G&A de 0,6). DD&A de USD 14,0/BOE. Tasa contable del 23% (guía); impuestos en efectivo del 20%. Capex de USD 4.300-4.400 M. Pro forma con Double Eagle: ~1.120 MBOE/d y ~560 MBO/d.

| (USD M, año 2027 normalizado) | WTI USD 65 | WTI USD 75 |
|---|---|---|
| EBIT, escala actual (regresión) | ~4.900 | ~7.000 |
| EBIT pro forma con Double Eagle | ~5.400 | ~7.600 |
| Ventas totales (incluye ~2.000 de crudo comprado) | ~17.800 | ~20.500 |
| Margen EBIT sobre ventas totales / sin crudo comprado | ~30% / ~34% | ~37% / ~42% |
| NOPAT (EBIT × 0,77) | ~4.150 | ~5.850 |
| CFO antes de capital de trabajo | ~9.800 | ~11.600 |
| FCF consolidado (CFO − capex) | **~5.500-6.000** | **~7.200-7.600** |
| FCF atribuible a FANG (menos distribuciones de Viper a minoritarios, ~0,6-0,7 bn) | ~4.900 | ~6.500 |
| FCF por acción (294,8 M pro forma) / rendimiento a USD 184 | ~16,6 USD / ~9,0% | ~22 USD / ~12% |

Contraste [I]: el FY2025 real, con WTI de USD 64,8 y 921 MBOE/d, dio un FCF ajustado de 5.892, ayudado por las coberturas de gas y un impuesto en efectivo bajo. Eso respalda el rango de USD 65.

**Qué precio de petróleo descuenta la cotización** [I]:
- EV pro forma ≈ capitalización 54.270 (294,8 M × 184,09) + deuda neta 14.970 (12.817 + 2.150) + minoritario de Viper a valor libros 6.167 ≈ **USD 75.400 M**. El minoritario a valor de mercado sería mayor, así que el EV está subestimado.
- WACC según la convención del proyecto: Rf de 4,85% (DGS10 del 25-nov-2026) + beta acotada en 0,8 × 5% = **8,85%**. La beta de 5 años de TradingView es ~0,47, por debajo del piso.
- Residual de Rappaport (NOPAT/WACC, sin crecimiento): descuenta un **WTI de ~USD 80** perpetuo.
- Perpetuidad de FCF desapalancado: el capex de mantenimiento (~USD 10,5/BOE) es menor que el DD&A (USD 14/BOE) porque las compras se registraron caras. Por esta vía descuenta un **WTI de ~USD 70**.
- Valor por acción con la convención NOPAT/WACC: ~USD 88 a WTI de 65 y ~USD 153 a WTI de 75. Con FCF desapalancado: ~USD 150 a 65 y ~USD 215 a 75.
- Lectura: a USD 184 el precio descuenta un WTI de USD 70-80. El "upside" de 3x del screen desaparece con precios de ciclo medio.

## 6. Balance, retorno al accionista y reservas
- [H] Deuda total consolidada al 30-sep-2026: 13.375; deuda neta consolidada: 12.817. Sin Viper: deuda 10.965 y deuda neta 10.417. El 1-oct-2026 rescató a la par las notas 2026 por 698. Recompró bonos 2054/2064 bajo la par (comunicado del 3T26).
- [I] Pro forma con Double Eagle: deuda neta consolidada de ~15.000, ~1,1x EBITDA a USD 65.
- [H] Dividendo base de 1,18 USD/trimestre (4,72 anual, +7,3%), con rendimiento de ~2,3%. Recompras: 2025, 13,84 M de acciones por USD 2.000 M a 145,26 USD; 9M26, USD 431 M en mercado + USD 509 M a SGF (parte relacionada); 4T26 hasta la fecha, USD 73 M a 186,69 USD. En 2026 abandonó el compromiso de devolver un % mínimo del FCF; compra de forma "oportunista" con un "techo" que calcula con precios de ciclo medio.
- [H] Reservas probadas al 31-dic-2025: 3.618 MMBOE (49% petróleo, +2%); PDP de 2.521 MMBOE. Las PUD comprenden 1.351 locaciones horizontales (1.321 en Midland). Auditadas por Ryder Scott.
- [I] Reservas probadas / producción 2025 (336 MMBOE) = **~10,8 años**.
- [H] Inventario adicional: Barnett/Woodford con 224k acres netos (+12% desde feb-2026); costo de perforación de ~USD 350/pie en el mejor pozo y de completación <USD 400/pie. Double Eagle suma 495 locaciones netas.
- [I] La duración del inventario de calidad es la variable clave del residual. FANG reconoce que el crecimiento de recursos de la próxima década será menor que el de la anterior.

## 7. Value triggers y qué vigilar
- Ventas: precio del WTI (backwardation hacia USD 68-73) y diferencial de Waha (hoy gas ≈ 0). Las nuevas salidas de gas (Solitude 4,5 bcf/d en 2S-2029) y los contratos de GNL y energía para data centers pueden re-precificar el gas. Volumen: Double Eagle (+92 MBOE/d) y productividad de Barnett.
- Costos: LOE de USD 5,95-6,20/BOE; inflación de servicios (diésel, arena, casing) si el petróleo sigue alto; EOR con surfactantes (−1% de declino base equivale a 10-15 pozos menos por año).
- Inversión: tasa de reinversión (~32% en 2026), costo por pie y ritmo de compras chicas ("ground game": 34 compras por USD 406 M en 2026).
- Vigilar: (1) la guía 2027 de febrero; (2) nuevos deterioros si el precio SEC de 12 meses cae; (3) el minoritario de Viper y las transacciones con partes relacionadas (SGF y Double Eagle); (4) emisión de acciones en M&A (las 15,56 M nuevas diluyen ~5,6%); (5) el precio de las recompras contra el "techo" de ciclo medio.

## 8. Fuentes
- Comunicado 3T26 (EX-99.1) y carta a accionistas (EX-99.2), 2-nov-2026: https://www.sec.gov/Archives/edgar/data/1539838/000153983826000180/
- 8-K y comunicado de la compra a Double Eagle, 13/16-nov-2026: https://www.sec.gov/Archives/edgar/data/1539838/000110465926128377/
- 8-K de la enmienda del acuerdo con SGF, 29-sep-2026: https://www.sec.gov/Archives/edgar/data/1539838/000110465926112325/
- Comunicado y carta del 4T25 / FY2025, 23-feb-2026: https://www.sec.gov/Archives/edgar/data/1539838/000153983826000006/
- Comunicado del 1T26, 4-may-2026: https://www.sec.gov/Archives/edgar/data/1539838/000153983826000073/
- XBRL companyfacts (local): /home/user/expectation-investing/data/sec/companyfacts_0001539838.json (descargado el 26-nov-2026)
- Precios índice: comunicado 3T26 de OXY, Schedule 8: https://www.sec.gov/Archives/edgar/data/797468/000162828026072193/
- Cotización, consenso y futuros: scanner de TradingView (API no oficial), 30-nov-2026
- Mercado petrolero: https://www.nationthailand.com/news/world/40073582 (16-nov-2026); https://gvwire.com/2026/11/19/oil-prices-inch-up-as-tanker-disruptions-offset-surplus-supply-outlook/ (19-nov-2026)
- Dividendo protegido <USD 40 (carta del 1T26): https://finviz.com/news/350319/letter-to-stockholders-issued-by-diamondback-energy-inc
- Llamada del 3T26 (resúmenes secundarios): https://rbnenergy.com/daily-posts/analyst-insight/q3-2026-earnings-calls-diamondback-holds-525-mbbld-barnett-closes-core ; https://fortune.com/company/diamondback-energy/earnings/q3-2026/
- Rf: /home/user/expectation-investing/data/rates/DGS10.csv (FRED, 25-nov-2026)
