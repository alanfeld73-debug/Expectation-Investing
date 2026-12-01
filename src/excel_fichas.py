"""Excel del piloto: una hoja por compañía con la proyección a 10 años en fórmulas (escenarios editables) y un resumen.

build(fichas, resultados, rf, path): fichas = lista de ficha.Ficha; resultados = salida de ficha.calcular.
Montos en USD millones. Celdas azules con fondo amarillo = supuestos editables.
"""
from openpyxl import Workbook
from openpyxl.comments import Comment
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter as L

from exportar_excel import BLUE, BOLD, COLORS, FONT, THIN, YELLOW, _style_header

F = Font(name=FONT)
GREEN = Font(name=FONT, color="008000")
MM = 1e6
COLS_ESC = ["B", "C", "D"]          # columnas de los 3 escenarios en la tabla de supuestos
ANIOS = [L(c) for c in range(3, 13)]  # C..L = años 1..10


def _celda(ws, ref, valor, fmt=None, font=F, fill=None, comment=None):
    c = ws[ref]
    c.value = valor
    c.font = font
    if fmt:
        c.number_format = fmt
    if fill:
        c.fill = fill
    if comment:
        c.comment = Comment(comment, "piloto")
    return c


def _input(ws, ref, valor, fmt, comment=None):
    return _celda(ws, ref, valor, fmt, BLUE, YELLOW, comment)


