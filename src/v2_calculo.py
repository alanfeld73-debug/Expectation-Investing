"""Calcula v1 y v2 para las 29 compañías (watchlist + finalistas del quintil 1). Ver PREREGISTRO_V2.md."""
import io
import contextlib

import rates
import v2_datos as V
from ficha import calcular_v2
from fichas_piloto import FICHAS as P
from fichas_q1 import FICHAS as Q
from fichas_watchlist import FICHAS as W, ORDEN as ORDEN_W

Q1_FINAL = ["CHTR", "CI", "DVA", "CMCSA", "CVS", "T", "GL", "ACGL"]
# Ventaja documentada por el analista (motivo escrito); no se infiere del precio.
VENTAJA = {
    "V": ("red", "Red de dos lados: comercios aceptan Visa porque los tarjetahabientes la usan y viceversa."),
    "BKNG": ("red", "Marketplace de dos lados: hoteles y viajeros; la oferta atrae demanda y viceversa."),
    "UBER": ("red", "Liquidez local de conductores y pasajeros (y delivery) que se refuerza con escala."),
    "MELI": ("red", "Marketplace y ecosistema de pagos (Mercado Pago) con efectos de red en América Latina."),
}


def fichas_29():
    out = {t: W[t] for t in ORDEN_W}
    for t in Q1_FINAL:
        out[t] = Q[t] if t in Q else P[t]
    return out


def calcular_todo():
    rf = rates.rf10()[0]
    res = {}
    for t, f in fichas_29().items():
        with contextlib.redirect_stdout(io.StringIO()):
            m = V.metricas(t, f.tasa)
        vent = VENTAJA.get(t, (None, ""))
        cap, motivo = V.cap_regla(m, vent[0])
        k_rd = (m or {}).get("k_rd", 0.0) if f.modelo == "FCF" else 0.0
        k_sga = (m or {}).get("k_sga", 0.0) if f.modelo == "FCF" else 0.0
        r = calcular_v2(f, rf, cap, k_rd, k_sga)
        r["v2"].update(roic=(m or {}).get("roic_mediano"), motivo_cap=motivo, ventaja=vent[1], n_roic=(m or {}).get("n_anios", 0))
        res[t] = r
    return rf, res


if __name__ == "__main__":
    rf, res = calcular_todo()
    for t, r in sorted(res.items(), key=lambda kv: -kv[1]["v2"]["upside_esperado"]):
        v2 = r["v2"]
        print(f"{t:6} precio {r['precio']:9.2f} | v1 {r['upside_esperado']:+5.0%} -> v2 {v2['upside_esperado']:+5.0%} | CAP {v2['cap']:2} | "
              f"k_rd {v2['k_rd']:.1%} k_sga {v2['k_sga']:.1%} | MIFP v1 {r['mifp_base']:.0f} v2 {'—' if v2['mifp'] is None else format(min(v2['mifp'], 99), '.0f')} | {v2['veredicto']}")
