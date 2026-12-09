# GGGOF: Golconda Gold Ltd. (TSXV:GG; OTCQX:GGGOF)

Fecha: 30-nov-2026. Marcas: [H] hecho con fuente, [I] inferencia propia, [TV] dato del scanner de TradingView (sin validar).
Moneda: **la compañía reporta en USD**. La acción cotiza en CAD (TSXV) y en USD (OTC). Tipo de cambio: **USDCAD 1,4277** (TradingView, 30-nov-2026).
**Ojo:** TradingView muestra los fundamentals de TSXV:GG **convertidos a CAD**. No deben mezclarse con los USD de los comunicados.

**Límite de acceso:** globenewswire, SEDAR+ y stockanalysis están bloqueados en esta sesión. No encontré el comunicado primario del 3T26: las cifras de ese trimestre vienen de un agregador (Pluang, que cita GlobeNewswire, 20-nov-2026). Hay que verificarlas.

## 1. Cifras financieras (USD)

| Concepto | FY2025 | 4T25 | 1T26 | 2T26 | 3T26 | TTM (4T25–3T26) |
|---|---|---|---|---|---|---|
| Ventas | 33,8 M [H] | 10,5 M [H] | 13,9 M [H] | 12,0 M [H] | 14,1 M [H-secundaria] | **50,5 M** [I] |
| Utilidad neta | 9,82 M [H] | ~2,6 M [I] | 5,5 M [H] | 3,9 M [H] | 5,8 M [H-secundaria] | **~17,8 M** [I/TV] |
| Producción (oz contenidas) | 13.020 [H] | 3.455 [H] | 3.693 [H] (3.637 en concentrado) | 3.648 [H] | 4.301 [H] (récord) | ~15.100 [I] |
| Onzas pagables | n.d. | n.d. | n.d. | 2.849 [H] (78% de las contenidas) | n.d. | |
| Precio realizado (USD/oz pagable) | +44% a/a [H] | | 5.025 [H] | 4.668 [H] | n.d. | |
| Costo operativo en efectivo sin regalías (USD/oz pagable) | 1.534 [H] | | 1.819 [H] | 1.830 [H] | n.d. | |

- EBIT TTM ≈ CAD 29,9 M ≈ **USD 20,9 M (margen ~41%)** [TV convertido, I]. EBIT FY25 ≈ CAD 16,7 M ≈ USD 12,0 M (~36%) [TV, I].
- FCF TTM ≈ CAD 10,9 M ≈ **USD 7,6 M** [TV]. FCF FY25 ≈ CAD 7,9 M ≈ USD 5,7 M [TV]. Flujo operativo del 1S26: USD 8,7 M [H].
- Acciones: **71,40 M** [TV].
- Precio: **CAD 2,36 (GG)** y **USD 1,658 (GGGOF)** [TV, 30-nov-2026]. Rango de 52 semanas: CAD 1,86–4,18 [TV]. Está ~44% debajo del máximo.
- Market cap: **CAD 166,4 M = USD 118,4 M** [TV]. EV ≈ USD 111 M (caja neta del punto 6) [I]. P/E TTM ≈ 6,6x; EV/EBIT TTM ≈ 5,3x [I].
- [I] El 78% pagable de las onzas contenidas refleja descuentos del contrato de concentrado (payables, tratamiento) y el stream de Empress. **En el modelo, los ingresos se calculan sobre onzas pagables, no contenidas.**

## 2. Ítems no recurrentes
- [H] La compañía repagó USD 2,6 M de deuda (nota de corto plazo) en el 1T26 y desde entonces no tiene deuda.
- [I] **El ítem "no recurrente" más grande es el precio del oro.** El realizado de 2026 (USD 4.668–5.025/oz) está muy por encima de cualquier precio de ciclo medio. Con USD 3.500/oz, las ventas TTM normalizadas serían ≈ USD 37 M y no 50,5 M.
- [I] Sin AISC publicado: la compañía informa "operating cash cost" sin regalías. No incluye regalías de Sudáfrica, capex de sostenimiento ni G&A corporativo.
- [I] La utilidad del 4T25 es un residuo: TV TTM menos 9M26. No la encontré publicada.

## 3. Guía y metas
- [H] Summit (Nuevo México): la minería debía empezar a fines del 2T26 y el procesamiento en el 2S26. En jul-2026 se movilizó al contratista minero (High Desert Mining LLC). **No encontré confirmación de primer oro en Summit.**
- [H] El PEA 2022 de Summit (oro USD 1.850, plata USD 22) estima 7 años de vida, ~9.500 oz de oro y ~444.000 oz de plata por año, con capex de vida útil de USD 13,4 M.
- [H-promocional] Crux Investor menciona una meta de **50.000+ oz para 2028** (Galaxy 40.000+, ~21.000 oz en 2027). **No la encontré en material de la compañía. No usar como guía.**
- [H] La fase 2 de expansión de Galaxy (stream de 2023–24) apuntaba a 48.000 t/mes y 2.800 oz recuperadas por mes (~33.600 oz/año). Hoy produce ~1.430 oz/mes, así que esa meta sigue lejos.

