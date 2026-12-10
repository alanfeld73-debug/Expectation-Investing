# Coherent Corp. (COHR): research para Expectations Investing

Fecha de corte: 1-dic-2026. Moneda: USD. Año fiscal: cierra el 30 de junio (FY26 = jul-2025 a jun-2026; 1T FY27 = jul-sep 2026).
Convención: **[H]** = hecho con fuente y fecha; **[I]** = inferencia o estimación propia.
Fuentes principales: 8-K del 1T FY27 (EX-99.1 y EX-99.2 con la presentación, 4-nov-2026), 10-Q del 1T FY27 (4-nov-2026), 10-K FY26 (14-ago-2026),
8-K del 4T FY26 (12-ago-2026), 8-K del 19-nov-2026 (recompra), XBRL de la SEC (`data/sec/companyfacts_0000820318.json`) y TradingView (`data/tv_cohr_2026-12-01.json`).

---

## 0. Conclusión para el modelo (¿la historia de márgenes sirve de guía? ¿el consenso de +58% es un error?)

**El consenso no es un error ni incluye M&A: es crecimiento orgánico guiado por la gerencia.** La compañía guía un crecimiento de ventas
**pro forma de más de 60% en FY27** (sin las desinversiones; nota de prensa del 4-nov-2026) [H]. El consenso de TradingView (US$11.211 M, +57,5%
sobre los US$7.118 M reportados de FY26) equivale a ~+60% sobre una base pro forma de FY26 de ~US$7.000 M [I]. Lo impulsan los transceptores
800G/1.6T para IA (Datacenter +85% interanual en el 1T), el scale-across/DCI (~US$1.000 M anualizados) y, desde 2027, PhotonLink (CPO/NPO) [H].
Las ventas del 1T FY27 ya fueron US$2.370 M (+50% reportado, +56% pro forma) y la guía del 2T es de US$2.550-2.750 M [H].

**La historia de márgenes (EBIT GAAP de 2-13% en FY17-FY26; ROIC mediano de 6%) no describe el negocio actual.** La mezcla pasó a
Datacenter & Communications (82% de las ventas del 1T FY27) [H]; el EBIT GAAP subió de 5,0% (FY25) a 12,6% (FY26) y **15,9% en el 1T FY27** [H],
y la gerencia elevó su meta a un margen bruto no-GAAP de **más de 45% en algún trimestre antes de fines de 2028** (antes: 42%, Investor Day 2025) [H].
Margen EBIT GAAP sostenible sugerido a 3 años: **12% / 20% / 24%** (bajista/base/alcista) [I].

**El problema es otro: la inversión y el precio.** El capex TTM (US$1.782 M; US$776 M solo en el 1T FY27) más el capital de trabajo dejan un FCF TTM
de -US$1.834 M [H]. Es inversión anticipada para una demanda contratada (LTA de PhotonLink por ~US$20.000 M a cinco años desde 2028, acuerdo con
NVIDIA) [H], pero sube la intensidad de capital de una industria cíclica. Con la convención del proyecto (WACC 13,3% por beta acotada en 1,8;
residual sin crecimiento), **el precio de US$270 exige crecer ~33% por año durante 10 años con 20% de margen EBIT**; los escenarios razonables valen
**US$20-140 por acción** (sección 8). Aun duplicando las ventas cada ~3 años, el valor no llega al precio. Es un caso donde el residual de Rappaport
y la beta alta castigan mucho; ver la sensibilidad al WACC en la sección 8.

---

## 1. Cifras del último ejercicio, trimestres y TTM

| Concepto (USD M) | FY25 [H] | FY26 [H] | 2T FY26 | 3T FY26 | 4T FY26 | 1T FY27 | TTM [I, suma] |
|---|---|---|---|---|---|---|---|
| Ventas | 5.810 | 7.118 | 1.686 | 1.806 | 2.046 | 2.370 | **7.907** |
| Datacenter & Communications | 3.755 | 5.275 | ~1.208 [I] | 1.362 | 1.615 | 1.952 | ~6.137 |
| Industrial | 2.055 | 1.844 | ~478 [I] | 444 | 431 | 419 | ~1.770 |
| Margen bruto GAAP | 35,2% | 37,5% | 36,9% | 37,7% | 38,5% | 39,1% | 38,9% |
| Margen bruto no-GAAP | 37,9% | 39,4% | n.d. | 39,6% | 40,2% | 40,6% | |
| I+D | 582 | 723 | 166 | 186 | 216 | 237 | 805 |
| SG&A | 927 | 1.045 | 259 | 268 | 266 | 305 | 1.097 |
| EBIT GAAP (definición de la compañía, con ganancias y deterioros) | 290 | 898 | 184 | 201 | 254 | 378 | 1.017 |
| **EBIT GAAP limpio** (sin deterioros de activos en venta ni ganancia por venta de negocios) | ~375 | ~838 | 195 | 192 | 298 | 378 | **1.063 (13,4%)** |
| EBIT no-GAAP | 1.037 | 1.457 | n.d. | 366 | 446 | 550 | |
| Utilidad neta atribuible | 49 | 805 | 147 | 191 | 241 | 385 | 963 |
| EPS diluido GAAP / no-GAAP | -0,52 / 3,53 | 4,12 / 5,61 | | 0,97 / 1,41 | 1,19 / 1,74 | 1,90 / 2,09 | |
| Flujo de caja operativo | 634 | 80 | | | | -93 | -59 |
| Capex | 441 | 1.103 | 154 | 290 | 556 | 776 | **1.775** |

