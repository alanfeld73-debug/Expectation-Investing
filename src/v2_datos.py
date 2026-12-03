"""Datos de la versión 2 (PREREGISTRO_V2.md): ROIC histórico e intensidad de intangibles por compañía, desde la SEC.

metricas(ticker, tasa) -> dict con roic_mediano, frac_12, frac_15, n_anios, k_rd, k_sga, moneda. Usa companyfacts
(us-gaap o ifrs-full) de 10-K/20-F/40-F, últimos 10 ejercicios. None si la compañía no presenta en la SEC.
"""
import datetime as dt

import numpy as np

import sec

TAGS = {
    "revenue": [("us-gaap", t) for t in ("Revenues", "RevenueFromContractWithCustomerExcludingAssessedTax", "SalesRevenueNet",
                                         "RevenueFromContractWithCustomerIncludingAssessedTax")] + [("ifrs-full", "Revenue")],
    "ebit": [("us-gaap", "OperatingIncomeLoss"), ("ifrs-full", "ProfitLossFromOperatingActivities")],
    "pretax": [("us-gaap", "IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest"),
               ("ifrs-full", "ProfitLossBeforeTax")],
    "interest": [("us-gaap", "InterestExpense"), ("ifrs-full", "FinanceCosts")],
    "assets": [("us-gaap", "Assets"), ("ifrs-full", "Assets")],
    "cash": [("us-gaap", "CashAndCashEquivalentsAtCarryingValue"), ("ifrs-full", "CashAndCashEquivalents")],
    "st_invest": [("us-gaap", "ShortTermInvestments"), ("us-gaap", "MarketableSecuritiesCurrent"),
                  ("us-gaap", "AvailableForSaleSecuritiesDebtSecuritiesCurrent")],
    "liab_cur": [("us-gaap", "LiabilitiesCurrent"), ("ifrs-full", "CurrentLiabilities")],
    "debt_cur": [("us-gaap", "LongTermDebtCurrent"), ("us-gaap", "DebtCurrent"), ("us-gaap", "ShortTermBorrowings"),
                 ("ifrs-full", "CurrentPortionOfLongtermBorrowings"), ("ifrs-full", "ShorttermBorrowings")],
    "rd": [("us-gaap", "ResearchAndDevelopmentExpense"), ("us-gaap", "ResearchAndDevelopmentExpenseExcludingAcquiredInProcessCost"),
           ("ifrs-full", "ResearchAndDevelopmentExpense")],
    "sga": [("us-gaap", "SellingGeneralAndAdministrativeExpense"), ("ifrs-full", "SellingGeneralAndAdministrativeExpense")],
    # SG&A informado en partes (misma partida): ventas y marketing + generales y administrativos
    "sm": [("us-gaap", "SellingAndMarketingExpense"), ("us-gaap", "MarketingAndAdvertisingExpense"), ("us-gaap", "MarketingExpense"),
           ("ifrs-full", "DistributionCosts"), ("ifrs-full", "SellingExpense")],
    "ga": [("us-gaap", "GeneralAndAdministrativeExpense"), ("ifrs-full", "AdministrativeExpense")],
}
FLUJOS = {"revenue", "ebit", "pretax", "interest", "rd", "sga", "sm", "ga"}
FORMS = {"10-K", "10-K/A", "20-F", "20-F/A", "40-F", "40-F/A"}


def _serie(facts, campo, moneda, as_of=None):
    """{año fiscal (cierre): valor}: une los tags por año (gana el de mayor prioridad que tenga dato ese año)."""
    total = {}
    for tax, tag in TAGS[campo]:
        items = facts.get(tax, {}).get(tag, {}).get("units", {}).get(moneda, [])
        out = {}
        for x in items:
            if x.get("form") not in FORMS or (as_of is not None and x["filed"] > as_of):
                continue
            if campo in FLUJOS:
                if "start" not in x:
                    continue
                d = (dt.date.fromisoformat(x["end"]) - dt.date.fromisoformat(x["start"])).days
                if not 350 <= d <= 380:
                    continue
            elif "start" in x:
                continue
            prev = out.get(x["end"])
            if prev is None or x["filed"] > prev[1]:
                out[x["end"]] = (x["val"], x["filed"])
        for k, (v, _) in out.items():
            total.setdefault(k, v)
    return total


def _moneda(facts):
    for tax, tag in TAGS["revenue"]:
        units = facts.get(tax, {}).get(tag, {}).get("units", {})
        if units:
            return max(units, key=lambda u: len(units[u]))
    return "USD"


def metricas(ticker, tasa=0.21, as_of=None):
    """as_of (AAAA-MM-DD): solo datos presentados hasta esa fecha (sin look-ahead)."""
    c = sec.cik(ticker)
    if c is None:
        return None
    try:
        facts = sec.companyfacts(c)["facts"]
    except Exception:
        return None
    mon = _moneda(facts)
    s = {k: _serie(facts, k, mon, as_of) for k in TAGS}
    anios = sorted(s["revenue"])[-10:]
    roics = []
    for y in anios:
        ebit = s["ebit"].get(y)
        if ebit is None and y in s["pretax"]:
            ebit = s["pretax"][y] + (s["interest"].get(y) or 0)
        a, lc = s["assets"].get(y), s["liab_cur"].get(y)
        if ebit is None or a is None or lc is None:
            continue
        cap = a - (s["cash"].get(y) or 0) - (s["st_invest"].get(y) or 0) - (lc - (s["debt_cur"].get(y) or 0))
        if cap > 0:
            roics.append(ebit * (1 - tasa) / cap)
    out = dict(moneda=mon, n_anios=len(roics))
    if len(roics) >= 6:
        r = np.array(roics)
        out.update(roic_mediano=float(np.median(r)), frac_12=float((r >= 0.12).mean()), frac_15=float((r >= 0.15).mean()))
    if anios:
        y = anios[-1]
        v = s["revenue"][y]
        rd = s["rd"].get(y) or 0.0
        sga = s["sga"].get(y) or ((s["sm"].get(y) or 0.0) + (s["ga"].get(y) or 0.0))
        # Control de antigüedad: con el último ejercicio de hace más de 2 años (p.ej. NBIS, datos de la época de Yandex)
        # la intensidad no representa a la compañía actual y queda en 0.
        hoy = dt.date.fromisoformat(as_of) if as_of else dt.date.today()
        reciente = dt.date.fromisoformat(y) >= hoy - dt.timedelta(days=730)
        if v and v > 0 and reciente:
            out.update(k_rd=rd / v, k_sga=0.30 * sga / v, fy=y)
        else:
            out.update(k_rd=0.0, k_sga=0.0, fy=y, nota_k="último ejercicio en la SEC de hace más de 2 años")
    return out


def cap_regla(m, ventaja=None):
    """CAP en años según PREREGISTRO_V2.md. ventaja: None, 'red' o 'costos_cambio'."""
    if not m or "roic_mediano" not in m:
        return 10, "sin datos suficientes en la SEC"
    r, f12, f15 = m["roic_mediano"], m["frac_12"], m["frac_15"]
    if r >= 0.50 and f15 >= 0.9 and ventaja == "red":
        return 25, f"ROIC mediano {r:.0%}, efecto de red"
    if r >= 0.30 and f15 >= 0.9 and ventaja in ("red", "costos_cambio"):
        return 20, f"ROIC mediano {r:.0%}, ventaja: {ventaja}"
    if r >= 0.20 and f12 >= 0.8:
        return 15, f"ROIC mediano {r:.0%}"
    return 10, f"ROIC mediano {r:.0%}: no alcanza 20% sostenido"
