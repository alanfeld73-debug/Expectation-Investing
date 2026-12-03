"""ASML point-in-time: ¿el método castiga a los monopolios? Mismo modelo v2 en fechas pasadas, solo con datos presentados.

Uso: python asml_pit.py -> resultados/asml/asml_pit.csv (+ json)

Reglas fijadas ANTES de ver resultados (2026-12-03):
- Fechas (cierre de mes): cada marzo 2014-2026 (después del 20-F), los pisos de P/E (2018-12, 2022-09) y los picos (2021-08, 2024-06).
- Datos: XBRL de la SEC (20-F) presentados hasta la fecha; ventas, EBIT, deuda y caja del último ejercicio presentado (en los
  pisos y picos el ejercicio queda desfasado hasta un año: limitación). EUR a USD con DEXUSEU del mes. Precio: cierre de Yahoo (ADR).
- Escenarios mecánicos (como el filtro sistemático): crecimiento año 1 = CAGR de ventas de 5 años (acotado 0-25%) ±3 pp, año 10
  3/4/5%; margen p25 / mediana / p75 de los últimos 10 ejercicios; probabilidades 25/50/25; inversión = mediana de
  Δcapital/Δventas de 5 años (acotada 0-50%); tasa 15%.
- CAP: (a) regla v2 con los datos de la fecha y ventaja "costos de cambio"; (b) CAP 20 fijo (el juicio de hoy hacia atrás).
- Beta: de la industria (mediana de pares, 60 meses) si CAP >= 20; si no, la propia de 60 meses. Rf: DGS10 del mes. ERP 5%.
- Resultado: retorno total (adjclose) de ASML a 1 y 3 años contra SPY.
"""
import contextlib
import io
import json
import os

import numpy as np
import pandas as pd

import betas as BT
import precios as PR
import sec
import v2_datos as V
from ficha import Escenario as S, Ficha, calcular_v2

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "resultados", "asml")
PARES = ["AMAT", "LRCX", "KLAC", "TER", "ONTO", "NVMI", "ENTG", "ACLS"]
FECHAS = sorted([f"{y}-03" for y in range(2014, 2027)] + ["2018-12", "2022-09", "2021-08", "2024-06"])
TIPO = {"2018-12": "piso de P/E", "2022-09": "piso de P/E", "2021-08": "pico de P/E", "2024-06": "pico de P/E"}


def _serie_fred(nombre):
    d = pd.read_csv(os.path.join(ROOT, "data", "rates", f"{nombre}.csv"))
    d.columns = ["fecha", "v"]
    d["v"] = pd.to_numeric(d.v, errors="coerce")
    d = d.dropna()
    d["mes"] = pd.to_datetime(d.fecha).dt.to_period("M")
    return d.groupby("mes").v.mean()


def _tag(facts, tags, mon, as_of, flujo):
    for tag in tags:
        out = {}
        for x in facts["us-gaap"].get(tag, {}).get("units", {}).get(mon, []):
            if not x.get("form", "").startswith("20-F") or x["filed"] > as_of:
                continue
            if flujo:
                if "start" not in x or not 350 <= (pd.Timestamp(x["end"]) - pd.Timestamp(x["start"])).days <= 380:
                    continue
            elif "start" in x:
                continue
            if x["end"] not in out or x["filed"] > out[x["end"]][1]:
                out[x["end"]] = (x["val"], x["filed"])
        if out:
            return {k: v for k, (v, _) in out.items()}
    return {}