- Segmentos 2T FY26 estimados por diferencia (FY26 menos 1T, 3T y 4T; el 1T FY26 de Datacenter & Communications fue 1.090) [I].
- La "ganancia operativa" de TradingView (US$1.195 M TTM) incluye otros ingresos (intereses ganados, cambio, venta de inversiones: ~US$150 M en el TTM) [I]. Para el modelo uso el **EBIT GAAP limpio de US$1.063 M (13,4%)**.
- Run rate del 1T FY27: EBIT GAAP 15,9% (no-GAAP 23,2%) [H].
- Segmentos (desde el 1-jul-2025 hay dos; antes eran Networking, Materials y Lasers) [H, 10-K]. Ganancia del segmento FY26: Datacenter & Communications 1.330 (25,2% de sus ventas), Industrial 423 (22,9%); 1T FY27: 509 (26,1%) y 122 (29,1%). Costos corporativos no asignados: 297 en FY26 [H].
- Dentro de Datacenter & Communications, en el 1T FY27 [H, presentación del 4-nov-2026]: Datacenter +17% trimestral y +85% interanual; Communications +34% y +84%; scale-across/DCI >US$200 M (~4x interanual, ~US$1.000 M anualizados).
- La compañía no publica ventas separadas de láseres, materiales/SiC ni transceptores desde el cambio de segmentos. SiC y láseres industriales están en Industrial (US$419 M en el trimestre; la gerencia espera que vuelva a crecer en el 2T FY27 por los pedidos de equipos de semiconductores) [H].
- Geografía FY26 (por sede del cliente) [H]: Norteamérica 4.634 (65%), Europa 814, China 813 (11%).

## 2. Desinversiones, ítems no recurrentes y comparabilidad

| Ítem | Monto | Período | Fuente |
|---|---|---|---|
| Venta de aeroespacial y defensa (Industrial) | ~US$400 M; ganancia de 115 | cerró el 2-sep-2025 (1T FY26) | [H] 10-Q, nota 7 |
| Venta de la división de herramientas de procesamiento de materiales de Múnich (Industrial) | pérdida neta de 96 (deterioros de 105, ganancia de 9 al cerrar) | cerró el 30-ene-2026 (3T FY26) | [H] 10-Q |
| Otros deterioros de activos en venta (tres entidades de Industrial; una sigue en venta) | 64 en FY26 (44 en el 4T) | FY26 | [H] |
| Reestructuración | 160 (FY25); 63 (FY26); 9 (1T FY27) | | [H] |
| Integración, consolidación de sitios y otros | 38 (FY25); 80 (FY26); 21 (1T FY27) | recurrente en la práctica | [H] |
| Amortización de intangibles (compra de Coherent Inc. en 2022) | 303 (FY25); 280 (FY26); 69,5 por trimestre | programada: FY27 277, FY28 243, FY29 274, FY30 252, FY31 240 | [H] 10-K |
| SBC | 161 (FY25); 194 (FY26); 73 (1T FY27) | sube; bono especial de PSU de US$100 M (ago-2026) | [H] |
| Beneficios fiscales discretos | tasa efectiva GAAP de 7% en FY26 y -6% en el 1T FY27 | | [H] |

**Comparabilidad** [I]:
- Las ventas **pro forma** excluyen aeroespacial y defensa y Múnich en todos los períodos [H]. La diferencia es de ~US$62 M en el 1T FY26 (1.581 reportado vs ~1.519 pro forma, implícito en el +56%) y de ~US$89 M en el 4T FY25 [I, calculado de los crecimientos].
- FY26 pro forma ≈ **US$7.000 M** (7.118 menos ~US$120 M de negocios vendidos) [I]. El TTM de 7.907 incluye a Múnich en el 2T FY26 y en enero (~US$50-80 M) [I]: el TTM pro forma es ~US$7.840 M.
- El consenso de FY27 de US$11.211 M es comparable con la base pro forma (+60%) y **no incluye adquisiciones** [I]. No hay M&A anunciado; lo único nuevo en el período es la venta de acciones a NVIDIA (no suma ventas) [H].
- Los márgenes de FY25-FY26 mejoran en parte porque se fueron negocios de menor margen (la gerencia lo dice para Industrial) [H].

## 3. Guía de la gerencia y consenso

**2T FY27 (oct-dic 2026), guía del 4-nov-2026** [H]: ventas US$2.550-2.750 M; margen bruto no-GAAP 40-42%; opex no-GAAP US$430-450 M; tasa no-GAAP 18-20%; EPS no-GAAP US$2,28-2,48.