## 4. Estimaciones para el modelo (USD)
**Recomendación de método:** arrancar desde ventas normalizadas a oro de ciclo medio y no desde el TTM. Opciones: `adj_rev`/`adj_ebit` en `A`, o ventas año 0 = onzas pagables × precio de ciclo medio.

Volumen año 0: ~17.000 oz contenidas (ritmo del 3T26) × 78% ≈ 13.300 oz pagables [I].

| Supuesto | Bajista | Base | Alcista | Razonamiento |
|---|---|---|---|---|
| Oro de ciclo medio (USD/oz) | 2.800 | 3.500 | 4.500 | [I] Spot/realizado 2026 ~4.700–5.000. La base descuenta ~30% por reversión |
| Ventas año 0 normalizadas | ~37 M a 2.800 → 30 M | 37 M | 50 M (≈ spot) | [I] |
| Crecimiento año 1 (en volumen y a precio constante) | −10% | +20% | +45% | [I] Base: Galaxy +10% más algo de Summit. Alcista: Summit plena (~9.500 oz Au más plata) y Galaxy en aumento. Bajista: problemas operativos en Sudáfrica o Summit demorada |
| Crecimiento año 10 | −3% | 0% | 0% | [I] Activo que se agota. Sin reserva vigente encontrada |
| Margen EBIT sostenible | 15% | 30% | 45% | [I] Costo EBIT por oz pagable ≈ 1.830 de costo en efectivo + ~4% de regalía + ~250 de D&A + ~150 de G&A ≈ 2.370. (3.500 − 2.370)/3.500 ≈ 32%. A 2.800 con costos firmes ≈ 15%. A 4.500 ≈ 47% (TTM real ~41%) |
| AISC estimado (USD/oz pagable) | 2.800 | 2.500 | 2.300 | [I] No publicado. Costo en efectivo 1.830 + regalías, sostenimiento y G&A |
| Tasa impositiva | 30% | 28% | 27% | [I] Sociedades en Sudáfrica 27%. Las minas de oro pueden usar la fórmula de oro (sube con el margen, hasta ~34%). La capex minera es deducible al 100% (ring-fenced), así que el impuesto pagado es menor en años de capex |
| Tasa de inversión (ΔVentas) | 45% | 30% | 20% | [I] TTM: NOPAT ~15 M contra FCF ~7,6 M implica ~7,5 M de inversión neta. Hay capex de desarrollo subterráneo (Galaxy/Princeton) y de puesta en marcha de Summit |
| WACC sugerido | 17% | 16% | 15% | [I] Rf 4,85% + beta acotada 1,8 (TV: 3,28) × 5% + riesgo país Sudáfrica 2,5–3% (≈ 16,5%), más prima por tamaño de ~1–2%. Sin deuda. El screen usó 14,6% |
| Probabilidad | 30% | 50% | 20% | |

- **Vida de reservas:** [H] No encontré una declaración NI 43-101 vigente de reservas. El último dato [H] es de recursos medidos e indicados de Galaxy: ~3,0 Mt a 2,64 g/t = **254.241 oz** (al 31-dic-2021, informe técnico 2020). Crux habla de ~2,5 Moz de recursos totales: no se puede conciliar ni verificar.
  - [I] Con 17.000 oz/año y una conversión de recursos a producción del 60–70% (luego de recuperación y dilución), da **~9–10 años** sin nuevos recursos. Summit (PEA): 7 años.
- **Alerta de convención:** el residual NOPAT/WACC es una perpetuidad y sobrevalora un activo que se agota. Sugiero cotejar con un NAV (residual = 0 en el año 10, o vida remanente explícita). Es un cambio de convención: hay que consultarlo antes de aplicarlo.
- [I] Control rápido con DCF de la firma (residual perpetuo, caja neta USD 7,6 M, 71,4 M de acciones): bajista ≈ USD 0,39, base ≈ USD 1,37, alcista ≈ USD 5,01. El valor esperado ≈ USD 1,80 queda apenas sobre el precio (1,658), **sin margen de seguridad del 20%**. El alcista equivale a oro cerca del spot y Summit funcionando: la tesis es básicamente apalancamiento al oro.

## 5. Posición competitiva y riesgos
- [I] Tomador de precios. Mina subterránea chica y madura en Barberton (Mpumalanga, Sudáfrica), de costos altos (por encima del promedio global de AISC) y apalancada al precio del oro. Es un productor sin coberturas [H].
- Concentración: [H] un solo activo productor (Galaxy). Summit todavía no confirma producción.
- [I] Riesgos en Sudáfrica: suministro de electricidad (Eskom), relaciones laborales, minería ilegal y seguridad, regulación (Mining Charter, BEE), regalías y rand. También riesgo de comprador único del concentrado.
- [H] Stream de Empress Royalty: 3,5% del oro pagable de Galaxy por las primeras 8.000 oz pagables y 2,0% después, con pago de 20% del spot.
- [I] Liquidez: GGGOF ≈ 139 mil acciones por día (~USD 230 mil) y GG ≈ 103 mil por día (~CAD 245 mil) [TV]. Es la más líquida de las tres, pero igual es microcap. Volatilidad alta (beta 5 años 3,3 [TV]).
- [I] Riesgo de ejecución en Summit: puesta en marcha de mina y planta en EE.UU. con un recurso definido a precios muy viejos.

