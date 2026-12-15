"""Fichas del piloto: pasos 1-3 del método completo para una compañía.

Uso: from ficha import calcular; calcular(FICHAS["LYB"])  (la configuración de cada compañía vive en fichas_piloto.py)

Cada ficha toma:
- Datos actuales (TradingView: precio, market cap, deuda, caja, beta, consenso) y la historia de la SEC.
- Normalización explícita (ajustes al EBIT o a la utilidad con su motivo).
- Escenarios: probabilidad, crecimiento año 1 con desaceleración lineal hasta el año 10, margen objetivo y años para
  llegar, tasa de inversión (FCF) o ROE incremental (EQUITY).
Devuelve: DCF inverso (g implícito y MIFP con datos normalizados), base rate, turbina, valor por escenario, valor
esperado, precio de entrada con margen de seguridad y veredicto. Usa expectations_screen.Co: el mismo motor del screen.
"""
import copy
from dataclasses import dataclass, field

import numpy as np

import expectations_screen as E
from baserates import prob

MARGEN_SEGURIDAD = 0.20


@dataclass
class Escenario:
    nombre: str
    prob: float
    g1: float                    # crecimiento de ventas (o de utilidad, EQUITY) del año 1
    g10: float                   # crecimiento del año 10 (la trayectoria baja en línea recta)
    margen: float | None = None  # margen EBIT objetivo (FCF)
    anios_margen: int = 3        # años para llegar al margen objetivo
    inv: float | None = None     # tasa de inversión incremental (FCF); None = la de la ficha
    roe: float | None = None     # ROE incremental (EQUITY)
    tesis: str = ""
    trayectoria: list | None = None  # crecimiento explícito de los años 1-10 (reemplaza g1 -> g10 lineal)
    valor_fijo: float | None = None  # valor por acción dado (p.ej. precio de una oferta de compra); omite el DCF
    extra: float = 0.0               # USD por acción sumados al DCF (p.ej. multa por ruptura de fusión)
    tasa: float | None = None        # tasa impositiva del escenario (p.ej. GTBIF según la reprogramación del cannabis)


@dataclass
class Ficha:
    ticker: str
    nombre: str
    modelo: str                  # "FCF" o "EQUITY"
    precio: float
    acciones: float              # acciones en circulación (market cap / precio)
    ventas: float                # ventas TTM (USD)
    ebit: float                  # EBIT TTM GAAP (USD)
    deuda: float
    caja: float
    beta: float
    tasa: float
    inv: float                   # tasa de inversión incremental base
    utilidad: float = 0.0        # EQUITY: utilidad normalizada del año base
    roe: float = 0.15            # EQUITY: ROE incremental base
    ajustes: list = field(default_factory=list)   # [(monto USD sumado al EBIT/utilidad, motivo)]
    escenarios: list = field(default_factory=list)
    g_hist3: float | None = None
    spread: float = 0.0125       # spread de la deuda sobre Rf (como el parámetro `spread` del screen)
    crp: float = 0.0             # prima de riesgo país (convención del WACC; se suma a Ke y a Kd, como en el screen)
    fecha_datos: str = ""
    notas: str = ""

    @property
    def ebit_norm(self):
        return self.ebit + sum(a for a, _ in self.ajustes) if self.modelo == "FCF" else self.ebit

    @property
    def utilidad_norm(self):
        return self.utilidad + sum(a for a, _ in self.ajustes) if self.modelo == "EQUITY" else self.utilidad


def construir_co(f, rf):
    E.RF = rf
    beta = min(max(f.beta, 0.8), 1.8)
    ke = rf + beta * E.ERP + f.crp
    mcap = f.precio * f.acciones
    if f.modelo == "EQUITY":
        wacc, net_debt = ke, 0.0
    else:
        kd = (rf + f.spread + f.crp) * (1 - f.tasa)
        wd = f.deuda / (f.deuda + mcap)
        wacc = (1 - wd) * ke + wd * kd
        net_debt = f.deuda - f.caja
    m0 = f.ebit_norm / f.ventas if f.ventas else 0.0
    return E.Co(t=f.ticker, model=f.modelo, price=f.precio, mcap=mcap, sales0=f.ventas, m0=m0, tax=f.tasa, inv=f.inv,
                wacc=wacc, ke=ke, net_debt=net_debt, g_ref=0.0, m_target=m0, ramp=0, ni0=f.utilidad_norm, roe=f.roe,
                g_hist=f.g_hist3)