**FY27 y después** [H, nota de prensa y presentación del 4-nov-2026]:
- Crecimiento pro forma de FY27 de **más de 60%**, "más del doble" del crecimiento pro forma de FY26.
- Primer trimestre de **US$3.000 M** antes del fin de FY27 y primer trimestre de **US$4.000 M** en FY28.
- PhotonLink (plataforma de óptica integrada para CPO, NPO y chip a chip): ventas de más de US$100 M en el trimestre de mar-2027 y US$250 M por trimestre antes de fines de 2027; LTA por **~US$20.000 M a cinco años**, con un cliente no identificado, cuyas ventas empiezan a crecer a principios de 2028.
- Scale-across/DCI: se espera que las ventas trimestrales se dupliquen respecto del 1T antes de fines de 2027. Multi-Rail: empieza a vender en el trimestre de mar-2027.
- 2027 calendario "básicamente reservado"; los clientes ya hacen pedidos para 2028 [H, Zacks / resúmenes de la llamada].
- Margen bruto no-GAAP: primer trimestre por encima de **45%** antes de fines de 2028 [H].

**Implícito** [I]: FY27 de US$11.200 M = 2.370 (1T) + ~2.650 (2T) + ~2.950 (3T) + ~3.250 (4T). Ventas de los próximos 12 meses (2T FY27 a 1T FY28) ≈ US$12.300-12.400 M, **+56% sobre el TTM**.

**Consenso** (las fuentes no coinciden en la fecha):

| Fuente | Ventas FY27 | Ventas FY28 | EPS FY27 (no-GAAP) | EPS FY28 | Precio objetivo |
|---|---|---|---|---|---|
| TradingView, 1-dic-2026 [H] | 11.211 | n.d. | 10,41 | n.d. | 368 (promedio) |
| Chartmill, 15-nov-2026 (28 analistas) [H, resumen de búsqueda] | n.d. | n.d. | 10,55 | n.d. | |
| TIKR, sep-2026 (antes del 1T) [H] | 10.630 | 14.760 | 9,39 | 13,92 | |
| 24/7 Wall St, sep-2026 [H] | | | | 13,95 | 416 |
| Webull (sin fecha) [H] | | | | | 388 (máximo 465) |

- El consenso de FY28 de ~US$14.800 M es de septiembre; con la guía de un trimestre de US$4.000 M en FY28 probablemente ya está en US$15.000-16.000 M [I].
- El EPS no-GAAP de FY27 de ~10,5 sobre 202 M de acciones diluidas equivale a una utilidad no-GAAP de ~US$2.120 M [I].

## 4. Márgenes: GAAP vs no-GAAP y margen sostenible

**Puente del 1T FY27 (USD M; % de ventas)** [H, tabla 6]:

| | Margen bruto | EBIT |
|---|---|---|
| GAAP | 927,8 (39,1%) | 377,9 (15,9%) |
| + SBC | 6,1 | 73,2 (3,1%) |
| + amortización de intangibles adquiridos | 27,7 | 69,5 (2,9%) |
| + integración, consolidación de sitios y otros | 0,4 | 21,2 (0,9%) |
| + reestructuración | | 8,6 (0,4%) |
| No-GAAP | 961,9 (40,6%) | 550,3 (23,2%) |

FY26: EBIT GAAP 898 (12,6%) vs no-GAAP 1.457 (20,5%). Diferencia: SBC 194, amortización 280, reestructuración 63, deterioros 64,
integración 80, menos la ganancia por la venta de negocios de 124 [H, 10-K nota 20].

**Metas** [H]: Investor Day de 2025: margen bruto no-GAAP de 42%+ y margen operativo no-GAAP de 24%+ en el largo plazo. Nov-2026: margen bruto no-GAAP de
45%+ en algún trimestre antes de fines de 2028, por optimización de precios, menores costos y más láseres de InP propios (6 pulgadas). En la llamada
se dijo que la mezcla de componentes propios vs comprados todavía no cambió en forma material [H, resúmenes de la llamada].

**Margen EBIT GAAP sostenible a 3 años (FY29-FY30)** [I]:
- Margen bruto no-GAAP de 44% + opex no-GAAP de ~15-16% de las ventas (la guía del 2T da 16,6%, y baja con el apalancamiento operativo) ⇒ EBIT no-GAAP de ~28%.
- Menos SBC (~3%), amortización (~US$250 M ≈ 1,7% sobre ~US$15.000 M) e integración/reestructuración (~0,5%) ⇒ **EBIT GAAP de ~23%** si se cumple la meta.
- Descuento por el ciclo de precios de la óptica (los precios por bit bajan 15-25% por año y la ventaja de costo de los láseres propios puede no trasladarse) ⇒ **base 20%**. El bajista (12%) supone un exceso de capacidad de láseres EML de InP en 2028 (lo preguntó un analista en la llamada) [H] y vuelve a la parte alta de la historia. El alcista (24%) es la meta cumplida con apalancamiento operativo.
- La historia (2-13%) mezclaba láseres industriales, materiales, telecom y la integración de Coherent Inc.; sirve como piso del bajista, no como base.

## 5. Capex e inversión incremental

