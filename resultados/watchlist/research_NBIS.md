# NBIS: Nebius Group N.V. (NASDAQ:NBIS)

Fecha: 30-nov-2026. Marcas: [H] hecho con fuente, [I] inferencia propia, [TV] dato del scanner de TradingView (sin validar).
Moneda: USD. Nebius es emisor extranjero (20-F anual y 6-K trimestral). **El XBRL de la SEC solo trae el 20-F**: los trimestres de 2026 salen de los 6-K (comunicado y carta a accionistas del 12-nov-2026).
Precio: **USD 95,61** [TV, 30-nov-2026]. Cerraba en USD 223,90 el 19-ago-2026 [H, comunicado de convertibles] y cayó ~17% el 12-nov tras el 3T26 [H-prensa]. Beta 5 años 1,56 [TV].

## 1. Cifras financieras (USD M)

| Concepto | FY2025 (20-F) | 9M2025 | 9M2026 | 3T26 | TTM (4T25–3T26) |
|---|---|---|---|---|---|
| Ventas | 529,8 [H] | 302,1 [H] | 1.962,1 [H] | 980,8 [H] | **2.189,8** [I] |
| EBIT GAAP (resultado de operaciones) | −611,7 [H] | −361,7 [H] | −253,5 [H] | **+50,4** [H] | **−503,5** (−23%) [I] |
| D&A | 417,9 [H] | 223,3 [H] | 826,4 [H] | 354,7 [H] | ~1.021 [I] |
| SBC (incluida en EBIT) | 83,4 [H] | 58,3 [H] | 196,5 [H] | 58,7 [H] | ~222 [I] |
| EBITDA ajustado | n.d. | −79,9 [H] | 831,5 [H] | 465,8 (47%) [H] | — |
| Utilidad neta (operaciones continuas) | 9,8 [H] | 278,6 [H] | 393,3 [H] | −37,5 [H] | **124,5** [I] |
| Utilidad neta total | 82,5 [H] (incluye 72,7 de operaciones discontinuadas, Toloka) | 351,3 [H] | 393,3 [H] | −37,5 [H] | 124,5 [I] |
| Flujo operativo (continuas) | 401,9 [H] | −432,4 [H] | 4.231,1 [H] | −273,0 [H] | **5.065** [I] |
| Capex (PP&E + intangibles) | 4.066,0 [H] | 2.010,0 [H] | 15.430,7 [H] | 7.300,4 [H] | **17.487** [I] |
| FCF (flujo operativo − capex) | −3.664 [I] | | | | **−12.421** [I] |

- [H] El flujo operativo de 9M26 (4.231) es casi todo **prepagos de clientes**: el ingreso diferido pasó de 1.577,5 (dic-25) a 9.409,2 (sep-26; 1.445,5 corriente + 7.963,7 no corriente).
- [H] RPO (backlog contratado): 21.333 M a dic-25 (20-F), 37.500 M a jun-26 y **38.700 M a sep-26**.
- [H] ARR: 3.000 M a jun-26 y **6.400 M a sep-26**. La compañía deja de guiar ARR desde 2027.
- [H] Nebius AI Cloud (≈99% de las ventas): ventas 3T26 de 973,8 M y EBITDA ajustado de 518,2 M (**53,2%**).
- [H] Desde 2026 la vida útil de servidores y equipos de red pasó de **4 a 5 años**, lo que baja la D&A. El EBIT GAAP 2026 no es comparable con 2025 en esto.
- **Acciones:** [H] **292.902.405** emitidas y en circulación al 30-sep-2026 (259.597.352 Clase A + 33.305.053 Clase B, 10 votos), excluidas 29,1 M en tesorería. A dic-25 eran 253,0 M [H, XBRL]: **+15,8% en 9 meses**. Promedio ponderado del 3T26: 298,0 M [H]. Ojo: TradingView muestra 259,6 M (solo Clase A); el market cap correcto es 292,9 M × 95,61 ≈ **USD 28.000 M** [I].
- **Participaciones (no operativas):**
  - [H] "Inversiones en títulos de capital no negociables": **1.603,9 M** a sep-26, contra 836,6 a dic-25. Incluye ClickHouse.
  - [H] Ganancias por revaluación: 597,4 M en 9M25 y **780,6 M en 9M26**. Ambas están dentro de la utilidad neta.
  - [H-prensa, citado por la compañía] ClickHouse levantó 400 M en ene-2026 (Serie D) con una valuación de ~15.000 M. Nebius conserva "una participación minoritaria significativa".
  - [I] La ganancia de 780,6 M de 9M26 frente a la suba de valuación (~6.350 M → ~15.000 M) sugiere una participación de **~9–11%**, ≈ 1.400–1.600 M. No está publicada: verificar.
  - [H] Toloka pasó a método de participación desde el 2T25 (inversión liderada por Bezos Expeditions). El saldo de inversiones por participación es "—" a sep-26.
  - [H] Avride (robotaxis y robots de reparto) sigue consolidada: 250 vehículos, robotaxi sin conductor previsto para el 1S27. TripleTen (edtech) también consolida.
  - [I] Valor no operativo total razonable: **USD 1.500–2.500 M** (≈ USD 5–8 por acción). Es chico frente al negocio de nube.

