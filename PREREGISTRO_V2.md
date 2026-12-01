# Versión 2 del modelo: período de ventaja competitiva e intangibles

Fijado el 2026-12-01, **antes de calcular cualquier valor con estas reglas**. Aprobado por el usuario como cambio de
convenciones (horizonte de 10 años fijo y residual sobre NOPAT GAAP). La versión 1 se conserva para comparar.

## 1. Período de ventaja competitiva (CAP) por regla
El horizonte de proyección deja de ser 10 años fijos: es el tiempo durante el que la compañía puede ganar más que su
costo de capital (Expectations Investing, cap. sobre el período de pronóstico implícito).

- **ROIC** = EBIT x (1 - tasa) / capital empleado, con capital empleado = activo total - caja - inversiones de corto plazo
  - (pasivo corriente - deuda de corto plazo). Datos anuales de la SEC, últimos 10 ejercicios (mínimo 6).
- **CAP de la regla:**
  | CAP | Condición |
  |---|---|
  | 10 años | Por defecto (también si no hay datos suficientes en la SEC) |
  | 15 años | ROIC mediano ≥ 20% y ROIC ≥ 12% en al menos 80% de los años |
  | 20 años | ROIC mediano ≥ 30%, ROIC ≥ 15% en al menos 90% de los años y ventaja documentada (efecto de red o costos de cambio) |
  | 25 años | Lo anterior con ROIC mediano ≥ 50% y efecto de red documentado |
- **Ventaja documentada:** la marca el analista en la ficha, con el motivo escrito (no se infiere del precio).
- **Por escenario:** bajista = 10 años siempre; base = CAP de la regla; alcista = CAP de la regla + 5 (máximo 25).
- Después del año 10 el crecimiento queda en el del año 10 y el margen en el objetivo; el residual de Rappaport
  (sin crecimiento) se aplica al final del CAP.
- En el modelo EQUITY se aplica igual (horizonte de la utilidad).

## 2. Intangibles capitalizados en el residual
La I+D y parte del SG&A son inversión que la contabilidad registra como gasto. En los años proyectados el flujo de caja
no cambia, pero el residual NOPAT/WACC trata como costo permanente la inversión en intangibles para crecer; sin
crecimiento, ese gasto bajaría a su nivel de mantenimiento (la amortización).

- **Intensidad:** k_I+D = I+D / ventas y k_SGA = 0,30 x SG&A / ventas (último ejercicio, SEC; 30% del SG&A como
  inversión, criterio de Peters y Taylor citado en la edición 2021 del libro).
- **Vida útil:** I+D 5 años; SG&A 3 años.
- **Ajuste al residual (modelo FCF):** NOPAT del residual = NOPAT_N + (1 - tasa) x ventas_N x
  [k_I+D x (1 - f(g_N, 5)) + k_SGA x (1 - f(g_N, 3))], con f(g, L) = (1/L) x Σ_{j=1..L} (1+g)^-j = amortización /
  inversión del año N si venía creciendo a g_N.
- Sin datos de I+D o SG&A en la SEC (emisores extranjeros), k = 0 salvo que la investigación documente el dato.
- No se aplica al modelo EQUITY (bancos, aseguradoras, generadoras).

## 3. Qué se reporta
- Valor v1 y v2 por compañía y por escenario, CAP usado, ROIC mediano, intensidad de intangibles.
- **MIFP** (años de ventaja que exige el precio con la trayectoria base) contra el CAP del análisis.

## 4. Riesgo reconocido
Estas reglas favorecen a compañías de ROIC alto. Para no fabricar la respuesta, no se modifican después de ver los
valores. Si se quiere validar la v2 con datos, corresponde un backtest con las mismas reglas point-in-time y el mismo
criterio de PREREGISTRO.md, informado como prueba nueva.

## Aclaraciones de datos (2026-12-01, antes de publicar valores)
- SG&A informado en partes (ventas y marketing + generales y administrativos, o marketing + G&A): se suman; es la misma
  partida. Afecta a BKNG, V, UBER, MELI y emisores IFRS (gastos de distribución + administrativos).
- Series de la SEC: se unen los tags por año (antes un cambio de tag cortaba la serie, p.ej. Visa en 2020).
- Si el último ejercicio disponible en la SEC tiene más de 2 años, la intensidad de intangibles queda en 0 (NBIS
  reporta datos de 2023 de la época de Yandex).
