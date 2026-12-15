"""Excel de la versión 2: proyección a 25 años en fórmulas, horizonte (CAP) editable por escenario e intangibles en el
residual (PREREGISTRO_V2.md). Una hoja por compañía y un resumen v1 vs v2.

build(fichas, resultados, rf, path): resultados = salida de ficha.calcular_v2 (con la clave "v2").
"""
from openpyxl import Workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Font, PatternFill
from openpyxl.utils import get_column_letter as L

from excel_fichas import BOLD, COLORS, FONT, THIN, _celda, _input, _style_header, E_ERP

F = Font(name=FONT)
GREEN = Font(name=FONT, color="008000")
MM = 1e6
T_MAX = 25
ESC = ["B", "C", "D", "E", "F"]   # hasta 5 escenarios
YRS = [L(c) for c in range(3, 3 + T_MAX)]          # C..AA = años 1..25
LAST = YRS[-1]


def _supuestos(ws, r, f, fila0, filas):
    ws[f"A{fila0}"] = "Supuestos"
    for j, e in enumerate(r["escenarios"]):
        ws[f"{ESC[j]}{fila0}"] = e["nombre"]
    _style_header(ws, fila0, 4)
    for k, (lab, getter, fmt) in enumerate(filas, 1):
        _celda(ws, f"A{fila0 + k}", lab)
        for j, e in enumerate(r["escenarios"]):
            _input(ws, f"{ESC[j]}{fila0 + k}", getter(j, e), fmt)
    return fila0 + len(filas)


def _resultado(ws, r, refs, b, precio_ref="B4", prob_row=None):
    ws[f"A{b}"] = "Resultado (versión 2)"
    for j, e in enumerate(r["escenarios"]):
        ws[f"{ESC[j]}{b}"] = e["nombre"]
    _style_header(ws, b, 4)
    _celda(ws, f"A{b + 1}", "Valor por acción (USD)")
    _celda(ws, f"A{b + 2}", "Upside vs precio")
    for j, ref in enumerate(refs):
        c = ESC[j]
        _celda(ws, f"{c}{b + 1}", f"={ref}", "#,##0.00")
        _celda(ws, f"{c}{b + 2}", f"={c}{b + 1}/${precio_ref[0]}${precio_ref[1:]}-1", "0%")
    _celda(ws, f"A{b + 4}", "Valor esperado (USD)", font=BOLD)
    u = ESC[len(r["escenarios"]) - 1]
    _celda(ws, f"B{b + 4}", f"=SUMPRODUCT(B{prob_row}:{u}{prob_row},B{b + 1}:{u}{b + 1})", "#,##0.00", font=BOLD)
    _celda(ws, f"A{b + 5}", "Upside esperado")
    _celda(ws, f"B{b + 5}", f"=B{b + 4}/{precio_ref}-1", "0%")
    _celda(ws, f"A{b + 6}", "Margen de seguridad exigido")
    _input(ws, f"B{b + 6}", 0.20, "0%")
    _celda(ws, f"A{b + 7}", "Precio de entrada (USD)")
    _celda(ws, f"B{b + 7}", f"=B{b + 4}/(1+B{b + 6})", "#,##0.00")
    _celda(ws, f"A{b + 8}", "Veredicto", font=BOLD)
    _celda(ws, f"B{b + 8}", f'=IF(B{b + 5}>=B{b + 6},"COMPRA","SEGUIMIENTO")', font=BOLD)
    for txt in ("COMPRA", "SEGUIMIENTO"):
        fill, font = COLORS["WATCHLIST" if txt == "SEGUIMIENTO" else txt]
        ws.conditional_formatting.add(f"B{b + 8}", FormulaRule(formula=[f'B{b + 8}="{txt}"'],
                                      fill=PatternFill("solid", fgColor=fill), font=Font(name=FONT, bold=True, color=font)))
    ws.freeze_panes = "B4"
    return dict(ve=f"B{b + 4}", up=f"B{b + 5}", entrada=f"B{b + 7}", veredicto=f"B{b + 8}")