## 2. Ítems no recurrentes en el TTM
| Ítem | Monto | Dónde | Tratamiento sugerido |
|---|---|---|---|
| Ingreso no recurrente del modelo asset-light (habilitación de arquitectura y plataforma en capacidad financiada por socios) | **~325 M** en ventas 3T26 [H] | Ventas y EBIT | `adj_rev = −325 M`. [I] Margen probablemente muy alto: `adj_ebit` entre −250 y −325 M. Sin eso, el margen EBIT TTM es ≈ −44% y el del 3T26 ≈ −42% |
| Ganancia por revaluación de inversiones (ClickHouse) | +780,6 M (9M26) [H] | Debajo del EBIT | No afecta NOPAT. Contar la participación como activo no operativo |
| Gasto por conversión inducida (canje de convertibles 2029/2031) | −49,5 M (3T26) [H] | Debajo del EBIT | Excluir |
| Otros ingresos netos (incluye diferencia de cambio) | +122,9 M (9M26) [H] | Debajo del EBIT | Excluir |
| Honorarios de financiamiento en SG&A | n.d. [H: la compañía lo menciona como causa del aumento] | EBIT | Menor; no se ajusta |
| Retraso de capacidad de terceros (Nueva Jersey) que pasa ingresos al 1S27 | n.d. | Ventas 4T26 | No es un ítem contable, pero baja la base 2026 |

## 3. Guía 2026–2027 [H, carta del 3T26, 12-nov-2026]
- **2026:** ventas en el **extremo bajo de 3.000–3.400 M**. Margen de EBITDA ajustado ~40%. Capex **~27.000 M** (antes 20–25.000 M). 5 GW de potencia contratada a fin de año (hoy >4 GW). Prepagos comprometidos: 10.000 M.
- **ARR:** la meta de 7–9.000 M para diciembre se corre a **>7.000 M en febrero-2027**.
- **2027 (primera guía):**
  - Ventas de **12.000–13.000 M** (~4x 2026).
  - Equilibrio antes de impuestos en el 4T27, después de costos financieros y con depreciación de 5 años.
  - Capex de **40.000–45.000 M** para >1 GW nuevo.
  - Prepagos de 17.000–20.000 M. Prepagos más financiamiento con garantía de contratos investment grade cubren 75–85% del capex 2027.
  - Desde 2027 la guía será de ventas, resultado antes de impuestos y capacidad.
- **Capacidad:** >1 GW nuevo por año.
  - Nuevos sitios propios en 2027: Missouri (1,1 GW bajo contrato), Lappeenranta, segundo Mäntsälä y Alabama. Suman >3 GW, a entregar en 3–3,5 años [H].
  - Colocaciones nuevas en Carolina del Sur, India y Alberta [H].
- **Precios y unidad económica** (contratos del 3T26) [H]:
  - ACV por MW >25 M (2T: >20 M). Precio por hora de GPU +20% contra el 2T.
  - Repago de 1 año y 7 meses en base a ingresos (cubre capex y opex).
  - Prepagos >100% del capex asociado (2T: 50–60%).
