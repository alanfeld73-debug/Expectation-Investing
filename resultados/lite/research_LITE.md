# Lumentum Holdings (LITE): research para Expectations Investing

Fecha de corte: 10-dic-2026. Moneda: USD. Año fiscal: termina el sábado más cercano al 30 de junio (FY26 = 29-jun-2025 a 27-jun-2026;
1T FY27 = 28-jun a 26-sep-2026; FY27 tiene 53 semanas).
Convención: **[H]** = hecho con fuente y fecha; **[H-gerencia]** = lo dijo la gerencia (proyección u opinión, no auditado); **[I]** = inferencia o estimación propia.
Fuentes principales: 8-K de resultados del 1T FY27 (EX-99.1, 2-nov-2026), 10-Q del 1T FY27 (3-nov-2026), 10-K FY26 (17-ago-2026), 8-K de la fusión con Marvell
(2-nov-2026), **S-4 de Marvell (1-dic-2026), con las proyecciones de la gerencia de Lumentum**, comunicaciones 425 (transcripciones del 2-nov, 6-nov, 19-nov y 2-dic-2026),
XBRL de la SEC (`data/sec/companyfacts_0001633978.json`, bajado el 10-dic-2026) y TradingView (`data/tv_lite_cohr_2026-12-10.json`).

---

## 0. Lo esencial antes de modelar

1. **LITE es hoy una acción con un canje pendiente, no una acción independiente.** El 2-nov-2026 Marvell (MRVL) acordó comprar Lumentum
   **solo con acciones: 4,500 acciones de MRVL por cada acción de LITE**, canje fijo [H, 8-K 2-nov-2026]. Al anunciarse valía ~US$1.132 por acción
   (valor empresa de US$115.000 M, prima de 23,9% sobre el cierre no afectado del 28-oct-2026, ~US$915). El cierre se espera en el **primer semestre de 2028** y
   requiere aprobación antimonopolio de EE.UU. (HSR) **y de China**, más los votos de ambos accionistas [H, 10-Q y S-4]. Indemnizaciones por ruptura: Lumentum
   paga US$2.900 M; Marvell paga US$5.800 M (o US$3.200 M si la frena un regulador) [H, 10-Q nota 17].
2. **El precio (US$577,45 al 10-dic-2026) está ~15% por debajo del valor del canje** (4,5 x US$151,09 de MRVL = US$680) [H precios TradingView; I cálculo].
   Ese descuento, alto para un canje fijo, refleja el plazo (~15-18 meses) y la duda regulatoria (China) [I]. La acción se mueve con MRVL (beta de MRVL: 2,4).
3. **La pérdida neta TTM de -US$6.579 M no es un deterioro ni toca el EBIT**: es una **pérdida contable por extinción de deuda de US$7.756,6 M** en el 4T FY26
   por canjear convertibles por acciones (valor de conversión por encima del principal), no deducible, sin salida de caja [H, 10-Q nota 9]. El EBIT GAAP TTM es
   **+US$877,9 M (23,5% de las ventas)** [H/I, suma de trimestres].
4. **El negocio está en un pico de escasez de láseres**: ventas +136,5% interanual en el 1T FY27, margen bruto GAAP de 51%, EBIT GAAP de 28,5%, y guía del 2T de
   US$1.575-1.625 M con margen operativo no-GAAP de 45-46% [H]. La historia (FY23-FY25 con pérdidas operativas) muestra lo cíclico que es.
5. **Lo más útil para los escenarios**: el S-4 publica la proyección de la gerencia de Lumentum (standalone) a 10 años: ventas de US$7.500 M (FY27),
   US$14.000 M (FY28), US$22.700 M (FY30) y US$52.800 M (FY37); margen operativo no-GAAP **después de SBC** de 41% a 51% [H-gerencia, S-4 p. 115-116].
   Con la convención del proyecto (WACC 13,6%, residual sin crecimiento), **ese plan vale ~US$720-780 por acción; el escenario base sugerido, ~US$295; el
   valor esperado, ~US$310 (-46%)** (sección 8).

---

## 1. Último trimestre reportado: 1T FY27 (trimestre cerrado el 26-sep-2026; reportado el 2-nov-2026)

Confirmación de fecha: el 1T FY27 cerró el **26-sep-2026** y se publicó el **2-nov-2026** (8-K, ítem 2.02), el mismo día del anuncio de la fusión [H].
No hubo llamada de resultados propia: la llamada conjunta con Marvell fue solo sobre la transacción [H, transcripción 425 del 2-nov-2026].

