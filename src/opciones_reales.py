"""Opciones reales (Rappaport & Mauboussin, cap. "Beyond DCF"): prueba con CTEK, LITE, GG y NBIS.

Valor = DCF del negocio actual (la ficha v2, sin tocar) + opciones reales identificables que los escenarios no incluyen.
Cada opción es una call europea de Black-Scholes:
  S = valor presente HOY de los flujos del proyecto si se lanza; X = inversión necesaria para lanzarlo;
  T = años hasta decidir; sigma = volatilidad del valor del proyecto; r = Rf (UST 10 años).
Regla contra el doble conteo: la opción se suma solo a los escenarios cuya tesis no la incluye.
Salida: resultados/opciones_reales/opciones_reales.html y .json. Uso: python opciones_reales.py
"""
import copy
import json
import math
import os

import rates
from ficha import calcular_v2
from pit import ROOT

N = lambda x: 0.5 * (1 + math.erf(x / math.sqrt(2)))


def bs_call(S, X, T, r, s):
    d1 = (math.log(S / X) + (r + s * s / 2) * T) / (s * math.sqrt(T))
    d2 = d1 - s * math.sqrt(T)
    return S * N(d1) - X * math.exp(-r * T) * N(d2), N(d2)


def proyecto(flujo_anual, anios, k, T):
    """Valor del proyecto al momento de decidir (anualidad de `anios` años) y su valor presente hoy (descontado T años)."""
    v_T = flujo_anual * (1 - (1 + k) ** -anios) / k
    return v_T, v_T / (1 + k) ** T