- **Microsoft:** [H] contrato de sep-2025 por 17.400 M, ampliable a 19.400 M, para capacidad en Nueva Jersey (Vineland). Hacia fin de 2026 estará entregado más de la mitad. El resto pasa al **2T27** por el cambio de fuente de energía de DataOne a pilas Bloom [H, carta 3T26].
- **Meta:** [H] contrato de 3.000 M (nov-2025). Nuevo contrato del 16-mar-2026 por **hasta 27.000 M en 5 años**: 12.000 M de capacidad dedicada (Vera Rubin) más hasta 15.000 M adicionales. La entrega empieza a principios de 2027.
- **Otros clientes nuevos 3T26** [H]: Databricks, Datadog, Snowflake y Palantir (socio preferido), Cognition y otros. Se firmaron 12.000 M de TCV desde el inicio del 3T. Token Factory (inferencia) está cerca de un ritmo anual de "varios cientos de millones".

## 4. Estimaciones para el modelo (RAMP)
**Recomendaciones de método:**
1. **Base de ventas.** Arrancar desde 2026E ≈ 3.000 M, o desde el TTM ajustado (2.190 − 325 ≈ 1.865 M), y no desde el TTM crudo.
2. **Trayectoria de crecimiento.** El fade lineal del screen (g1 → 4%, con g_ref acotado a 60%) **no representa** un año 1 de +300%. Conviene una trayectoria explícita año por año (tabla de abajo). Para usar el fade lineal, el g1 equivalente a un CAGR de ~40% a 10 años sería ~0,85, por encima del tope de 0,60.
3. **Margen inicial.** El m0 del TTM (−23%) está inflado por el ingreso no recurrente. El margen del 3T26 sin ese ingreso es ≈ −42% [I], aunque el 3T26 reportado ya fue positivo (+5%).

| Supuesto | Bajista | Base | Alcista | Razonamiento [I] |
|---|---|---|---|---|
| Ventas 2027 (año 1) | 9.000 M (+200% vs 2026E) | 12.500 M (+317%) | 13.500 M (+350%) | Guía 12–13.000 M. Bajista: más retrasos de colocación y de energía, como en Nueva Jersey |
| Ventas 2030 | 22.000 M | 40.000 M | 60.000 M | ~1 GW por año × 20–25 M de ACV/MW, con descuento por GPUs que envejecen y bajan de precio. Base ≈ 1,8–2 GW activos facturando |
| Ventas 2035 (año 10) | 35.000 M | 65.000 M | 100.000 M | |
| CAGR 10 años desde TTM (2,19 mil M) | ~32% | ~40% | ~47% | |
| Crecimiento año 10 | 3% | 6% | 8% | Mercado de cómputo de IA todavía creciendo en 2035. Bajista: commoditización |
| Margen EBIT GAAP objetivo | 12% | 22% | 30% | EBITDA ajustado de nube 53% hoy. A madurez: EBITDA 50–58%, menos D&A ~26–30% de ventas (GPU ~70% del capex/MW a 5 años, edificio a 20 años), menos SBC ~4%. CoreWeave y otras neoclouds muestran márgenes GAAP de un dígito. El caso alcista supone software (Token Factory, Tavily) y precios premium sostenidos |
| Años para llegar | 7 | 5 | 4 | La guía implica resultado antes de impuestos ≈ 0 en el 4T27. Con intereses de ~1,5–2.000 M/año, el EBIT del 4T27 rondaría 10–12% de las ventas |
| Tasa de inversión incremental (neta: capex − D&A + ΔCT) / ΔVentas | 2,0 | 1,4 | 1,0 | Capex/MW ≈ 40 M (45.000 M / >1 GW) contra ingresos de 20–25 M/MW: capital bruto/ventas ≈ 1,7–1,9x. Neto de depreciación ≈ 1,2–1,4x en estado estable. Los prepagos (capital de trabajo negativo: diferido 9,4 mil M contra cuentas por cobrar 4,0 mil M) restan ~0,2–0,4x. En 2026–28 la tasa real será 3–4x porque se construye antes de facturar. El screen usa 1,30 |
| Tasa impositiva | 25% | 21% | 18% | Países Bajos 25,8%, EE.UU. 21% más estatal, Finlandia 20%. Quebrantos: activo diferido de 206 M con reserva de valuación de 284 M [H]. La tasa efectiva 2025 fue 29% sobre una base chica [H] |
| WACC | +1 pp | Rf + 1,56 × 5% | | Beta TV 1,56, dentro de la banda 0,8–1,8 |
| Probabilidad | 35% | 45% | 20% | La ejecución y el financiamiento pesan más que la demanda |

