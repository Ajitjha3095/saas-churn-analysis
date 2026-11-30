"""
KPI Calculations — SaaS Churn Analysis
======================================

Reusable functions that compute the five dashboard KPIs plus the supporting
analysis metrics, from the cleaned dataset.

Dashboard KPIs (PRD §6)
-----------------------
    K1  total_customers()     6,985
    K2  churn_rate()          37.19%
    K3  mrr()                 ₹12,391,213   (active customers only)
    K4  mrr_lost()            ₹3,863,905    (churned customers)
    K5  at_risk_customers()   48             (active, RiskScore >= 4)

Supporting analysis metrics (PRD §6.3)
--------------------------------------
    active_customers, churned_customers, arpu, avg_tenure,
    retention_rate, highest_churn_plan, churn_by_plan,
    churn_by_tenure, churn_by_source, risk_segment_counts,
    revenue_at_risk, churn_impact_of_reduction

Usage
-----
    python src/kpis.py

    from kpis import compute_all, kpi_summary
    df = pd.read_csv("data/cleaned/clean_customers.csv")
    print(kpi_summary(df))
"""

from __future__ import annotations

import os
import pandas as pd

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLEAN_PATH = os.path.join(BASE_DIR, "data", "cleaned", "clean_customers.csv")

AT_RISK_THRESHOLD = 4          # RiskScore at or above this = high risk


# ---------------------------------------------------------------------------
# The five dashboard KPIs (PRD §6)
# ---------------------------------------------------------------------------
def total_customers(df: pd.DataFrame) -> int:
    """K1 — Total customers. COUNTROWS(customers)."""
    return int(len(df))


def churn_rate(df: pd.DataFrame) -> float:
    """K2 — Churn rate as a percentage. Churned ÷ Total × 100."""
    if len(df) == 0:
        return 0.0
    return round((df["Churned"] == "Yes").mean() * 100, 2)


def mrr(df: pd.DataFrame) -> float:
    """K3 — Monthly recurring revenue from active customers only.

    Free customers contribute ₹0, which is correct and expected.
    """
    return float(df.loc[df["Churned"] == "No", "MonthlyRevenue"].sum())


def mrr_lost(df: pd.DataFrame) -> float:
    """K4 — Monthly recurring revenue lost to churn."""
    return float(df.loc[df["Churned"] == "Yes", "MonthlyRevenue"].sum())


def at_risk_customers(df: pd.DataFrame,
                      threshold: int = AT_RISK_THRESHOLD) -> int:
    """K5 — Active customers with RiskScore at or above the threshold."""
    mask = (df["Churned"] == "No") & (df["RiskScore"] >= threshold)
    return int(mask.sum())


# ---------------------------------------------------------------------------
# Supporting analysis metrics (PRD §6.3)
# ---------------------------------------------------------------------------
def active_customers(df: pd.DataFrame) -> int:
    return int((df["Churned"] == "No").sum())


def churned_customers(df: pd.DataFrame) -> int:
    return int((df["Churned"] == "Yes").sum())


def retention_rate(df: pd.DataFrame) -> float:
    """Retention rate as a percentage. Churn + Retention = 100%."""
    return round(100 - churn_rate(df), 2)


def arpu(df: pd.DataFrame) -> float:
    """Average revenue per active user."""
    active = df[df["Churned"] == "No"]
    if len(active) == 0:
        return 0.0
    return round(float(active["MonthlyRevenue"].mean()), 2)


def avg_tenure(df: pd.DataFrame, churned: str | None = None) -> float:
    """Average tenure in months, optionally for churned or active only."""
    subset = df if churned is None else df[df["Churned"] == churned]
    if len(subset) == 0:
        return 0.0
    return round(float(subset["TenureMonths"].mean()), 2)


def churn_by(df: pd.DataFrame, column: str) -> pd.DataFrame:
    """Churn rate and customer count grouped by a dimension.

    Returns a DataFrame sorted by churn rate, descending.
    """
    out = (
        df.groupby(column, observed=True)
          .agg(
              customers=("CustomerID", "size"),
              churned=("Churned", lambda s: int((s == "Yes").sum())),
              churn_rate=("Churned", lambda s: round((s == "Yes").mean() * 100, 2)),
          )
          .sort_values("churn_rate", ascending=False)
    )
    return out


def churn_by_plan(df: pd.DataFrame) -> pd.DataFrame:
    return churn_by(df, "Plan")


def churn_by_tenure(df: pd.DataFrame) -> pd.DataFrame:
    return churn_by(df, "TenureBucket")


