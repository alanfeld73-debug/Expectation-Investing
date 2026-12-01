"""Base point-in-time de fundamentals (SEC companyfacts) para el universo.

Uso:  python pit.py            -> descarga (con caché) y arma data/pit/facts.parquet

Cada fila es un dato tal como fue presentado: (cik, ticker, campo, tag, unidad, inicio, cierre, valor,
formulario, fy, fp, fecha de presentación, accn). El campo `filed` permite reconstruir qué sabía el
mercado en cada fecha (sin look-ahead): para una fecha D, usar solo filas con filed <= D.
Desde 2005 en adelante (fecha de cierre); en la práctica, desde 2007.
"""
import os
import sys

import pandas as pd

import sec

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data", "pit", "facts.parquet")
UNIVERSO = os.path.join(ROOT, "data", "universo", "constituents.csv")
DESDE = "2005-01-01"   # el primer 10-K en XBRL (FY2009) trae comparativos desde 2007

# campo normalizado -> tags XBRL en orden de prioridad (se guardan todos; la prioridad se aplica al usar)
CAMPOS = {
    "revenue": ["Revenues", "RevenueFromContractWithCustomerExcludingAssessedTax", "SalesRevenueNet",
                "RevenueFromContractWithCustomerIncludingAssessedTax", "RevenuesNetOfInterestExpense",
                # Etiquetas previas a ASC 606 (2018), con menor prioridad:
                "SalesRevenueGoodsNet", "SalesRevenueServicesNet"],
    "interest": ["InterestExpense", "InterestExpenseDebt", "InterestAndDebtExpense", "InterestExpenseNonoperating"],
    "ebit": ["OperatingIncomeLoss"],
    "pretax": ["IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest",
               "IncomeLossFromContinuingOperationsBeforeIncomeTaxesMinorityInterestAndIncomeLossFromEquityMethodInvestments",
               "IncomeLossFromContinuingOperationsBeforeIncomeTaxesDomestic"],
    "tax": ["IncomeTaxExpenseBenefit"],
    "net_income": ["NetIncomeLoss", "ProfitLoss"],
    "capex": ["PaymentsToAcquirePropertyPlantAndEquipment", "PaymentsToAcquireProductiveAssets",
              "PaymentsToAcquireOilAndGasPropertyAndEquipment", "PaymentsToAcquireOilAndGasProperty"],
    # Se suman al capex (son conceptos distintos, no alternativos):
    "capex_sw": ["PaymentsToDevelopSoftware"],
    "capex_re": ["PaymentsToAcquireRealEstate", "PaymentsToDevelopRealEstateAssets", "PaymentsForCapitalImprovements"],
    "amort_intang": ["AmortizationOfIntangibleAssets"],
    "da": ["DepreciationDepletionAndAmortization", "DepreciationAndAmortization",
           "DepreciationAmortizationAndAccretionNet", "Depreciation"],
    "acquisitions": ["PaymentsToAcquireBusinessesNetOfCashAcquired"],
    "sbc": ["ShareBasedCompensation", "AllocatedShareBasedCompensationExpense"],
    "assets_cur": ["AssetsCurrent"],
    "liab_cur": ["LiabilitiesCurrent"],
    "cash": ["CashAndCashEquivalentsAtCarryingValue",
             "CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents"],
    "st_invest": ["ShortTermInvestments", "MarketableSecuritiesCurrent", "AvailableForSaleSecuritiesDebtSecuritiesCurrent"],
    "debt_cur": ["LongTermDebtCurrent", "DebtCurrent", "ShortTermBorrowings", "CommercialPaper"],
    "debt_lt": ["LongTermDebtNoncurrent", "LongTermDebt", "LongTermDebtAndCapitalLeaseObligations"],
    "equity": ["StockholdersEquity",
               "StockholdersEquityIncludingPortionAttributableToNoncontrollingInterest"],
    # Versión 2 (PREREGISTRO_V2.md): capital empleado e intangibles
    "assets": ["Assets"],
    "rd": ["ResearchAndDevelopmentExpense", "ResearchAndDevelopmentExpenseExcludingAcquiredInProcessCost"],
    "sga": ["SellingGeneralAndAdministrativeExpense"],
    "shares_dil": ["WeightedAverageNumberOfDilutedSharesOutstanding",
                   "WeightedAverageNumberOfShareOutstandingBasicAndDiluted"],
}
TAG2CAMPO = {t: c for c, tags in CAMPOS.items() for t in tags}
DEI = {"EntityCommonStockSharesOutstanding": "shares_out"}
# CIK predecesores cuya historia se agrega al ticker actual (reorganizaciones bajo un holding nuevo).
PREDECESORES = {"XOM": [34088]}   # 2026: Exxon Mobil pasó a un holding con CIK nuevo (2115436)


def extraer(cik, ticker):
    rows = []
    for c in [cik] + PREDECESORES.get(ticker, []):
        rows += _extraer_cik(c, ticker)
    return rows


def _extraer_cik(cik, ticker):
    facts = sec.companyfacts(cik)["facts"]
    rows = []
    for tax, mapa in (("us-gaap", TAG2CAMPO), ("dei", DEI)):
        for tag, campo in mapa.items():
            for unit, items in facts.get(tax, {}).get(tag, {}).get("units", {}).items():
                for x in items:
                    if x["end"] < DESDE:
                        continue
                    rows.append((cik, ticker, campo, tag, unit, x.get("start"), x["end"], x["val"],
                                 x.get("form"), x.get("fy"), x.get("fp"), x.get("filed"), x.get("accn")))
    return rows


def universo():
    u = pd.read_csv(UNIVERSO)
    u = u.rename(columns={"Symbol": "ticker", "Security": "nombre", "GICS Sector": "sector",
                          "GICS Sub-Industry": "subindustria", "CIK": "cik"})
    return u[["ticker", "nombre", "sector", "subindustria", "cik"]]


def universo_completo():
    """Lista actual + universo histórico del backtest (si existe), sin duplicados."""
    u = universo()[["ticker", "cik"]]
    bt = os.path.join(ROOT, "data", "universo", "universo_bt.csv")
    if os.path.exists(bt):
        b = pd.read_csv(bt).dropna(subset=["ticker"])[["ticker", "cik"]]
        u = pd.concat([u, b]).drop_duplicates("ticker")
    return u.astype({"cik": int})


def main():
    u = universo_completo()
    rows, fallas = [], []
    for i, r in enumerate(u.itertuples(), 1):
        try:
            rows += extraer(int(r.cik), r.ticker)
        except Exception as e:
            fallas.append((r.ticker, str(e)[:80]))
        if i % 50 == 0:
            print(f"[pit] {i}/{len(u)}", flush=True)
    df = pd.DataFrame(rows, columns=["cik", "ticker", "campo", "tag", "unit", "start", "end", "val", "form",
                                     "fy", "fp", "filed", "accn"])
    for c in ("start", "end", "filed"):
        df[c] = pd.to_datetime(df[c])
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    df.to_parquet(OUT, index=False)
    print(f"[pit] {len(df):,} filas, {df.ticker.nunique()} compañías -> {OUT}")
    if fallas:
        print(f"[pit] fallas ({len(fallas)}):", fallas)
    return df


if __name__ == "__main__":
    sys.exit(0 if main() is not None else 1)