def hoja_fcf(wb, f, r, rf):
    ws = wb.create_sheet(f.ticker)
    ws["A1"] = f"{f.nombre} ({f.ticker}) — escenarios editables"
    ws["A1"].font = Font(name=FONT, bold=True, size=13)
    ws["A2"] = f"Datos al {f.fecha_datos}. USD millones salvo precio y por acción. Celdas amarillas = supuestos editables."
    ws["A2"].font = Font(name=FONT, italic=True, color="595959")
    filas = [
        (4, "Precio (USD)", f.precio, "#,##0.00", "TradingView"),
        (5, "Acciones (millones)", f.acciones / MM, "#,##0.0", "Market cap / precio (TradingView)"),
        (6, "Ventas TTM", f.ventas / MM, "#,##0", "TradingView, conciliado con la SEC"),
        (7, "EBIT TTM GAAP", f.ebit / MM, "#,##0", "TradingView"),
        (8, "Ajustes de normalización", sum(a for a, _ in f.ajustes) / MM, "#,##0",
         "\n".join(f"{a / MM:+,.0f}: {m}" for a, m in f.ajustes) or "Sin ajustes"),
        (11, "Tasa impositiva", f.tasa, "0.0%", "Tasa efectiva histórica (SEC) o juicio"),
        (12, "Tasa de inversión base", f.inv, "0%", "Inversión incremental / Δ ventas"),
        (13, "Deuda", f.deuda / MM, "#,##0", "TradingView, último trimestre"),
        (14, "Caja e inversiones CP", f.caja / MM, "#,##0", "TradingView, último trimestre"),
        (15, "Rf (UST 10 años)", rf, "0.00%", "FRED DGS10"),
        (16, "Beta 5 años", f.beta, "0.00", "TradingView"),
        (18, "Prima de riesgo de mercado", E_ERP, "0.0%", "Convención del modelo"),
        (24, "Spread de la deuda sobre Rf", f.spread, "0.00%", "1,25% por defecto; mayor para deuda de grado especulativo"),
        (25, "Prima de riesgo país", f.crp, "0.00%", "Convención del WACC: se suma a Ke y a Kd"),
    ]
    for row, lab, val, fmt, com in filas:
        _celda(ws, f"A{row}", lab)
        _input(ws, f"B{row}", val, fmt, com)
    calc = [(9, "EBIT normalizado", "=B7+B8", "#,##0"), (10, "Margen EBIT normalizado", "=B9/B6", "0.0%"),
            (17, "Beta usada (acotada 0,8-1,8)", "=MIN(MAX(B16,0.8),1.8)", "0.00"),
            (19, "Costo del equity (Ke)", "=B15+B17*B18+B25", "0.0%"), (20, "Market cap", "=B4*B5", "#,##0"),
            (21, "Costo de deuda después de impuestos", "=(B15+B24+B25)*(1-B11)", "0.0%"),
            (22, "Peso de la deuda", "=B13/(B13+B20)", "0.0%"), (23, "WACC", "=(1-B22)*B19+B22*B21", "0.0%")]
    for row, lab, fml, fmt in calc:
        _celda(ws, f"A{row}", lab)
        _celda(ws, f"B{row}", fml, fmt)
    ws["A23"].font = ws["B23"].font = BOLD
    # Supuestos por escenario
    ws["A26"] = "Supuestos"
    for j, e in enumerate(r["escenarios"]):
        ws[f"{COLS_ESC[j]}26"] = e["nombre"]
    _style_header(ws, 26, 4)
    params = [(27, "Probabilidad", "prob", "0%"), (28, "Crecimiento de ventas año 1", "g1", "0.0%"),
              (29, "Crecimiento de ventas año 10", "g10", "0.0%"), (30, "Margen EBIT objetivo", "margen", "0.0%"),
              (31, "Años hasta el margen objetivo", "anios_margen", "0"), (32, "Tasa de inversión", "inv", "0%")]
    for row, lab, k, fmt in params:
        _celda(ws, f"A{row}", lab)
        for j, e in enumerate(r["escenarios"]):
            v = e[k] if e[k] is not None else (r["m0"] if k == "margen" else None)
            _input(ws, f"{COLS_ESC[j]}{row}", v, fmt)
    _celda(ws, "A34", "Tasa impositiva del escenario")
    for j, e in enumerate(r["escenarios"]):
        _input(ws, f"{COLS_ESC[j]}34", e.get("tasa") if e.get("tasa") is not None else f.tasa, "0.0%")
    _celda(ws, "A33", "Suma de probabilidades")
    _celda(ws, "B33", "=SUM(B27:D27)", "0%")
    ws.conditional_formatting.add("B33", FormulaRule(formula=["ROUND(B33,6)<>1"], fill=PatternFill("solid", fgColor="FFC7CE")))
    # Proyección por escenario
    filas_val = []
    for j, e in enumerate(r["escenarios"]):
        b = 36 + j * 12
        p = COLS_ESC[j]
        ws[f"A{b}"] = f"Proyección · {e['nombre']}"
        ws[f"B{b}"] = "Año 0"
        for t, col in enumerate(ANIOS, 1):
            ws[f"{col}{b}"] = t
        _style_header(ws, b, 12)
        labs = ["Crecimiento de ventas", "Ventas", "Margen EBIT", "NOPAT", "Inversión incremental", "Flujo libre (FCF)",
                "Factor de descuento", "Valor presente del FCF"]
        for k, lab in enumerate(labs, 1):
            _celda(ws, f"A{b + k}", lab)
        _celda(ws, f"B{b + 2}", "=$B$6", "#,##0")
        for t, col in enumerate(ANIOS, 1):
            prev = L(1 + t)  # columna del año anterior (B para t=1)
            tt = f"{col}${b}"
            if e.get("trayectoria"):   # crecimiento explícito por año (editable)
                _input(ws, f"{col}{b + 1}", e["trayectoria"][t - 1], "0.0%")
            else:
                _celda(ws, f"{col}{b + 1}", f"={p}$28+({p}$29-{p}$28)*({tt}-1)/9", "0.0%")
            _celda(ws, f"{col}{b + 2}", f"={prev}{b + 2}*(1+{col}{b + 1})", "#,##0")
            _celda(ws, f"{col}{b + 3}", f"=$B$10+({p}$30-$B$10)*MIN({tt}/{p}$31,1)", "0.0%")
            _celda(ws, f"{col}{b + 4}", f"={col}{b + 2}*{col}{b + 3}*(1-{p}$34)", "#,##0")
            _celda(ws, f"{col}{b + 5}", f"={p}$32*({col}{b + 2}-{prev}{b + 2})", "#,##0")
            _celda(ws, f"{col}{b + 6}", f"={col}{b + 4}-{col}{b + 5}", "#,##0")
            _celda(ws, f"{col}{b + 7}", f"=1/(1+$B$23)^{tt}", "0.000")
            _celda(ws, f"{col}{b + 8}", f"={col}{b + 6}*{col}{b + 7}", "#,##0")
        _celda(ws, f"A{b + 9}", "Valor operativo (VP + residual NOPAT₁₀ / WACC)")
        _celda(ws, f"B{b + 9}", f"=SUM(C{b + 8}:L{b + 8})+L{b + 4}/$B$23*L{b + 7}", "#,##0")
        _celda(ws, f"A{b + 10}", "Valor por acción (USD)", font=BOLD)
        if e.get("valor_fijo") is not None:   # valor dado (oferta de compra): editable
            _input(ws, f"B{b + 10}", e["valor_fijo"], "#,##0.00", "Valor fijo del escenario (no sale del DCF)")
        else:
            extra = f"+({e.get('extra', 0)})" if e.get("extra") else ""
            _celda(ws, f"B{b + 10}", f"=(B{b + 9}-$B$13+$B$14)/$B$5{extra}", "#,##0.00", font=BOLD)
        filas_val.append(f"B{b + 10}")
    resumen_hoja(ws, r, filas_val, 72)
    ws.column_dimensions["A"].width = 44
    for c in range(2, 13):
        ws.column_dimensions[L(c)].width = 12
    return ws


