# CTEK: Cleantek Industries Inc. (TSXV:CTEK; OTC:GLKFF)

Fecha: 30-nov-2026. Marcas: [H] hecho con fuente, [I] inferencia propia, [TV] dato del scanner de TradingView (sin validar contra estados financieros).
Moneda: la compañía reporta en **CAD**. Tipo de cambio: **USDCAD 1,4277** (TradingView FX_IDC:USDCAD, 30-nov-2026), es decir, 1 CAD = 0,7004 USD.

**Límite de acceso:** en esta sesión no pude abrir SEDAR+, newsfilecorp, globenewswire ni stockanalysis (están bloqueados por la red). Las cifras [H] vienen de los comunicados de la compañía tal como los reproducen las búsquedas (extractos de newsfile, finanznachrichten, barchart y stocktitan) y del informe de Atrium Research. Hay que conciliarlas contra el MD&A del 3T26 en SEDAR+ antes de usarlas en decisiones.

## 0. Identificación del ticker
- [H] En la TSXV, CTEK es **Cleantek Industries Inc.**: TradingView devuelve "Cleantek Industries Inc." para TSXV:CTEK; el comunicado del 13-nov-2026 dice "Cleantek Industries Inc. (TSXV: CTEK)". La compañía se llamaba antes Glacier Lake Resources (OTC: GLKFF).
- [I] Otros usos del ticker: **CTEK AB** cotiza en Nasdaq Estocolmo (cargadores de baterías suecos; Quartr tiene un "CTEK Q3 2026" que corresponde a esa compañía). **CynergisTek** cotizaba como CTEK en NYSE American y salió de bolsa en 2022 al ser adquirida. En nuestro sistema, el símbolo `TSXV:CTEK` apunta bien a Cleantek, así que se puede borrar el comentario "podría ser CTEK AB" en `expectations_screen.py`.
- Negocio [H]: alquiler y venta de equipos para petróleo y gas en Canadá. Incluye torres de iluminación solar/híbridas HALO (versión SE Crown Mount para equipos de perforación) y tratamiento/deshidratación de aguas residuales (ZeroE). Desde enero de 2026 tiene un contrato internacional en EAU por hasta 60 unidades HALO SE Crown Mount.

## 1. Cifras financieras

| Concepto | FY2025 (dic-25) | TTM al 30-sep-26 | Fuente |
|---|---|---|---|
| Ventas | CAD 13,765 M (USD 9,64 M) | CAD 17,25 M (USD 12,08 M) | FY: [H] comunicado 4T25 (30-abr-2026). TTM: [I] mi aritmética, 13,765 − 10,339 (9M25) + 13,827 (9M26), coincide con [TV] 17,253 |
| EBITDA ajustado | CAD 4,6 M (33%) | ~CAD 6,1 M (FY25 4,6 − 9M25 3,03 + 9M26 4,553) | FY: [H] Atrium. 9M: [H] comunicado 3T26. TTM: [I] |
| EBIT (resultado operativo) | CAD 2,17 M (15,8%) | CAD 3,57 M (20,7%) | [TV] |
| Utilidad neta | CAD 0,94 M (6,8%) | CAD 2,60 M (15,1%) | [TV]. Atrium da ~0,9 M para FY25 [H] |
| FCF | CAD 0,58 M | CAD 0,30 M | [TV]: FCF bajo por el armado de capital de trabajo y la capex del contrato EAU [I] |
| 3T26 | Ventas CAD 5,187 M (+58% a/a); utilidad neta CAD 1,265 M (vs 0,352 M); EBITDA aj. CAD 2,126 M | | [H] comunicado 3T26, 13-nov-2026 |
| Mezcla 3T26 | Venta de equipos CAD 1,753 M (HALO EAU); alquiler y servicio CAD 3,434 M (+12%) | | [H] comunicado 3T26 |

- Acciones en circulación: **29,49 M** [TV]. El número diluido no está verificado: conviene revisar opciones y warrants en el MD&A.
- Precio: **CAD 0,68** (TSXV) y USD 0,39 (GLKFF) [TV, 30-nov-2026]. Rango de 52 semanas: CAD 0,43–0,84 [TV].
- Market cap: **CAD 20,1 M (USD 14,0 M)** [TV].
- EV ≈ CAD 29,6 M (USD 20,8 M), sumando la deuda neta del punto 6 [I]. EV/EBITDA TTM ≈ 5,2x [TV] o 4,9x con el EBITDA ajustado [I]. P/E TTM ≈ 7,7x [I].

