# Estrategia "calidad + upside": seguimiento hacia adelante

Fijado el 2026-12-03, **antes de armar la cartera**. Origen: hallazgo exploratorio del backtest v3 (resultados/v3_backtest.html):
dentro de las franquicias del S&P 500, el tercio de mayor brecha con la regla actual rindió 17,2% anual contra 14,0% del
universo y 13,1% del SPY (2015-2026), con alfa de 3,4% (t 2,74). Como salió de datos ya vistos, se valida solo hacia adelante.

## 1. Reglas (idénticas al backtest, sin cambios)
- **Universo:** miembros actuales del S&P 500 (lista del screen, data/screen_sp500.csv) valuados con el modelo FCF.
- **Calidad:** ROIC mediano >= 20% y ROIC >= 12% en al menos 80% de los años (últimos 10 ejercicios, mínimo 6), con datos de
  la SEC presentados hasta la fecha (data/pit). EBIT y ventas positivos en el último ejercicio.
- **Valuación (src/v3_backtest.fecha, regla R0):** crecimiento año 1 = crecimiento de ventas del último ejercicio,
  desaceleración al base rate en el año 10; margen del último ejercicio; CAP 15 (20 si ROIC mediano >= 30% y >= 15% en 90% de
  los años, con beta de la industria); intangibles en el residual (v2); WACC con Rf del día y ERP 5%. Se excluyen las marcadas
  "[revisar]".
- **Cartera:** tercio de mayor brecha (valor / precio - 1), pesos iguales. Sin límites por sector ni ajustes manuales.
- **Precios de entrada:** cierre del 2026-12-03 (TradingView). Betas y splits con precios mensuales hasta 2026-11.
- **Rebalanceo:** anual, primera semana de diciembre (2027, 2028), con las mismas reglas y datos de ese momento. Entre
  rebalanceos no se toca la cartera (fusiones o salidas del índice: el efectivo queda en caja hasta el rebalanceo).
- **Costos:** 20 pb por lado sobre el volumen operado.

## 2. Medición
- Retorno total (precios ajustados por dividendos de Yahoo) desde el cierre del 2026-12-03.
- Referencias: SPY, RSP y el universo de calidad completo con pesos iguales (mide si la brecha agrega algo a la calidad).
- Reporte en cada revisión (src/calidad_seguimiento.py) y evaluación formal a los 3 años (diciembre de 2029).

## 3. Criterio de éxito a 3 años (fijado ahora)
1. Retorno acumulado neto de costos mayor que el del SPY **y** que el del RSP.
2. Retorno acumulado mayor que el del universo de calidad con pesos iguales.
Si cumple las dos, la estrategia pasa a ser la base sistemática del dashboard. Si no, se informa igual. Tres años son poca
muestra: el resultado se lee junto con el backtest, no solo.

## 4. Qué no se hace
- No se cambian las reglas después de ver retornos. Cualquier cambio se anota acá con fecha y motivo y abre un seguimiento nuevo.
- Las fichas con el método completo (escenarios investigados) siguen aparte; esta cartera es la versión sistemática.
