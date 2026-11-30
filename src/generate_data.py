"""
SaaS Customer Churn — Sample Data Generator
============================================
Generates ~7,000 realistic SaaS customers over 24 months.

The data is generated with REALISTIC PATTERNS so your analysis will find
real insights:
  - Free plan churns more than Enterprise
  - New customers (tenure < 3 months) churn more
  - Low product usage predicts churn
  - More support tickets = higher churn risk
  - Referral customers stay longer than Paid Ads customers

Intentional messiness (for cleaning practice):
  - ~3% missing SupportTickets
  - ~2% missing FeatureUsageScore
  - ~0.5% duplicate rows
  - A few invalid MonthlyRevenue values (0 or negative)
  - A few inconsistent Churned flags (to cross-check with ChurnDate)

Run:  python src/generate_data.py
Output: data/raw/saas_customers.csv
"""

import numpy as np
import pandas as pd
from datetime import datetime, timedelta

# ---------------------------------------------------------------------------
# Settings
# ---------------------------------------------------------------------------
SEED = 42
N_CUSTOMERS = 7000
REFERENCE_DATE = datetime(2026, 11, 11)   # "today" — end of data period
START_DATE = datetime(2024, 12, 1)        # signups start ~24 months ago

rng = np.random.default_rng(SEED)

# ---------------------------------------------------------------------------
# 1. Customer IDs and Signup Dates
# ---------------------------------------------------------------------------
customer_ids = [f"CUST-{1001 + i}" for i in range(N_CUSTOMERS)]

# Signups spread over 24 months (slight growth trend = realistic)
days_range = (REFERENCE_DATE - START_DATE).days
signup_offsets = rng.integers(0, days_range, N_CUSTOMERS)
# Bias toward recent months (company growing)
signup_offsets = np.sort(signup_offsets)[::-1]  # more recent signups
signup_dates = [START_DATE + timedelta(days=int(d)) for d in signup_offsets]

# ---------------------------------------------------------------------------
# 2. Plans and Pricing
# ---------------------------------------------------------------------------
plans = rng.choice(
    ["Free", "Basic", "Pro", "Enterprise"],
    size=N_CUSTOMERS,
    p=[0.20, 0.40, 0.30, 0.10],   # 20% Free, 40% Basic, 30% Pro, 10% Enterprise
)

base_price = {"Free": 0, "Basic": 999, "Pro": 2999, "Enterprise": 9999}
monthly_revenue = np.array([
    base_price[p] * rng.uniform(0.9, 1.15) if p != "Free" else 0
    for p in plans
]).round(0)

# ---------------------------------------------------------------------------
# 3. Customer Attributes
# ---------------------------------------------------------------------------
acquisition_sources = rng.choice(
    ["Organic", "Paid Ads", "Referral", "Partner", "Direct"],
    size=N_CUSTOMERS,
    p=[0.30, 0.25, 0.20, 0.15, 0.10],
)

industries = rng.choice(
    ["IT", "Finance", "Healthcare", "Retail", "Education", "Manufacturing", "Logistics"],
    size=N_CUSTOMERS,
)

company_sizes = rng.choice(
    ["Small", "Medium", "Large", "Enterprise"],
    size=N_CUSTOMERS,
    p=[0.45, 0.30, 0.17, 0.08],
)

payment_methods = rng.choice(
    ["Credit Card", "UPI", "Bank Transfer", "Invoice"],
    size=N_CUSTOMERS,
    p=[0.50, 0.25, 0.15, 0.10],
)

countries = rng.choice(
    ["India", "USA", "UK", "UAE", "Singapore", "Germany", "Australia"],
    size=N_CUSTOMERS,
    p=[0.45, 0.20, 0.10, 0.08, 0.07, 0.05, 0.05],
)

# ---------------------------------------------------------------------------
# 4. Usage and Support (correlated with churn — low usage = churn risk)
# ---------------------------------------------------------------------------
# Most customers use the product well; a segment uses it poorly
usage_scores = np.clip(
    rng.normal(65, 25, N_CUSTOMERS), 0, 100
).round(1)

# Support tickets: most have few, some have many
support_tickets = rng.poisson(2.5, N_CUSTOMERS)
# A troubled segment gets many tickets
troubled = rng.random(N_CUSTOMERS) < 0.08
support_tickets[troubled] += rng.integers(5, 15, troubled.sum())

# ---------------------------------------------------------------------------
# 5. Churn Logic — probability based on plan, tenure, usage, tickets, source
# ---------------------------------------------------------------------------
# Tenure at reference date (months)
tenure_months = np.array([
    (REFERENCE_DATE - d).days // 30 for d in signup_dates
])

plan_churn_base = {"Free": 0.55, "Basic": 0.32, "Pro": 0.18, "Enterprise": 0.08}
source_churn_adj = {"Organic": 0.0, "Paid Ads": 0.08, "Referral": -0.10,
                    "Partner": -0.05, "Direct": 0.0}