| USD M | FY24 | FY25 | FY26 | 1T FY26 | 4T FY26 | 1T FY27 | TTM |
|---|---|---|---|---|---|---|---|
| Capex (pagado) [H] | 347 | 441 | 1.103 | 104 | 556 | 776 | 1.775 |
| Capex devengado e impago (en proveedores) al cierre [H] | 63 | 67 | 372 | | | 528 | |
| D&A total [H] | 560 | 554 | 522 | | | ~147 | |
| de ello, depreciación [H] | 272 | 251 | 242 | 53 | | 78 | |
| Capex / ventas [I] | 7,4% | 7,6% | 15,5% | 6,6% | 27,2% | 32,7% | 22,4% |

**¿Por qué US$1.800 M?** [H, 10-K, 10-Q y llamada]: expansión de la capacidad de InP de 6 pulgadas (Sherman, Texas, 700.000 pies²; Europa),
VCSEL de GaAs de 6 pulgadas, líneas de transceptores 1.6T, capacidad para el acuerdo con NVIDIA (que "puede requerir inversiones incrementales en
equipos, mano de obra y capital de trabajo hasta 2030") y para el LTA de PhotonLink. La capacidad interna de InP se duplicó en un año (un trimestre antes
de lo previsto) y se espera que se duplique otra vez antes de fines de 2027. Se espera que el capex del 2T FY27 suba otra vez; **no hay guía de capex anual** [H].
El SiC tiene su propia caja restringida (US$581 M en Silicon Carbide LLC, aportados por Denso y Mitsubishi Electric) [H].

**Financiamiento** [H]: US$2.000 M de NVIDIA en acciones (7,79 M a US$256,80; 2-mar-2026); anticipos de clientes (pasivos contractuales de 63 a 333 en el 1T FY27;
la gerencia dice que casi todos los LTA traen un pago por adelantado o de ingeniería no recurrente); líneas locales sin garantía de la controladora (US$598 M +
US$205 M usados al 30-sep); término preliminar de CHIPS por US$50 M.

**Capital de trabajo** [H]: inventarios de 2.581 a 3.341 en un trimestre (+737); proveedores +430. El FCO de FY26 fue de solo US$80 M (utilidad neta de 805) por el aumento de inventarios.

**¿Extraordinario o recurrente?** [I]: el nivel de 2026-27 es una rampa (capex de 4-7x la depreciación, para ventas que llegan en 2028 con PhotonLink),
pero la industria exige reinvertir en cada generación (200G → 400G por carril, CPO). Capex normalizado sugerido: 10-12% de las ventas después de la rampa
(vs 7% en FY24-25), con una depreciación que converge a ~6-8%.

**Inversión incremental sobre ΔVentas** [I]:
- TTM: reinversión ≈ NOPAT (~850) - FCF (-1.834) ≈ US$2.700 M sobre ΔVentas de 1.864 (7.907 - 6.043) ⇒ **~145%** (anticipada; no es representativa).
- Capital tangible (PP&E de 3.870 + capital de trabajo neto de ~2.700) ≈ US$6.600 M sobre ventas anualizadas de ~US$9.500 M ⇒ ~0,7 de capital por dólar de ventas.
- Ciclo FY26-FY28: si las ventas van de ~7.000 a ~15.000 M con capex acumulado de ~US$5.000-6.000 M menos ~US$1.000 M de depreciación más ~US$1.500 M de capital de trabajo ⇒ ~60-80% de ΔVentas; con anticipos de clientes, ~45-60%.
- Sugerido: **60% / 45% / 35%** (bajista/base/alcista). El año 1 real será más alto (>100%).

## 6. Balance, acciones y tasa impositiva

Al 30-sep-2026 [H, 10-Q]:
- Deuda total **4.001** (Term A, Term B-3 con vencimiento el 1-jul-2029 a SOFR + 1,75%, notas senior, US$598 M de la línea de agosto de 2026 y US$205 M de las líneas locales); tasa promedio de 5%; revolver de US$700 M sin usar. Arrendamientos operativos de 346 ⇒ **deuda con arrendamientos 4.347** (cifra de TradingView).
- Caja 1.553 + inversiones de corto plazo 200 + caja restringida corriente 45 = **1.798**. Caja restringida no corriente de 539, de Silicon Carbide LLC (solo para el SiC): no la cuento.
- **Deuda neta ≈ US$2.550 M** [I: 4.347 - 1.798]; sin arrendamientos, US$2.200 M.
- Interés minoritario: 25% de Silicon Carbide LLC (Denso y Mitsubishi Electric pagaron US$1.000 M en dic-2023); valor contable de 332 [H]. Restar ~US$300-1.000 M del valor del equity según cuánto valga el SiC [I].
- Recompra de hasta **US$2.000 M** aprobada el 18-nov-2026 (8-K del 19-nov) [H].