def hoja_equity(wb, f, r, rf):
    ws = wb.create_sheet(f.ticker)
    ws["A1"] = f"{f.nombre} ({f.ticker}) — escenarios editables (modelo de equity)"
    ws["A1"].font = Font(name=FONT, bold=True, size=13)
    ws["A2"] = (f"Datos al {f.fecha_datos}. USD millones salvo precio y por acción. Flujo al accionista = utilidad x "
                f"(1 − crecimiento / ROE incremental). Celdas amarillas = supuestos editables.")
    ws["A2"].font = Font(name=FONT, italic=True, color="595959")
    filas = [(4, "Precio (USD)", f.precio, "#,##0.00", "TradingView"),
             (5, "Acciones (millones)", f.acciones / MM, "#,##0.0", "Market cap / precio"),
             (6, "Utilidad neta TTM", f.utilidad / MM, "#,##0", "TradingView / SEC"),
             (7, "Ajustes de normalización", sum(a for a, _ in f.ajustes) / MM, "#,##0",
              "\n".join(f"{a / MM:+,.0f}: {m}" for a, m in f.ajustes) or "Sin ajustes"),
             (9, "Rf (UST 10 años)", rf, "0.00%", "FRED DGS10"), (10, "Beta 5 años", f.beta, "0.00", "TradingView"),
             (12, "Prima de riesgo de mercado", E_ERP, "0.0%", "Convención del modelo"),
             (14, "Prima de riesgo país", f.crp, "0.00%", "Convención del WACC")]
    for row, lab, val, fmt, com in filas:
        _celda(ws, f"A{row}", lab)
        _input(ws, f"B{row}", val, fmt, com)
    for row, lab, fml, fmt in [(8, "Utilidad normalizada", "=B6+B7", "#,##0"),
                               (11, "Beta usada (acotada 0,8-1,8)", "=MIN(MAX(B10,0.8),1.8)", "0.00"),
                               (13, "Costo del equity (Ke)", "=B9+B11*B12+B14", "0.0%")]:
        _celda(ws, f"A{row}", lab)
        _celda(ws, f"B{row}", fml, fmt)
    ws["A13"].font = ws["B13"].font = BOLD
    ws["A26"] = "Supuestos"
    for j, e in enumerate(r["escenarios"]):
        ws[f"{COLS_ESC[j]}26"] = e["nombre"]
    _style_header(ws, 26, 4)
    for row, lab, k, fmt in [(27, "Probabilidad", "prob", "0%"), (28, "Crecimiento de utilidad año 1", "g1", "0.0%"),
                             (29, "Crecimiento de utilidad año 10", "g10", "0.0%"), (30, "ROE incremental", "roe", "0.0%")]:
        _celda(ws, f"A{row}", lab)
        for j, e in enumerate(r["escenarios"]):
            _input(ws, f"{COLS_ESC[j]}{row}", e[k], fmt)
    _celda(ws, "A33", "Suma de probabilidades")
    _celda(ws, "B33", "=SUM(B27:D27)", "0%")
    filas_val = []
    for j, e in enumerate(r["escenarios"]):
        b = 36 + j * 12
        p = COLS_ESC[j]
        ws[f"A{b}"] = f"Proyección · {e['nombre']}"
        ws[f"B{b}"] = "Año 0"
        for t, col in enumerate(ANIOS, 1):
            ws[f"{col}{b}"] = t
        _style_header(ws, b, 12)
        for k, lab in enumerate(["Crecimiento de utilidad", "Utilidad neta", "Retención (crecimiento / ROE)",
                                 "Flujo al accionista", "Factor de descuento", "Valor presente"], 1):
            _celda(ws, f"A{b + k}", lab)
        _celda(ws, f"B{b + 2}", "=$B$8", "#,##0")
        for t, col in enumerate(ANIOS, 1):
            prev = L(1 + t)
            tt = f"{col}${b}"
            _celda(ws, f"{col}{b + 1}", f"={p}$28+({p}$29-{p}$28)*({tt}-1)/9", "0.0%")
            _celda(ws, f"{col}{b + 2}", f"={prev}{b + 2}*(1+{col}{b + 1})", "#,##0")
            _celda(ws, f"{col}{b + 3}", f"={col}{b + 1}/{p}$30", "0%")
            _celda(ws, f"{col}{b + 4}", f"={col}{b + 2}*(1-{col}{b + 3})", "#,##0")
            _celda(ws, f"{col}{b + 5}", f"=1/(1+$B$13)^{tt}", "0.000")
            _celda(ws, f"{col}{b + 6}", f"={col}{b + 4}*{col}{b + 5}", "#,##0")
        _celda(ws, f"A{b + 9}", "Valor del equity (VP + residual utilidad₁₀ / Ke)")
        _celda(ws, f"B{b + 9}", f"=SUM(C{b + 6}:L{b + 6})+L{b + 2}/$B$13*L{b + 5}", "#,##0")
        _celda(ws, f"A{b + 10}", "Valor por acción (USD)", font=BOLD)
        if e.get("valor_fijo") is not None:
            _input(ws, f"B{b + 10}", e["valor_fijo"], "#,##0.00", "Valor fijo del escenario (no sale del DCF)")
        else:
            extra = f"+({e.get('extra', 0)})" if e.get("extra") else ""
            _celda(ws, f"B{b + 10}", f"=B{b + 9}/$B$5{extra}", "#,##0.00", font=BOLD)
        filas_val.append(f"B{b + 10}")
    resumen_hoja(ws, r, filas_val, 72)
    ws.column_dimensions["A"].width = 44
    for c in range(2, 13):
        ws.column_dimensions[L(c)].width = 12
    return ws