OPCIONES = {
    "CTEK": dict(
        nombre="Programa internacional de HALO (contratos repetidos tipo EAU)",
        que="Si el cliente de EAU (o sus vecinos) repite, CTEK arma un negocio de venta internacional: ~40 HALO por año.",
        flujo=40 * 100e3 * 0.45, anios=8, k=0.14, T=2.0, X=3.0e6, sigma=0.60,
        supuestos=["40 unidades por año a ~C$100 mil con contribución de 45% (margen bruto 48% menos flete): C$1,8 M por año",
                   "8 años de vida del programa, descontado al 14% (WACC de la ficha)",
                   "Inversión para lanzarlo: C$3 M (capital de trabajo para ~60 unidades a C$45 mil de costo y capacidad)",
                   "Se decide en ~2 años (cuando se sepa si EAU repite); volatilidad 60% (microcap, un solo cliente)",
                   "Sin impuestos: las pérdidas fiscales de C$65 M cubren estos flujos"],
        sin_opcion=["Bajista", "Base"], moneda="C$"),
    "LITE": dict(
        nombre="Óptica co-empaquetada (CPO) a escala, por encima del escenario base",
        que="Si CPO se vuelve estándar en los switches de IA desde 2029, Lumentum agrega un negocio de láseres de alta potencia.",
        flujo=4.0e9 * 0.30 * (1 - 0.18), anios=12, k=0.136, T=3.0, X=2.5e9, sigma=0.50,
        supuestos=["US$4.000 M de ventas adicionales con margen EBIT de 30% y 18% de impuestos: ~US$980 M por año",
                   "12 años de vida, descontado al 13,6% (WACC de la ficha)",
                   "Inversión: US$2.500 M en capacidad de fosfuro de indio (InP)",
                   "Se decide en ~3 años (2029, cuando se vea la adopción); volatilidad 50%",
                   "El segundo contrato de CPO (> US$5.000 M) ya está en el escenario base: esto es lo que excede ese contrato"],
        sin_opcion=["Bajista", "Base"], moneda="US$"),
    "GG": dict(
        nombre="Summit a plena capacidad (por encima del +10% del escenario base)",
        que="Si la puesta en marcha de Summit (Nuevo México) funciona, Golconda completa la rampa hasta el ritmo del PEA; si no, la frena.",
        flujo=(0.60 * (9500 * 3500 + 444e3 * 40) - 0.10 * 1.28 * 37e6) * 0.30 * (1 - 0.25), anios=7, k=0.169, T=1.5, X=10e6,
        sigma=0.50,
        supuestos=["Ritmo del PEA 2022 (9.500 oz de oro y 444.000 oz de plata por año) con un recorte de 40% por ser una reapertura "
                   "con recurso viejo: ~US$31 M de ventas a oro US$3.500 y plata US$40",
                   "Menos lo que el escenario base ya cuenta (+10% de volumen, ~US$4,7 M): ~US$26 M de ventas adicionales",
                   "Margen EBIT de 30% (menor al 37% de Galaxy por ser una puesta en marcha) y 25% de impuestos (EE.UU.): ~US$5,8 M por año",
                   "7 años de vida (PEA), descontado al 16,9% (WACC de la ficha, con prima país)",
                   "Inversión para completar la rampa: US$10 M (el PEA estima US$13,4 M de capex de vida útil y ya se gastó una parte)",
                   "Se decide en ~1,5 años (cuando Summit muestre ritmo); volatilidad 50% (oro más riesgo de ejecución)",
                   "No incluye extender la vida de Galaxy: con el residual perpetuo de la ficha eso ya está contado"],
        sin_opcion=["Bajista", "Base"], moneda="US$", precio=2.30 / 1.44259),
    "NBIS": dict(
        nombre="Un GW adicional de capacidad (sitios propios 2027-2030) por encima del escenario base",
        que="Nebius tiene 5 GW de potencia contratada y >3 GW de sitios propios en desarrollo; el base factura ~2 GW en 2030. "
            "Construir 1 GW más es una decisión que puede esperar a ver precios de GPU y demanda de inferencia.",
        flujo=1000 * 20e6 * 0.22 * (1 - 0.21), anios=15, k=0.096, T=3.0, X=1.4 * 1000 * 20e6, sigma=0.60,
        supuestos=["1 GW = 1.000 MW a US$20 M de ventas anuales por MW (los contratos nuevos superan US$25 M; se descuenta el "
                   "envejecimiento de las GPU): US$20.000 M de ventas",
                   "Margen EBIT de 22% (el del escenario base) y 21% de impuestos: ~US$3.480 M de NOPAT por año",
                   "15 años de vida (edificio y energía; las GPU se reponen con la depreciación, que ya está en el EBIT), descontado "
                   "al 9,6% (WACC de la ficha)",
                   "Inversión: 1,4 x ΔVentas = US$28.000 M (la misma tasa neta de la ficha: capex de ~US$40 M por MW menos prepagos y "
                   "depreciación)",
                   "Se decide en ~3 años (2029, cuando se entreguen los sitios propios); volatilidad 60% (neocloud, precio de GPU)",
                   "Las participaciones (ClickHouse, Toloka, Avride) no son una opción: la ficha ya las resta de la deuda neta"],
        sin_opcion=["Bajista", "Base"], moneda="US$", precio=84.40),
}


def evaluar(t, f, rf):
    o = OPCIONES[t]
    v_T, S = proyecto(o["flujo"], o["anios"], o["k"], o["T"])
    call, p_ej = bs_call(S, o["X"], o["T"], rf, o["sigma"])
    vpn_hoy = S - o["X"] / (1 + o["k"]) ** o["T"]   # el mismo proyecto como obligación (sin flexibilidad)
    por_accion = call / f.acciones
    if "precio" in o:                       # precio actualizado para esta prueba (la ficha publicada queda igual)
        f = copy.deepcopy(f)
        f.precio = o["precio"]
    base = calcular_v2(f, rf, 10)["v2"]
    g = copy.deepcopy(f)
    for e in g.escenarios:
        if e.nombre in o["sin_opcion"]:
            e.extra += por_accion
    con = calcular_v2(g, rf, 10)["v2"]
    return dict(ticker=t, nombre=o["nombre"], que=o["que"], supuestos=o["supuestos"], moneda=o["moneda"], v_T=v_T, S=S, X=o["X"],
                T=o["T"], sigma=o["sigma"], r=rf, call=call, p_ejercer=p_ej, vpn_hoy=vpn_hoy, por_accion=por_accion,
                precio=f.precio, sin_opcion=o["sin_opcion"],
                antes=dict(valor=base["valor_esperado"], upside=base["upside_esperado"], veredicto=base["veredicto"],
                           esc=[(e["nombre"], e["prob"], e["valor"]) for e in base["escenarios"]]),
                despues=dict(valor=con["valor_esperado"], upside=con["upside_esperado"], veredicto=con["veredicto"],
                             esc=[(e["nombre"], e["prob"], e["valor"]) for e in con["escenarios"]]))