| USD M | 1T FY26 | 2T FY26 | 3T FY26 | 4T FY26 | **1T FY27** | TTM [I, suma] |
|---|---|---|---|---|---|---|
| Ventas [H] | 533,8 | 665,5 | 808,4 | 1.006,3 | **1.262,6** | **3.742,8** |
| Crecimiento interanual [H/I] | | | | | **+136,5%** (+25,5% trimestral) | +103% vs TTM sep-25 (1.841,9) |
| Componentes (láseres, chips, subsistemas) [H] | 379,2 | | | 649,4 | 754,2 (+98,9%) | |
| Sistemas (transceptores, OCS, láseres industriales) [H] | 154,6 | | | 356,9 | 508,4 (+228,8%) | |
| Margen bruto GAAP [H] | 34,0% | 36,1% | 44,2% | 47,4% | **51,0%** | 45,9% |
| Margen bruto no-GAAP [H] | 39,4% | | | 50,4% | 53,2% | |
| **EBIT GAAP** [H] | 6,7 | 64,3 | 174,5 | 279,3 | **359,8** | **877,9 (23,5%)** |
| Margen EBIT GAAP [I] | 1,3% | 9,7% | 21,6% | 27,8% | **28,5%** | 23,5% |
| EBIT no-GAAP [H] | 99,8 | | | 368,8 | 534,4 (42,3%) | |
| Utilidad neta GAAP [H] | 4,2 | 78,2 | 144,2 | **-7.161,7** | 360,3 | **-6.579,0** |
| EPS diluido GAAP / no-GAAP [H] | 0,05 / 1,10 | | | -84,65 / 3,23 | 3,54 / 4,57 | |
| SBC (flujo de caja) [H] | 42,4 | 45,4 | 41,6 | 40,8 | **132,5** | 260,3 (7,0%) |
| Flujo operativo [H] | 57,9 | 126,7 | 203,8 | 363,0 | 267,7 | **961,2** |
| Capex pagado [H] | 76,2 | 83,6 | 124,7 | 166,8 | 229,8 | **604,9** |
| **FCF (FCO - capex)** [I] | -18,3 | 43,1 | 79,1 | 196,2 | **37,9** | **356,3** |

Márgenes brutos del 2T y 3T FY26 calculados con la utilidad bruta del XBRL (240,1 y 357,0) [I]. SBC y FCO trimestrales del 2T-4T FY26 por diferencia de acumulados del XBRL [I].

**Ítems no recurrentes y "ruido" del 1T FY27 (USD M)** [H, tabla de conciliación del 8-K]:

| Ítem | 1T FY27 | 4T FY26 | 1T FY26 | ¿Afecta el EBIT GAAP? |
|---|---|---|---|---|
| SBC + impuestos sobre nómina | 146,7 (de ello **89,4 por la modificación de premios de un ejecutivo que se retira** y 14,2 de impuestos) | 50,1 | 46,5 | Sí (es gasto; la convención no la suma) |
| Amortización de intangibles comprados (NeoPhotonics 2022, Cloud Light 2023, Oclaro) | 32,8 (19,1 en costo de ventas) | 33,5 | 34,4 | Sí |
| Reestructuración | 0 | 2,4 | 8,3 | Sí |
| Baja de intangibles | 0 | 2,5 | 0 | Sí |
| Ganancia por venta de una línea de productos | -6,9 | 0 | 0 | Sí (a favor) |
| Otros (legales, calificación de la planta de Greensboro) | 1,7 | 0,5 | 3,4 | Sí |
| **Pérdida por extinción de deuda (canje de convertibles)** | 0 | **7.756,6** | 0 | **No** (debajo del EBIT) |
| Gasto por inducción de conversión | 0 | 0 | 5,9 | No (otros gastos) |
| Diferencia de cambio | 6,7 | 2,2 | -1,5 | No |

- **EBIT GAAP TTM limpio** [I]: 877,9 - 6,9 (ganancia) + 2,5 (baja) + 3,1 (reestructuración 2T-4T FY26) ≈ **US$877 M (23,4%)**. Sin la modificación de SBC de 89,4
  (un solo trimestre, aunque es SBC) sería ~US$966 M (25,8%). Sugiero **no sumarla** (convención), pero notar que el margen GAAP "corriente" del 1T sin ella es 35,6%.
- **Amortización futura de intangibles** [H, 10-K nota 9]: FY27 123,5; FY28 83,0; FY29 52,6; FY30 46,5; FY31 20,0. Se extingue: en el largo plazo el EBIT GAAP converge al no-GAAP menos SBC.
- **Tasa impositiva del trimestre**: 2,7% GAAP (beneficio discreto de 37,0 por deducción de SBC) [H].

**¿Qué es la pérdida neta TTM de -US$6.579 M?** [H, 10-Q nota 9; 8-K 1T FY27]
- El 7-abr-2026 Lumentum entregó ~5,7 M de acciones a cambio de US$264,8 M de notas 2026 y US$209,7 M de notas 2029; el 29-may-2026, ~5,0 M de acciones por US$650,4 M de notas 2028.
  Como eran canjes negociados (ASC 470-50, extinción), registró una **pérdida por extinción de US$7.756,6 M**, casi toda "valor de conversión por encima del principal" (US$7.755,1 M).
  **No es un deterioro ni un derivado a valor razonable; no pasa por el EBIT; no es deducible; no usa caja.** La dilución ya está en las acciones en circulación.
- En el 4T FY26 hubo además un beneficio fiscal de US$296,6 M (liberación de reserva de valuación de activos diferidos en EE.UU.) [H].
- Utilidad neta TTM = 78,2 + 144,2 - 7.161,7 + 360,3 = **-6.579,0**, igual a la cifra de TradingView [I].
- Las conversiones posteriores (US$756,2 M de principal acumulado pagado en caja al 26-sep-2026) se contabilizaron contra patrimonio, sin resultado [H].

**Productos del 1T FY27** [H, 10-Q MD&A y nota de prensa]: el crecimiento de Componentes vino 66% de chips y ensambles láser (EML, CW, bombas) y 34% de transporte de datos
(subsistemas de línea, láseres de bombeo para cables submarinos). En Sistemas, los **transceptores para la nube crecieron más de 266%** interanual y los **OCS (switches
ópticos de circuito) aportaron más de US$108 M**, el primer trimestre de tres dígitos. El margen bruto subió por mayor uso de las fábricas propias (42% de la mejora),
mezcla (45%) y menor amortización (13%) [H].

