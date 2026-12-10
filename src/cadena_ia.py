"""Cadena de valor de la IA (lámina de CEDEARs del usuario, 10 eslabones): brecha del screen con precios de hoy.

Mismo modelo que la corrida cruda del S&P 500 (screen_sp500.construir: consenso año 1, desaceleración hacia el base
rate, defaults de tasa e inversión por sector GICS, Utilities con el modelo EQUITY). Se agrega la ficha v2 cuando
existe (valor de la ficha / precio de hoy). Salida: data/cadena_ia.csv y resultados/cadena_ia/cadena_ia.html.
Uso: python cadena_ia.py
"""
import datetime as dt
import json
import os
import urllib.request
from types import SimpleNamespace

import numpy as np
import pandas as pd

import defaults_sector as DS
import expectations_screen as E
import rates
import screen_sp500 as S5
from baserates import prob
from pit import ROOT, universo

CADENA = [
    ("1. Generación", "Utilities", ["CEG", "VST", "TLN", "NEE", "CCJ", "OKLO", "NRG"]),
    ("2. Equipamiento", "Industrials", ["GEV", "JCI", "HON", "CAT", "SIEGY", "VRT", "ETN", "PWR", "EMR", "TT", "MOD", "NVT"]),
    ("3. Fabricación", "Information Technology", ["TSM", "ASML", "AMAT", "LRCX", "KLAC"]),
    ("4. Aceleradores", "Information Technology", ["NVDA", "AVGO", "AMD", "ARM"]),
    ("5. Memoria", "Information Technology", ["SKHY", "SMSN", "MU"]),
    ("6. Redes", "Information Technology", ["ANET", "MRVL", "CSCO", "ALAB", "GLW", "CIEN", "COHR", "LITE", "FN", "AAOI", "CRDO"]),
    ("7. Servidores", "Information Technology", ["DELL", "CLS", "SMCI", "FLEX", "JBL"]),
    ("8. Nube", "Information Technology", ["MSFT", "AMZN", "GOOGL", "ORCL", "META", "NBIS", "CRWV", "IREN"]),
    ("9. Modelos", "Information Technology", ["ANT", "OpenAI"]),
    ("10. Aplicación", "Information Technology", ["PLTR", "SNOW", "CRM", "NOW", "ADBE", "CRWD", "PANW", "TEAM", "IBM", "APP", "DDOG",
                                                  "SNPS", "CDNS"]),
]
SECTOR_PROPIO = {"CCJ": "Energy", "AMZN": "Consumer Discretionary", "GOOGL": "Communication Services",
                 "META": "Communication Services"}
COREA = {"SKHY": "KRX:000660", "SMSN": "KRX:005930"}   # SK Hynix y Samsung: datos en KRW (la brecha es un cociente)
NO_COTIZA = {"ANT": "Anthropic no cotiza (la lámina muestra un CEDEAR que no encontré)", "OpenAI": "no cotiza"}
EXTRA = ["description", "price_52_week_high", "Perf.1M", "Perf.3M"]
FICHAS = {t: (t.lower(), "10-dic") for t in ["CRDO", "CIEN", "AAOI", "LITE", "COHR", "MU"]} | {"ASML": ("asml", "3-dic")}


def tv(tickers):
    path = os.path.join(E.DATA, f"tv_cadena_ia_{dt.date.today():%Y-%m-%d}.json")
    if os.path.exists(path):
        return json.load(open(path))
    cols = ["name"] + E.COLS + EXTRA
    out = {}
    body = {"filter": [{"left": "name", "operation": "in_range", "right": tickers}], "columns": cols, "range": [0, 500],
            "markets": ["america"]}
    req = urllib.request.Request("https://scanner.tradingview.com/america/scan", data=json.dumps(body).encode(),
                                 headers={"User-Agent": "Mozilla/5.0", "Content-Type": "application/json"})
    for x in json.load(urllib.request.urlopen(req, timeout=60))["data"]:
        d = dict(zip(cols, x["d"]))
        # Una fila por ticker: la de mayor market cap (evita listados duplicados en otras bolsas u OTC)
        if d["name"] not in out or (d.get("market_cap_basic") or 0) > (out[d["name"]].get("market_cap_basic") or 0):
            out[d["name"]] = dict(d, tv_symbol=x["s"])
    body = {"symbols": {"tickers": list(COREA.values())}, "columns": cols}
    req = urllib.request.Request("https://scanner.tradingview.com/korea/scan", data=json.dumps(body).encode(),
                                 headers={"User-Agent": "Mozilla/5.0", "Content-Type": "application/json"})
    inv = {v: k for k, v in COREA.items()}
    for x in json.load(urllib.request.urlopen(req, timeout=60))["data"]:
        out[inv[x["s"]]] = dict(zip(cols, x["d"]), tv_symbol=x["s"])
    json.dump(out, open(path, "w"))
    return out