**Acciones** [H]: **196,96 M** en circulación al 2-nov-2026 (portada del 10-Q); diluidas promedio del 1T FY27 de 202,0 M (5,8 M de equivalentes por planes de acciones).
**Ya no hay preferidas de Bain**: las Serie B-1 y B-2 se convirtieron en 30,1 M de acciones comunes en el 2T FY26 (oct-dic 2025); se reclasificaron US$2.500 M de patrimonio temporal a comunes.
Market cap: 270,07 x 196,96 = **US$53.190 M** [I].

**Tasa impositiva** [H]: efectiva GAAP de -8% (FY24), 68% (FY25, por activos en venta y reserva de valuación), 7% (FY26, liberación de posiciones inciertas, SBC y Alemania)
y -6% (1T FY27). Tasa normalizada no-GAAP de **19%** para FY26 y FY27. Sugerido: **20%** [I] (mezcla de EE.UU. 21% con Asia; Pillar Two).

## 7. Competencia y ventaja

- **Participación de mercado** [H, Counterpoint, ago-2026, vía búsqueda]: transceptores para centros de datos, Innolight ~27%, Coherent ~17%, Eoptolink tercero. Según un análisis basado en LightCounting, Eoptolink ya pasó a Coherent en transceptores puros. Yole proyecta 50-60% de los 1.6T de 2026 para Innolight [H, resumen de búsqueda].
- **Márgenes de los rivales chinos**: margen neto 2023-24 de 33% (Eoptolink) y 22% (Innolight) vs pérdidas o márgenes finos en Coherent y Lumentum [H, resumen de búsqueda]. Compiten en ensamblado con láseres comprados (en buena parte a Lumentum y Coherent).
- **Lumentum**: el otro gran proveedor de láseres EML/CW de InP; también firmó una asociación con NVIDIA (mar-2026) [H]. **Broadcom**: DSP, láseres y switches con CPO [I, conocimiento general].
- **Integración vertical** [H, 10-K]: Coherent fabrica láseres, detectores, circuitos integrados, ópticas pasivas, PIC y el transceptor completo; es de los primeros con InP de 6 pulgadas. Los EML de 200G por carril (Coherent y Lumentum) son el cuello de botella de los 1.6T en 2026 [H, Yole]. Es una ventaja de costo y de abastecimiento mientras haya escasez, no una barrera permanente.
- **Concentración de clientes** [H, 10-K]: dos clientes de más de 10% de las ventas cada uno en FY26. NVIDIA: acuerdo plurianual no exclusivo con un compromiso de compra de "varios miles de millones" y derechos de capacidad, más US$2.000 M en acciones. LTA de PhotonLink de ~US$20.000 M con un cliente no identificado. Los LTA suelen durar hasta fines de la década [H].
- **CPO** [H/I]: Coherent está en ambos lados (pluggables 1.6T y PhotonLink para CPO/NPO, con clientes ancla y ventas desde el 4T de 2026). El riesgo es que el valor pase a los fabricantes de switches y a TSMC, y que el láser externo se vuelva un commodity. Morgan Stanley espera solo 6-7 M de motores ópticos de CPO en 2027 (el mercado esperaba 20-30 M) [H, resumen de búsqueda].
- **Precios y ciclo**: la óptica de centros de datos tuvo ciclos de exceso de capacidad (2001, 2019). Los analistas ya preguntan por un exceso de capacidad de EML de InP en 2028 [H]. Riesgo político: una propuesta de la FCC para prohibir transceptores chinos (ago-2026) favorecería a Coherent [H, Counterpoint].
- **Costos de cambio y efecto de red** [I]: **no hay efecto de red**. Hay costos de cambio moderados por la calificación (6-12 meses por cliente y generación) y por los LTA con anticipos, pero cada generación (800G → 1.6T → 3.2T/CPO) se vuelve a licitar. Los hyperscalers usan dos o tres proveedores a propósito.
- **Duración de la ventaja** [I]: corta a media, de **3-7 años (base 5)**. El ROIC histórico (6% mediano) nunca superó el WACC en forma sostenida; el spread actual depende de la escasez de láseres.

## 8. Escenarios sugeridos para el modelo [I]

Base: ventas TTM 7.907 (pro forma ~7.840), EBIT GAAP limpio TTM 1.063 (13,4%), deuda 4.347, caja 1.798, 196,96 M de acciones, tasa 20%,
WACC 13,26% (Rf 4,94% al 27-nov-2026; beta 2,16 acotada a 1,8 ⇒ Ke 13,94%; Kd después de impuestos 4,95%; peso de la deuda 7,6%).
Con la desaceleración lineal estándar (año 1 → año 10), un año 1 de +50% lleva las ventas a ~US$80.000 M en 10 años, algo que no es razonable;
por eso sugiero **trayectorias explícitas** (`Escenario.trayectoria`).