def main():
    import canada_fichas as CF
    import opticas as O
    import fichas_watchlist as W
    rf = rates.rf10()[0]
    f_ctek = copy.deepcopy(CF.FICHAS["CTEK"])
    CF.escudo_fiscal(f_ctek, rf, CF.NOL_CTEK)      # la ficha publicada incluye el escudo fiscal
    res = [evaluar("CTEK", f_ctek, rf), evaluar("LITE", O.FICHAS["LITE"], rf),
           evaluar("GG", CF.FICHAS["GG"], rf), evaluar("NBIS", W.FICHAS["NBIS"], rf)]
    out = os.path.join(ROOT, "resultados", "opciones_reales")
    os.makedirs(out, exist_ok=True)
    json.dump(res, open(os.path.join(out, "opciones_reales.json"), "w"), indent=1)
    for r in res:
        print(r["ticker"], {k: (round(v, 3) if isinstance(v, float) else v) for k, v in r.items()
                            if k in ("v_T", "S", "X", "call", "p_ejercer", "vpn_hoy", "por_accion")})
        print("  antes", r["antes"]), print("  después", r["despues"])
    return res



def sensibilidad(t, acciones, rf):
    o, filas = OPCIONES[t], []
    for lab, mult, ds in [("Caso planteado", 1, 0), ("Flujos a la mitad", 0.5, 0), ("Volatilidad −20 pp", 1, -0.2),
                          ("Volatilidad +20 pp", 1, 0.2)]:
        _, S = proyecto(o["flujo"] * mult, o["anios"], o["k"], o["T"])
        c, p = bs_call(S, o["X"], o["T"], rf, o["sigma"] + ds)
        intr = max(S - o["X"] * math.exp(-rf * o["T"]), 0)
        filas.append((lab, S, c, intr, c - intr, c / acciones, p))
    return filas