def margen_ciclo(t, n=10):
    """Mediana del margen EBIT de los últimos n ejercicios en la SEC (10-K/20-F/40-F). None si no hay datos."""
    import contextlib, io
    import sec
    import v2_datos as V
    with contextlib.redirect_stdout(io.StringIO()):
        c = sec.cik(t)
        if c is None:
            return None
        try:
            facts = sec.companyfacts(c)["facts"]
        except Exception:
            return None
    mon = V._moneda(facts)
    rev, ebit = V._serie(facts, "revenue", mon), V._serie(facts, "ebit", mon)
    m = [ebit[y] / rev[y] for y in sorted(rev)[-n:] if y in ebit and rev[y]]
    return float(np.median(m)) if len(m) >= 5 else None


def ficha_valor(t):
    if t in FICHAS:
        d, fecha = FICHAS[t]
        j = json.load(open(os.path.join(ROOT, "resultados", d, f"{d}.json")))
        return j["v2"]["valor"], f"ficha v2 {fecha}"
    for f, fecha in [("v2/v2.csv", "v2 fines de nov")]:
        df = pd.read_csv(os.path.join(ROOT, "resultados", f)).set_index("ticker")
        if t in df.index:
            return df.loc[t, "valor_v2"], f"ficha {fecha}"
    return None, ""