| | Bajista (30%) | **Base (50%)** | Alcista (20%) |
|---|---|---|---|
| Tesis | La rampa de 2027 se cumple, pero en 2028 hay exceso de capacidad de InP y bajan los precios; Coherent vuelve a ser un proveedor cíclico | Se cumple la guía de FY27-28 (trimestres de US$3.000 y 4.000 M), después crece como el mercado de óptica para IA con márgenes de ~20% | PhotonLink/CPO y la escasez de láseres sostienen el crecimiento y la meta de 45% de margen bruto |
| Crecimiento año 1 | 30% | **50%** | 58% |
| Trayectoria años 1-10 | 30, 0, -5, 5, 5, 4, 4, 3, 3, 3 | **50, 22, 12, 8, 7, 6, 5, 5, 4, 4** | 58, 30, 20, 12, 10, 8, 7, 6, 5, 5 |
| Crecimiento año 10 | 3% | **4%** | 5% |
| Ventas año 10 (USD M) | ~12.700 | **~23.700** | ~32.400 |
| Margen EBIT GAAP objetivo | 12% | **20%** | 24% |
| Años para llegar | 3 | **3** | 3 |
| Inversión incremental (% de ΔVentas) | 60% | **45%** | 35% |
| Valor por acción (motor `ficha.calcular`, v1) | ~20 | **~79** | ~139 |
| vs precio de US$270,07 | -93% | **-71%** | -49% |

- Valor esperado ponderado ≈ **US$73 (-73%)**. MIFP: infinito con la trayectoria del consenso (el precio no se justifica en 40 años con esos supuestos).
- DCF inverso: crecimiento constante implícito de **43% por 10 años** con el margen actual (13,4%) y 45% de inversión; **33%** con 20% de margen.
  Probabilidad por base rates: ~0%.
- Turbina (base): ventas +1 pp por año: +6%; margen +1 pp: +7%; inversión +10 pp: -6%; WACC -0,5 pp: +6%.
- Sensibilidad al WACC (base): 11% ⇒ ~106; 10% ⇒ ~122. Alcista con WACC de 10% ⇒ ~208. Alcista extremo (ventas de ~US$47.000 M en el año 10, margen de 25%, inversión de 35%) ⇒ ~199.
- Lectura de expectativas [I]: a US$270 el mercado descuenta un crecimiento de 30-40% por año durante una década o un costo de capital mucho menor que el de la convención. El precio objetivo promedio de los analistas (US$368) se apoya en múltiplos de EPS de FY28 (~25-30x 13,9), no en flujos. **No hay margen de seguridad con ningún escenario razonable**. Un comprador apuesta a que la ventaja de los láseres dure más que el ciclo.
- Script: `/tmp/claude-0/-home-user-expectation-investing/ca51f682-a392-5cbb-a11d-4845afbb7223/scratchpad/cohr_dcf.py` (convención del proyecto, v1, sin CAP).

## 9. Value triggers y qué vigilar

1. **Ventas trimestrales vs la guía** (US$2.550-2.750 M en el 2T; US$3.000 M antes de jun-2027; US$4.000 M en FY28).
2. **Margen bruto no-GAAP** hacia 42-45%: ¿lo sostienen los precios o los láseres propios? Cada +1 pp de EBIT ≈ +7% de valor.
3. **Capex y FCF**: capex trimestral (US$776 M en el 1T, todavía subiendo), inventarios (+737 en el 1T), anticipos de clientes. Recompra de US$2.000 M vs deuda.
4. **PhotonLink**: >US$100 M en el trimestre de mar-2027 y US$250 M por trimestre antes de fines de 2027; rampa del LTA de US$20.000 M en 2028.
5. **Capacidad de la industria**: expansiones de InP de Lumentum y de los chinos; precios de 800G/1.6T; señales de exceso de capacidad en 2028.
6. **Concentración**: NVIDIA y los hyperscalers (dos clientes de más de 10%); capex de los hyperscalers (p.ej. Microsoft frenó arrendamientos, nov-2026 [H, resumen de búsqueda]).
7. **Industrial**: vuelta al crecimiento en el 2T FY27 (equipos de semiconductores); venta de la entidad que queda en venta.
8. **Precio**: la acción cayó ~40% entre el reporte de agosto y el de noviembre y cerró en ~US$195 el 5-nov-2026 [H, Earnings Whispers]; TradingView marca US$270,07 al 1-dic-2026 (+38% en un mes) [H]. No verifiqué la causa del rebote.

## 10. Fuentes