def main():
    facts = sec.companyfacts(sec.cik("ASML"))["facts"]
    rf_m, fx_m = _serie_fred("DGS10") / 100, _serie_fred("DEXUSEU")
    px = {t: PR.a_tabla(t, PR.bajar(t)).set_index("mes") for t in ("ASML", "SPY")}
    filas = []
    for mes in FECHAS:
        p = pd.Period(mes, "M")
        as_of = str(p.end_time.date())
        s = {k: V._serie(facts, k, "EUR", as_of) for k in ("revenue", "ebit", "assets", "cash", "st_invest", "liab_cur", "debt_cur")}
        anios = sorted(s["revenue"])[-10:]
        fy = anios[-1]
        ventas = np.array([s["revenue"][y] for y in anios])
        marg = np.array([s["ebit"][y] / s["revenue"][y] for y in anios if y in s["ebit"]])
        capital = {y: s["assets"][y] - (s["cash"].get(y) or 0) - (s["st_invest"].get(y) or 0) - (s["liab_cur"][y] - (s["debt_cur"].get(y) or 0))
                   for y in anios if y in s["assets"] and y in s["liab_cur"]}
        ys = [y for y in anios if y in capital][-6:]
        ratios = [(capital[b] - capital[a]) / (s["revenue"][b] - s["revenue"][a]) for a, b in zip(ys, ys[1:]) if s["revenue"][b] != s["revenue"][a]]
        inv = float(np.clip(np.median(ratios), 0, 0.5)) if ratios else 0.15
        g5 = float(np.clip((ventas[-1] / ventas[-6]) ** 0.2 - 1, 0, 0.25)) if len(ventas) >= 6 else 0.05
        deuda = (_tag(facts, ["LongTermDebt"], "EUR", as_of, False).get(fy)
                 or (_tag(facts, ["LongTermDebtNoncurrent"], "EUR", as_of, False).get(fy, 0) + (s["debt_cur"].get(fy) or 0)))
        caja = (s["cash"].get(fy) or 0) + (s["st_invest"].get(fy) or 0)
        acciones = _tag(facts, ["WeightedAverageNumberOfDilutedSharesOutstanding"], "shares", as_of, True)[fy]
        ni = _tag(facts, ["NetIncomeLoss"], "EUR", as_of, True).get(fy)
        fx, rf, precio = float(fx_m[p]), float(rf_m[p]), float(px["ASML"].loc[p, "close"])
        with contextlib.redirect_stdout(io.StringIO()):
            m = V.metricas("ASML", 0.15, as_of)
        k_rd, k_sga = m.get("k_rd", 0), m.get("k_sga", 0)
        b_ind = BT.beta_industria(PARES, mes)[0]
        b_own = BT.beta_industria(["ASML"], mes)[0]
        fila = dict(fecha=mes, tipo=TIPO.get(mes, "marzo (post 20-F)"), ejercicio=fy, precio=precio,
                    pe_trailing=precio / (ni * fx / acciones) if ni else None, g1_base=g5, margen_med=float(np.median(marg)),
                    inv=inv, rf=rf, roic_mediano=m.get("roic_mediano"), beta_ind=b_ind, beta_propia=b_own)
        for var, cap_fn in (("regla", lambda: V.cap_regla(m, "costos_cambio")[0]), ("cap20", lambda: 20)):
            cap = cap_fn()
            f = Ficha(ticker="ASML", nombre="ASML", modelo="FCF", precio=precio, acciones=acciones, ventas=ventas[-1] * fx,
                      ebit=s["ebit"][fy] * fx, deuda=deuda * fx, caja=caja * fx, beta=b_ind if cap >= 20 else b_own, tasa=0.15, inv=inv,
                      fecha_datos=as_of, escenarios=[
                          S("Bajista", 0.25, max(g5 - 0.03, 0), 0.03, margen=float(np.quantile(marg, 0.25)), anios_margen=2),
                          S("Base", 0.50, g5, 0.04, margen=float(np.median(marg)), anios_margen=3),
                          S("Alcista", 0.25, g5 + 0.03, 0.05, margen=float(np.quantile(marg, 0.75)), anios_margen=3)])
            with contextlib.redirect_stdout(io.StringIO()):
                r = calcular_v2(f, rf, cap, k_rd, k_sga)["v2"]
            fila.update({f"cap_{var}": cap, f"valor_{var}": r["valor_esperado"], f"upside_{var}": r["upside_esperado"],
                         f"veredicto_{var}": r["veredicto"]})
        for h in (12, 36):
            q = p + h
            if q in px["ASML"].index and q in px["SPY"].index:
                ra = px["ASML"].loc[q, "adjclose"] / px["ASML"].loc[p, "adjclose"] - 1
                rs = px["SPY"].loc[q, "adjclose"] / px["SPY"].loc[p, "adjclose"] - 1
                fila.update({f"asml_{h}m": ra, f"spy_{h}m": rs, f"exceso_{h}m": ra - rs})
        filas.append(fila)
    D = pd.DataFrame(filas)
    os.makedirs(OUT, exist_ok=True)
    D.to_csv(os.path.join(OUT, "asml_pit.csv"), index=False)
    pd.set_option("display.width", 250)
    print(D[["fecha", "tipo", "ejercicio", "precio", "pe_trailing", "g1_base", "margen_med", "inv", "roic_mediano", "cap_regla",
             "upside_regla", "upside_cap20", "beta_ind", "beta_propia", "exceso_12m", "exceso_36m"]].round(3).to_string(index=False))
    return D


if __name__ == "__main__":
    main()