def co_escenario(base, e):
    c = copy.deepcopy(base)
    c.g_ref, c.g_term = e.g1, e.g10
    if e.trayectoria:
        tray = list(e.trayectoria)
        assert len(tray) == 10, "la trayectoria tiene que tener 10 años"
        c.fade_path = lambda n=10, tray=tray: (tray + [tray[-1]] * max(0, n - 10))[:n]
    if e.tasa is not None:
        c.tax = e.tasa
    if c.model == "FCF":
        if e.margen is not None:
            c.m_target, c.ramp = e.margen, max(int(e.anios_margen), 1)
        if e.inv is not None:
            c.inv = e.inv
    elif e.roe is not None:
        c.roe = e.roe
    return c


def calcular(f, rf):
    base = construir_co(f, rf)
    out = dict(ticker=f.ticker, nombre=f.nombre, modelo=f.modelo, precio=f.precio, wacc=base.wacc, ke=base.ke,
               m0=base.m0, ss_share=base.steady_state_share(), ajustes=f.ajustes)
    gi = base.implied_g()
    out["g_impl"] = gi
    if gi is not None and f.modelo == "FCF":
        p, n, med = prob(f.ventas, gi, f.g_hist3)
        out.update(p_base_rate=p, base_rate_n=n, base_rate_mediana=med)
    esc = []
    for e in f.escenarios:
        c = co_escenario(base, e)
        v = e.valor_fijo if e.valor_fijo is not None else c.value_per_share(c.fade_path()) + e.extra
        esc.append(dict(nombre=e.nombre, prob=e.prob, g1=e.g1, g10=e.g10, margen=e.margen, anios_margen=e.anios_margen,
                        inv=c.inv if f.modelo == "FCF" else None, roe=c.roe if f.modelo == "EQUITY" else None,
                        valor=v, upside=v / f.precio - 1, tesis=e.tesis, mifp=c.mifp(), trayectoria=e.trayectoria,
                        valor_fijo=e.valor_fijo, extra=e.extra, tasa=c.tax))
    assert abs(sum(e.prob for e in f.escenarios) - 1) < 1e-9, f"{f.ticker}: las probabilidades no suman 1"
    ve = sum(e["prob"] * e["valor"] for e in esc)
    out.update(escenarios=esc, valor_esperado=ve, upside_esperado=ve / f.precio - 1,
               precio_entrada=ve / (1 + MARGEN_SEGURIDAD),
               veredicto="COMPRA" if ve / f.precio - 1 >= MARGEN_SEGURIDAD else "SEGUIMIENTO")
    # Turbina alrededor del escenario base
    eb = next(e for e in f.escenarios if e.nombre.lower().startswith("base"))
    cb = co_escenario(base, eb)
    p0 = cb.fade_path()
    vb = cb.value_per_share(p0)
    up = [g + 0.01 for g in p0]
    if f.modelo == "EQUITY":
        shocks = {"Crecimiento +1 pp por año": dict(path=up), "ROE incremental +2 pp": dict(path=p0, roe=cb.roe + 0.02),
                  "Costo de capital −0,5 pp": dict(path=p0, k=cb.ke - 0.005)}
    else:
        shocks = {"Ventas +1 pp por año": dict(path=up), "Margen EBIT +1 pp": dict(path=p0, m_shift=0.01),
                  "Inversión incremental +10 pp": dict(path=p0, inv=cb.inv + 0.10),
                  "Costo de capital −0,5 pp": dict(path=p0, k=cb.wacc - 0.005)}
    out["turbina"] = {k: cb.value_per_share(**kw) / vb - 1 for k, kw in shocks.items()}
    out["mifp_base"] = cb.mifp()
    return out


