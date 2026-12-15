# Sistema de selección de acciones — Expectations Investing

## Objetivo
Seleccionar acciones que le ganen al SPY en horizontes de 3 a 5 años con el método de Expectations
Investing (Rappaport & Mauboussin). Destino final: dashboard confiable para decisiones (posible módulo de Alyc.IA).

## Método
1. Leer expectativas: DCF inverso (crecimiento, margen y duración de ventaja que descuenta el precio).
2. Oportunidades de revisión: turbina de value triggers (ventas, costos, inversión) + análisis competitivo.
3. Comprar/vender: escenarios con probabilidades, valor esperado vs. precio, margen de seguridad 20%.
4. Cartera y monitoreo: pesos vs. SPY, reglas de salida, alertas.

## Convenciones del modelo (no cambiar sin preguntar)
- NOPAT = EBIT GAAP x (1 - tasa). La SBC es gasto (no se suma).
- FCF = NOPAT - inversión incremental, con inversión = tasa x ΔVentas.
- Residual de Rappaport: NOPAT_N / WACC, sin crecimiento después del horizonte (v1: 10 años; v2: CAP por regla de ROIC,
  con intangibles a nivel de mantenimiento en el residual; ver PREREGISTRO_V2.md).
- WACC: Rf (UST 10 años) + beta 5 años (acotada 0,8-1,8) x ERP 5% + prima riesgo país. En compañías con ventaja
  documentada (CAP >= 20) se usa la beta mediana de la industria (pares, 60 meses vs SPY; `src/betas.py`).
- Modelos: FCF (estándar), RAMP (margen converge a objetivo), EQUITY (bancos y generadores sobre
  utilidad o FCF ajustado de guía, ROE incremental).
- Base rates: CAGR de ventas a 10 años (SEC frames), por tamaño y crecimiento previo.
- `tests/test_modelo.py` verifica estas convenciones: correrlo (`python -m pytest -q tests`) después de cada cambio.

## Archivos
- `src/expectations_screen.py`: paso 1 (screen). Supuestos por compañía en el diccionario `A`.
- `src/baserates.py`: distribución de crecimiento histórico (visión externa).
- `src/escenarios.py`: pasos 2-3 (turbina, escenarios, regla de compra).
- `src/reverse_dcf.py`: análisis individual con grilla de sensibilidad.
- `src/sec.py`: SEC (mapa ticker->CIK, companyfacts, ventas anuales, CAGR) con caché.
- `src/rates.py`: Rf desde FRED DGS10 con fecha y caché.
- `src/exportar_excel.py`: Excel con colores por recomendación en resultados/ (screen + escenarios + criterios).
- `src/pit.py`: base point-in-time de la SEC (data/pit/facts.parquet), con fecha de presentación.
- `src/fundamentals.py`: series anuales con `as_of` (sin look-ahead), tasas impositiva y de inversión por compañía.
- `src/defaults_sector.py`: defaults por sector GICS (medianas).
- `src/screen_sp500.py` / `src/exportar_sp500.py`: corrida cruda del S&P 500 y su Excel.
- `src/exportar_html.py`: página HTML de la corrida del S&P 500 (tabla filtrable, quintiles, sectores).
- `src/sesgo.py`: rankings (principal, 4%, P(base rate), sector, doble orden por múltiplo) y diagnóstico de sesgo value.
- `src/factores.py`: regresión Fama-French 5 + momentum (Newey-West) para el backtest.
- `PREREGISTRO.md`: diseño y criterio del backtest fijados antes de ver resultados. No cambiar sin anotar.
- `src/universo_bt.py`: miembros históricos del S&P 500 por fecha de rebalanceo (renombres, sector GICS/SIC).
- `src/precios.py`: precios mensuales de Yahoo (close, adjclose, factor de split).
- `src/historico.py`: brecha point-in-time en cada rebalanceo con el mismo modelo del screen.
- `src/backtest.py` / `src/reporte_backtest.py`: carteras, criterio pre-registrado y página de resultados.
- `src/concentracion.py`: exploratorio, top N de brecha contra carteras al azar del Q1.
- `src/sorteo.py`: sorteo reproducible de candidatos del Q1 (una por sector, semilla registrada).
- `src/ficha.py` / `src/fichas_piloto.py` / `src/piloto.py`: fichas del método completo (normalización, escenarios,
  turbina, veredicto); `src/excel_fichas.py` arma el Excel editable. Salida en resultados/piloto/.