**FCF y capex** [H]: capex de US$229,8 M en el trimestre (18,2% de las ventas) más **US$253,5 M de capex devengado e impago** en proveedores (US$66,6 M un año antes) ⇒ la inversión
real es mayor que la pagada [I]. El FCF del trimestre (37,9) lo absorbieron cuentas por cobrar (+105), inventarios (+114) y anticipos e IVA (+114). La caja bajó US$758,8 M por pagos en
efectivo del principal de convertibles convertidos (493,3) y retenciones de impuestos por liquidación neta de RSU (306,9) [H].

## 2. Guía, metas y consenso

**Guía del 2T FY27 (oct-dic 2026), 2-nov-2026** [H-gerencia]: ventas de **US$1.575-1.625 M** (punto medio +140% interanual y +27% trimestral), margen operativo no-GAAP de
**45,0-46,0%**, EPS no-GAAP de **US$5,90-6,20** (tasa no-GAAP de 16,5% para FY27). EBIT GAAP implícito [I]: no-GAAP ~US$728 M menos SBC ordinaria (~US$55-65 M) y amortización (~US$31 M)
⇒ **~US$635 M (~40%)**.

**Metas y comentarios** [H-gerencia]:
- **Trimestres de más de US$1.000 M**: ya superado (4T FY26: US$1.006 M; 1T FY27: US$1.263 M). Hurlston: el aumento de ~US$350 M del 2T "es mayor que las ventas trimestrales de toda la compañía hace dos años" (nota de prensa, 2-nov-2026).
- **Segundo gran contrato de NPO/CPO** con compromisos de compra de **más de US$5.000 M** (2-nov-2026). Ventas de láseres para scale-up en alto volumen desde el 2S de 2027 para despliegues de 2028 [H-gerencia, resumen de búsqueda de la llamada del 4T FY26].
- **OCS**: "la visibilidad se amplió en forma significativa"; puede ser un negocio de "varios miles de millones por año" (2-nov-2026).
- Algunos productos están "casi agotados para 2029"; los láseres (scale-up para NVIDIA, bombas, EML) rinden más de lo esperado en las fábricas y eso da "más upside en 2027 y 2028" (Hurlston en CNBC, 19-nov-2026, y en la conferencia de UBS, 2-dic-2026; 425).
- Margen bruto: "históricamente en los 30, pasamos a los 40, y con la guía estamos en los 50" (Hurlston, 19-nov-2026).
- Meta de **EPS de ~US$40 en FY28** (citada por la nota de Beating the Bull del 25-sep-2026 y por Seeking Alpha; no la verifiqué en un documento de la compañía) [H-gerencia, vía terceros].

**Proyección de la gerencia en el S-4 (Lumentum standalone, preparada antes del 1-nov-2026)** [H-gerencia, S-4 de Marvell del 1-dic-2026, p. 115-116]:

| USD miles de M | FY27 | FY28 | FY29 | FY30 | FY31 | FY32 | FY33 | FY34 | FY35 | FY36 | FY37 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Ventas | 7,5 | 14,0 | 18,9 | 22,7 | 26,8 | 31,2 | 35,7 | 40,3 | 44,8 | 49,0 | 52,8 |
| Crecimiento [I] | +149% | +87% | +35% | +20% | +18% | +16% | +14% | +13% | +11% | +9% | +8% |
| EBIT no-GAAP sin SBC | 3,4 | 6,8 | 9,5 | 11,5 | 13,7 | 16,0 | 18,4 | 20,9 | 23,3 | 25,7 | 27,7 |
| EBIT no-GAAP con SBC | 3,1 | 6,5 | 9,2 | 11,2 | 13,3 | 15,5 | 17,9 | 20,4 | 22,8 | 25,1 | 27,1 |
| Margen con SBC [I] | 41% | 46% | 49% | 49% | 50% | 50% | 50% | 51% | 51% | 51% | 51% |
| FCF no apalancado (con SBC) | 0,5 | 3,4 | 6,2 | 8,0 | 10,0 | 12,1 | 14,3 | 16,3 | 18,2 | 20,0 | 21,7 |

- Supuestos explícitos: CAGR de ventas FY27-37 de ~22%; tasa impositiva en caja de ~17%; SBC de ~4% de las ventas en FY27 y ~1% en FY37 [H-gerencia / I].
- Reinversión implícita (NOPAT con 17% de impuestos menos FCF, sobre ΔVentas) [I]: FY27 ~46%, FY28 ~31%, FY29 ~29%, FY30 ~34%, FY31 ~25%, FY37 ~21%.
- Los asesores de Lumentum descontaron este plan a **15-18%** con crecimiento perpetuo de **5-7%** y obtuvieron **US$790-1.070** (Citi) y **US$857-1.213** (Evercore) por acción [H, S-4].
  Qatalyst (asesor de Marvell): US$885-1.682 con el plan y US$654-1.242 con el consenso (múltiplos de ventas de 2028) [H, S-4].

**Consenso** (las fuentes no coinciden en la fecha):