## 2. Ítems no recurrentes
- [H] El 4T24 incluyó una ganancia por condonación de deuda de CAD 518 mil. Por eso la utilidad neta del 4T24 (1,466 M) no es comparable con la del 4T25 (0,600 M).
- [H] El 4T25 tuvo una pérdida por tipo de cambio de CAD 160 mil.
- [H] Desde FY2025, el EBITDA ajustado excluye ganancias y pérdidas por venta de activos de largo plazo, por baja de activos por derecho de uso y por condonación de deuda. Las series de 2024 y 2025 no son comparables sin ajustar.
- [I] **Lo más importante:** la venta de equipos del contrato HALO EAU es un ingreso de un solo contrato. Son ~32 unidades al 30-sep, unas 146 mil CAD por unidad si se toman los 1,753 M del 3T26 sobre 12 unidades. Calculo ~CAD 4–5 M en 2026 y otros ~4 M si se entregan las 28 unidades restantes. Si el contrato no se repite, en 2027 hay que normalizar las ventas sacando esa porción (alquiler y servicio ≈ CAD 13–14 M anualizados).

## 3. Guía
- [H] Guía 2026 (3-feb-2026): ventas CAD 21,5–22,5 M, EBITDA ajustado CAD 7,2–7,5 M, capex CAD 1,5–1,65 M (podría subir con nuevas oportunidades). La compañía planeaba sumar deuda para ejecutar el contrato internacional.
- [H] Con el 1T26, la gerencia mantuvo la guía de EBITDA. No encontré una revisión en el 3T26.
- [I] Para cumplirla, el 4T26 necesita ventas de CAD 7,7–8,7 M y EBITDA aj. de 2,65–2,95 M, contra el récord de 5,19 M y 2,13 M del 3T26. Solo es posible si se entregan casi todas las 28 unidades HALO pendientes en el 4T (4 se entregaron en octubre). **Riesgo concreto de no cumplir la guía de ventas.** La de EBITDA es más alcanzable.

## 4. Estimaciones para el modelo (CAD; la tasa de inversión se aplica sobre ΔVentas)
Base de ventas año 0: ~CAD 20 M para FY2026E [I] (9M 13,8 M + 4T ~6,2 M).

| Supuesto | Bajista | Base | Alcista | Razonamiento |
|---|---|---|---|---|
| Crecimiento año 1 (2027) | −15% | +5% | +25% | [I] Bajista: el contrato EAU termina sin repetirse y cae la actividad en Canadá. Base: el alquiler crece ~10% y compensa la baja de equipos. Alcista: llega un segundo contrato internacional |
| Crecimiento año 10 | 2% | 3% | 4% | [I] Nicho de servicios petroleros, cíclico |
| Margen EBIT sostenible | 10% | 17% | 22% | [I] FY25 15,8%, TTM 20,7% (con equipos de margen alto). El alquiler tiene apalancamiento operativo |
| Tasa impositiva | 23% | 23% | 23% | [I] Tasa combinada de Alberta (15% federal + 8% provincial). Puede haber quebrantos que bajen el impuesto pagado al principio: no verificado |
| Tasa de inversión (ΔVentas) | 55% | 40% | 30% | [I] Flota de alquiler intensiva en capital. FCF TTM 0,3 M contra NOPAT ~2,7 M implica ~50% del ΔVentas, incluido el capital de trabajo |
| WACC sugerido | 15% | 13,5% | 12,5% | [I] Rf 4,85% (DGS10, 25-nov-2026) + beta acotada 1,8 (la de TV es 2,31) × 5% = 13,85% de Ke. Sumo **prima por tamaño/iliquidez de +2–3%** y deuda ~30% del EV al ~8% antes de impuestos. El screen usó 11,4%, que me parece bajo |
| Probabilidad | 30% | 50% | 20% | |

- [I] Control rápido con DCF de la firma (10 años, residual NOPAT/WACC, deuda neta CAD 9,6 M, 29,49 M de acciones): bajista ≈ CAD 0,01, base ≈ CAD 0,46, alcista ≈ CAD 1,92 por acción. El valor esperado (≈ CAD 0,62) queda por debajo del precio (0,68). **No hay margen de seguridad del 20% en la base.** El valor depende de si se repiten contratos internacionales de equipos.