def main():
    E.RF, E.RF_DATE, _ = rates.rf10()
    co, sec = DS.main()
    sec_by, co_by = sec.set_index("sector"), co.set_index("ticker")
    u = universo().set_index("ticker")
    todos = [t for _, _, ts in CADENA for t in ts if t not in NO_COTIZA and t not in COREA]
    data = tv(todos)
    rows = []
    for capa, sect_def, ts in CADENA:
        for t in ts:
            base = dict(capa=capa, ticker=t)
            if t in NO_COTIZA:
                rows.append(dict(base, nota=NO_COTIZA[t]))
                continue
            d = data.get(t)
            if d is None:
                rows.append(dict(base, nota="no vino en TradingView"))
                continue
            sector = u.loc[t, "sector"] if t in u.index else SECTOR_PROPIO.get(t, sect_def)
            subind = u.loc[t, "subindustria"] if t in u.index else ""
            r = SimpleNamespace(ticker=t, sector=sector, subindustria=subind)
            cm = co_by.loc[t].to_dict() if t in co_by.index else None
            c, flags = S5.construir(r, d, sec_by.loc[sector], cm)
            alto, p = d.get("price_52_week_high"), d.get("close")
            base.update(nombre=d.get("description"), sector=sector, precio=p, mcap_bn=(d.get("market_cap_basic") or 0) / 1e9,
                        desde_max=(p / alto - 1) if alto and p else None, perf_1m=(d.get("Perf.1M") or 0) / 100,
                        perf_3m=(d.get("Perf.3M") or 0) / 100)
            fv, fsrc = ficha_valor(t)
            if fv is not None and p:
                base.update(ficha_valor=fv, ficha_upside=fv / p - 1, ficha_fuente=fsrc)
            if c is None:
                rows.append(dict(base, nota="; ".join(flags)))
                continue
            # Año 1 sobre el TTM: si el TTM ya superó al último ejercicio, el consenso del próximo ejercicio se mide contra
            # el TTM (fwd / TTM - 1) para no contar dos veces el crecimiento ya ocurrido (NVDA, DELL, TSM, SMCI...).
            ttm, fy, fwd = d.get("total_revenue_ttm"), d.get("total_revenue_fy"), d.get("revenue_forecast_next_fy")
            if c.model == "FCF" and ttm and fy and fwd and ttm > fy * 1.02:
                c.g_ref = float(np.clip(fwd / ttm - 1, -0.10, 0.60))
            g_term = prob(c.sales0, 0.0, c.g_hist)[2] if c.sales0 > 0 else None
            c.g_term = float(np.clip(g_term, *S5.G_TERM_CLIP)) if g_term is not None else None
            v = c.value_per_share(c.fade_path())
            # Normalización (regla fija para las marcadas [revisar] con EBIT > 0): el margen converge en 3 años a la
            # mitad entre el actual y la mediana de 10 ejercicios, para no proyectar márgenes de pico del ciclo de IA.
            v_norm, med = None, None
            if "[revisar]" in "; ".join(flags) and c.model == "FCF" and c.m0 > 0:
                med = margen_ciclo(t)
                if med is not None:
                    c.m_target, c.ramp = min(c.m0, (c.m0 + med) / 2), 3
                    v_norm = c.value_per_share(c.fade_path())
                    c.m_target, c.ramp = c.m0, 0
                else:
                    v_norm = v   # sin 5 ejercicios en la SEC: queda sin normalizar (se marca en la fuente)
            gi = c.implied_g() if c.m0 > 0 or c.model == "EQUITY" else None
            rows.append(dict(base, modelo=c.model, margen_ebit=c.m0 if c.model == "FCF" else None, g_ref=c.g_ref, g_impl=gi,
                             wacc=c.ke if c.model == "EQUITY" else c.wacc, v_fade=v, brecha=v / c.price - 1,
                             margen_10a=med, brecha_norm=(v_norm / c.price - 1) if v_norm is not None else None,
                             nota="; ".join(flags)))
    df = pd.DataFrame(rows)
    # Brecha de decisión: la de la ficha v2 cuando existe (normalizada a mano), si no la del screen
    marc = df.nota.fillna("").str.contains("[revisar]", regex=False)
    ebit_neg = df.nota.fillna("").str.contains("EBIT ≤ 0", regex=False)
    df["brecha_final"] = np.where(df.ficha_upside.notna(), df.ficha_upside,
                         np.where(~marc, df.brecha, np.where(ebit_neg, np.nan, df.brecha_norm)))
    df["fuente"] = np.where(df.ficha_upside.notna(), df.ficha_fuente,
                   np.where(~marc & df.brecha.notna(), "screen",
                   np.where(df.brecha_norm.notna() & ~ebit_neg & df.margen_10a.isna(), "screen sin normalizar (sin historia)",
                   np.where(df.brecha_norm.notna() & ~ebit_neg, "screen normalizado", "sin valuación"))))
    df.to_csv(os.path.join(E.DATA, "cadena_ia.csv"), index=False)
    return df


if __name__ == "__main__":
    df = main()
    pagina(df)
    pd.set_option("display.width", 250)
    print(df[["capa", "ticker", "precio", "desde_max", "perf_1m", "g_ref", "margen_ebit", "brecha", "margen_10a", "brecha_norm", "ficha_upside", "brecha_final", "fuente"]].round(3).to_string())


NO_CONFIABLE = {"SKHY": "memoria en el pico sin historia en la SEC para normalizar el margen (la ficha de MU, con ciclo, da −25%)",
                "SMSN": "memoria en el pico sin historia en la SEC para normalizar (y conglomerado: celulares, pantallas)",
                "SMCI": "EV/EBIT ~3x: el precio descuenta riesgo contable y de gobierno que el screen no ve"}


