# Versión 3: regla de escenarios para franquicias (persistencia en lugar de reversión a la media)

Fijado el 2026-12-03, **antes de calcular cualquier resultado con estas reglas**. Motivo: la prueba point-in-time de ASML
(src/asml_pit.py) mostró que el escenario mecánico con reversión a la media dijo "cara" en 17 de 17 fechas mientras ASML le
ganaba al SPY, y que con las ventas y márgenes realizados el mismo modelo habría dicho "barata". Pedido del usuario.

Riesgo reconocido: la regla nace de un solo caso elegido sabiendo que ganó. Por eso se prueba en un universo definido
mecánicamente (sin elegir nombres a mano) y ASML no forma parte (no está en el S&P 500).

## 1. Universo de franquicias (mecánico, point-in-time)
Cada fin de abril de 2010 a 2025 (backtest v1, mismas fechas), miembros del S&P 500 en esa fecha (universo_bt) valuados
con el modelo FCF que cumplen, con datos de la SEC presentados hasta la fecha (data/pit):
- **ROIC mediano >= 20% y ROIC >= 12% en al menos 80% de los años** (la condición de CAP 15 de la v2), con mínimo de 6
  ejercicios y hasta 10. ROIC = EBIT x (1 - tasa) / (activo - caja - inversiones CP - (pasivo corriente - deuda CP)),
  tasa = tasa efectiva de 5 años de la compañía (o la mediana del sector).
- EBIT y ventas positivos en el último ejercicio; precio y acciones disponibles.

## 2. Motor común (igual para las dos reglas)
- Valor por acción con Co.op_value, residual de Rappaport al final del CAP y ajuste de intangibles de la v2 (k_I+D y
  30% del SG&A del último ejercicio).
- **CAP:** 15 años; 20 años si ROIC mediano >= 30% y >= 15% en al menos 90% de los años (en esta prueba la condición
  cuantitativa reemplaza a la "ventaja documentada", que no se puede marcar point-in-time sin mirar el futuro).
- **WACC:** Rf (DGS10 del mes) + beta x 5%, beta acotada 0,8-1,8. Con CAP 20 se usa la beta de la industria (mediana de
  las betas de 60 meses de los miembros del mismo sector GICS en la fecha); si no, la propia. Deuda y caja del último
  balance; tasa e inversión incremental de la compañía (fundamentals.metricas_compania) o la mediana del sector.
- Un solo escenario (base). Margen = margen EBIT del último ejercicio, constante, en las dos reglas.

## 3. Las dos reglas que se comparan
- **R0, reversión (la actual):** crecimiento año 1 = crecimiento de ventas del último ejercicio (acotado -10% a 60%),
  desaceleración lineal hasta el base rate (g_term del screen) en el año 10; del año 11 al CAP, el crecimiento del año 10.
- **R1, persistencia (v3):** crecimiento = CAGR de ventas de los últimos 10 ejercicios (mínimo 6), acotado 0% a 25%,
  **constante en los años 1 a 5**, desaceleración lineal hasta el base rate en el año 10; del año 11 al CAP, el
  crecimiento del año 10.

## 4. Carteras y criterio
- Cada fin de abril, dentro del universo de franquicias, se ordena por brecha (valor / precio - 1) con cada regla y se arma
  el **tercio superior** con pesos iguales, mantenido 12 meses (backtest.cartera: retornos totales, 20 pb por lado).
- Referencias: universo de franquicias con pesos iguales, SPY y RSP; y el tercio superior de R0.
- **Se adopta la v3 si se cumplen las tres:**
  1. El tercio superior de R1 le gana al universo de franquicias (pesos iguales) en al menos 60% de los años completos y
     en CAGR del período completo.
  2. El tercio superior de R1 tiene mayor CAGR que el tercio superior de R0.
  3. Alfa del tercio superior de R1 menos el universo de franquicias, contra Fama-French 5 + momentum (Newey-West),
     positivo con t >= 1,5 (la regla no es solo momentum o crecimiento).
- Se informa además: años en que R1 le gana al SPY, cantidad de franquicias por fecha, mediana de brecha con cada regla
  (si R1 declara barato a casi todo, es una inclinación a calidad y no selección) y la tasa de acierto a 3 años
  (franquicias con brecha >= 0 que después le ganaron al SPY).
- Si no se cumple, la v3 no se adopta y se informa igual. Las reglas no se modifican después de ver resultados.
