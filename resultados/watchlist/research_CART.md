# Maplebear / Instacart (CART): insumos para escenarios

Fecha de corte: 30-nov-2026. Cifras en millones de USD salvo aclaración. [H] = hecho con fuente; [I] = inferencia propia.
Precio de referencia: CART USD 56,98 y DASH USD 166,35 (30-nov-2026, Yahoo Finance chart API) [H].

> **Hecho dominante**: el 28-oct-2026 CART firmó su fusión con DoorDash (~17.000 de valor del equity, USD 65 por acción en el anuncio) [H, 8-K 29-oct-2026]. Por eso suspendió la guía, retiró la guía de largo plazo y frenó las recompras [H]. La valuación pasa a ser de **arbitraje de fusión**. El DCF standalone sirve para el escenario "la fusión se cae".

## 1. Resultados FY2025 y TTM a sep-2026

| Concepto | FY2025 | TTM sep-2026 (4T25 + 9M26) | Fuente |
|---|---|---|---|
| GTV | 37.224 | 41.018 (9.852 + 10.288 + 10.350 + 10.528) | [H] comunicados trimestrales |
| Órdenes (M) | 338,8 | 362,4 (89,5 + 91,2 + 90,3 + 91,4) | [H] |
| Ventas | 3.742 (10,1% del GTV) | 4.149 (992 + 3.157) | [H] XBRL |
| EBIT GAAP | 498 (13,3%) | 596 (97 + 499) = 14,4% | [H] XBRL |
| Utilidad neta | 447 (11,9%) | 484 (81 + 403) | [H] |
| Flujo operativo | 971 | 1.269 | [H] |
| Capex (incluye software capitalizado) | 61 | 58 | [H] |
| FCF | 910 | 1.211 (171 + 253 + 480 + 307) | [H] conciliación 3T26 |
| SBC (gasto, incluido en EBIT) | 352 | 440 (10,6% de ventas) | [H] |
| EBITDA ajustado | 1.087 (29%) | 1.258 (303 + 300 + 313 + 342) | [H] |

Mix de ventas 3T26 [H]: transacciones 764 (7,3% del GTV, +14%) y publicidad y otros 331 (3,1% del GTV, +23%).
Acciones en circulación: 236,6 M al 31-oct-2026 (10-Q 3T26), ya con la conversión de la preferida Serie A [H]; diluidas 3T26: 247,6 M [H]. Hace un año eran 262,5 M (−9,9%) [H]. El valor de 17.000 a USD 65 implica ~261 M totalmente diluidas [I].
Capitalización a USD 56,98: ~13.500 M (sobre 236,6 M) [I].

## 2. Ítems no recurrentes en el EBIT TTM

| Ítem | 4T25 | 1T26 | 2T26 | 3T26 | TTM | Fuente |
|---|---|---|---|---|---|---|
| Reservas y acuerdos legales y regulatorios | 78 | 1 | −13 (reversión) | 4 | 70 | [H] conciliaciones |
| Reservas de impuestos indirectos, netas | −1 | 0 | 1 | 4 | 4 | [H] |
| Gastos de transacciones o adquisiciones | 1 | 1 | 3 | 1 | 6 | [H] |
| Deterioros de activos de largo plazo | — | 6 | 0 | 1 | ~8 | [H] XBRL / flujo de caja |

**EBIT normalizado TTM** [I]: 596 + 70 + 4 + 6 = **676**, margen **16,3%**. FY2025: 498 + 126 (legales) − 3 + 1 ≈ **622 (16,6%)**.
Lo que viene (no está en el TTM) [H, 8-K 26-oct-2026]: cierre de Caper Cart, con cargos de 55-80 antes de impuestos, mayormente en el 4T26 (30-50 en efectivo). A eso se suman los costos de la fusión. Ambos se normalizan.
El SBC (440) se trata como gasto según la convención y no se ajusta.

## 3. Guía y metas

- **Suspendida** el 29-oct-2026 por la fusión, y la guía de largo plazo fue retirada [H, comunicado 3T26].
- Última guía antes de la fusión [H]:
  - 1T26: GTV 10.125-10.275 (+11-13%), EBITDA ajustado 280-290.
  - 2T26: GTV 10.100-10.250, EBITDA 290-300.
  - 3T26: GTV +~14% en el punto medio, EBITDA +~19%.
  - Para 2026: "EBITDA ajustado creciendo más rápido que el GTV", con la expansión moderándose por la reinversión.