def _anios(ws, b, titulo):
    ws[f"A{b}"] = titulo
    ws[f"B{b}"] = "Año 0"
    for t, col in enumerate(YRS, 1):
        ws[f"{col}{b}"] = t
    _style_header(ws, b, 2 + T_MAX)



def hoja_fcf(wb, f, r, rf, k_rd, k_sga):
    ws = wb.create_sheet(f.ticker)
    v2 = r["v2"]
    ws["A1"] = f"{f.nombre} ({f.ticker}) — versión 2: CAP {v2['cap']} años e intangibles en el residual"
    ws["A1"].font = Font(name=FONT, bold=True, size=13)
    ws["A2"] = f"Datos al {f.fecha_datos}. USD millones salvo precio y por acción. Celdas amarillas = supuestos editables."
    ws["A2"].font = Font(name=FONT, italic=True, color="595959")
    entradas = [(4, "Precio (USD)", f.precio, "#,##0.00"), (5, "Acciones (millones)", f.acciones / MM, "#,##0.0"),
                (6, "Ventas TTM", f.ventas / MM, "#,##0"), (7, "EBIT TTM", f.ebit / MM, "#,##0"),
                (8, "Ajustes de normalización", sum(a for a, _ in f.ajustes) / MM, "#,##0"),
                (11, "Tasa impositiva (base)", f.tasa, "0.0%"), (12, "Tasa de inversión base", f.inv, "0%"),
                (13, "Deuda", f.deuda / MM, "#,##0"), (14, "Caja", f.caja / MM, "#,##0"), (15, "Rf (UST 10 años)", rf, "0.00%"),
                (16, "Beta 5 años", f.beta, "0.00"), (18, "Prima de riesgo de mercado", E_ERP, "0.0%"),
                (24, "Spread de la deuda", f.spread, "0.00%"), (25, "Prima de riesgo país", f.crp, "0.00%"),
                (26, "Intensidad I+D (I+D / ventas)", k_rd, "0.0%"), (27, "Intensidad SG&A (30% del SG&A / ventas)", k_sga, "0.0%"),
                (28, "Vida útil I+D (años)", 5, "0"), (29, "Vida útil SG&A (años)", 3, "0")]
    for row, lab, val, fmt in entradas:
        _celda(ws, f"A{row}", lab)
        _input(ws, f"B{row}", val, fmt)
    for row, lab, fml, fmt in [(9, "EBIT normalizado", "=B7+B8", "#,##0"), (10, "Margen EBIT normalizado", "=B9/B6", "0.0%"),
                               (17, "Beta usada (0,8-1,8)", "=MIN(MAX(B16,0.8),1.8)", "0.00"),
                               (19, "Ke", "=B15+B17*B18+B25", "0.0%"), (20, "Market cap", "=B4*B5", "#,##0"),
                               (21, "Kd después de impuestos", "=(B15+B24+B25)*(1-B11)", "0.0%"),
                               (22, "Peso de la deuda", "=B13/(B13+B20)", "0.0%"), (23, "WACC", "=(1-B22)*B19+B22*B21", "0.0%")]:
        _celda(ws, f"A{row}", lab)
        _celda(ws, f"B{row}", fml, fmt)
    esc = r["escenarios"]
    fin = _supuestos(ws, r, f, 31, [
        ("Probabilidad", lambda j, e: e["prob"], "0%"), ("Crecimiento año 1", lambda j, e: e["g1"], "0.0%"),
        ("Crecimiento año 10 y siguientes", lambda j, e: e["g10"], "0.0%"),
        ("Margen EBIT objetivo", lambda j, e: e["margen"] if e["margen"] is not None else r["m0"], "0.0%"),
        ("Años hasta el margen", lambda j, e: e["anios_margen"], "0"), ("Tasa de inversión", lambda j, e: e["inv"], "0%"),
        ("Tasa impositiva", lambda j, e: e.get("tasa") if e.get("tasa") is not None else f.tasa, "0.0%"),
        ("Horizonte de ventaja (CAP, años)", lambda j, e: v2["escenarios"][j]["cap"], "0")])
    P_PROB, P_G1, P_G10, P_M, P_A, P_INV, P_TAX, P_N = range(32, 40)
    refs = []
    for j, e in enumerate(esc):
        b = 42 + j * 13
        p = ESC[j]
        _anios(ws, b, f"Proyección · {e['nombre']}")
        for k, lab in enumerate(["Crecimiento de ventas", "Ventas", "Margen EBIT", "NOPAT", "Inversión incremental", "FCF",
                                 "Factor de descuento", "VP del FCF (dentro del horizonte)"], 1):
            _celda(ws, f"A{b + k}", lab)
        _celda(ws, f"B{b + 2}", "=$B$6", "#,##0")
        for t, col in enumerate(YRS, 1):
            prev = L(1 + t + 1 - 1)  # columna anterior
            prev = L(2 + t - 1)
            tt = f"{col}${b}"
            if e.get("trayectoria"):
                _input(ws, f"{col}{b + 1}", e["trayectoria"][min(t, 10) - 1], "0.0%")
            else:
                _celda(ws, f"{col}{b + 1}", f"=IF({tt}<=10,{p}${P_G1}+({p}${P_G10}-{p}${P_G1})*({tt}-1)/9,{p}${P_G10})", "0.0%")
            _celda(ws, f"{col}{b + 2}", f"={prev}{b + 2}*(1+{col}{b + 1})", "#,##0")
            _celda(ws, f"{col}{b + 3}", f"=$B$10+({p}${P_M}-$B$10)*MIN({tt}/{p}${P_A},1)", "0.0%")
            _celda(ws, f"{col}{b + 4}", f"={col}{b + 2}*{col}{b + 3}*(1-{p}${P_TAX})", "#,##0")
            _celda(ws, f"{col}{b + 5}", f"={p}${P_INV}*({col}{b + 2}-{prev}{b + 2})", "#,##0")
            _celda(ws, f"{col}{b + 6}", f"={col}{b + 4}-{col}{b + 5}", "#,##0")
            _celda(ws, f"{col}{b + 7}", f"=1/(1+$B$23)^{tt}", "0.000")
            _celda(ws, f"{col}{b + 8}", f"=IF({tt}<={p}${P_N},{col}{b + 6}*{col}{b + 7},0)", "#,##0")
        n = f"{p}${P_N}"
        rng = lambda k: f"$C{b + k}:${LAST}{b + k}"
        _celda(ws, f"A{b + 9}", "Residual NOPAT_N / WACC (VP)")
        _celda(ws, f"B{b + 9}", f"=INDEX({rng(4)},{n})/$B$23*INDEX({rng(7)},{n})", "#,##0")
        _celda(ws, f"A{b + 10}", "Intangibles a mantenimiento en el residual (VP)")
        g = f"INDEX({rng(1)},{n})"
        fa = lambda vida: f"IF({g}=0,1,(1-(1+{g})^-{vida})/({g}*{vida}))"
        _celda(ws, f"B{b + 10}", f"=(1-{p}${P_TAX})*INDEX({rng(2)},{n})*($B$26*(1-{fa('$B$28')})+$B$27*(1-{fa('$B$29')}))/$B$23*INDEX({rng(7)},{n})", "#,##0")
        _celda(ws, f"A{b + 11}", "Valor por acción (USD)", font=BOLD)
        if e.get("valor_fijo") is not None:
            _input(ws, f"B{b + 11}", e["valor_fijo"], "#,##0.00")
        else:
            extra = f"+({e['extra']})" if e.get("extra") else ""
            _celda(ws, f"B{b + 11}", f"=(SUM($C{b + 8}:${LAST}{b + 8})+B{b + 9}+B{b + 10}-$B$13+$B$14)/$B$5{extra}", "#,##0.00", font=BOLD)
        refs.append(f"B{b + 11}")
    pos = _resultado(ws, r, refs, 42 + len(r['escenarios']) * 13 + 1, prob_row=P_PROB)
    ws.column_dimensions["A"].width = 46
    for c in range(2, 3 + T_MAX):
        ws.column_dimensions[L(c)].width = 11
    return pos