- 8-K del 1T FY27, 4-nov-2026: nota de prensa https://www.sec.gov/Archives/edgar/data/820318/000119312526447200/d176836dex991.htm ; presentación https://www.sec.gov/Archives/edgar/data/820318/000119312526447200/d176836dex992.htm
- 10-Q del 1T FY27 (4-nov-2026): https://www.sec.gov/Archives/edgar/data/820318/000082031826000023/iivi-20260930.htm (notas 7, 12, 13, 16 y 18; liquidez)
- 10-K FY26 (14-ago-2026): https://www.sec.gov/Archives/edgar/data/820318/000082031826000020/iivi-20260630.htm (acuerdo con NVIDIA, concentración de clientes, nota 20 de segmentos, amortización futura, tasa efectiva)
- 8-K del 4T FY26 (12-ago-2026): https://www.sec.gov/Archives/edgar/data/820318/000119312526346860/d128030dex991.htm
- 8-K del 19-nov-2026 (recompra de US$2.000 M): https://www.sec.gov/Archives/edgar/data/820318/000119312526467737/d867801d8k.htm ; 8-K del 31-ago-2026 (PSU especiales)
- XBRL de la SEC: `data/sec/companyfacts_0000820318.json`; TradingView: `data/tv_cohr_2026-12-01.json`; DGS10: `data/rates/DGS10.csv` (4,94% al 27-nov-2026).
- Llamada y cobertura del 1T FY27: https://www.fool.com/earnings/call-transcripts/2026/11/05/coherent-cohr-q1-2027-earnings-call-transcript/ ; https://www.tradingkey.com/news/transcripts/262279490- ; https://www.earningswhispers.com/article/COHR/r1518 ; https://www.zacks.com/commentary/3029045/bull-of-the-day:-coherent-(cohr) ; https://theinference.org/article/coherent-s-20-billion-handshake-an-unnamed-customer-funds-a-third-of-the-build ; https://www.simpletechtrend.com/en/post/cohr-q1-fy2027-earnings-photonlink-20b-lta-capex-en
- Consenso: https://www.chartmill.com/stock/quote/COHR/estimates ; https://www.tikr.com/blog/coherent-stock-fell-nearly-10-in-a-day-as-rising-yields-hit-optics-stocks-heres-where-the-stock-could-go-by-2031 ; https://247wallst.com/investing/2026/09/03/coherent-fell-hard-over-3-months-it-will-nearly-double-according-to-these-analysts/
- Investor Day 2025 (metas de 42% / 24%): https://www.tipranks.com/news/the-fly/coherent-sees-long-term-revenue-cagr-10-15-thefly ; https://quartr.com/events/coherent-corp-cohr-investor-day-2025_33bmfC7R
- Competencia y CPO: https://counterpointresearch.com/en/insights/fcc-china-ban-ai-component ; https://www.yolegroup.com/product/report/optical-transceivers-for-datacom-and-telecom-2026/ ; https://photoncap.net/p/chinese-optical-modules-own-7-of ; https://wccftech.com/nvidia-optics-partners-crush-cpo-delay-rumors-with-coherents-scale-out-revenue-starting-late-2026/ ; https://newsletter.semianalysis.com/p/co-packaged-optics-cpo-book-scaling
- No se pudieron abrir con WebFetch (dominios no habilitados en esta sesión): nasdaq.com, chartmill.com. Lo citado de terceros viene de los resúmenes de búsqueda; las cifras de la compañía vienen de los documentos de la SEC.

---

## Anexo 10-dic-2026

Solo lo nuevo desde el corte del 1-dic-2026. Fuentes: TradingView (`data/tv_lite_cohr_2026-12-10.json`, 10-dic-2026), 8-K del 7-dic-2026, submissions de la SEC,
S-4 de Marvell (1-dic-2026), DGS10 y resúmenes de búsqueda. Mismas marcas: **[H]**, **[H-gerencia]**, **[I]**.

### A1. Precio: de US$270 a US$244

| Fecha | Precio | Fuente |
|---|---|---|
| 1-dic-2026 | US$270,07 | [H] TradingView (corte anterior) |
| 3-dic-2026 | ~US$270 | [H] Longbridge, vía búsqueda |
| 4-dic-2026 | ~US$244 (-9,5% en el día, después de subir ~21% en las cuatro ruedas previas) | [H] Kalkine, vía búsqueda |
| 8-dic-2026 | ~US$230,50 (-3,5%; -13,3% en la semana) | [H] GuruFocus, vía búsqueda (Kalkine da US$238,78 de cierre y US$230,50 de premarket el 9-dic) |
| **10-dic-2026** | **US$244,78** (+1,7% en el día; -7,4% en la semana; +13,9% en el mes; -19,3% en 3 meses; +30% en el año) | [H] TradingView |

- **Causa**: venta en todo el hardware para IA (dudas sobre si OpenAI puede financiar sus compromisos de cómputo); **no hubo noticias propias de Coherent** el 4-dic [H, resúmenes de búsqueda].
  Zacks: -36% en 6 meses al 2-dic-2026 [H]. El sector óptico también arrastra la caída de MRVL/LITE tras su fusión (A3) [I].
- Market cap: 244,78 x 196,96 M = **US$48.212 M**; valor empresa **US$51.093 M** (TradingView) [H].
- **Efecto en la ficha** [I]: con US$244,78 y Rf de 5,01% (8-dic; antes 4,94%), el WACC queda en 13,27% (sin cambio material) y los escenarios valen igual: bajista ~20, **base ~79**, alcista ~138;
  **valor esperado ~US$73 (-70% vs -73% antes)**. Crecimiento constante implícito: ~41% por 10 años con el margen actual (antes 43%). La conclusión no cambia: no hay margen de seguridad.
  Script: `/tmp/claude-0/-home-user-expectation-investing/ca51f682-a392-5cbb-a11d-4845afbb7223/scratchpad/cohr_dcf_1210.py`.

### A2. Novedades de la compañía