| Fuente | Ventas FY27 | Ventas FY28 | EPS no-GAAP FY27 | EPS FY28 | Precio objetivo |
|---|---|---|---|---|---|
| TradingView, 10-dic-2026 [H] | 6.629 | n.d. | 24,66 | n.d. | **1.012** promedio (659-1.400); recomendación 1,24 (compra fuerte) |
| TradingView, 2T FY27 [H] | 1.596 (trimestre) | | | | |
| Beating the Bull, 25-sep-2026 [H, PDF vía búsqueda] | 6.320 | 9.610 | | 39,70 | |
| Barchart / Yahoo, previa del 1T [H, resumen de búsqueda] | | | | 33,08 | |
| TIKR (sin fecha exacta, nov-2026) [H, resumen de búsqueda] | | | 25,04 (normalizado; 21,79 a fines de oct) | 35,92 | |
| Plan de la gerencia (S-4) [H-gerencia] | **7.500** | **14.000** | | | |

- El consenso de FY27 (US$6.629 M) quedó **~12% debajo del plan de la gerencia** (US$7.500 M); el de FY28 de septiembre (US$9.610 M) está ~31% debajo de los US$14.000 M del plan [I].
  Con la guía del 2T, el consenso de FY28 probablemente ya está en US$10.000-12.000 M [I, no verificado].
- El precio objetivo de US$1.012 de TradingView mezcla objetivos previos a la fusión y objetivos atados a MRVL (4,5 x US$249 de objetivo promedio de MRVL = US$1.122) [I]. **No es un valor standalone.**

## 3. Historia: márgenes EBIT GAAP y SBC (5 ejercicios)

| USD M | FY22 | FY23 | FY24 | FY25 | FY26 | 1T FY27 |
|---|---|---|---|---|---|---|
| Ventas [H] | 1.712,6 | 1.767,0 | 1.359,2 | 1.645,0 | 3.014,0 | 1.262,6 |
| EBIT GAAP [H] | 303,3 | -115,7 | -434,0 | -180,1 | 524,8 | 359,8 |
| **Margen EBIT GAAP** [I] | **17,7%** | **-6,5%** | **-31,9%** | **-10,9%** | **17,4%** | **28,5%** |
| SBC [H] | 103,1 | 148,4 | 128,8 | 177,2 | 170,2 | 132,5 |
| SBC / ventas [I] | 6,0% | 8,4% | 9,5% | 10,8% | 5,6% | 10,5% (4,4% sin el 89,4) |
| Amortización de intangibles [H] | 85,5 | 127,7 | 150,6 | 149,7 | 135,7 | 32,8 |
| Reestructuración [H] | -1,1 | 28,1 | 72,6 | 22,8 | 11,4 | 0 |
| EBIT antes de amortización y reestructuración [I] | 387,7 (22,6%) | 40,1 (2,3%) | -210,8 (-15,5%) | -7,6 (-0,5%) | 671,9 (22,3%) | 392,6 (31,1%) |
| Capex [H] | 91,2 | 128,5 | 133,0 | 231,0 | 451,3 | 229,8 |
| Depreciación [H] | 81,6 | 106,6 | 110,6 | 104,3 | 128,8 | 43,6 |

- Antes: FY20 12,2% (204,1 / 1.678,6) y FY21 30,2% (527,0 / 1.742,8), con 3D sensing para Apple y telecom [H XBRL; I margen].
- FY23-FY25: caída por corrección de inventarios de los fabricantes de equipos de telecom, fin del ciclo de 3D sensing, amortización de NeoPhotonics y Cloud Light, y fábricas subutilizadas [H, 10-K "Industry Conditions"].
  FY25 incluye una ganancia de US$34,9 M por venta de una planta [H].
- **Lectura** [I]: el margen GAAP "a través del ciclo" de FY20-FY26 promedia ~5%; el máximo previo a la IA fue 30% (FY21). El 28-40% actual es un pico con escasez de láseres de InP.

## 4. Balance, convertibles y acciones diluidas

**Al 26-sep-2026** [H, 10-Q / 8-K]:
- Caja 1.272,2 + inversiones de corto plazo 707,4 = **US$1.979,6 M**.
- Deuda: convertibles por **US$1.317,5 M de principal** (valor contable 1.308,8; valor razonable 6.997,5) + préstamos en yenes de SMBC por 90,8 + arrendamientos 30,6 ⇒ **US$1.430,2 M** (cifra de TradingView).
  Todos los convertibles figuran como corrientes porque la acción superó 130% del precio de conversión (son convertibles a opción del tenedor en el 2T FY27).
- **Caja neta ≈ US$550 M** [I]. Indemnización por ruptura a favor de Lumentum: US$5.800 M / US$3.200 M (~US$58 / ~US$32 por acción) [H/I].

**Convertibles** (al 26-sep-2026; el principal se paga en efectivo y el excedente en efectivo, acciones o una combinación, a elección de la compañía) [H, 10-Q nota 9]:

| Serie | Principal (USD M) | Cupón | Vencimiento | Precio de conversión | Acciones subyacentes (M) [I] | Acciones netas a US$577 (método del excedente) [I] |
|---|---|---|---|---|---|---|
| Notas 2032 | 1.265,0 | 0,375% | 15-mar-2032 | 187,77 (5,3257 acc. por US$1.000) | 6,74 | 4,55 (3,61 con el capped call) |
| Notas 2029 | 27,2 | | 15-dic-2029 | 69,54 | 0,39 | 0,34 |
| Notas 2028 | 21,1 | | 15-jun-2028 | 131,03 | 0,16 | 0,12 |
| Notas 2026 | 4,2 | 0,50% | 2026 | 99,29 | 0,04 | 0,04 |
| **Total** | **1.317,5** | | | | **7,33** | **5,05 (4,11 con el capped call)** |