- [I] **Trayectoria base sugerida (ventas, USD mil M):** 2026E 3,0 → 2027 12,5 → 2028 22 → 2029 32 → 2030 40 → 2031 47 → 2032 53 → 2033 58 → 2034 62 → 2035 65. Crecimientos: +317%, +76%, +45%, +25%, +18%, +13%, +9%, +7%, +6%.
- [I] **Chequeo de consistencia:** un margen del 22% sobre 65 mil M da un NOPAT de ~11.300 M en el año 10. Con una inversión de 1,4 × ΔVentas acumulada (~87 mil M), el ROIC incremental es ≈ 13%: algo por encima de un WACC de ~12%. **El valor depende casi entero del ROIC incremental.** Con un margen del 12% (bajista), el crecimiento destruye valor.

## 5. Posición competitiva y riesgos
**A favor** [H/I]:
- Integración vertical: diseño propio de data centers y servidores, nube completa, inferencia administrada (Token Factory) y búsqueda para agentes (Tavily). Precios premium: ACV/MW +25% t/t.
- Calificación Platinum de SemiAnalysis ClusterMAX 3.0 [H].
- Cliente ancla investment grade (Microsoft, Meta). Prepagos que cubren >100% del capex de los contratos nuevos.
- Acceso temprano a NVIDIA Vera Rubin [H].
- Sitios propios en Finlandia, Islandia y Missouri con energía asegurada para 2027 [H].

**Riesgos:**
- **Ejecución y energía:** retrasos en colocaciones de terceros (Nueva Jersey) ya movieron ingresos de 2026 a 2027 [H].
- **Financiamiento:**
  - Capex 2026–27 ≈ 70.000 M contra un market cap de ~28.000 M. La deuda bruta subió de 4,1 a 14,2 mil M en 9 meses [H].
  - El mercado duda de cómo se financia la construcción de IA; la propia carta lo reconoce [H].
- **Concentración de clientes:** Microsoft y Meta suman la mayor parte del RPO [I].
- **Riesgo de contraparte en laboratorios de IA chicos** [I].
- **Obsolescencia de GPUs:** la vida útil subió a 5 años en 2026 [H]. Si los precios por hora de GPU caen más rápido, la D&A queda corta [I].
- **Competencia:** CoreWeave, Oracle OCI, los propios hiperescaladores, Lambda y Crusoe. Ciclo de sobreoferta posible en 2028–29 [I].
- **Gobierno corporativo:** Clase B con 10 votos (Volozh) [H]. Orígenes en Yandex (desinversión de Rusia en 2024) [H, historia conocida].
- **Dilución recurrente:** ATM y convertibles (ver 6).

## 6. Deuda neta, dilución y recompras
**Balance (sep-26)** [H]:
- Caja y equivalentes 7.425,6 M.
- Deuda corriente 187,5 M y no corriente 14.003,3 M (valor contable, neto de descuento): **deuda contable 14.190,8 M**.
- Pasivos por arrendamiento operativo no corriente 1.768,8 M.
- **Deuda neta contable ≈ 6.765 M** [I], sin arrendamientos.
- Después del trimestre: línea senior garantizada de **3.500 M con Citi** (oct-2026) [H]. No sé cuánto se dispuso.

**Convertibles** (principal original) [H]:

| Serie | Principal | Cupón | Precio de conversión | Acciones potenciales [I] |
|---|---|---|---|---|
| 2029 (jun-2029) | 500 M − 400 M canjeados = ~100 M | 2,00% | ~51,45 (efectivo al vencimiento 61,74) | ~1,9 M |
| 2031 (jun-2031) | ~100 M (luego del canje de 400 M) | 3,00% | efectivo al vencimiento ~64,31 | ~1,9 M (estimado) |
| 2030 (sep-2030) | ~1.580 M | 1,00% | 138,75 (al vencimiento 159,56) | 11,4 M |
| 2032 (sep-2032) | ~1.580 M | 2,75% | 138,75 (al vencimiento 159,56) | 11,4 M |
| 2030 (feb-2030) | 3.450 M | 0,50%, acreta a 110% | 313,46 (al vencimiento 344,81) | 11,0 M |
| 2034 (feb-2034) | 2.300 M | 4,50%, acreta a 125% | 324,65 (al vencimiento 405,82) | 7,1 M |
| **Total** | **~9.100 M** | | | **~44,7 M (+15%)** |