- **8-K del 7-dic-2026** (evento del 1-dic): renuncia la contadora principal (Chief Accounting Officer y Controller), Ilaria Mocciaro, desde el 11-dic-2026; se queda como asesora hasta el 1-mar-2027.
  La CFO, **Sherri Luther, asume además como principal accounting officer** desde el 11-dic. La compañía dice que no hubo desacuerdos sobre prácticas contables [H].
  Lectura [I]: rotación en un puesto clave en plena rampa de capex e inventarios; vigilar el 10-Q del 2T FY27 (controles internos, cambios de estimaciones).
- **8-K del 20-nov-2026**: resultados de la asamblea anual del 18-nov (ítem 5.07) [H]. Formularios 4 de directivos entre el 19-nov y el 4-dic y formularios 144 (ventas previstas) [H, submissions de la SEC; no revisé montos].
- No hubo nueva guía, M&A ni anuncios de contratos en el período [H, submissions de la SEC al 10-dic-2026].
- Próximo reporte (2T FY27): ~10-feb-2027 según TradingView [H].

### A3. Novedades del sector que afectan a Coherent

- **Marvell compra Lumentum** (2-nov-2026; S-4 del 1-dic-2026): solo con acciones, 4,5 MRVL por LITE, ~US$1.132 por acción al anuncio (valor empresa US$115.000 M), cierre esperado en el 1S 2028 sujeto a China [H].
  Implicancias [I]: (1) el principal rival en láseres de InP se integra con DSP, switches y silicon photonics de Marvell, justo la integración vertical que Coherent presenta como ventaja; (2) Marvell es uno de los proveedores de DSP de los transceptores
  de Coherent [conocimiento general, no verificado en esta revisión], lo que crea un conflicto de proveedor-competidor; (3) referencia de valuación: el plan de Lumentum en el S-4 proyecta margen operativo no-GAAP con SBC de 41-51% (FY27-FY37) vs ~20% EBIT GAAP base de Coherent,
  porque Lumentum vende más láseres y menos transceptores armados. Ver `resultados/lite/research_LITE.md`.
- **Participación en EML** (TrendForce 2026, vía búsqueda): Lumentum, Broadcom y Mitsubishi Electric suman ~72%; Coherent no está entre los primeros en EML (sí en transceptores y en InP de 6 pulgadas) [H].
  Capacidad de EML + CW-DFB de la industria: ~50,7 M de unidades por mes en 2026, más del doble que en 2025 [H]. Refuerza el riesgo de sobrecapacidad en 2028 del escenario bajista [I].
- Coherent sería el tercer proveedor de módulos ópticos de Meta (análisis citado por Longbridge, vía búsqueda) [H, no verificado].

### A4. Consenso actualizado (10-dic-2026)

| Fuente | Ventas FY27 | EPS no-GAAP FY27 | Ventas 2T FY27 | Precio objetivo | Recomendación |
|---|---|---|---|---|---|
| TradingView, 10-dic-2026 [H] | 11.211 (sin cambio) | 10,41 (sin cambio) | 2.654 (guía: 2.550-2.750) | **367,7** promedio (228-525; antes 368) | 1,26 (compra) |
| CMB International, 6-dic-2026 [H, resumen de búsqueda] | | | | 465 (inicio con compra) | |
| Agregador de Investing.com, 22 analistas (sin fecha) [H, resumen de búsqueda] | | | | 391 (230-465) | |

- El consenso no se movió con la caída: el precio objetivo promedio implica +50% sobre US$244,78 [I]. Sigue apoyándose en múltiplos de EPS de FY28, no en flujos.
- GuruFocus estima un "GF Value" de ~US$127 y califica la acción como muy sobrevaluada [H, resumen de búsqueda]; es otra metodología, pero coincide en dirección con la ficha.

### A5. Fuentes del anexo

- 8-K del 7-dic-2026: https://www.sec.gov/Archives/edgar/data/820318/000119312526489658/d196243d8k.htm ; 8-K del 20-nov-2026: https://www.sec.gov/Archives/edgar/data/820318/000119312526470356/d349041d8k.htm
- S-4 de Marvell (1-dic-2026): https://www.sec.gov/Archives/edgar/data/1835632/000110465926133358/tm2630233-1_s4.htm
- TradingView (API del scanner): `data/tv_lite_cohr_2026-12-10.json`; DGS10: `data/rates/DGS10.csv` (5,01% al 8-dic-2026).
- Precio y causas (resúmenes de búsqueda): https://kalkine.com/news/technology/why-did-coherent-nysecohr-plunge-953-on-december-4-after-a-1407-jump-a-week-earlier ; https://www.gurufocus.com/news/9245893/coherent-corp-cohr-shares-fall-35-gf-value-says-still-overvalued ;
  https://longbridge.com/en/dolphin/post/45693525 ; https://www.zacks.com/stock/news/3038912/cohr-stock-down-36-in-6-months-is-the-buying-opportunity-intact ; https://www.benzinga.com/quote/COHR/price-targets ; https://au.investing.com/equities/coherent-consensus-estimates
- EML: https://udn.com/news/story/7240/9544010 (TrendForce).
- No se pudo abrir kalkine.com con WebFetch (dominio no habilitado); lo citado viene del resumen de búsqueda.