- **Capped call de las notas 2032**: precio de ejercicio 187,77, **techo de US$268,24** [H]. Con la acción a US$577, cubre ~0,94 M de acciones; arriba del techo no hay más protección [I].
- Pedidos de conversión anticipada acumulados al 30-oct-2026: US$779,9 M de principal (US$756,2 M ya pagados al 26-sep-2026) [H].

**Acciones** [H]: 90,889 M comunes al 20-nov-2026 (S-4); **2,876 M de preferidas Serie A de NVIDIA** (compradas el 2-mar-2026 a US$695,31, US$2.000 M; convierten 1 a 1 y reciben el mismo canje de 4,5 en la fusión);
RSU/PSU dilutivas de ~2,5 M (1T FY27). Diluidas del 1T FY27: 101,7 M (GAAP, si-convertido) y 101,0 M (no-GAAP, con capped call).

| Conteo de acciones diluidas [I] | M |
|---|---|
| Comunes (20-nov-2026) | 90,89 |
| + Preferidas de NVIDIA | 2,88 |
| + RSU/PSU (método de la acción en tesorería, 1T FY27) | 2,50 |
| + Convertibles, solo el excedente (principal tratado como deuda), neto del capped call | 4,11 |
| **= Diluidas con el principal como deuda (uso este conteo con deuda de US$1.430 M)** | **100,4** |
| Alternativa: convertibles 100% en acciones (7,33 M) y sin el principal en la deuda | 103,6 |

Market cap diluida: 577,45 x 100,4 ≈ **US$58.000 M**; valor empresa ≈ **US$57.400 M** [I]. TradingView usa 90,7 M (US$52.375 M), sin preferidas ni dilución.

## 5. Productos, clientes, capacidad y competencia

**Productos** (un solo segmento; ventas por "Componentes" y "Sistemas") [H, 10-K / 10-Q, salvo indicación]:
- **Láseres EML y CW (fuentes de luz continua para silicon photonics) de InP** para transceptores 800G/1.6T: el núcleo del crecimiento (78% del aumento de Componentes en FY26, con precios
  algo mayores por el paso a 200G por carril) [H]. Lumentum mostró un EML de 400G por carril en OFC 2026 [H, resumen de búsqueda].
- **Láseres de alta potencia (ultra-high-power, UHP) para CPO/NPO**: contrato con NVIDIA (que además compró US$2.000 M de preferidas) y un segundo contrato de NPO/CPO con compromisos de más de
  US$5.000 M [H-gerencia]. "US$1.000 M de ventas anualizadas de scale-up optics en algún momento de 2027; cero en 2026" (Murphy y Hurlston, UBS, 2-dic-2026) [H-gerencia]. Para sustratos, la demanda
  de UHP obligó a sumar oferta de AXT [H-gerencia, resumen de búsqueda].
- **OCS** (switches ópticos MEMS para redes de IA reconfigurables; el gran cliente es Google [I, conocimiento general]): >US$108 M en el 1T FY27; los envíos se duplicaron del 3T al 4T FY26 [H].
- **Transceptores para la nube** (Cloud Light, comprada en nov-2023, fabricación en Asia): +266% interanual en el 1T FY27; mayormente 800G, con 1.6T creciendo desde el 1T FY27 [H].
- **Telecom y submarino**: subsistemas de línea, láseres de bombeo y de ancho de línea angosto (ROADM, transporte coherente) [H].
- **Industrial y 3D sensing**: láseres ultrarrápidos y de fibra, emisores VCSEL; pequeño y en declive relativo [H].

**Concentración de clientes** [H]:
- 1T FY27: **dos clientes finales con 37% y 11%** de las ventas (1T FY26: 22% y 21%). Por cobrar: tres clientes con 33,4%, 13,7% y 11,3%.
- FY26: Cliente A 26,6%, Cliente B 15,0% (FY25: 15,4% y 16,0%). No se nombran; por la mezcla, el 37% probablemente sea Google (OCS + transceptores) o NVIDIA [I, no verificado].
- 76% de las ventas se envían fuera de EE.UU. (México 18%, Tailandia 18%, Hong Kong 15%, China 13%), mayormente a fabricantes por contrato [H].

**Capacidad de InP** [H-gerencia salvo indicación]:
- "Lumentum tiene la mayor huella de fabricación de InP del mundo"; fábricas propias (manufactura significativa en EE.UU., Tailandia, China, Reino Unido, Eslovenia y Japón, según el 10-K; el edificio de la fábrica de Sagamihara, Japón, se compró en jul-2024) y la planta de
  **Greensboro, Carolina del Norte**, comprada el 17-mar-2026 por US$38 M [H, 10-Q nota 4; 2-nov-2026].
- La demanda superó la producción de láseres de InP en ~30% en 2025 (TechInsights) y la compañía asigna oferta entre clientes [H, resumen de búsqueda; 10-K "demand is outpacing our current supply"].
- Meta previa de +40% de capacidad de InP (llamadas de FY26) [H-gerencia, resumen de búsqueda]. Las fábricas "rinden más de lo esperado hace 2-3 meses" (2-dic-2026).
- El acuerdo de fusión **limita el capex y las adquisiciones sin acuerdo de Marvell** hasta el cierre [H, 10-Q factores de riesgo].

