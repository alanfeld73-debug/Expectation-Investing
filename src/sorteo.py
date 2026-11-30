"""Sorteo reproducible de candidatos del quintil 1 (sin sesgo de quien elige).

Uso: python sorteo.py [n] [semilla]  -> resultados/sorteo_<fecha del screen>.json

Procedimiento: se toman las compañías del quintil 1 del screen (data/screen_sp500.csv, sin marcas [revisar]), se
ordenan por ticker y se recorren en un orden aleatorio con la semilla dada; se acepta cada compañía cuyo sector
todavía no está en la muestra, hasta juntar n. Cada compañía tiene la misma chance de salir primero, así que los
sectores con más compañías en el Q1 tienen más chance de entrar, pero nunca se repite sector.
"""
import json
import os
import sys

import numpy as np
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def sortear(n=5, semilla=20261130):
    d = pd.read_csv(os.path.join(ROOT, "data", "screen_sp500.csv"))
    q1 = d[d.quintil == 1].sort_values("ticker").reset_index(drop=True)
    orden = np.random.default_rng(semilla).permutation(len(q1))
    elegidas, sectores = [], set()
    for i in orden:
        r = q1.loc[i]
        if r.sector not in sectores:
            elegidas.append(r)
            sectores.add(r.sector)
        if len(elegidas) == n:
            break
    out = pd.DataFrame(elegidas)[["ticker", "nombre", "sector", "brecha", "g_impl", "g_ref", "mcap_bn"]]
    meta = dict(semilla=semilla, n=n, universo=len(q1), fecha_screen=str(d.rf_fecha.iloc[0]),
                procedimiento="permutación aleatoria del Q1 ordenado por ticker; una compañía por sector")
    return out, meta


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    semilla = int(sys.argv[2]) if len(sys.argv) > 2 else 20261130
    out, meta = sortear(n, semilla)
    path = os.path.join(ROOT, "resultados", "sorteo_piloto.json")
    with open(path, "w") as f:
        json.dump(dict(meta, elegidas=out.round(4).to_dict("records")), f, indent=1, ensure_ascii=False)
    print(json.dumps(meta, ensure_ascii=False))
    print(out.round(3).to_string(index=False))
