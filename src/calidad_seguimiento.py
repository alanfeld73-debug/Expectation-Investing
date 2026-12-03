"""Seguimiento de la estrategia calidad + upside (PREREGISTRO_CALIDAD.md).

Uso: python calidad_seguimiento.py [fecha de la cartera]  -> resultados/calidad/seguimiento.json
Retorno total con precios diarios ajustados de Yahoo desde el cierre de la fecha de armado; compra y mantenimiento con
pesos iguales, 20 pb de costo de entrada. Referencias: SPY, RSP y el universo de calidad con pesos iguales.
"""
import datetime as dt
import json
import os
import sys
import time
import urllib.request

import pandas as pd

from pit import ROOT

OUT = os.path.join(ROOT, "resultados", "calidad")
CACHE = os.path.join(ROOT, "data", "calidad")
COSTO = 0.002


def diario(t, desde):
    os.makedirs(CACHE, exist_ok=True)
    path = os.path.join(CACHE, f"{t}_{dt.date.today()}.json")
    if not os.path.exists(path):
        p1 = int(pd.Timestamp(desde).timestamp()) - 86400 * 3
        url = (f"https://query2.finance.yahoo.com/v8/finance/chart/{t.replace('.', '-')}?period1={p1}"
               f"&period2={int(time.time())}&interval=1d&events=div,split")
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        try:
            body = urllib.request.urlopen(req, timeout=30).read()
        except Exception:
            return None
        open(path, "wb").write(body)
        time.sleep(0.1)
    try:
        r = json.load(open(path))["chart"]["result"][0]
        s = pd.Series(r["indicators"]["adjclose"][0]["adjclose"], index=pd.to_datetime(r["timestamp"], unit="s").normalize())
    except (KeyError, IndexError, TypeError):
        return None
    return s.dropna().groupby(level=0).last()


def cartera_valor(tickers, desde):
    series = {t: diario(t, desde) for t in tickers}
    P = pd.DataFrame({t: s for t, s in series.items() if s is not None}).sort_index()
    P = P[P.index >= pd.Timestamp(desde)]
    if P.empty:
        return None, []
    base = P.iloc[0]
    rel = (P / base).ffill()   # si una acción deja de cotizar, queda en su último valor
    faltan = [t for t in tickers if t not in P.columns]
    return rel.mean(axis=1) * (1 - COSTO), faltan


def main(fecha):
    meta = json.load(open(os.path.join(OUT, f"cartera_{fecha}.json")))
    curvas, faltan = {}, {}
    for nombre, tks in (("Cartera calidad + upside", meta["cartera"]), ("Universo de calidad (pesos iguales)", meta["universo_calidad"])):
        curvas[nombre], faltan[nombre] = cartera_valor(tks, fecha)
    for b in ("SPY", "RSP"):
        s = diario(b, fecha)
        s = s[s.index >= pd.Timestamp(fecha)]
        curvas[b] = s / s.iloc[0]
    C = pd.DataFrame(curvas).dropna()
    res = dict(fecha_armado=fecha, ultima_fecha=str(C.index.max().date()), dias=len(C) - 1,
               retorno={k: float(C[k].iloc[-1] - 1) for k in C}, faltan=faltan,
               curva={str(i.date()): {k: float(v) for k, v in r.items()} for i, r in C.iterrows()})
    json.dump(res, open(os.path.join(OUT, "seguimiento.json"), "w"), indent=1)
    print(json.dumps({k: res[k] for k in ("fecha_armado", "ultima_fecha", "dias", "retorno", "faltan")}, indent=1))
    return res


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "2026-12-03")
