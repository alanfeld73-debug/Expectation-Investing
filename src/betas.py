"""Beta de la industria: mediana de las betas de 60 meses (retornos mensuales vs SPY, Yahoo) de un grupo de pares.

Convención (2026-12-03, aprobada por el usuario): en compañías con ventaja documentada (CAP >= 20 por la regla v2) se usa
la beta de la industria en lugar de la propia, con el mismo acotamiento 0,8-1,8.
"""
import numpy as np
import pandas as pd

import precios as P


def beta_industria(pares, hasta, meses=60):
    rets = {}
    for t in list(pares) + ["SPY"]:
        df = P.a_tabla(t, P.bajar(t))
        if df is not None:
            rets[t] = df.set_index("mes")["adjclose"].pct_change()
    R = pd.DataFrame(rets)
    R = R[R.index <= pd.Period(hasta, "M")].tail(meses)
    betas = {}
    for t in pares:
        if t in R:
            x = R[[t, "SPY"]].dropna()
            if len(x) >= 36:
                betas[t] = float(np.cov(x[t], x["SPY"])[0, 1] / x["SPY"].var())
    return float(np.median(list(betas.values()))), betas