def pagina(res):
    import piloto as P
    import canada_fichas as CF
    import opticas as O
    import fichas_watchlist as W
    rf = res[0]["r"]
    acc = {"CTEK": CF.FICHAS["CTEK"].acciones, "LITE": O.FICHAS["LITE"].acciones, "GG": CF.FICHAS["GG"].acciones,
           "NBIS": W.FICHAS["NBIS"].acciones}
    mm = lambda x, m: f"{m}{x / 1e6:,.1f} M".replace(",", "X").replace(".", ",").replace("X", ".")
    bloques = ""
    for r in res:
        m, t = r["moneda"], r["ticker"]
        sup = "".join(f"<li>{s}</li>" for s in r["supuestos"])
        esc = "".join(f"<tr><td>{a[0]}</td><td class='r num'>{P.pct(a[1])}</td><td class='r num'>{P.num(a[2])}</td>"
                      f"<td class='r num'>{P.num(b[2])}</td><td>{'sí' if a[0] in r['sin_opcion'] else 'no: ya la incluye'}</td></tr>"
                      for a, b in zip(r["antes"]["esc"], r["despues"]["esc"]))
        sens = "".join(f"<tr><td>{l}</td><td class='r num'>{mm(S, m)}</td><td class='r num'>{mm(c, m)}</td><td class='r num'>{mm(i, m)}</td>"
                       f"<td class='r num'>{mm(fx, m)}</td><td class='r num'>{P.num(pa)}</td><td class='r num'>{P.pct(p)}</td></tr>"
                       for l, S, c, i, fx, pa, p in sensibilidad(t, acc[t], rf))
        intr = max(r["S"] - r["X"] * math.exp(-rf * r["T"]), 0)
        bloques += f"""<section class="panel"><h2>{t}: {r['nombre']}</h2>
<p><b>Paso 1. El DCF del negocio actual (la ficha, sin tocar).</b> Valor esperado {m}{P.num(r['antes']['valor'])} contra un precio de
{m}{P.num(r['precio'])}: {P.pct(r['antes']['upside'])}, {r['antes']['veredicto']}.</p>
<p><b>Paso 2. La opción.</b> {r['que']}</p><ul>{sup}</ul>
<p><b>Paso 3. Los cinco datos de Black-Scholes.</b> Valor del proyecto al decidir {mm(r['v_T'], m)} → hoy (S) {mm(r['S'], m)};
inversión (X) {mm(r['X'], m)}; plazo (T) {P.num(r['T'], 1)} años; volatilidad (σ) {P.pct(r['sigma'])}; tasa libre de riesgo (r) {P.pct(rf, 2)}.</p>
<p><b>Paso 4. El valor de la opción.</b> {mm(r['call'], m)} = {m}{P.num(r['por_accion'], 3 if t in ('CTEK', 'GG') else 2)} por acción. De eso,
{mm(intr, m)} es valor "intrínseco" (el proyecto ya vale más que lo que cuesta) y {mm(r['call'] - intr, m)} es el valor de poder esperar
y decidir después. Probabilidad (neutral al riesgo) de que convenga lanzarlo: {P.pct(r['p_ejercer'])}.</p>
<p><b>Paso 5. Se suma solo donde la ficha no la incluye.</b></p>
<div class="scroll"><table><thead><tr><th>Escenario</th><th class="r">Prob.</th><th class="r">Valor sin opción</th>
<th class="r">Valor con opción</th><th>¿Se suma?</th></tr></thead><tbody>{esc}</tbody></table></div>
<p><b>Resultado.</b> Valor esperado {m}{P.num(r['antes']['valor'])} → <b>{m}{P.num(r['despues']['valor'])}</b>
({P.pct(r['antes']['upside'])} → <b>{P.pct(r['despues']['upside'])}</b>), {r['despues']['veredicto']}.</p>
<p><b>Sensibilidad.</b></p><div class="scroll"><table><thead><tr><th>Caso</th><th class="r">S (hoy)</th><th class="r">Opción</th>
<th class="r">Intrínseco</th><th class="r">Flexibilidad</th><th class="r">Por acción</th><th class="r">P(lanzar)</th></tr></thead>
<tbody>{sens}</tbody></table></div></section>"""
    estilo = open(os.path.join(ROOT, "resultados", "opticas", "fichas.html")).read().split("<style>")[1].split("</style>")[0]
    html = f"""<title>Opciones reales</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap">
<style>{estilo}</style>
<div class="wrap"><header><div class="eyebrow">Expectations Investing · opciones reales · prueba con CTEK, LITE, GG y NBIS</div>
<h1>Opciones reales: lo que el DCF no ve</h1>
<p class="lede">Valor = DCF del negocio actual + opciones reales identificables. Cada opción es una call de Black-Scholes: el
derecho, no la obligación, de invertir X en un proyecto que hoy vale S, decidiendo en T años. Se suma solo a los escenarios cuya
tesis no la incluye, para no contar dos veces.</p></header>
<section class="panel"><h3>Resumen</h3><div class="scroll"><table><thead><tr><th>Ticker</th><th>Opción</th><th class="r">Por acción</th>
<th class="r">Sin opciones</th><th class="r">Con opciones</th><th>Veredicto</th></tr></thead><tbody>
{''.join(f"<tr><td><b>{r['ticker']}</b></td><td>{r['nombre']}</td><td class='r num'>{r['moneda']}{P.num(r['por_accion'], 2)}</td><td class='r num'>{P.pct(r['antes']['upside'])}</td><td class='r num'><b>{P.pct(r['despues']['upside'])}</b></td><td>{r['despues']['veredicto']}</td></tr>" for r in res)}
</tbody></table></div></section>
{bloques}</div>"""
    open(os.path.join(ROOT, "resultados", "opciones_reales", "opciones_reales.html"), "w").write(html)


if __name__ == "__main__":
    pagina(main())