churn_prob = np.zeros(N_CUSTOMERS)
for i in range(N_CUSTOMERS):
    p = plan_churn_base[plans[i]]
    p += source_churn_adj[acquisition_sources[i]]
    # New customers churn more
    if tenure_months[i] < 3:
        p += 0.15
    elif tenure_months[i] < 6:
        p += 0.05
    # Low usage churns more
    if usage_scores[i] < 30:
        p += 0.20
    elif usage_scores[i] < 50:
        p += 0.08
    # Many support tickets churn more
    if support_tickets[i] > 5:
        p += 0.12
    churn_prob[i] = np.clip(p, 0.02, 0.95)

churned = rng.random(N_CUSTOMERS) < churn_prob

# ---------------------------------------------------------------------------
# 6. Churn Dates and Last Activity
# ---------------------------------------------------------------------------
churn_dates = []
last_activity_dates = []

for i in range(N_CUSTOMERS):
    signup = signup_dates[i]
    if churned[i]:
        # Churn happens sometime between signup+30d and reference date
        max_days = max((REFERENCE_DATE - signup).days - 1, 31)
        churn_day = signup + timedelta(days=int(rng.integers(30, max_days)))
        churn_dates.append(churn_day)
        # Last activity is shortly before churn
        last_activity_dates.append(
            churn_day - timedelta(days=int(rng.integers(1, 30)))
        )
    else:
        churn_dates.append(None)
        # Active customers: last activity within last 30 days
        last_activity_dates.append(
            REFERENCE_DATE - timedelta(days=int(rng.integers(0, 30)))
        )

# ---------------------------------------------------------------------------
# 7. Build DataFrame
# ---------------------------------------------------------------------------
df = pd.DataFrame({
    "CustomerID": customer_ids,
    "SignupDate": signup_dates,
    "Plan": plans,
    "MonthlyRevenue": monthly_revenue,
    "TenureMonths": tenure_months,
    "LastActivityDate": last_activity_dates,
    "Churned": np.where(churned, "Yes", "No"),
    "ChurnDate": churn_dates,
    "AcquisitionSource": acquisition_sources,
    "Industry": industries,
    "CompanySize": company_sizes,
    "SupportTickets": support_tickets,
    "FeatureUsageScore": usage_scores,
    "PaymentMethod": payment_methods,
    "Country": countries,
})

# ---------------------------------------------------------------------------
# 8. Inject intentional messiness (for cleaning practice)
# ---------------------------------------------------------------------------
n = len(df)

# ~3% missing SupportTickets
mask = rng.random(n) < 0.03
df.loc[mask, "SupportTickets"] = np.nan

# ~2% missing FeatureUsageScore
mask = rng.random(n) < 0.02
df.loc[mask, "FeatureUsageScore"] = np.nan

# ~0.5% duplicate rows
dup_idx = rng.choice(n, size=int(n * 0.005), replace=False)
df = pd.concat([df, df.iloc[dup_idx]], ignore_index=True)

# A few invalid MonthlyRevenue values (0 for paid plans, negative)
invalid_idx = rng.choice(len(df), size=15, replace=False)
df.loc[invalid_idx, "MonthlyRevenue"] = rng.choice([0, -500, -999], size=15)

# A few inconsistent Churned flags (says No but has ChurnDate, or vice versa)
inconsistent_idx = rng.choice(len(df), size=10, replace=False)
for idx in inconsistent_idx:
    if df.loc[idx, "Churned"] == "Yes":
        df.loc[idx, "Churned"] = "No"      # has ChurnDate but flag says No
    else:
        df.loc[idx, "Churned"] = "Yes"     # flag says Yes but no ChurnDate

# Shuffle so duplicates/invalid rows are not at the end
df = df.sample(frac=1, random_state=SEED).reset_index(drop=True)

# ---------------------------------------------------------------------------
# 9. Save and summarize
# ---------------------------------------------------------------------------
df.to_csv("data/raw/saas_customers.csv", index=False)

print(f"✅ Generated {len(df):,} rows → data/raw/saas_customers.csv")
print(f"   Columns: {list(df.columns)}")
print(f"   Churn rate: {(df['Churned'] == 'Yes').mean() * 100:.1f}%")
print(f"   Date range: {df['SignupDate'].min()} to {REFERENCE_DATE.date()}")
print(f"   Plans: {df['Plan'].value_counts().to_dict()}")
print(f"   Missing SupportTickets: {df['SupportTickets'].isna().sum()}")
print(f"   Missing FeatureUsageScore: {df['FeatureUsageScore'].isna().sum()}")
print(f"   Duplicate CustomerIDs: {df.duplicated(subset='CustomerID').sum()}")
