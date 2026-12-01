# Freddie Mac (FMCC, OTCQB): insumos para escenarios

Fecha de corte: 1-dic-2026. [H] = hecho con fuente y fecha. [I] = inferencia o cálculo propio.
El contexto político y legal es común a ambas GSE y está detallado en `research_FNMA.md` (§0, §1 y §4). Acá va lo propio de Freddie y un resumen de lo común.

## 0. Advertencia sobre la posición de Burry
- [H] En oct-2026 Burry vendió la común de Fannie y Freddie y compró preferidas junior (JPS) de varias series. Según Stocktwits (13-oct-2026), la apuesta en JPS de las GSE equivale al 8-10% de su cartera. [I] Hay que verificar si lo que lista el posteo del 1-dic-2026 es FMCC común o JPS (p. ej. FMCKJ).

## 1. Estado de la intervención (resumen; detalle en research_FNMA.md)
- [H] Bajo intervención de FHFA desde sep-2008, "sin fecha de terminación especificada". El 10-Q del 3T-2026 dice: "The Administration has made comments regarding ... a public offering of our equity securities while in conservatorship or outside of conservatorship, and the potential for our exit from conservatorship. We cannot predict whether or when any of these transactions could take place". (10-Q 3T-2026, 29-oct-2026)
- [H] Bessent (20-oct-2026): la estructura accionaria se tratará en 2027-28 y las tasas hipotecarias son la "North Star". No hay un plan anunciado. Orden ejecutiva del 22-oct-2026 sobre costos de vivienda. Freddie dice que "está evaluando" su impacto. (Semafor; 10-Q)
- [H] **Preferida senior: LP de US$150,4B al 30-sep-2026, que sube a US$153,6B al 31-dic-2026.** Valor contable declarado: US$72,6B. (10-Q 3T-2026)
- [H] **Warrant del Tesoro por el 79,9%:** el promedio ponderado de acciones para el EPS es de 3.234M (incluye ~2.584M emitibles por el warrant). Vence el 7-sep-2028 y es prorrogable (NMN).
- [H] Valor razonable para el Tesoro al 30-sep-2025: preferida senior de Freddie US$154,0B y warrants US$28,2B. (Treasury Financial Report FY2025, nota 7) [I] El Tesoro implícitamente valúa la común total en ~US$35B, unos US$10,9 por acción con 3,23B de acciones (sep-2025).
- [H] Preferidas junior: US$14,11B al valor de rescate. (10-Q)

### Capital (ERCF) al 30-sep-2026 [H] (10-Q 3T-2026, tabla de métricas de capital)
| Métrica | Mínimo | Colchón | Requerido con colchón | Disponible | Faltante |
|---|---|---|---|---|---|
| Capital total | 102 | — | 102 | 16 | -86 |
| CET1 | 57 | 60 | **117** | **-10** | **-127** |
| Tier 1 | 76 | 60 | 136 | 4 | -132 |
| Capital total ajustado | 102 | 60 | **162** | 4 | **-158** |
| Capital core (apalancamiento) | 98 | — | 98 | 8 | -90 |
- [H] Al 31-dic-2025 el faltante de CET1 era de 136 y el de capital total ajustado de 165: mejora de ~US$8-9B en 9 meses.
- [I] Faltante de CET1 sobre utilidad anual: ~9 años, contra ~10,5 de Fannie. Freddie está algo mejor capitalizada en relación con lo que gana.

## 2. Resultados
| | FY2023 | FY2024 | FY2025 | 9M-2026 | 3T-2026 |
|---|---|---|---|---|---|
| Utilidad neta (US$B) | 10,5 | 11,9 | 10,7 | 10,63 | 3,24 |
| Patrimonio neto (US$B) | | | | 81,0 | 81,0 (3T-25: 67,6) |
[H] SEC XBRL NetIncomeLoss y 10-Q del 3T-2026: la utilidad del 3T subió 17% interanual. Ingresos netos de US$6,8B (+19%). Utilidad antes de impuestos de 9M de US$13,2B (+33%). Liquidez provista: US$114B en el 3T.
- [I] Utilidad normal: ~US$13,5-14B por año (2026E ≈ 10,6 + ~3,2 = 13,8).

## 3. Escenarios para el valor por acción común [I]
Supuestos (mismo marco que Fannie):
- Utilidad normal de 13,8 menos 10% = **US$12,4B**, a **10x** = ~US$124B (en el alcista, 13x y 5% de comisión: ~US$170B).
- Si se cancela la preferida senior, la común queda con 81,0 - 14,1 = US$66,9B. Menos ~4-5 de impuestos diferidos, el CET1 es ~62 contra 117 requerido: **faltan ~US$55B a emitir** (15% de descuento, ~US$10B de costo).
- JPS a la par: se restan US$14,1B.
- Acciones: 650,06M comunes (6-oct-2026). Con el warrant, ~3,234B.