## 5. Posición competitiva y riesgos
- [I] Ventaja: tecnología propia de iluminación solar/híbrida que baja el diésel y las emisiones de los equipos, con el atractivo ESG y de costos que eso tiene para los operadores. Es un nicho chico con competidores grandes de alquiler de torres de iluminación y servicios de campo.
- [H] Concentración: un solo contrato EAU (hasta 60 unidades) es "el mayor evento de ingresos de un solo contrato de la historia de la compañía". La actividad en Canadá depende de la cantidad de equipos de perforación activos y del precio del petróleo y el gas.
- [I] Liquidez de la acción: volumen promedio de 30 días ≈ 39 mil acciones en TSXV (~CAD 27 mil por día) y ≈ 9 mil en GLKFF [TV]. **Muy ilíquida:** una posición de USD 50 mil equivale a varias semanas de volumen.
- [I] Otros riesgos: deuda relevante para su tamaño, posible dilución si necesita capital para crecer, gobierno corporativo de una microcap, riesgo de cobro en el exterior y tipo de cambio (pérdida FX en el 4T25).

## 6. Deuda, recompras y dividendos
- [H] Al 31-dic-2025: caja CAD 0,3 M y deuda CAD 10,0 M (Atrium). La deuda no corriente subió en el 1T26 por desembolsos de la línea de manufactura de BDC.
- [TV] Último trimestre: deuda total CAD 10,97 M (probablemente incluye arrendamientos) y caja CAD 1,39 M, o sea **deuda neta ≈ CAD 9,6 M (USD 6,7 M)**.
- [H] En el 3T26, la compañía repagó toda la línea operativa con flujo de caja propio. El capital de trabajo pasó a CAD +4,022 M (era −0,482 M en dic-25).
- [H/TV] Sin dividendos (rendimiento 0 en TV). No encontré programa de recompras.

## 7. Value triggers y qué vigilar
- Ventas: (1) un segundo contrato internacional o la extensión del de EAU es el disparador principal; (2) cantidad de equipos activos en el WCSB; (3) utilización y tarifas de la flota de alquiler HALO.
- Costos: margen EBITDA del alquiler (>35%) y escala en manufactura.
- Inversión: capex frente a la guía (1,5–1,65 M), días de cobro de EAU, ritmo de desendeudamiento.
- Corto plazo: resultados FY2026 (~abr-2027), si cumple la guía de ventas y EBITDA, y la guía 2027 (feb-2027).

## 8. Fuentes
- Comunicado 3T26, "Cleantek Industries Reports Strong Third Quarter 2026 Financial Results", 13-nov-2026: https://www.cantechletter.com/newswires/cleantek-industries-reports-strong-third-quarter-2026-financial-results/ (extracto vía búsqueda; no pude abrir la página)
- Guía 2026, 3-feb-2026: https://www.newsfilecorp.com/release/282488/Cleantek-Industries-Provides-2026-Guidance ; resumen: https://www.stocktitan.net/news/GLKFF/cleantek-industries-provides-2026-h5vucctbs1nr.html
- 1T26 Interim Update, 21-may-2026: https://www.newsfilecorp.com/release/298497/Cleantek-Industries-Inc.-First-Quarter-2026-Interim-Update
- 4T25 y FY2025, 30-abr-2026: https://www.finanznachrichten.de/nachrichten-2026-04/68364397-cleantek-industries-inc-cleantek-industries-inc-announces-fourth-quarter-and-full-year-2025-results-296.htm
- Atrium Research, "CTEK: Strong profitability in Q4, accelerating growth in 2026": https://www.research-tree.com/companies/canada/oil-gas-services/cleantek-industries-inc-/research/atrium-research/ctek-strong-profitability-in-q4-accelerating-growth-in-2026/110_1295caa6-0c7f-4edf-9287-876e9efa50ce
- TradingView scanner (TSXV:CTEK, OTC:GLKFF, FX_IDC:USDCAD), consultado el 30-nov-2026. No oficial y sin validar.
- Pendiente: el MD&A y los estados financieros del 3T26 en SEDAR+ (https://www.sedarplus.ca) para confirmar el EBIT, la deuda, el número diluido de acciones y los quebrantos fiscales.