def resumen_hoja(ws, r, filas_val, b):
    ws[f"A{b}"] = "Resultado"
    for j, e in enumerate(r["escenarios"]):
        ws[f"{COLS_ESC[j]}{b}"] = e["nombre"]
    _style_header(ws, b, 4)
    _celda(ws, f"A{b + 1}", "Valor por acción (USD)")
    _celda(ws, f"A{b + 2}", "Upside vs precio")
    for j, ref in enumerate(filas_val):
        c = COLS_ESC[j]
        _celda(ws, f"{c}{b + 1}", f"={ref}", "#,##0.00")
        _celda(ws, f"{c}{b + 2}", f"={c}{b + 1}/$B$4-1", "0%")
    _celda(ws, f"A{b + 4}", "Valor esperado (USD)", font=BOLD)
    _celda(ws, f"B{b + 4}", f"=SUMPRODUCT(B27:D27,B{b + 1}:D{b + 1})", "#,##0.00", font=BOLD)
    _celda(ws, f"A{b + 5}", "Upside esperado")
    _celda(ws, f"B{b + 5}", f"=B{b + 4}/B4-1", "0%")
    _celda(ws, f"A{b + 6}", "Margen de seguridad exigido")
    _input(ws, f"B{b + 6}", 0.20, "0%", "Convención del método")
    _celda(ws, f"A{b + 7}", "Precio de entrada (USD)")
    _celda(ws, f"B{b + 7}", f"=B{b + 4}/(1+B{b + 6})", "#,##0.00")
    _celda(ws, f"A{b + 8}", "Veredicto", font=BOLD)
    _celda(ws, f"B{b + 8}", f'=IF(B{b + 5}>=B{b + 6},"COMPRA","SEGUIMIENTO")', font=BOLD)
    for txt in ("COMPRA", "SEGUIMIENTO"):
        fill, font = COLORS["WATCHLIST" if txt == "SEGUIMIENTO" else txt]
        ws.conditional_formatting.add(f"B{b + 8}", FormulaRule(formula=[f'B{b + 8}="{txt}"'],
                                      fill=PatternFill("solid", fgColor=fill), font=Font(name=FONT, bold=True, color=font)))
    ws.freeze_panes = "B4"
    return b + 4  # fila del valor esperado