- Lo realizado superó la guía: GTV +13%, +14% y +15% en 1T, 2T y 3T26; EBITDA ajustado +23%, +19% y +23% [H].

## 4. Estimaciones para el modelo (DCF standalone, solo para el escenario "fusión se cae") [I]

| Supuesto | Bajista | Base | Alcista | Razonamiento |
|---|---|---|---|---|
| Crecimiento de ventas, año 1 (2027) | 7% | 11% | 14% | El GTV viene a +13-15% y la publicidad a +16-23%. Si la fusión se cae, hay daño de franquicia (retailers y empleados en pausa) y Amazon sigue expandiéndose. |
| Crecimiento de ventas, año 10 | 3% | 4% | 5% | Penetración online del grocery en EE.UU. todavía baja, pero el mercado está casi totalmente en EE.UU. y Canadá. |
| Margen EBIT GAAP sostenible | 12% | 19% | 24% | Normalizado actual 16,3%. EBITDA ajustado de ~31% de ventas, menos SBC (~10%) y D&A (~3%), da ~18%. Alcista: más peso de publicidad y Enterprise y SBC bajando. Bajista: guerra de precios con Amazon, DoorDash y Uber, y retailers que internalizan. |
| Tasa impositiva efectiva | 25% | 23% | 21% | ETR 19,6% en FY2025 y 22% en 9M26. Impuestos en efectivo casi nulos (4 en 9M26) por quebrantos; activo diferido de 564. |
| Tasa de inversión (Δcapital / Δventas) | 10% | 5% | 2% | Capex ~60/año contra D&A ~130. El capital de trabajo oscila (cobros de retailers, SNAP). El base incluye M&A chico (106 en 2025, Arpalus en 2026) y la expansión internacional (Instaleap). |
| WACC (referencia del screen) | — | ~8,9% | — | |

**Escenarios de valor por acción (estructura sugerida)** [I]:

1. **La fusión cierra (fin de 2027 / 1S28)**: el accionista recibe la contraprestación mixta prorrateada.
   - El tope de acciones equivale a que todos reciban la "Mixed": USD 48,75 en efectivo + 0,0843 DASH [H].
   - Hoy vale 48,75 + 0,0843 × 166,35 = **USD 62,77**. Un 10,2% sobre el precio actual, en ~12-18 meses.
   - La elección "solo efectivo" (USD 65) se prorratea si hay exceso [H]. El valor esperado para el agregado es la Mixed [I].
   - Sensibilidad: cada ±10% en DASH mueve ±USD 1,40.
2. **La fusión se cae por razones regulatorias**: valor del DCF standalone más la comisión de ruptura que paga DoorDash, **USD 1.250 M ≈ USD 5,0-5,3 por acción** [H, 8-K]. Escenarios bajista, base y alcista como en la tabla.
3. **La fusión se cae por otra razón** (oferta superior, voto): CART paga USD 650 M a DoorDash [H]. Baja probabilidad.

**Probabilidad implícita en el mercado** [I]:
- Valor de cierre descontado ~USD 59,5 (62,77 a ~5% por ~14 meses).
- Supuesto de ruptura: standalone ~USD 45 + 5 de comisión = 50.
- p = (56,98 − 50) / (59,5 − 50) ≈ **73%**.

Probabilidades sugeridas: cierre 70%; ruptura regulatoria 25% (bajista 10 / base 10 / alcista 5); otra ruptura 5%.

## 5. Posición competitiva

- **DoorDash** [H]: compra a CART. Antes del acuerdo, DoorDash tenía 65,1% de las órdenes de delivery en EE.UU., Uber Eats 25,8% e Instacart 9,1% (YipitData vía Reuters, 2025). Ese solapamiento es el centro del riesgo antimonopolio.
  - [H] No está claro si revisa la FTC (que tradicionalmente ve grocery) o el DOJ: Reuters dice FTC y Supermarket News dice que el DOJ "will look over" y priorizará la asequibilidad. Grupos como Groundwork Collaborative piden bloquearla.
  - [H] DoorDash se comprometió a remedios hasta un "Regulatory Material Adverse Effect" y a compromisos específicos con grocers, comercios y consumidores.
  - [H] Fecha límite: 12 meses, extensible 4 veces por 3 meses si solo falta lo antimonopolio (hasta ~oct-2028).