**Competencia** [H salvo indicación]:
- **EML**: Lumentum, Broadcom y Mitsubishi Electric suman **~72%** (TrendForce, 2026, vía UDN). En EML + CW-DFB, los tres primeros (Broadcom, Lumentum, Sumitomo Electric) suman 55%.
  La capacidad mundial de EML + CW-DFB se duplicaría a 50,7 M de unidades por mes en 2026 [H, resumen de búsqueda]. **Coherent** no está entre los primeros en EML, pero integra láseres propios de InP de 6 pulgadas.
- **Transceptores**: Innolight (~27%), Coherent (~17%) y Eoptolink lideran (Counterpoint, ago-2026; ver research de COHR). Cloud Light es un jugador menor con clientes específicos [I].
  Muchos competidores en módulos también son clientes de los láseres de Lumentum [H, 10-K].
- **CPO/OCS**: Broadcom (switches con CPO), Coherent (PhotonLink, OCS), TSMC (empaque) y diseños internos de los hyperscalers [I]. Riesgo FCC: una regla que prohíba transceptores fabricados en China podría afectar a
  Lumentum (fabrica en China) pero también golpear a rivales chinos [H, 10-Q factores de riesgo].
- **Ventaja** [I]: escala en InP (difícil de replicar, años de proceso y confiabilidad), calificación con hyperscalers y contratos de largo plazo. No hay efecto de red. La industria tuvo ciclos de sobrecapacidad (2001, 2019, FY23-24)
  y los chinos están invirtiendo en InP. Duración de la ventaja sugerida: **5-8 años (base 6)**, algo más larga que la de Coherent por la posición en láseres.

## 6. Precio actual y por qué se movió

| Fecha | Precio | Evento |
|---|---|---|
| sep-2026 | ~US$945 | [I: -38,9% en 3 meses según TradingView] |
| oct-2026 | máximo de 52 semanas US$1.143 | [H, TradingView] |
| 28-oct-2026 | ~US$915 (cierre no afectado) | último día antes de los rumores [H, S-4] |
| 30-oct-2026 | | MRVL cerró en US$196,40 (US$251,65 el 28-oct) [H, S-4] |
| 2-nov-2026 | US$684,40 (-18,6%) | anuncio de la fusión solo con acciones; MRVL -12,7% [H, TIKR vía búsqueda] |
| semana del 2 al 6-nov-2026 | "casi -40% en la semana" | fusión + temor a menor construcción de centros de datos tras las elecciones + caída del trade de IA [H, CNBC, 425 del 9-nov] |
| **10-dic-2026** | **US$577,45** | MRVL en US$151,09; -3,3% en la semana [H, TradingView] |

- 52 semanas: US$309,07-1.143; +52% en el año [H, TradingView].
- **Por qué**: (1) la fusión convierte a LITE en 4,5 acciones de MRVL, y MRVL cayó de US$252 a US$151 (-40%) porque el mercado duda del precio pagado y de las sinergias de ingresos de
  US$11.000 M ("demasiado agresivas", BofA) [H, resumen de búsqueda]; (2) corrección del sector de hardware para IA (dudas sobre el financiamiento del capex, p.ej. OpenAI, dic-2026) [H, resumen de búsqueda];
  (3) **descuento de ~15% respecto del canje** por plazo y riesgo regulatorio en China [I].
- Los resultados del negocio mejoraron en el mismo período (la gerencia dice que sus números subieron ~30% desde agosto) [H-gerencia, UBS 2-dic-2026].
- **Precio objetivo promedio**: US$1.012 (TradingView, 10-dic-2026; 659-1.400) [H]. Ver la advertencia de la sección 2.

## 7. Costo de capital (convención del proyecto)

- Rf: **5,01%** (DGS10 al 8-dic-2026, `data/rates/DGS10.csv`) [H].
- Beta de 5 años: **1,76** (TradingView), dentro del rango 0,8-1,8 [H]. No hay ventaja documentada de CAP >= 20 ⇒ no se usa la beta de la industria [I].
- Ke = 5,01% + 1,76 x 5% = 13,8%; deuda ~2% del capital ⇒ **WACC ≈ 13,6%** (motor `ficha.calcular`) [I].
- Para comparar: los asesores usaron 15-18% de descuento pero con crecimiento perpetuo de 5-7% [H, S-4]; la convención (residual sin crecimiento) es más exigente.

## 8. Implicancias para escenarios [I]

**Base del modelo**: ventas TTM US$3.742,8 M; EBIT GAAP TTM US$877,9 M (23,5%); deuda US$1.430,2 M; caja US$1.979,6 M; **100,4 M de acciones diluidas**; tasa 18%; WACC 13,6%.
Con crecimientos de año 1 de +70% a +120%, la desaceleración lineal estándar no sirve: uso **trayectorias explícitas** (`Escenario.trayectoria`), año 1 = próximos 12 meses desde el TTM.