def hoja_resumen(wb, fichas, resultados):
    ws = wb.active
    ws.title = "Resumen"
    ws["A1"] = "Piloto Expectations Investing — 5 compañías sorteadas del quintil 1"
    ws["A1"].font = Font(name=FONT, bold=True, size=13)
    ws["A2"] = "Valores vinculados a cada hoja: si cambiás un supuesto allá, se actualiza acá."
    ws["A2"].font = Font(name=FONT, italic=True, color="595959")
    hdr = ["Ticker", "Compañía", "Modelo", "Precio", "Valor esperado", "Upside esperado", "Precio de entrada", "Veredicto"]
    for j, h in enumerate(hdr, 1):
        ws.cell(row=4, column=j, value=h)
    _style_header(ws, 4, len(hdr))
    for i, f in enumerate(fichas, 5):
        s = f"'{f.ticker}'"
        vals = [f.ticker, f.nombre, f.modelo, f"={s}!B4", f"={s}!B76", f"={s}!B77", f"={s}!B79", f"={s}!B80"]
        fmts = [None, None, None, "#,##0.00", "#,##0.00", "0%", "#,##0.00", None]
        for j, (v, fmt) in enumerate(zip(vals, fmts), 1):
            c = ws.cell(row=i, column=j, value=v)
            c.font = GREEN if isinstance(v, str) and v.startswith("=") else F
            c.border = THIN
            if fmt:
                c.number_format = fmt
    last = 4 + len(fichas)
    for txt in ("COMPRA", "SEGUIMIENTO"):
        fill, font = COLORS["WATCHLIST" if txt == "SEGUIMIENTO" else txt]
        ws.conditional_formatting.add(f"H5:H{last}", FormulaRule(formula=[f'H5="{txt}"'],
                                      fill=PatternFill("solid", fgColor=fill), font=Font(name=FONT, bold=True, color=font)))
    for j, w in enumerate([9, 28, 9, 11, 14, 14, 15, 15], 1):
        ws.column_dimensions[L(j)].width = w


E_ERP = 0.05


def build(fichas, resultados, rf, path):
    wb = Workbook()
    hoja_resumen(wb, fichas, resultados)
    for f, r in zip(fichas, resultados):
        (hoja_equity if f.modelo == "EQUITY" else hoja_fcf)(wb, f, r, rf)
    wb.save(path)
    return path