| Escenario | Descripción | Participación de la común actual | Valor por acción | Prob. (3-5 años) |
|---|---|---|---|---|
| (a) Sigue la intervención | La LP crece ~US$13-14B por año y la común es una opción | — | **US$1,5** (0-2) | **55%** |
| (b) Salida dilutiva | Warrant más conversión parcial de la preferida senior (el Tesoro con ~92,5%), más emisión de ~US$55B | ~7,5% | **US$11,6** (cada punto porcentual ≈ US$1,5 por acción) | **30%** |
| (c) Salida favorable | La preferida senior se da por pagada, se ejerce el warrant por el 79,9% y se relista | 20,1% (650/3.234) | **US$31** a 10x; **US$47** a 13x | **15%** |
| Valor esperado | | | **~US$9,0** (con 60/28/12: US$7,9) contra un precio de **US$3,91** | |

- [I] **Observación:** por acción totalmente diluida Freddie gana ~US$4,2 (13,8/3,23) y Fannie ~US$2,8 (16,5/5,86), pero FMCC (US$3,91) cotiza casi igual que FNMA (US$4,15). El consenso de EPS del próximo año fiscal en TradingView da lo mismo: 4,21 contra 2,71. O el mercado valúa casi solo la opción (escenario a), o descuenta tratamientos distintos (p. ej. una fusión con relación de canje desfavorable, o que Freddie quede segunda en la cola). Si hay que elegir una común, Freddie ofrece más por dólar en (b) y (c). El riesgo binario es el mismo.
- [I] JPS: FMCKJ cotiza US$6,29 contra US$25 de par (~25%). Misma lógica que en Fannie.

## 4. Tesis públicas (ver research_FNMA.md §4)
- [H] Burry: "relisting nearly upon us" (2025); 3-4x / 6-7x si la LP se da por pagada (posteo "Washington goes to Fannie Mae and Freddie Mac"); en oct-2026 pasa a JPS y califica el fallo del Circuito de DC y los comentarios de Bessent de "good news" (20-oct-2026). Un artículo de Stocktwits titulado "From Freddie Mac to Zoetis: Burry's Five Buys" (fecha no verificada) mencionaba a Freddie Mac entre sus compras.
- [H] Ackman: dar por pagada la preferida senior, ejercer el warrant y relistar. Valúa Freddie a 13x la utilidad 2026E (Fannie a 16x). Se opone a la fusión.

## 5. Precio, acciones y riesgos
- [H] Precio: **US$3,91** (1-dic-2026). Rango de 52 semanas: US$2,70-11,80. Cierre del 20-oct-2026: US$3,38 (+7,6% ese día). (Yahoo; Stocktwits) Market cap de la común: ~US$2,5B. Con el warrant: ~US$12,6B.
- [H] Acciones comunes en circulación: 650.059.553 (6-oct-2026, portada del 10-Q). Emitidas: 725,9M (hay acciones en tesorería).
- Riesgos: los mismos que Fannie (conversión de la LP, discrecionalidad total del Tesoro y FHFA, la "North Star" de las tasas, el doble rol de Pulte, *Collins v. Yellen*). El fallo de US$812M es inmaterial por acción. Específicos de Freddie: posible fusión o absorción en una "Great American Mortgage Corp." con canje incierto; crédito (sensibilidad: -300 pb en el precio de las viviendas ⇒ +US$1,2B de previsión, según el 10-Q). [H/I]

## 6. Fuentes (consultadas el 1-dic-2026)
- 10-Q 3T-2026 (29-oct-2026): https://www.sec.gov/Archives/edgar/data/1026214/000102621426000063/fmcc-20260930.htm
- SEC XBRL NetIncomeLoss: https://data.sec.gov/api/xbrl/companyconcept/CIK0001026214/us-gaap/NetIncomeLoss.json
- Tesoro, nota 7 del FY2025: https://fiscal.treasury.gov/system/files/2026-04/2025-note-7-financial-statements.pdf
- Semafor, 20-oct-2026: https://www.semafor.com/article/10/20/2026/trump-administration-punts-on-releasing-fannie-freddie
- American Banker, 2027-28: https://www.americanbanker.com/news/bessent-puts-gse-exit-on-2027-2028-agenda-boosting-shares
- Inman, Freddie 3T-2026: https://www.inman.com/2026/10/29/freddie-macs-profit-jumps-17-even-as-loss-provisions-soar/
- Burry, Ackman y el fallo del Circuito de DC: ver las URL en research_FNMA.md §6. Stocktwits "Five Buys": https://stocktwits.com/news-articles/markets/equity/from-freddie-mac-to-zoetis-burry-s-five-buys-and-chip-short/cZofZdGRJ9z
- Precios: Yahoo Finance chart API (FMCC). FMCKJ y consenso: TradingView scanner, 1-dic-2026.