| | Bajista (30%) | **Base (50%)** | Alcista (20%) |
|---|---|---|---|
| Tesis | La rampa de 2027 se cumple, pero en 2028-29 sobra capacidad de InP (chinos, Coherent, Broadcom), bajan los precios por bit y el CPO se demora; Lumentum vuelve a ser un proveedor cíclico | Se cumple el consenso de FY27-28 (algo debajo del plan de la gerencia); después crece como la óptica para IA, con márgenes altos pero bajo el pico | Se cumple el plan del S-4: CPO/NPO, OCS y escasez de láseres sostienen crecimientos de 15-20% hasta 2032 |
| Trayectoria de ventas, años 1-10 | **70, 5, -15, 5, 5, 5, 4, 4, 3, 3** | **100, 45, 25, 15, 10, 8, 7, 6, 5, 4** | **120, 70, 35, 20, 18, 16, 14, 13, 11, 9** |
| Ventas año 1 / año 10 (USD M) | 6.360 / 7.540 | 7.490 / 22.960 | 8.230 / 48.380 |
| Margen EBIT GAAP de largo plazo (después de SBC) | **18%** | **32%** | **42%** |
| Años para llegar | 3 | 2 | 3 |
| Inversión incremental (capex + capital de trabajo, % de ΔVentas) | **50%** | **35%** | **28%** |
| Tasa impositiva | 18% | **18%** | 18% |
| Valor por acción (motor `ficha.calcular`, v1, WACC 13,6%) | ~68 | **~295** | ~711 |
| vs precio de US$577,45 | -88% | **-49%** | +23% |

- **Valor esperado ponderado ≈ US$310 (-46%)**. DCF inverso: crecimiento constante implícito de **~35% por 10 años con 32% de margen** (30% con 42%). Probabilidad por base rates: ~0%. MIFP: infinito con el escenario base.
- Turbina (base): ventas +1 pp por año: +5,7%; margen +1 pp: +3,5%; inversión +10 pp: -4,0%; WACC -0,5 pp: +5,0%.
- Sensibilidad al WACC (base): 12% ⇒ ~347; 11% ⇒ ~389; 10% ⇒ ~439. Alcista a 10%: ~1.093.
- **Plan de la gerencia (S-4) con la convención**: margen de 45% e inversión de 25% ⇒ ~US$778; 42% y 28% ⇒ ~US$716. El precio está **debajo del plan de la gerencia y por encima del base**.
- Script: `/tmp/claude-0/-home-user-expectation-investing/ca51f682-a392-5cbb-a11d-4845afbb7223/scratchpad/lite_dcf.py`.

**Justificación de los supuestos**:
1. **Trayectorias.** El año 1 base (+100%, ~US$7.500 M en los próximos 12 meses) cae entre el consenso de FY27 (US$6.629 M) y el de los próximos 12 meses (2T FY27 a 1T FY28 ≈ 1.600 + 1.800 + 2.000 + 2.300 ≈ US$7.700 M) y queda debajo
   del plan de la gerencia (FY27 US$7.500 M, FY28 US$14.000 M). El año 2 (+45%) es menor que el +87% del plan de FY28 porque el plan se armó en un pico y para justificar la fusión, y porque
   la base de clientes está concentrada (37% en uno). El alcista replica el plan del S-4 (CAGR de 22% a 10 años). El bajista copia la forma de los ciclos de 2001 y FY23-24: +70% de rampa ya
   pedida, luego estancamiento y una caída de 15%.
2. **Margen de largo plazo (EBIT GAAP después de SBC).** Hoy: 28,5% GAAP en el 1T (35,6% sin la SBC extraordinaria) y ~40% implícito en la guía del 2T. La amortización de intangibles desaparece
   (FY31: US$20 M) y la SBC ordinaria corre a ~4-5% de las ventas. Base 32%: el máximo previo (30% en FY21) más escala, por debajo del pico de escasez; la mezcla de transceptores (margen menor) sube.
   Alcista 42%: el plan de la gerencia (46-51% no-GAAP con SBC) recortado por el ciclo de precios. Bajista 18%: el nivel de FY22/FY26, la parte alta del promedio del ciclo (~5% en FY20-26).
3. **Inversión incremental.** TTM: capex pagado 604,9 - depreciación 144,6 + capital de trabajo operativo +512 (incluye capex impago) ≈ US$973 M sobre ΔVentas de US$1.901 M ⇒ **~51%**; con el capex devengado, ~61%.
   FY26: ~30% (capex 451 - depreciación 129 + capital de trabajo 82, sobre ΔVentas de 1.369). El plan de la gerencia implica ~31% en FY28, ~29% en FY29 y ~21% en FY37. El modelo es híbrido (fábricas de InP
   propias + armado por contrato), menos intensivo que Coherent (45% base en su ficha). Base 35%; alcista 28% (el plan, con anticipos de clientes); bajista 50% (capacidad comprometida con ventas que no llegan).
4. **Tasa impositiva 18%.** No-GAAP de 16,5% para FY27, tasa en caja de ~17% en el plan del S-4; la GAAP es volátil (2,7% en el 1T por beneficios discretos; beneficio de US$296,6 M sobre una pérdida antes de impuestos de -US$7.458 M en el 4T FY26). EE.UU. 21% con
   ingresos en Tailandia, Japón y China, y mínimo global de 15% (Pilar Dos). 18% deja un margen frente a la caja de 17%.
5. **Probabilidades 30/50/20.** La óptica para IA es un mercado real y contratado hasta 2028, pero la historia de la compañía es de ciclos violentos y la valuación exige que la escasez dure.

**Cómo usar esta ficha mientras la fusión esté pendiente** [I]:
- El precio de LITE ≈ 4,5 x MRVL x (1 - descuento). **El valor standalone importa solo si la fusión se cae** (probabilidad que el descuento de ~15% sugiere no despreciable), en cuyo caso el accionista recibe además US$3.200-5.800 M de
  indemnización (~US$32-58 por acción).