def hoja_equity(wb, f, r, rf):
    ws = wb.create_sheet(f.ticker)
    v2 = r["v2"]
    ws["A1"] = f"{f.nombre} ({f.ticker}) — versión 2 (modelo de equity): CAP {v2['cap']} años"
    ws["A1"].font = Font(name=FONT, bold=True, size=13)
    ws["A2"] = "USD millones salvo precio y por acción. Flujo al accionista = utilidad x (1 − crecimiento / ROE incremental)."
    ws["A2"].font = Font(name=FONT, italic=True, color="595959")
    for row, lab, val, fmt in [(4, "Precio (USD)", f.precio, "#,##0.00"), (5, "Acciones (millones)", f.acciones / MM, "#,##0.0"),
                               (6, "Utilidad TTM", f.utilidad / MM, "#,##0"),
                               (7, "Ajustes de normalización", sum(a for a, _ in f.ajustes) / MM, "#,##0"),
                               (9, "Rf", rf, "0.00%"), (10, "Beta 5 años", f.beta, "0.00"), (12, "ERP", E_ERP, "0.0%"),
                               (14, "Prima de riesgo país", f.crp, "0.00%")]:
        _celda(ws, f"A{row}", lab)
        _input(ws, f"B{row}", val, fmt)
    for row, lab, fml, fmt in [(8, "Utilidad normalizada", "=B6+B7", "#,##0"), (11, "Beta usada", "=MIN(MAX(B10,0.8),1.8)", "0.00"),
                               (13, "Ke", "=B9+B11*B12+B14", "0.0%")]:
        _celda(ws, f"A{row}", lab)
        _celda(ws, f"B{row}", fml, fmt)
    esc = r["escenarios"]
    _supuestos(ws, r, f, 31, [("Probabilidad", lambda j, e: e["prob"], "0%"), ("Crecimiento año 1", lambda j, e: e["g1"], "0.0%"),
                              ("Crecimiento año 10 y siguientes", lambda j, e: e["g10"], "0.0%"),
                              ("ROE incremental", lambda j, e: e["roe"], "0.0%"),
                              ("Horizonte de ventaja (CAP, años)", lambda j, e: v2["escenarios"][j]["cap"], "0")])
    P_PROB, P_G1, P_G10, P_ROE, P_N = range(32, 37)
    refs = []
    for j, e in enumerate(esc):
        b = 42 + j * 13
        p = ESC[j]
        _anios(ws, b, f"Proyección · {e['nombre']}")
        for k, lab in enumerate(["Crecimiento de utilidad", "Utilidad", "Retención", "Flujo al accionista", "Factor de descuento",
                                 "VP (dentro del horizonte)"], 1):
            _celda(ws, f"A{b + k}", lab)
        _celda(ws, f"B{b + 2}", "=$B$8", "#,##0")
        for t, col in enumerate(YRS, 1):
            prev = L(2 + t - 1)
            tt = f"{col}${b}"
            _celda(ws, f"{col}{b + 1}", f"=IF({tt}<=10,{p}${P_G1}+({p}${P_G10}-{p}${P_G1})*({tt}-1)/9,{p}${P_G10})", "0.0%")
            _celda(ws, f"{col}{b + 2}", f"={prev}{b + 2}*(1+{col}{b + 1})", "#,##0")
            _celda(ws, f"{col}{b + 3}", f"={col}{b + 1}/{p}${P_ROE}", "0%")
            _celda(ws, f"{col}{b + 4}", f"={col}{b + 2}*(1-{col}{b + 3})", "#,##0")
            _celda(ws, f"{col}{b + 5}", f"=1/(1+$B$13)^{tt}", "0.000")
            _celda(ws, f"{col}{b + 6}", f"=IF({tt}<={p}${P_N},{col}{b + 4}*{col}{b + 5},0)", "#,##0")
        n = f"{p}${P_N}"
        rng = lambda k: f"$C{b + k}:${LAST}{b + k}"
        _celda(ws, f"A{b + 9}", "Residual utilidad_N / Ke (VP)")
        _celda(ws, f"B{b + 9}", f"=INDEX({rng(2)},{n})/$B$13*INDEX({rng(5)},{n})", "#,##0")
        _celda(ws, f"A{b + 11}", "Valor por acción (USD)", font=BOLD)
        extra = f"+({e['extra']})" if e.get("extra") else ""
        _celda(ws, f"B{b + 11}", f"=(SUM($C{b + 6}:${LAST}{b + 6})+B{b + 9})/$B$5{extra}", "#,##0.00", font=BOLD)
        refs.append(f"B{b + 11}")
    pos = _resultado(ws, r, refs, 42 + len(r['escenarios']) * 13 + 1, prob_row=P_PROB)
    ws.column_dimensions["A"].width = 40
    return pos