- `src/q1_sistematico.py` / `src/fichas_q1.py` / `src/q1_final.py`: quintil 1 con reglas fijas, verificación con investigación y lista final (resultados/q1/).
- `src/fichas_watchlist.py` / `src/watchlist.py`: la watchlist del usuario (21) con el método completo (resultados/watchlist/).
- `PREREGISTRO_V2.md`: reglas de la versión 2 (CAP por ROIC e intangibles en el residual), fijadas antes de calcular.
- `src/v2_datos.py` / `src/v2_calculo.py` / `src/v2_pagina.py` / `src/excel_v2.py`: versión 2 para las 29 compañías (resultados/v2/).
- `src/burry.py` / `src/fichas_burry.py` / `src/burry_final.py`: portafolio de Burry con la versión 2 (resultados/burry/).
- `src/individual.py`: armador de fichas individuales v2 (página, Excel, JSON en resultados/<ticker>/); `src/cohr.py`, `src/asml.py`, `src/chwy.py`, `src/dcbo.py`, `src/asan.py`, `src/strl.py`, `src/googl.py`, `src/dell.py` lo usan.
- `src/asml_pit.py` / `src/asml_pit_perfecto.py`: prueba point-in-time de ASML (¿el método castiga a los monopolios?).
- `PREREGISTRO_V3.md` / `src/v3_backtest.py` / `src/v3_reporte.py`: prueba de la regla de persistencia en franquicias (NO aprobada; resultados/v3_backtest.html).
- `PREREGISTRO_CALIDAD.md` / `src/calidad.py` / `src/calidad_seguimiento.py` / `src/calidad_pagina.py`: estrategia calidad + upside
  seguida hacia adelante desde el 2026-12-03 (resultados/calidad/). Actualizar: calidad_seguimiento.py y calidad_pagina.py.
  `src/calidad_backtest.py` / `src/calidad_backtest_pagina.py` (plantilla en src/plantillas/): backtest 2011-2026 y su página.
  `src/calidad_composicion.py`: composición vs SPY, métricas, tracking error y Sharpe (composicion.json, sección de calidad.html).
  `src/calidad_umbral.py`: exploratorio, umbral de brecha >= 20% y rebalanceo bienal (umbral.json).
  `src/calidad_sobrepeso.py`: exploratorio, sobrepeso a brecha >= 20% dentro del tercio (sobrepeso.json).
- `src/canada_screen.py` / `src/canada_pagina.py`: screen de small y micro caps canadienses (aprox. TSX SmallCap y Venture; resultados/canada/).
  `src/canada_fichas.py`: fichas v2 de BRM, CTZ, TCW, CTEK y GG (resultados/<ticker>/ y resultados/canada/fichas.html).
- `src/opticas.py`: fichas v2 de CRDO, CIEN, AAOI, VIAV, VISN, LITE, COHR y MU (resultados/<ticker>/ y resultados/opticas/fichas.html).
- `src/cadena_ia.py`: cadena de valor de la IA (lámina de CEDEARs, 10 eslabones): brecha del screen normalizada o de la ficha v2 (resultados/cadena_ia/).
- `src/implicito_ia.py`: DCF inverso (qué descuenta el precio) de la cadena de IA de la lámina de Equity Taste (data/implicito_ia.csv).
- `src/opciones_reales.py`: opciones reales (Black-Scholes) sumadas a la ficha v2 sin tocarla; prueba con CTEK, LITE, GG, NBIS, MELI, UBER, NU y NVO (resultados/opciones_reales/).
- `src/betas.py`: beta de la industria (mediana de pares, 60 meses vs SPY, precios de Yahoo).
- `src/config.py`: User-Agent de la SEC (sobreescribible con la variable SEC_USER_AGENT).
- `SUPUESTOS.md`: registro de supuestos y cambios con fecha y motivo.

## Fuentes de datos
- SEC (data.sec.gov): fuente principal de fundamentals. www.sec.gov puede estar bloqueado: mantener mapa ticker->CIK propio.
- TradingView scanner (API no oficial): precios, consenso y TTM de no listados en EE.UU. Puede cambiar sin aviso; conciliar contra SEC.
- Cachear todo en `data/` (no versionado) para no repetir descargas.

## Problemas conocidos
- Generadores (CEG, VST, TLN): EBIT GAAP distorsionado por MTM de coberturas -> guía ajustada.
- Ítems no recurrentes y M&A distorsionan TTM y consenso -> overrides documentados.
- El residual castiga franquicias de ventaja larga (V, UBER): mirar MIFP.
- Escenarios mecánicos con reversión a la media subestiman monopolios que siguen creciendo (prueba ASML 2014-2026).
- Base rates con sesgo de supervivencia.
- Microcaps con datos de TradingView sin validar.

## Plan de trabajo
- Semana 1: corrida cruda del S&P 500 con defaults por sector + base point-in-time (SEC, desde 2012).
- Semana 2: normalización manual de 40-60 candidatos + backtest v1 (quintiles de brecha vs. SPY).
- Backtest v1 (2026-11-26): NO aprobado. Ver PREREGISTRO.md y resultados/backtest_v1.html.
- Backtest v3 (2026-12-03): NO aprobado (persistencia en franquicias). Exploratorio: la brecha actual elige bien dentro de franquicias.
- Calidad + upside: cartera armada el 2026-12-03, rebalanceo cada diciembre, evaluación en dic-2029 (PREREGISTRO_CALIDAD.md).
- Semana 3: resultados y decisión. Criterio definido ANTES de ver resultados: el quintil de mayor brecha
  le gana al SPY después de costos en la mayoría de los años y no se explica solo por value.

## Cómo trabajar
- Idioma: español.
- Commit en git al cerrar cada hito, con mensaje descriptivo.
- Todo supuesto nuevo queda registrado en SUPUESTOS.md con fecha y motivo.
- Antes de cambiar una convención del modelo, preguntar.