- Para una decisión de compra hay que valuar **MRVL** (lo que realmente se recibe) y ponderar: P(cierre) x 4,5 x valor de MRVL + (1 - P(cierre)) x (valor standalone + indemnización). Con un valor standalone de ~US$310,
  la tesis de compra de LITE depende casi toda de MRVL.
- Las preferidas de NVIDIA reciben el mismo canje (o preferidas de MRVL) [H].

## 9. Value triggers y qué vigilar

1. **Fusión**: votos de accionistas, HSR, **aprobación de China (SAMR)**, plazo (1S 2028; Murphy "cada vez más optimista" de cerrar antes de fin de 2027 [H-gerencia, resumen de búsqueda]); descuento del canje.
2. **MRVL**: es la moneda. Guía de MRVL para FY28 (enero de 2028) de más de US$22.000 M (+80%) [H-gerencia, resumen de búsqueda].
3. **Ventas vs guía**: 2T FY27 de US$1.575-1.625 M (próximo reporte estimado el ~11-feb-2027, TradingView); FY27 vs US$7.500 M del plan.
4. **Margen bruto** en los 50: ¿precio o uso de las fábricas? Cada +1 pp de EBIT ≈ +3,5% de valor.
5. **Capex y capital de trabajo**: capex devengado (pagado + impago de US$253,5 M), inventarios (+114 en el 1T), anticipos de clientes (pasivo de US$100 M nuevo).
6. **Concentración**: el cliente de 37%; contratos de NPO/CPO (NVIDIA y el de US$5.000 M); OCS.
7. **Capacidad de la industria**: expansiones de InP de Coherent (duplicó la suya en un año), Broadcom, Mitsubishi, Sumitomo y los chinos; precios de 800G/1.6T en 2028.
8. **Regulación**: lista de la FCC (transceptores fabricados en China), aranceles, controles de exportación.

## 10. Fuentes

- 8-K de resultados del 1T FY27 (2-nov-2026): https://www.sec.gov/Archives/edgar/data/1633978/000162828026068655/lite_ex991xq1fy27.htm
- 10-Q del 1T FY27 (3-nov-2026): https://www.sec.gov/Archives/edgar/data/1633978/000162828026069615/lite-20260926.htm (notas 3, 4, 9, 12, 13, 15, 17; MD&A; factores de riesgo)
- 10-K FY26 (17-ago-2026): https://www.sec.gov/Archives/edgar/data/1633978/000162828026057358/lite-20260627.htm (clientes A y B, amortización futura, fábricas, preferidas de NVIDIA)
- 8-K de la fusión (2-nov-2026) y nota de prensa: https://www.sec.gov/Archives/edgar/data/1633978/000119312526442758/d163169d8k.htm ; https://www.sec.gov/Archives/edgar/data/1633978/000119312526442758/d163169dex991.htm
- S-4 de Marvell (1-dic-2026), proyecciones de Lumentum y opiniones de Citi, Evercore, Qatalyst y J.P. Morgan: https://www.sec.gov/Archives/edgar/data/1835632/000110465926133358/tm2630233-1_s4.htm
- 425 de Lumentum: llamada conjunta del 2-nov-2026 (https://www.sec.gov/Archives/edgar/data/1633978/000119312526443876/d178787d425.htm); CNBC del 6-nov (https://www.sec.gov/Archives/edgar/data/1633978/000119312526453776/d180680d425.htm);
  CNBC del 19-nov (https://www.sec.gov/Archives/edgar/data/1633978/000119312526476165/d157120d425.htm); UBS del 2-dic (https://www.sec.gov/Archives/edgar/data/1633978/000119312526485724/d186103d425.htm)
- XBRL de la SEC: `data/sec/companyfacts_0001633978.json` (10-dic-2026). TradingView: `data/tv_lite_cohr_2026-12-10.json` (LITE, MRVL y COHR al 10-dic-2026). DGS10: `data/rates/DGS10.csv` (5,01% al 8-dic-2026).
- Cobertura y consenso (resúmenes de búsqueda): https://www.tikr.com/blog/lumentum-sinks-19-on-115-billion-all-stock-marvell-deal-billed-as-once-in-a-generation ; https://www.fool.com/investing/2026/11/02/why-lumentum-stock-fell-14-9-today/ ;
  https://www.cnbc.com/2026/12/08/marvell-ceo-defends-lumentum-deal-despite-steep-stock-sell-off.html ; https://www.webull.com/news/16025084296438784 ; https://beatingthebull.com/reports/LITE_Lumentum_Report_25_September_2026.pdf ;
  https://finance.yahoo.com/markets/stocks/articles/earnings-preview-expect-lumentum-report-110045849.html ; https://seekingalpha.com/article/4949823-lumentum-40-eps-bet-changes-everything ; https://www.zacks.com/stock/news/2973530/lumentum-q4-earnings-call-focuses-on-ai-optics-ocs-npo-ramps
- Competencia: https://udn.com/news/story/7240/9544010 (TrendForce) ; https://techinsights.com/zh-cn/node/61482 ; https://iconnect007.com/article/147995/ai-boom-sparks-laser-crunch-as-nvidia-tightens-grip-on-supply-chain/147992
- No se pudieron abrir (dominios no habilitados en esta sesión): quartr.com, tikr.com, kalkine.com, www.tradingview.com (la API del scanner sí funcionó). Lo citado de terceros viene de resúmenes de búsqueda.