def churn_by_source(df: pd.DataFrame) -> pd.DataFrame:
    return churn_by(df, "AcquisitionSource")


def highest_churn_plan(df: pd.DataFrame) -> str:
    return str(churn_by_plan(df).index[0])


def risk_segment_counts(df: pd.DataFrame) -> dict:
    """Customer counts and churn rate per risk segment (all customers)."""
    out = churn_by(df, "RiskScore")
    return {
        int(score): {
            "customers": int(row["customers"]),
            "churn_rate": float(row["churn_rate"]),
        }
        for score, row in out.iterrows()
    }


def revenue_at_risk(df: pd.DataFrame,
                    threshold: int = AT_RISK_THRESHOLD) -> float:
    """MRR held by active high-risk accounts — the saveable revenue."""
    mask = (df["Churned"] == "No") & (df["RiskScore"] >= threshold)
    return float(df.loc[mask, "MonthlyRevenue"].sum())


def churn_impact_of_reduction(df: pd.DataFrame, points: float = 5.0) -> float:
    """MRR protected if churn falls by N percentage points.

    Interprets the reduction as N% of total customers retained, valued at
    the average revenue per retained customer.
    """
    total = total_customers(df)
    avg_rev = mrr(df) / active_customers(df) if active_customers(df) else 0.0
    return float(round(total * (points / 100) * avg_rev, 0))


# ---------------------------------------------------------------------------
# Aggregation
# ---------------------------------------------------------------------------
def compute_all(df: pd.DataFrame) -> dict:
    """Return every KPI and supporting metric in one dictionary."""
    return {
        # Dashboard KPIs
        "K1_total_customers": total_customers(df),
        "K2_churn_rate_pct": churn_rate(df),
        "K3_mrr_active": mrr(df),
        "K4_mrr_lost": mrr_lost(df),
        "K5_at_risk_customers": at_risk_customers(df),
        # Supporting metrics
        "active_customers": active_customers(df),
        "churned_customers": churned_customers(df),
        "retention_rate_pct": retention_rate(df),
        "arpu": arpu(df),
        "avg_tenure_all": avg_tenure(df),
        "avg_tenure_churned": avg_tenure(df, "Yes"),
        "avg_tenure_active": avg_tenure(df, "No"),
        "highest_churn_plan": highest_churn_plan(df),
        "revenue_at_risk": revenue_at_risk(df),
        "mrr_protected_5pp": churn_impact_of_reduction(df, 5),
    }


def kpi_summary(df: pd.DataFrame) -> pd.DataFrame:
    """The five dashboard KPIs as a tidy, printable table."""
    return pd.DataFrame(
        [
            {"KPI": "K1 Total Customers", "Value": f"{total_customers(df):,}"},
            {"KPI": "K2 Churn Rate", "Value": f"{churn_rate(df):.2f}%"},
            {"KPI": "K3 MRR (active)", "Value": f"₹{mrr(df):,.0f}"},
            {"KPI": "K4 MRR Lost", "Value": f"₹{mrr_lost(df):,.0f}"},
            {"KPI": "K5 At-Risk Customers", "Value": f"{at_risk_customers(df):,}"},
        ]
    )


if __name__ == "__main__":
    data = pd.read_csv(CLEAN_PATH)

    print("=" * 52)
    print("SAAS CHURN — DASHBOARD KPIs")
    print("=" * 52)
    print(kpi_summary(data).to_string(index=False))

    print("\n" + "=" * 52)
    print("SUPPORTING METRICS")
    print("=" * 52)
    for key, value in compute_all(data).items():
        if isinstance(value, float) and value > 1000:
            print(f"  {key:28} ₹{value:,.0f}")
        else:
            print(f"  {key:28} {value}")

    print("\n" + "=" * 52)
    print("CHURN BY PLAN")
    print("=" * 52)
    print(churn_by_plan(data).to_string())

    print("\n" + "=" * 52)
    print("CHURN BY TENURE BUCKET")
    print("=" * 52)
    print(churn_by_tenure(data).to_string())

    print("\n" + "=" * 52)
    print("CHURN BY ACQUISITION SOURCE")
    print("=" * 52)
    print(churn_by_source(data).to_string())

    print("\n" + "=" * 52)
    print("RISK SEGMENTS (all customers)")
    print("=" * 52)
    for score, stats in risk_segment_counts(data).items():
        print(f"  RiskScore {score}: {stats['customers']:>5,} customers · "
              f"{stats['churn_rate']:>6.2f}% churn")