def build(fichas, resultados, rf, path):
    wb = Workbook()
    ws = wb.active
    ws.title = "Resumen"
    ws["A1"] = "Versión 2 — CAP por regla e intangibles en el residual (PREREGISTRO_V2.md)"
    ws["A1"].font = Font(name=FONT, bold=True, size=13)
    hdr = ["Ticker", "Compañía", "Precio", "Upside v1", "CAP (años)", "Valor esperado v2", "Upside v2", "Precio de entrada v2",
           "Veredicto v2", "MIFP base (años)"]
    for j, h in enumerate(hdr, 1):
        ws.cell(row=3, column=j, value=h)
    _style_header(ws, 3, len(hdr))
    for i, (f, r) in enumerate(zip(fichas, resultados), 4):
        v2 = r["v2"]
        pos = (hoja_equity(wb, f, r, rf) if f.modelo == "EQUITY" else hoja_fcf(wb, f, r, rf, v2["k_rd"], v2["k_sga"]))
        s = f"'{f.ticker}'"
        mifp = v2.get("mifp")
        vals = [f.ticker, f.nombre, f.precio, r["upside_esperado"], v2["cap"], f"={s}!{pos['ve']}", f"={s}!{pos['up']}",
                f"={s}!{pos['entrada']}", f"={s}!{pos['veredicto']}",
                None if mifp is None else (">40" if mifp == float("inf") or mifp > 40 else round(mifp, 1))]
        fmts = [None, None, "#,##0.00", "0%", "0", "#,##0.00", "0%", "#,##0.00", None, "0.0"]
        for j, (v, fmt) in enumerate(zip(vals, fmts), 1):
            c = ws.cell(row=i, column=j, value=v)
            c.font = GREEN if isinstance(v, str) and v.startswith("=") else F
            c.border = THIN
            if fmt:
                c.number_format = fmt
    last = 3 + len(fichas)
    for txt in ("COMPRA", "SEGUIMIENTO"):
        fill, font = COLORS["WATCHLIST" if txt == "SEGUIMIENTO" else txt]
        ws.conditional_formatting.add(f"I4:I{last}", FormulaRule(formula=[f'I4="{txt}"'], fill=PatternFill("solid", fgColor=fill),
                                                                 font=Font(name=FONT, bold=True, color=font)))
    for j, w in enumerate([9, 30, 11, 10, 10, 15, 10, 16, 15, 14], 1):
        ws.column_dimensions[L(j)].width = w
    wb.save(path)
    return path