- [H] En ago-2026 se canjearon 800 M de principal 2029/2031 por ~15,8 M de acciones Clase A.
- [I] Al precio actual (95,6) solo las series 2029/2031 están en el dinero. El resto conviene tratarlo como deuda.
- [I] El resto de la deuda (~5.000 M contables) incluye la línea con garantía de contratos (775 M a SOFR + 2,50%, jul-2026 [H]) y otras líneas garantizadas.

**Acciones** [H]:
- Venta de acciones de tesorería por 1.150 M en 2025 (20-F).
- ATM de ~1.000 M netos en el 3T26.
- Sin recompras. Recompra de acciones para retención de impuestos de SBC: 181,5 M en 2025.

**Dilución anual** [I]: ~15% en 2026 (canje, ATM y SBC). Esperable 5–10% por año mientras dure el capex, a menos que alcancen los prepagos y la deuda con garantía.

**Para el modelo** [I]: net_debt ≈ 6.765 M − valor de participaciones (~1.600 M) ≈ **5.200 M**. Usar 292,9 M de acciones más ~3,8 M de los convertibles en el dinero. Sensibilizar con la línea de Citi dispuesta (+3.500 M).

## 7. Value triggers y qué vigilar
- **Ventas (el principal):**
  - Entrega de los tramos de Microsoft en Nueva Jersey (2T27).
  - Arranque del contrato de Meta (principios de 2027).
  - ARR >7.000 M en febrero.
  - Guía 2027 de 12–13.000 M cumplida trimestre a trimestre.
  - MW activos contra contratados (5 GW).
- **Margen operativo:**
  - Margen EBIT GAAP trimestral sin el ingreso asset-light.
  - D&A/ventas con la vida de 5 años.
  - Precio por hora de GPU en renovaciones (las subastas de reserva cerraron +15% sobre el precio de reserva [H]).
  - Peso de software y de Token Factory.
- **Inversión:**
  - Capex/MW (~40 M).
  - Prepagos como % del capex: hoy >100% en contratos nuevos. Si cae a 50–60%, la necesidad de capital externo sube mucho.
  - Costo de la deuda con garantía.
- **Riesgo financiero:**
  - Nuevas emisiones (ATM, convertibles).
  - Covenants de la línea de Citi.
  - Spreads de crédito de las neoclouds (CoreWeave).
- **Señal de sobreoferta:** precios spot de H100/B200 y vacancia en neoclouds [I].

## 8. Fuentes
- Nebius, 6-K con carta a accionistas del 3T26 (12-nov-2026): https://www.sec.gov/Archives/edgar/data/1513845/000110465926126008/tm2629571d1_ex99-2.htm
- Nebius, 6-K con comunicado del 3T26 y estados financieros (12-nov-2026): https://www.sec.gov/Archives/edgar/data/1513845/000110465926126008/tm2629571d1_ex99-1.htm
- Nebius, 20-F FY2025 (presentado el 30-abr-2026), vía XBRL companyfacts: /home/user/expectation-investing/data/sec/companyfacts_0001513845.json
- Nebius, cierre de convertibles por 5.750 M (ago-2026): https://nebius.com/newsroom/nebius-group-announces-closing-of-private-offering-of-convertible-senior-notes-with-aggregate-gross-proceeds-of-approximately-5-75-billion y https://datacenterdynamics.com/en/news/nebius-secures-575bn-in-senior-notes-offering
- Nebius, convertibles de 3.160 M y oferta de acciones de 1.000 M (15-sep-2025): https://www.businesswire.com/news/home/20250915531515/en
- Nebius, convertibles de 1.000 M 2029/2031 (2-jun-2025): https://nebius.com/newsroom/nebius-group-announces-private-placement-of-1-billion-in-aggregate-principal-amount-of-convertible-notes
- Nebius y Meta, hasta 27.000 M (16-mar-2026): https://nebius.com/newsroom/nebius-signs-new-ai-infrastructure-agreement-with-meta y https://siliconangle.com/2026/03/16/nebius-secures-27b-ai-infrastructure-commitment-meta-platforms/
- Reacción del mercado al 3T26 (12–13-nov-2026): https://thenextweb.com/news/nebius-q3-2026-shares-fall-data-centre-delays-outlook , https://blockspace.media/insight/nebius-cuts-2026-revenue-outlook/
- Precio, beta y market cap: scanner de TradingView (30-nov-2026) [TV].