## 6. Deuda, recompras y dividendos
- [H] Sin deuda desde el 1T26.
- [H] Caja al 31-mar-2026: USD 5,89 M. [TV] Último trimestre: caja ≈ CAD 10,8 M (≈ USD 7,6 M) y deuda 0, o sea **caja neta ≈ USD 7,6 M** (falta verificar con el balance del 3T26).
- [H/TV] Sin dividendos. No encontré recompras.
- [I] Pasivos a vigilar: provisión de rehabilitación ambiental (Sudáfrica y EE.UU.) y obligación del stream.

## 7. Value triggers y qué vigilar
- Ventas: precio del oro (el disparador dominante), primer oro y aumento de producción en Summit (con crédito de plata), cumplimiento del ritmo de 4.000+ oz por trimestre en Galaxy, y si el ratio pagable/contenido mejora.
- Costos: costo por oz contra la inflación en rand, tarifas de electricidad y publicación de un AISC.
- Inversión: capex de desarrollo subterráneo y de Summit. Uso de la caja (posible primer dividendo o recompra).
- Datos que faltan y son críticos: una declaración de reservas actualizada (NI 43-101) y el MD&A del 3T26 completo (AISC, onzas vendidas, caja).

## 8. Fuentes
- Resultados 3T26 (secundaria, cita GlobeNewswire), 20-nov-2026: https://pluang.com/en/news-feed/golconda-gold-hasil-keuangan-dan-operasi-q3-2026
- Producción 3T26: https://investingnews.com/goldconda-gold-releases-q3-2026-production-update-at-galaxy/
- Resultados 2T26, 28-ago-2026: https://investingnews.com/golconda-gold-releases-financial-and-operating-results-for-q2-2026/
- Producción 2T26 y contratista en Summit, 10-jul-2026: https://www.bnnbloomberg.ca/press-releases/2026/07/10/golconda-gold-releases-q2-2026-production-update-at-galaxy-and-announces-mobilisation-of-mining-contractor-at-summit/
- Resultados 1T26, 25-may-2026: https://investingnews.com/golconda-gold-releases-financial-and-operating-results-for-q1-2026/
- Resultados FY2025, 23-abr-2026: https://www.globenewswire.com/news-release/2026/04/23/3280433/0/en/Golconda-Gold-Releases-Financial-and-Operating-Results-for-2025.html
- Producción FY2025, ene-2026: https://investingnews.com/golconda-gold-releases-galaxy-fy-2025-production-update/
- Resultados 3T25, 26-nov-2025: https://www.globenewswire.com/news-release/2025/11/26/3195409/0/en/Golconda-Gold-Ltd-Releases-Financial-and-Operating-Results-for-Q3-2025.html
- Revisión 2022 (recursos de Galaxy y PEA de Summit): https://ca.finance.yahoo.com/news/golconda-gold-ltd-reviews-2022-123000618.html
- Stream de Empress: https://mining.com/empress-royalty-buys-5m-galaxy-mine-gold-stream
- Crux Investor (promocional; meta de 50 koz): https://www.cruxinvestor.com/posts/golconda-gold-emerges-debt-free-as-self-funded-producer-targeting-50-000-ounces-by-2028
- TradingView scanner (TSXV:GG, OTC:GGGOF, FX), 30-nov-2026. Sin validar.
- Pendiente: el MD&A del 3T26 y el informe técnico en SEDAR+ (https://www.sedarplus.ca) y en golcondagold.com.

## Anexo 9-dic-2026: datos del 3T26 y recompra
- [H] Comunicado del 3T26 (GlobeNewswire, 19-nov-2026, vía extracto de buscador; la página no se pudo abrir): ventas US$14,1 M,
  3.395 oz pagables, precio realizado US$4.434/oz pagable, **costo en efectivo sin regalías US$1.559/oz pagable** (2T26: US$1.830),
  regalías ~US$0,84 M (~US$246/oz). Corrige el costo de US$1.830 usado antes (era el del 2T26). Señalado por el usuario.
  https://www.globenewswire.com/news-release/2026/11/19/3407169/0/en/golconda-gold-releases-financial-and-operating-results-for-q3-2026.html
- [H-usuario] El CEO anunció recompra de acciones el 4-dic-2026. [H-secundaria] En una entrevista (MicroCapClub, "Update with Golconda
  Gold") Ravi Sood describe una recompra programática a VWAP una vez que Summit esté encaminado, financiada con caja de Galaxy y sin
  emitir acciones ni deuda para Summit. No encontré el aviso formal de NCIB (SEDAR+/TSXV no accesibles): verificar monto y plazo.
  https://microcapclub.com/update-with-golconda-gold-gg-v-gggof-disciplined-gold-producer/
- [I] Costo EBIT por onza pagable ≈ 1.559 + 246 + ~250 D&A + ~150 G&A ≈ US$2.205; margen a US$3.500 ≈ 37% (antes 30%).