- **Amazon** [H]: delivery en el día de perecederos en más de 2.300 ciudades de EE.UU. a dic-2025, con más expansión en 2026. Gratis para Prime sobre USD 25. BofA lo califica como riesgo competitivo de largo plazo para CART. [I] Erosiona el valor de Instacart+ y el poder de negociación con retailers medianos.
- **Fortalezas** [H]:
  - 2.200 banners y ~100.000 tiendas.
  - Storefront en más de 380 sitios de grocers, con más de 70 nuevos en 2025.
  - Publicidad (~1.065 en FY2025, más de 9.000 marcas, Carrot Ads en más de 310 socios).
  - Integraciones con ChatGPT (Instant Checkout) y Google Gemini.
  - Ticket promedio ~USD 110.
- Uber Eats y Walmart (con delivery propio) completan la competencia [I].

## 6. Caja neta y recompras (30-sep-2026)

- Caja 830 + valores negociables de corto plazo 97 + de largo plazo 8 = **935** (más 93 restringidos). La compañía habla de "~1 mil M en caja y activos similares" [H].
- **Sin deuda financiera** [H]. Revolver de USD 500 M sin usar desde may-2026, con vencimiento abr-2031 [H, 8-K 6-may-2026].
- **Caja neta ≈ 0,94 mil M** [I].
- Recompras: 1.386 en FY2025 (1.100 en 4T25, incluido un ASR de 250), 921 en 9M26 (230 en 3T26). Autorización remanente 768 [H]. **Suspendidas** mientras siga vigente el acuerdo de fusión [H, 10-Q].

## 7. Value triggers y qué vigilar

**La fusión**
- S-4 de DoorDash y voto de accionistas (D1 y Sequoia ya se comprometieron a votar a favor).
- Agencia que revisa (FTC o DOJ), segundo pedido de información y remedios propuestos.
- Aprobaciones en Canadá e Israel.
- Spread de arbitraje y precio de DASH (el 25% de la contraprestación es en acciones). DASH cayó ~14% desde el anuncio (USD 192,8 implícito, contra 166,35 hoy).
- Posibilidad de que DoorDash elija acciones Clase C.

**Si cae**: retención de retailers grandes (Kroger, Costco, Publix), el GTV de Amazon en perecederos, la publicidad como % del GTV (3,1%) y el SBC.

**Costos**: cierre de Caper (55-80) y retención de talento durante la espera (sube el SBC: 120 en 3T26 contra 82 en 3T25).

## 8. Fuentes

- Comunicado 3T26 y anuncio de la fusión, 8-K Ex. 99.1 del 29-oct-2026: https://www.sec.gov/Archives/edgar/data/1579091/000119312526437014/d24470dex991.htm
- 8-K del acuerdo de fusión (Item 1.01), 29-oct-2026: https://www.sec.gov/Archives/edgar/data/1579091/000119312526437075/d171568d8k.htm
- 10-Q 3T26, 5-nov-2026: https://www.sec.gov/Archives/edgar/data/1579091/000157909126000055/cart-20260930.htm
- 8-K Item 2.05 (cierre de Caper Cart), 26-oct-2026: https://www.sec.gov/Archives/edgar/data/1579091/000157909126000050/cart-20261025.htm
- Carta a accionistas 4T25, 8-K del 12-feb-2026: https://www.sec.gov/Archives/edgar/data/1579091/000157909126000006/cartfourthquarter2025sha.htm
- Comunicado 1T26 y crédito revolvente, 8-K del 6-may-2026: https://www.sec.gov/Archives/edgar/data/1579091/000157909126000032/q12026pressrelease.htm
- Comunicado 2T26, 6-ago-2026: https://www.sec.gov/Archives/edgar/data/0001579091/000157909126000040/q22026pressrelease.htm (cifras tomadas del resumen de búsqueda: GTV 10.350, órdenes 90,3 M, EBITDA 313)
- Antimonopolio: https://thedailyrecord.com/2026/10/29/doordash-instacart-deal-ftc-scrutiny-cost-concerns/ ; https://www.supermarketnews.com/mergers-acquisitions/doj-will-look-over-doordash-instacart-deal
- Amazon perecederos: https://techcrunch.com/2025/12/10/amazon-now-offers-same-day-delivery-of-perishable-groceries-in-2300-us-cities/ ; https://aboutamazon.com/news/retail/amazon-same-day-fresh-grocery-delivery-united-states
- XBRL companyfacts (CIK 0001579091), caché local `data/sec/companyfacts_0001579091.json`
- Precios CART y DASH: Yahoo Finance chart API, 30-nov-2026