# ---------------------------------------------------------------------------------------------------------------
# Versión 2 (PREREGISTRO_V2.md): período de ventaja competitiva (CAP) e intangibles en el residual
# ---------------------------------------------------------------------------------------------------------------
VIDA_RD, VIDA_SGA = 5, 3


def f_amort(g, vida):
    """Amortización / inversión del año N si la inversión venía creciendo a g: (1/L) Σ_{j=1..L} (1+g)^-j."""
    return sum((1 + g) ** -j for j in range(1, vida + 1)) / vida


def ajuste_intangibles(c, path, k_rd, k_sga):
    """VP del aumento del residual por llevar la inversión en intangibles del año N a su nivel de mantenimiento."""
    if c.model != "FCF" or (k_rd == 0 and k_sga == 0):
        return 0.0
    s = c.sales0
    for g in path:
        s *= 1 + g
    g_n = path[-1]
    extra = (1 - c.tax) * s * (k_rd * (1 - f_amort(g_n, VIDA_RD)) + k_sga * (1 - f_amort(g_n, VIDA_SGA)))
    n = len(path)
    return extra / c.wacc / (1 + c.wacc) ** n


def valor_v2(c, e, n, k_rd, k_sga):
    """Valor por acción con horizonte n años y residual con intangibles a nivel de mantenimiento."""
    if e.valor_fijo is not None:
        return e.valor_fijo
    path = c.fade_path(n)
    op = c.op_value(path) + ajuste_intangibles(c, path, k_rd, k_sga)
    eq = op if c.model == "EQUITY" else op - c.net_debt
    return eq / c.mcap * c.price + e.extra


def mifp_v2(c, k_rd, k_sga, objetivo, max_n=40):
    """Años de ventaja (con la trayectoria del escenario base) que exige el precio, con el residual de la v2."""
    e0 = Escenario("x", 1.0, c.g_ref, c.g_term if c.g_term is not None else E.G_TERMINAL)
    prev = None
    for n in range(1, max_n + 1):
        v = valor_v2(c, e0, n, k_rd, k_sga)
        if v >= objetivo:
            return n - 1 + ((objetivo - prev) / (v - prev) if prev is not None and v != prev else 0.0)
        prev = v
    return float("inf")


def calcular_v2(f, rf, cap, k_rd=0.0, k_sga=0.0):
    """Resultado v1 (calcular) más la v2: CAP por escenario (bajista 10, base cap, alcista cap+5 hasta 25)."""
    r = calcular(f, rf)
    base = construir_co(f, rf)
    caps = {0: 10, 1: cap, 2: min(cap + 5, 25)}

    def cap_de(nombre, i):
        """Bajista 10, base cap, alcista cap+5 por nombre (fichas con más de 3 escenarios); si no, por posición."""
        n = nombre.lower()
        if n.startswith("base"):
            return cap
        if n.startswith("alcista"):
            return min(cap + 5, 25)
        if n.startswith(("bajista", "disrup", "pico")):
            return 10
        return caps.get(i, cap)

    esc2 = []
    for i, e in enumerate(f.escenarios):
        c = co_escenario(base, e)
        n = cap_de(e.nombre, i)
        v = valor_v2(c, e, n, k_rd, k_sga)
        esc2.append(dict(nombre=e.nombre, prob=e.prob, cap=n, valor=v, upside=v / f.precio - 1))
    ve = sum(x["prob"] * x["valor"] for x in esc2)
    eb = next(e for e in f.escenarios if e.nombre.lower().startswith("base"))
    cb = co_escenario(base, eb)
    r["v2"] = dict(cap=cap, k_rd=k_rd, k_sga=k_sga, escenarios=esc2, valor_esperado=ve, upside_esperado=ve / f.precio - 1,
                   precio_entrada=ve / (1 + MARGEN_SEGURIDAD),
                   veredicto="COMPRA" if ve / f.precio - 1 >= MARGEN_SEGURIDAD else "SEGUIMIENTO",
                   mifp=mifp_v2(cb, k_rd, k_sga, f.precio) if eb.valor_fijo is None else None)
    return r