def pagina(df):
    import piloto as P
    df = df.copy()
    df.loc[df.ticker.isin(NO_CONFIABLE), "fuente"] = "no confiable"
    ok = df.brecha_final.notna() & ~df.ticker.isin(NO_CONFIABLE)
    med = df[ok].groupby("capa").brecha_final.median().sort_values(ascending=False)
    orden = list(med.index) + [c for c, _, _ in CADENA if c not in med.index]
    filas_cap, bloques = "", ""
    for i, capa in enumerate(orden, 1):
        g = df[df.capa == capa].copy()
        g["k"] = g.brecha_final.where(~g.ticker.isin(NO_CONFIABLE))
        g = g.sort_values("k", ascending=False, na_position="last")
        n_ok = int(g.k.notna().sum())
        mejor = g.iloc[0] if n_ok else None
        m = med.get(capa)
        filas_cap += (f"<tr><td class='r num'>{i}</td><td><a href='#c{i}'>{capa}</a></td><td class='r num'>"
                      f"{P.pct(m) if m == m and m is not None else '—'}</td><td class='r num'>{n_ok}</td><td>"
                      f"{(mejor.ticker + ' ' + P.pct(mejor.k)) if mejor is not None else '—'}</td></tr>")
        filas = ""
        for j, r in enumerate(g.itertuples(), 1):
            b = r.k if r.k == r.k else None
            cls = "pos" if b is not None and b >= 0.2 else ("neg" if b is not None and b < 0 else "")
            nota = NO_CONFIABLE.get(r.ticker) or (NO_COTIZA.get(r.ticker) or "")
            if not nota and isinstance(r.nota, str) and "EBIT ≤ 0" in r.nota and r.fuente == "sin valuación":
                nota = "EBIT ≤ 0: el screen no la valúa"
            filas += (f"<tr><td class='r num'>{j if b is not None else ''}</td><td><b>{r.ticker}</b></td><td>{r.nombre if isinstance(r.nombre, str) else ''}</td>"
                      f"<td class='r num'>{P.num(r.precio) if r.precio == r.precio else '—'}</td>"
                      f"<td class='r num'>{P.pct(r.desde_max) if r.desde_max == r.desde_max else '—'}</td>"
                      f"<td class='r num'><span class='{cls}'>{P.pct(b) if b is not None else '—'}</span></td>"
                      f"<td>{r.fuente}</td><td>{nota}</td></tr>")
        bloques += (f"<section class='panel' id='c{i}'><h3>{i}. {capa.split('. ', 1)[1]} <span class='note'>mediana "
                    f"{P.pct(m) if m == m and m is not None else '—'}</span></h3><div class='scroll'><table><thead><tr><th class='r'>#</th>"
                    f"<th>Ticker</th><th>Compañía</th><th class='r'>Precio</th><th class='r'>Desde máx. 52s</th><th class='r'>Brecha</th>"
                    f"<th>Fuente</th><th>Nota</th></tr></thead><tbody>{filas}</tbody></table></div></section>")
    estilo = open(os.path.join(ROOT, "resultados", "opticas", "fichas.html")).read().split("<style>")[1].split("</style>")[0]
    html = f"""<title>Cadena de valor de la IA</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap">
<style>{estilo}</style>
<div class="wrap">
  <header>
    <div class="eyebrow">Expectations Investing · {dt.date.today():%d-%m-%Y} · precios después de la corrección de noviembre</div>
    <h1>Cadena de valor de la IA: dónde queda valor</h1>
    <p class="lede">Los 10 eslabones de la lámina ordenados por la mediana de la brecha (valor / precio − 1) y, dentro de cada uno, las
      compañías de mayor a menor brecha. Brecha de la ficha v2 cuando existe; si no, la del screen del S&amp;P 500 con precios de hoy.
      Compra = brecha de 20% o más.</p>
  </header>
  <section class="panel"><h3>Eslabones</h3><div class="scroll"><table><thead><tr><th class="r">#</th><th>Eslabón</th>
    <th class="r">Mediana de brecha</th><th class="r">Valuadas</th><th>La de más valor</th></tr></thead><tbody>{filas_cap}</tbody></table></div>
    <p class="note">Screen: consenso del próximo ejercicio medido contra el TTM, desaceleración hacia el base rate, tasa e inversión por
      sector, ventaja de 10 años, beta acotada 0,8-1,8, Utilities con el modelo de equity. Normalización (las marcadas por
      hipercrecimiento): el margen EBIT converge en 3 años a la mitad entre el actual y la mediana de 10 ejercicios de la SEC. Fichas
      v2 al 10-dic (CRDO, CIEN, AAOI, LITE, COHR, MU), 3-dic (ASML) y fines de noviembre (CEG, VST, TLN, NBIS), contra el precio de hoy.
      El screen es una primera lectura: antes de comprar, ficha completa.</p></section>
  {bloques}
</div>
"""
    os.makedirs(os.path.join(ROOT, "resultados", "cadena_ia"), exist_ok=True)
    open(os.path.join(ROOT, "resultados", "cadena_ia", "cadena_ia.html"), "w").write(html)
    return med
