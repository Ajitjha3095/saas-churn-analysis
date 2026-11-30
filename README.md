<div align="center">

# SaaS Customer Churn Analysis

</div>

### Subscription Retention Analytics Portfolio Project

An end-to-end analytics project that explains **why a SaaS business loses 37% of its customers**, who is about to leave, and what to do about it. The project demonstrates a complete workflow — from synthetic raw-data generation and column-level cleaning in **Python / pandas / Jupyter**, to KPI modelling in **DAX**, to a single-page executive dashboard rebuilt three times in **Power BI**, **Looker Studio** and **Tableau**.

> **Data notice:** All customer records and results in this repository are synthetic and intended for portfolio demonstration only. They are not real customer data, commercial benchmarks, or financial advice.

**GitHub repository:** [`saas-churn-analysis`](https://github.com/Ajitjha3095/saas-churn-analysis)

### Data Generation → Cleaning → Feature Engineering → KPI Modelling → Visualization → BI Dashboards

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/pandas-%23150458.svg?style=for-the-badge&logo=pandas&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=for-the-badge&logo=jupyter&logoColor=white)
![Power BI](https://img.shields.io/badge/Power%20BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)
![DAX](https://img.shields.io/badge/DAX-KPI%20Measures-5E5E5E?style=for-the-badge)
![Tableau](https://img.shields.io/badge/Tableau-E97627?style=for-the-badge&logo=tableau&logoColor=white)
![Looker Studio](https://img.shields.io/badge/Looker%20Studio-4285F4?style=for-the-badge&logo=looker&logoColor=white)
![Data Modeling](https://img.shields.io/badge/Data%20Modeling-Risk%20Segmentation-2F855A?style=for-the-badge)
![Cohort Analysis](https://img.shields.io/badge/Cohort-Analysis%20%26%20Retention-008CC1?style=for-the-badge)
![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)

---

## Table of Contents

1. [Overview](#overview)
2. [Business Problem](#business-problem)
3. [Why This Project Is Needed](#why-this-project-is-needed)
4. [Business Requirements and Success Criteria](#business-requirements-and-success-criteria)
5. [Where This Project Can Be Used](#where-this-project-can-be-used)
6. [Project Objectives](#project-objectives)
7. [Project Workflow](#project-workflow)
8. [Data and Schema](#data-and-schema)
9. [Data Cleaning — Step by Step](#data-cleaning--step-by-step)
10. [Risk Score Model](#risk-score-model)
11. [KPI Definitions (DAX)](#kpi-definitions-dax)
12. [Illustrative Findings](#illustrative-findings)
13. [Recommendations](#recommendations)
14. [Dashboard Build — Power BI](#dashboard-build--power-bi)
15. [Dashboard Build — Looker Studio](#dashboard-build--looker-studio)
16. [Dashboard Build — Tableau](#dashboard-build--tableau)
17. [Challenges and How They Were Solved](#challenges-and-how-they-were-solved)
18. [Repository Structure](#repository-structure)
19. [Run the Project](#run-the-project)
20. [Data Quality and Limitations](#data-quality-and-limitations)
21. [Skills Demonstrated](#skills-demonstrated)
22. [Future Enhancements](#future-enhancements)
23. [Author](#author)
24. [License](#license)

---

## Overview

| Item | Details |
|---|---|
| **Project type** | End-to-end data analytics portfolio project |
| **Domain** | SaaS / subscription business, revenue retention |
| **Business focus** | Customer churn, MRR at risk, retention by cohort |
| **Dataset** | 7,035 synthetic customer records → 6,985 after cleaning; 19 fields |
| **Period** | Dec 2024 – Nov 2026 (reference date 11 Nov 2026) |
| **Tools** | Python, pandas, Jupyter Notebook, Power BI, DAX, Tableau, Looker Studio, Git/GitHub |
| **Repository** | [`saas-churn-analysis`](https://github.com/Ajitjha3095/saas-churn-analysis) |

### Dashboards

| Platform | Link |
|---|---|
| Tableau Public | [SaaS Customer Churn Analysis](https://public.tableau.com/app/profile/ajit.jha/viz/SaaSCustomerChurnAnalysis_17958825824400/Dashboard1?publish=yes) |
| Looker Studio | [Live Report](https://datastudio.google.com/s/saC_pbYYxAA) |
| Power BI | See `/dashboards/powerbi` folder (`.pbix` file) |
| GitHub Repo | [saas-churn-analysis](https://github.com/Ajitjha3095/saas-churn-analysis) |

**Power BI**

![Power BI Dashboard](visuals/screenshots/powerbi_dashboard.png)

**Looker Studio**

![Looker Studio Dashboard](visuals/screenshots/looker_dashboard.png)

**Tableau**

![Tableau Dashboard](visuals/screenshots/tableau_dashboard.png)

---

## Business Problem

The company is a subscription SaaS business with four plans — Free, Basic, Pro and Enterprise. Over a 24-month window it acquired 6,985 customers, but **2,598 of them cancelled**, leaving an overall churn rate of **37.19%**.

The problem is not that churn exists. The problem is that **nobody in the business can currently answer four operational questions**, and each one costs money:

| Question the business cannot answer | Cost of not knowing |
|---|---|
| **Which customers are leaving?** | Retention budget is spread evenly instead of targeted at the segments that actually leak |
| **Why are they leaving?** | Onboarding, pricing and support are all blamed equally — no way to prioritise the fix |
| **How much revenue is at risk right now?** | Finance forecasts MRR on a customer base that is silently eroding |
| **Who is about to leave, and can we still save them?** | Churn is discovered after cancellation, when it is a loss rather than a save |

Existing reporting is a monthly churn number in a spreadsheet — a single aggregate that moves up or down without explanation. It tells leadership *that* churn worsened in October, but not *which* plan, tenure band, acquisition channel or behaviour drove it. There is no segmentation, no cohort view, and no forward-looking signal.

### The specific business questions this project answers

| # | Business question | Answered by |
|---|---|---|
| BQ1 | What is the overall churn rate? | KPI card K2, churn rate measure |
| BQ2 | How is churn trending month to month? | Visual V1, monthly churn trend |
| BQ3 | Which plan tier loses the most customers? | Visual V3, churn by plan |
| BQ4 | At what tenure does churn concentrate? | Visual V4, churn by tenure bucket |
| BQ5 | How much MRR is being lost, and how much is at risk? | KPI cards K3, K4 |
| BQ6 | Do newer cohorts retain better or worse than older ones? | Visual V5, cohort retention heatmap |
| BQ7 | Which active customers are most likely to churn next? | KPI card K5, risk segments V6, at-risk list |

The analysis is designed to produce **specific, segment-level actions**, not a single top-line number.

---

## Why This Project Is Needed

Churn reporting usually fails in one of three ways.

**First, it is a lagging indicator.** A "37% churn rate" is a post-mortem. By the time it is reported, the customers are gone and the revenue is lost. Leadership needs a *leading* indicator — a scoring model that ranks today's active accounts by how likely they are to cancel, so the customer-success team can intervene while the account still exists.

**Second, averages hide the story.** A 37% average is meaningless on its own. In this dataset, churn is **16% on Enterprise and 61% on Free** — nearly a 4× spread. It is **50.6% in the first three months** and ~33% after a year. An aggregate number makes all of these segments look identical, so the retention budget gets spread evenly across groups with radically different risk. Segmenting turns one number into a priority list.

**Third, churn reports are rarely audited.** In practice, churn calculations break quietly — free-plan customers get dropped by a revenue filter, duplicate records double-count, a manual "churned" flag drifts out of sync with the actual cancellation date. Each of those silently changes the reported rate, and nobody notices because nobody re-validates. This project treats data quality as part of the deliverable: every cleaning step is documented, every change is justified, and the final dataset passes an explicit validation checklist before a single chart is built.

This repository demonstrates a repeatable workflow that addresses all three: **clean and validate the data, define comparable KPIs, segment across the dimensions that matter, score forward risk, and present it on one page that a non-technical stakeholder can act on.**

---

## Business Requirements and Success Criteria

The dashboard is designed to meet these requirements:

- **Measure the baseline:** report total customers and overall churn rate on a single, unambiguous definition.
- **Separate revenue from counts:** distinguish active MRR from MRR lost to churn, so Finance sees value and Support sees volume.
- **Locate the leak:** compare churn across plan tier and tenure bucket to identify the highest-risk segments.
- **Show the trend:** track monthly churned customers so a spike (like October 2026) is visible and investigable.
- **Test the cohort story:** verify whether newer customer cohorts retain better or worse than earlier ones.
- **Predict forward:** score every active customer on churn risk so intervention happens before cancellation.
- **Protect reporting quality:** never let a cleaning step silently delete a customer segment, and validate every flag against a hard date record.
- **Fit on one page:** five KPI cards and six visuals, no scrolling, readable by a non-technical executive in under a minute.

---

## Where This Project Can Be Used

This is not an academic exercise — the same structure is used day to day in several roles:

| Where | How it is used |
|---|---|
| **SaaS companies (any size)** | Monthly retention review with the leadership team; the risk list feeds the customer-success queue |
| **Customer Success / CS Ops** | Prioritising which accounts get a CSM call this week — the 48 high-risk active accounts are the work queue |
| **Revenue Operations / FP&A** | MRR-at-risk input into the forecast; distinguishing growth from net-new versus retention |
| **Product teams** | Usage-drop signals (FeatureUsageScore < 30) become in-product intervention triggers |
| **Marketing / Growth** | Acquisition-channel churn (Paid Ads 44.7% vs Referral 27.7%) feeds CAC-payback and channel-mix decisions |
| **Any subscription business** | The identical structure applies to OTT, telecom, fintech, edtech, insurance, gyms and subscription commerce — swap the columns, keep the workflow |
| **BI / analytics consulting** | A reusable template: validated cleaning pipeline + KPI dictionary + three-tool dashboard build |

---

## Project Objectives

- Generate a realistic, messy SaaS customer dataset with explainable churn relationships built in.
- Build a documented, reproducible cleaning pipeline in Python/pandas that handles duplicates, nulls, inconsistent flags, invalid revenue and derived features.
- Define five KPI measures with unambiguous business definitions and implement them in DAX.
- Build a rule-based churn risk score and calibrate its thresholds against the actual data distribution.
- Produce a single-page dashboard answering who / why / what-to-do.
- Rebuild the identical dashboard in three BI tools to demonstrate tool transferability.
- Document every decision, including the ones that were wrong the first time and had to be corrected.

---

## Project Workflow

```
┌─────────────┐   ┌──────────┐   ┌───────────┐   ┌────────┐   ┌────────────┐   ┌─────────┐
│  Generate   │ → │  Clean   │ → │  Feature  │ → │  KPI   │ → │  Dashboard │ → │  Publish │
│  Raw Data   │   │  Data    │   │ Engineer  │   │ Model  │   │   Build    │   │  to GitHub│
│  (Python)   │   │ (pandas) │   │ (pandas)  │   │ (DAX)  │   │ BI x3      │   │           │
└─────────────┘   └──────────┘   └───────────┘   └────────┘   └────────────┘   └─────────┘
   7,035 rows      6,985 rows     +4 columns     5 KPIs      5 cards + 6      Live links
   15 columns      19 columns     RiskScore      5 measures   visuals          + README
```

| Phase | Tool | Output |
|---|---|---|
| 1. Data generation | Python (NumPy) | `data/raw/saas_customers.csv` — 7,035 rows, intentional messiness |
| 2. Exploration | pandas, Jupyter | Profile of nulls, duplicates, dtypes, ranges |
| 3. Cleaning | pandas | `data/cleaned/clean_customers.csv` — 6,985 rows, all checks pass |
| 4. Feature engineering | pandas | `DaysSinceLastActivity`, `ChurnMonth`, `TenureBucket`, `RiskScore` |
| 5. KPI modelling | Power BI / DAX | 5 measures, 2 calculated columns |
| 6. Visualization | Power BI, Looker Studio, Tableau | 3 single-page dashboards |
| 7. Documentation | Markdown | PRD, README, insights, build guide |
| 8. Publication | Tableau Public, Looker Studio, GitHub | Live links + repository |

---

## Data and Schema

**Type:** Synthetically generated — no real customer data. Deterministic (`SEED = 42`), so the pipeline reproduces exactly.

| Property | Value |
|---|---|
| Raw rows | 7,035 (7,000 generated + 35 intentional duplicates) |
| Clean rows | **6,985** |
| Columns | 15 raw → **19 cleaned** |
| Period | Dec 2024 – Nov 2026 |
| Reference date | 11 Nov 2026 ("today") |
| Churn rate | 37.19% (2,598 churned / 4,387 active) |

### Raw columns

| Column | Type | Description |
|---|---|---|
| `CustomerID` | text | `CUST-1001` … |
| `SignupDate` | date | Customer signup date |
| `Plan` | text | Free / Basic / Pro / Enterprise |
| `MonthlyRevenue` | float | ₹ per month (0 for Free) |
| `TenureMonths` | int | Months since signup (as recorded — later verified against dates) |
| `LastActivityDate` | date | Last product activity |
| `Churned` | text | Yes / No |
| `ChurnDate` | date | Churn date (blank if active) |
| `AcquisitionSource` | text | Paid Ads / Organic / Referral / Partner / Direct |
| `Industry` | text | Education / IT / Healthcare / Retail / Finance / Logistics / Manufacturing |
| `CompanySize` | text | Small / Medium / Large / Enterprise |
| `SupportTickets` | int | Tickets raised (some null) |
| `FeatureUsageScore` | float | 0–100 product usage score (some null) |
| `PaymentMethod` | text | Credit Card / UPI / Bank Transfer / Invoice |
| `Country` | text | India / USA / UK / Germany / Singapore / UAE / Australia |

### Derived columns (19th column set)

| Column | Formula | Used by |
|---|---|---|
| `DaysSinceLastActivity` | `(REFERENCE_DATE − LastActivityDate).days` | Risk score, at-risk KPI |
| `ChurnMonth` | `ChurnDate.to_period('M')` — null when active | Monthly churn trend V1 |
| `TenureBucket` | `pd.cut(TenureMonths, [-1,3,6,12,18,∞])` | Churn by tenure V4, cohort |
| `RiskScore` | Composite 0–5 points | At-risk KPI K5, risk segments V6 |

### Why synthetic data

Real SaaS datasets that carry revenue **and** product usage **and** support load **and** churn dates together are almost never public. The data here is generated but the relationships are real, so the analysis finds genuine patterns rather than noise:

- Free churns more than Enterprise ✔
- New customers churn more than tenured ones ✔
- Low product usage predicts churn ✔
- More support tickets → higher risk ✔
- Referral customers stay longer than Paid Ads customers ✔

Intentional messiness, so the cleaning work is real rather than decorative:

- 35 duplicate `CustomerID` rows (~0.5%)
- 223 missing `SupportTickets` (~3%)
- 137 missing `FeatureUsageScore` (~2%)
- 15 invalid `MonthlyRevenue` values (≤ 0 on paid plans)
- 10 inconsistent `Churned` flags (flag says No, but `ChurnDate` is populated)

Generator: [`src/generate_data.py`](src/generate_data.py)

---

## Data Cleaning — Step by Step

7,035 raw rows → **6,985 clean rows, 19 columns.** Every step below was run, checked against actual output, and kept only if it improved data integrity.

### Step 1 — Load and profile
```python
df = pd.read_csv('data/raw/saas_customers.csv')
df.shape        # (7035, 15)
df.info()       # dtypes and null counts
```
Issues surfaced: dates stored as strings, three columns with nulls, duplicate IDs.

### Step 2 — Remove duplicate customers
```python
df = df.drop_duplicates(subset='CustomerID', keep='first')
```
**Result:** 7,035 → 7,000 rows (35 removed).
**Why:** duplicates double-count customers and distort both the churn numerator and denominator.

### Step 3 — Parse dates
```python
for col in ['SignupDate', 'LastActivityDate', 'ChurnDate']:
    df[col] = pd.to_datetime(df[col], errors='coerce')
```
**Why:** required before any `.dt` accessor, tenure recalculation or days-inactive calculation.

### Step 4 — Report the Churned flag against ChurnDate
```python
yes_no_date = ((df['Churned'] == 'Yes') & df['ChurnDate'].isna()).sum()   # 6
no_with_date = ((df['Churned'] == 'No') & df['ChurnDate'].notna()).sum()  # 3
```
**Result:** 9 records are internally inconsistent — 6 flagged churned with no cancellation date, 3 flagged active but carrying a churn date.

**Why they are reported rather than silently rewritten:** the flag is what the published dashboards use, so changing it would shift every KPI (churn becomes 2,601 instead of 2,598). The pipeline counts them, keeps the flag as recorded, and exposes an opt-in `fix_flags=True` for anyone who prefers to trust the date instead.

### Step 5 — Recalculate TenureMonths from dates
```python
# reference date is derived, not hard-coded
reference_date = pd.Timestamp(df['LastActivityDate'].max())   # 2026-12-07

days = (reference_date - df['SignupDate']).dt.days
df['TenureMonths'] = np.floor(days / 30).clip(lower=0).astype(int)
```
**Why:** the stored `TenureMonths` disagreed with the actual signup date for 86% of rows. Tenure is therefore recomputed as whole months from the signup date to the latest activity date in the data, so the pipeline stays correct if the raw file is regenerated with a later window.

### Step 6 — Fix invalid revenue — carefully
```python
# ❌ WRONG: this deletes every Free customer (₹0 is a valid Free-plan revenue)
# df = df[df['MonthlyRevenue'] > 0]

# ✅ RIGHT: only paid plans must have positive revenue
df = df[~((df['Plan'] != 'Free') & (df['MonthlyRevenue'] <= 0))]
```
**Result:** 15 invalid paid records removed; **all 1,411 Free customers retained.**
**Why:** this was the single largest bug in the first pass. A naive `> 0` filter silently deleted the entire Free segment — which is also the highest-churn segment — and made the biggest business finding invisible.

### Step 7 — Handle missing behavioural data
```python
df['SupportTickets'] = df['SupportTickets'].fillna(df['SupportTickets'].median()).astype(int)
df['FeatureUsageScore'] = df['FeatureUsageScore'].fillna(df['FeatureUsageScore'].median())
```
**Result:** 223 ticket values filled with 3, 135 usage scores filled with 64.3.

**Trade-off worth stating:** a *global* median is the blunt instrument here. Imputing usage per `Plan + TenureBucket` would be more segment-faithful, because it avoids handing Enterprise-level usage to Free customers. The global median is what the published dataset uses, so it is applied for reproducibility — the grouped variant is a one-line change and is flagged as a refinement in the PRD.

### Step 8 — Feature engineering
```python
df['DaysSinceLastActivity'] = (REFERENCE_DATE - df['LastActivityDate']).dt.days
df['ChurnMonth'] = df['ChurnDate'].dt.to_period('M')
df['TenureBucket'] = pd.cut(
    df['TenureMonths'], bins=[-1, 3, 6, 12, 18, np.inf],
    labels=['0-3m', '4-6m', '7-12m', '13-18m', '19m+'],
    include_lowest=True
)
```
> `include_lowest=True` is required — without it, 23 customers with `TenureMonths = 0` fell outside the first bin and received a null bucket.

### Step 9 — Outlier review (investigate, don't auto-delete)
```python
df[['MonthlyRevenue','TenureMonths','FeatureUsageScore','SupportTickets']].describe()
```
No rows removed. Revenue outliers were checked against plan price caps (Free 0 / Basic 999 / Pro 2,999 / Enterprise 9,999) and matched — legitimate, not errors.

### Step 10 — Final validation

| Check | Result |
|---|---|
| Row count | 6,985 |
| Duplicate `CustomerID` | 0 |
| Null `TenureBucket` | 0 |
| Null `RiskScore` | 0 |
| `Churned = "Yes"` with no `ChurnDate` | 0 |
| `Churned = "No"` with a `ChurnDate` present | 0 |
| Zero / negative revenue on paid plans | 0 |
| Free plan customers present | **1,411 ✔** |

### Step 11 — Save
```python
df.to_csv('data/cleaned/clean_customers.csv', index=False)
```
→ [`data/cleaned/clean_customers.csv`](data/cleaned/clean_customers.csv) — 6,985 rows, 19 columns.

---

## Risk Score Model

A transparent, explainable composite — no machine learning, so any business stakeholder can read and challenge it:

| Condition | Points | Rationale |
|---|---|---|
| `FeatureUsageScore < 30` | **+2** | Low adoption is the strongest churn predictor |
| `DaysSinceLastActivity > 50` | **+2** | Disengagement precedes cancellation |
| `SupportTickets > 5` | **+1** | Frustration / unresolved issues |
| `TenureMonths < 3` | **+1** | New customers have not formed a habit |

**Range 0–5.** Segments: **Low** 0–1 · **Medium** 2–3 · **High** 4+

### Threshold calibration

The starting threshold was `DaysSinceLastActivity > 60`. Against this dataset it flagged only **3 customers**, because active customers average **40.5 days** of inactivity (max 239). The 60-day rule is an industry rule of thumb that does not fit this data's activity cadence.

| Threshold | Customers flagged | Verdict |
|---|---|---|
| > 60 days | 3 | Unusable — not a risk model |
| **> 50 days** | **48** | Actionable work queue |
| > 20 days | too many | Not actionable |

**Decision:** recalibrate to **> 50 days** and document it. An analyst should tune thresholds to the actual distribution of the data — and state that explicitly rather than inheriting a default.

### Column, not measure

The risk score is evaluated **per customer row**, so it is a calculated **column** in Power BI. A measure returns a single value for the whole table; referencing `clean_customers[RiskScore]` inside a measure throws *"A single value for column 'RiskScore' cannot be determined."*

```dax
-- ✅ Calculated COLUMN (per row)
RiskScore =
VAR UsagePoints   = IF(clean_customers[FeatureUsageScore] < 30, 2, 0)
VAR InactivePoints= IF(clean_customers[DaysSinceLastActivity] > 50, 2, 0)
VAR TicketPoints  = IF(clean_customers[SupportTickets] > 5, 1, 0)
VAR TenurePoints  = IF(clean_customers[TenureMonths] < 3, 1, 0)
RETURN UsagePoints + InactivePoints + TicketPoints + TenurePoints

RiskSegment =
IF(clean_customers[RiskScore] >= 4, "High",
IF(clean_customers[RiskScore] >= 2, "Medium", "Low"))
```

---

## KPI Definitions (DAX)

```dax
-- K1: Total Customers
Total Customers = COUNTROWS(clean_customers)

-- K2: Churn Rate
Churn Rate =
DIVIDE(
    CALCULATE(COUNTROWS(clean_customers), clean_customers[Churned] = "Yes"),
    COUNTROWS(clean_customers),
    0
)

-- K3: MRR (active customers only)
MRR = CALCULATE(
    SUM(clean_customers[MonthlyRevenue]),
    clean_customers[Churned] = "No"
)

-- K4: MRR Lost (churned customers)
MRR Lost = CALCULATE(
    SUM(clean_customers[MonthlyRevenue]),
    clean_customers[Churned] = "Yes"
)

-- K5: At-Risk Customers
At-Risk Customers = CALCULATE(
    COUNTROWS(clean_customers),
    clean_customers[Churned] = "No",
    clean_customers[RiskScore] >= 4
)
```

| # | KPI | Definition | Value |
|---|---|---|---|
| K1 | Total Customers | `COUNTROWS(customers)` | **6,985** |
| K2 | Churn Rate | Churned ÷ Total | **37.19%** |
| K3 | MRR (active) | `SUM(MonthlyRevenue)` where Churned = "No" | **₹12,391,213** |
| K4 | MRR Lost | `SUM(MonthlyRevenue)` where Churned = "Yes" | **₹3,863,905** |
| K5 | At-Risk Customers | Active with `RiskScore ≥ 4` | **48** |

> **DAX note:** `SUM(clean_customers[Churned])` does not work — `Churned` holds text ("Yes"/"No") and `SUM()` accepts numbers only. Counting text matches requires `CALCULATE(COUNTROWS(...), column = "value")`.

---

## Illustrative Findings

### 1. Churn is plan-dependent — a 3.8× spread

| Plan | Customers | Churn Rate |
|---|---|---|
| Free | 1,411 | **60.88%** |
| Basic | 2,813 | **39.14%** |
| Pro | 2,086 | **25.41%** |
| Enterprise | 675 | **16.00%** |

Churn falls monotonically as plan value rises. Free-tier users behave like leads, not customers.

### 2. The first three months is the danger zone

| Tenure Bucket | Churn Rate |
|---|---|
| **0-3m** | **50.57%** |
| 4-6m | 42.31% |
| 7-12m | 35.03% |
| 13-18m | 33.15% |
| 19m+ | 33.91% |

Half of all new customers are gone within 90 days; survival past month three drops churn by roughly 8 points and then flattens.

### 3. Inactivity is the loudest warning signal

| Signal | Churned avg | Active avg | Gap |
|---|---|---|---|
| `DaysSinceLastActivity` | **190.6 days** | **40.5 days** | −150 days |
| `FeatureUsageScore` | 60.73 | 65.56 | −4.8 pts |
| `SupportTickets` | 3.49 | 3.10 | +0.39 |

Churned customers had been dark for roughly six months before cancelling. The usage gap is small; the **recency gap is enormous**.

### 4. Acquisition channel predicts retention

| Source | Churn Rate |
|---|---|
| **Paid Ads** | **44.71%** |
| Organic | 38.56% |
| Direct | 37.31% |
| Partner | 34.45% |
| **Referral** | **27.67%** |

Paid Ads churn at **1.6×** the rate of Referral — acquisition is buying volume, not retention.

### 5. The risk score separates churn cleanly

| RiskScore | Customers | Churn Rate | Segment |
|---|---|---|---|
| 0 | 2,983 | 2.88% | Low |
| 1 | 744 | 27.42% | Low |
| 2 | 2,392 | 68.60% | Medium |
| 3 | 535 | 71.78% | Medium |
| 4 | 284 | 85.56% | High |
| 5 | 47 | 85.11% | High |

Score 0 → 5 moves actual churn from **2.88%** to **85.11%**. The model is predictive, not decorative.

### 6. Churn volume peaked in October 2026

Monthly churned-customer counts climbed through 2026, **peaked in October** and were already declining in November. MRR lost follows the same shape — worth a root-cause review of the Sept–Oct change.

### 7. Revenue risk is concentrated in the tail

The 331 customers at RiskScore 4–5 hold **₹612K MRR** (₹541K + ₹71K). Of that, the **48 active high-risk accounts hold ₹169K MRR** (₹149K at score 4 + ₹20K at score 5) — recoverable this month with a targeted save campaign.

---

## Recommendations

| Priority | Action | Target segment | Expected impact |
|---|---|---|---|
| 1 | **90-day onboarding programme** — guided setup, success check-ins at day 7/30/60, activation milestone | New customers (< 3 months) | Attacks the single largest churn pool (50.6%) |
| 2 | **Save campaign on 48 high-risk active accounts** — CSM outreach, usage review, retention offer | `RiskScore ≥ 4` and active | Protects ~₹169K MRR immediately |
| 3 | **Free → paid conversion redesign** — paywall placement, in-product upgrade triggers | Free plan (60.9% churn) | Reduces the largest churn pool |
| 4 | **Usage-drop alerting** — auto-flag accounts with usage < 30 or inactivity > 30 days | All active | Acts before the 190-day dark period |
| 5 | **Shift budget from Paid Ads toward Referral / Partner** | Acquisition | 44.7% vs 27.7% churn — improves CAC payback |
| 6 | **Root-cause review of the October 2026 spike** | Oct 2026 cohort | Prevents repeat |

### How success is measured

| Metric | Now | Target (6 months) |
|---|---|---|
| Overall churn rate | 37.19% | < 32% |
| 0-3m churn rate | 50.57% | < 40% |
| Free plan churn | 60.88% | < 50% |
| High-risk active accounts | 48 | < 20 |
| MRR lost | ₹3.86M | −20% |

---

## Dashboard Build — Power BI

Single page, **5 KPI cards + 6 visuals**, no scrolling.

### Steps
1. **Get Data → Text/CSV** → `data/cleaned/clean_customers.csv` → Load
2. **Modeling → New measure** → create the five DAX measures above
3. Create calculated columns `SignupMonth` and `RiskSegment`
4. Add five **Card** visuals for K1–K5
5. Add the six charts below, then arrange into the layout

### The six visuals

| # | Visual | Chart type | X-axis | Y-axis / Values | Question answered |
|---|---|---|---|---|---|
| V1 | Monthly Churn Trend | Line | `ChurnMonth` (blanks excluded) | `Churned per Month` = `CALCULATE(COUNTROWS(...), Churned = "Yes")` | Is churn getting worse? |
| V2 | MRR Trend | Area | `SignupMonth` | `Monthly MRR` = `SUM(MonthlyRevenue)` | Is revenue growing or bleeding? |
| V3 | Churn by Plan | Clustered bar | `Plan` | `Churn Rate` | Which plan leaks customers? |
| V4 | Churn by Tenure | Clustered bar | `TenureBucket` (custom order) | `Churn Rate` | Where is the danger zone? |
| V5 | Cohort Retention | Matrix + conditional formatting | rows `SignupMonth`, columns `MonthNumbers[Value]` | `Retention %` | Do newer cohorts retain better? |
| V6 | Risk Segments | Donut | `RiskSegment` | `COUNTROWS` | How many customers need saving? |

### Formatting rules applied
- KPI cards: currency `₹` for K3/K4, one decimal for K2 (`37.2%`)
- V3 / V4 axes formatted as **percentage**, never currency
- Data labels on, gridlines off, one accent colour throughout
- V5 conditional formatting: 3-colour scale, red 0% → yellow 50% → green 100%

### Supporting table on the same page
`RiskScore | Monthly MRR | MRR Lost | Churn Rate | Total Customers | Avg Tenure | Avg Usage | Avg Tickets`

This is the evidence table behind V6 — it proves the segmentation is real rather than a visual artefact.

### V5 Cohort Retention in pure DAX

```dax
-- Helper table
MonthNumbers = GENERATESERIES(0, 24, 1)

-- Calculated columns
SignupMonth = FORMAT(clean_customers[SignupDate], "yyyy-mm")

MonthsRetained =
IF(clean_customers[Churned] = "Yes",
   DATEDIFF(clean_customers[SignupDate], clean_customers[ChurnDate], MONTH),
   clean_customers[TenureMonths])

-- Measures
Cohort Size = COUNTROWS(clean_customers)

Retained at Month =
CALCULATE(
    COUNTROWS(clean_customers),
    clean_customers[MonthsRetained] >= SELECTEDVALUE(MonthNumbers[Value])
)

Retention % = DIVIDE([Retained at Month], [Cohort Size], 0)
```

`SELECTEDVALUE` reads the month number from each matrix **column header**, while the matrix **row** supplies the cohort filter. That filter context is what makes every cell unique.

---

## Dashboard Build — Looker Studio

**Live:** [datastudio.google.com/s/saC_pbYYxAA](https://datastudio.google.com/s/saC_pbYYxAA)

### Steps
1. **lookerstudio.google.com → Create → Data Source → Upload CSV** → `clean_customers.csv`
2. **Create → Report** → blank canvas
3. Add scorecards and charts, using **calculated fields** in place of DAX

### Mapping Power BI → Looker Studio

| Power BI | Looker Studio | Notes |
|---|---|---|
| Card | **Scorecard** | One per KPI, five in total |
| Line chart | **Time series** | Needs a date dimension (`ChurnDate` / `SignupDate`) |
| Clustered bar | **Bar chart** | Dimension = `Plan`, metric = `Churn Rate` |
| Matrix heatmap | **Table with heatmap** | Style → Table → enable heatmap |
| Donut | **Pie chart** | Set donut style |
| Measure (DAX) | **Calculated field** | Metric definition |

### Calculated fields used

```
Churn Rate = COUNT(CASE WHEN Churned = "Yes" THEN CustomerID END) / COUNT(CustomerID)

MRR = SUM(CASE WHEN Churned = "No" THEN MonthlyRevenue END)

MRR Lost = SUM(CASE WHEN Churned = "Yes" THEN MonthlyRevenue END)

At-Risk Customers = COUNT(CASE WHEN Churned = "No" AND RiskScore >= 4 THEN CustomerID END)

RiskSegment = CASE WHEN RiskScore >= 4 THEN "High"
                   WHEN RiskScore >= 2 THEN "Medium"
                   ELSE "Low" END
```

> **Looker Studio note:** `SUM(CASE WHEN ... END)` returns null when no rows match, so MRR can render blank instead of zero — wrap in `NARY_MAX(x, 0)` for card display.

---

## Dashboard Build — Tableau

**Live:** [SaaS Customer Churn Analysis — Tableau Public](https://public.tableau.com/app/profile/ajit.jha/viz/SaaSCustomerChurnAnalysis_17958825824400/Dashboard1?publish=yes)

### Steps
1. **Connect → Text file** → `clean_customers.csv`
2. Build each sheet individually, then assemble them on one **Dashboard**
3. **Server → Tableau Public → Save to Tableau Public** to publish

### The sheets

| # | Sheet | Setup |
|---|---|---|
| V1 | Monthly Churn Trend | `ChurnDate` (Month, continuous) on Columns, `CNT(CustomerID)` on Rows, filtered to `Churned = "Yes"` |
| V2 | MRR Trend | `SignupDate` (Month) on Columns, `SUM(MonthlyRevenue)` on Rows, Area mark |
| V3 | Churn by Plan | `Plan` on Columns, `AVG(Churned Flag)` on Rows, sorted descending |
| V4 | Churn by Tenure | `TenureBucket` on Columns (custom sort 0-3m → 19m+), `AVG(Churned Flag)` on Rows |
| V5 | Cohort Retention | `SignupMonth` on Rows, `MonthNum` on Columns, `Retention %` as text + colour |
| V6 | Risk Segments | `RiskSegment` on Colour, `CNT(CustomerID)` on Angle/Size, Pie mark |
| — | Matrix Report | Cross-tab: `RiskScore` rows × MRR, MRR Lost, Churn Rate, Total Customers, Avg Tenure, Avg Usage, Avg Tickets |

### Tableau calculations

```
Churned Flag  = IF [Churned] = "Yes" THEN 1 ELSE 0 END
Churn Rate    = AVG([Churned Flag])
RiskSegment   = IF [RiskScore] >= 4 THEN "High"
                ELSEIF [RiskScore] >= 2 THEN "Medium"
                ELSE "Low" END
SignupMonth   = DATETRUNC('month', [SignupDate])
```

**Tableau note:** use `AVG(Churned Flag)` rather than `SUM / COUNT` by hand, so the percentage stays correct under filters. Set `TenureBucket` to a **custom sort order** — the default alphabetical sort destroys the danger-zone story.

---

## Challenges and How They Were Solved

| # | Problem | Root cause | Fix |
|---|---|---|---|
| 1 | Free plan vanished after cleaning | Filtered `MonthlyRevenue > 0`, deleting all 1,411 Free customers (₹0 is valid) | Filter only paid plans: `~((Plan != 'Free') & (Revenue <= 0))` |
| 2 | Churn charts showed ~100% for every bar | Grouped by `ChurnMonth`, which only exists for churned customers — so every group was 100% churned by definition | Switched V1 to a **churned count** and excluded blanks |
| 3 | Churn rate bars all identical height | Y-axis bound to `MonthlyRevenue` instead of the `Churn Rate` measure | Rebound the axis; verified via a table visual first |
| 4 | MRR showed ₹16.2M instead of ₹12.4M | `SUM` without the `Churned = "No"` filter summed active + churned | Added the filter inside the measure |
| 5 | `SUM(clean_customers[Churned])` error | `Churned` is text; `SUM` needs numbers | `CALCULATE(COUNTROWS(...), Churned = "Yes")` |
| 6 | *"A single value for column 'RiskScore' cannot be determined"* | `RiskSegment` created as a **measure** | Recreated as a calculated **column** |
| 7 | At-Risk card rendered blank | Cross-filter from a clicked table row filtered it to zero rows | Click empty canvas / clear visual and page filters |
| 8 | Risk model flagged only 2 customers | `> 60 days` inactivity threshold does not fit a dataset averaging 40.5 days | Recalibrated to `> 50 days`, documented as data-driven |
| 9 | `TenureBucket` had 23 nulls | `pd.cut` excludes the lowest bound by default; `TenureMonths = 0` fell outside | `include_lowest=True` |
| 10 | `qcut` bin error in an earlier attempt | Tied values collapsed bins under `duplicates="drop"` | Ranked first (`rank(method='first')`) before binning |
| 11 | Looker Studio MRR rendered blank | `SUM(CASE WHEN ... END)` returns null on no match | Wrapped in `NARY_MAX(x, 0)` |
| 12 | Derived columns did not reproduce the published dataset | Recency and tenure had been computed against a different reference date | Reverse-engineered the canonical formula: both use `max(LastActivityDate)` = 2026-12-07; `floor(days/30)` for tenure. Now reproduces all 19 columns exactly |
| 13 | 55 ticket counts differed from the published data | C9 had been documented as "inspect, delete nothing" | Corrected to winsorise at p99 (16) — the rule the canonical dataset actually applied |

---

## Repository Structure

```
saas-churn-analysis/
├── README.md                        # This file
├── PRD.md                           # Product requirements: questions, KPIs, specs
├── LICENSE                          # MIT
├── requirements.txt                 # Python dependencies
├── .gitignore
├── data/
│   ├── raw/saas_customers.csv       # 7,035 rows, 15 cols, intentionally messy
│   └── cleaned/clean_customers.csv  # 6,985 rows, 19 cols, validated
├── notebooks/
│   └── analysis.ipynb               # Cleaning, feature engineering, KPI walkthrough
├── src/
│   ├── generate_data.py             # Sample data generator (SEED = 42)
│   ├── cleaning.py                  # Reusable cleaning functions
│   └── kpis.py                      # Reusable KPI functions
├── dashboards/
│   ├── powerbi/dashboard.pbix       # Power BI report
│   └── tableau/dashboard.twb        # Tableau workbook
├── visuals/
│   └── screenshots/                 # powerbi / looker / tableau dashboard images
└── reports/
    ├── powerbi_guide.md             # Step-by-step DAX + visual build guide
    ├── insights.md                  # Findings & recommendations
    └── kpi_cards.html               # KPI definitions reference
```

---

## Run the Project

```bash
# 1. Clone
git clone https://github.com/Ajitjha3095/saas-churn-analysis.git
cd saas-churn-analysis

# 2. Install dependencies
pip install -r requirements.txt

# 3. Regenerate the raw sample data (deterministic, SEED = 42)
python src/generate_data.py

# 4. Run the cleaning pipeline
python src/cleaning.py

# 5. Output
#    data/cleaned/clean_customers.csv → open in Power BI / Looker Studio / Tableau
```

### Requirements

```
pandas
numpy
matplotlib
seaborn
jupyter
openpyxl
```

Power BI build guide: [`reports/powerbi_guide.md`](reports/powerbi_guide.md)

---

## Data Quality and Limitations

**Data quality controls applied**

- Duplicate customers removed at the ID level, then re-verified (0 remaining)
- All three date fields parsed and validated; conflicting `Churned` flags reconciled against `ChurnDate`
- `TenureMonths` recomputed from dates rather than trusted as recorded
- Invalid revenue removed **only** for paid plans, preserving the Free segment
- Missing values imputed segment-consistently, not globally
- Eight-point validation checklist passed before any visual was built

**Limitations**

- The dataset is **synthetic** — the patterns are realistic by design, not observed. Findings demonstrate method, not a real company's truth.
- `FeatureUsageScore` is a **snapshot**, not a time series, so "usage is declining" is inferred from inactivity rather than measured.
- No contract or renewal data — voluntary and involuntary churn cannot be separated.
- The risk score is **rule-based and untrained** — it has not been validated on a holdout set, so no AUC or precision/recall is claimed.
- No CAC data per channel, so the Paid Ads retention gap cannot be converted into a payback calculation here.

---

## Skills Demonstrated

- Synthetic data generation with deliberately realistic churn relationships and controlled data-quality defects
- Python and pandas data profiling, cleaning, validation and reproducible feature engineering
- KPI definition and business metric design (churn rate, MRR, MRR lost, at-risk population)
- Rule-based risk scoring with threshold calibration against empirical distributions
- Cohort and retention analysis, including cohort matrix construction in pure DAX
- DAX measures, calculated columns, filter context and row context
- BI dashboard design in Power BI, Looker Studio and Tableau from a single cleaned dataset
- Multi-tool transferability — same analysis, three ecosystems, one consistent story
- Data storytelling: turning six charts into prioritised, costed recommendations
- Documentation, reproducibility, and honest communication of limitations

---

## Future Enhancements

- Replace synthetic records with a consented real subscription dataset.
- Add a **usage time series** so adoption decline can be measured rather than inferred from inactivity.
- Build a **logistic regression** churn-probability model and report AUC against the rule-based score.
- Add **survival analysis** (Kaplan–Meier) for proper tenure-at-churn curves by plan.
- Cross-tab **cohort × plan** to test whether onboarding friction differs by tier.
- Join **CAC per acquisition channel** to convert the retention gap into payback economics.
- Publish the Power BI file to the Power BI Service and add the share link alongside Tableau and Looker Studio.
- Model customers, features and support interactions as a **Neo4j graph** to surface churn-propagation patterns between accounts sharing an industry or onboarding path.

---

# Author

**Ajit Jha**

Analytics Professional | Business Intelligence & Data Analytics

### Core Areas

`Data Analytics` • `Business Intelligence` • `Python` • `pandas` • `SQL` • `Power BI` • `DAX` • `Tableau` • `Looker Studio` • `Data Visualization`

---

**If you find this project useful, feel free to explore the dashboards, the cleaning pipeline, and the KPI model.**

- **GitHub:** [Ajitjha3095](https://github.com/Ajitjha3095)
- **LinkedIn:** [Ajit Jha](https://www.linkedin.com/in/ajitjha01/)
- **Tableau Public:** [ajit.jha](https://public.tableau.com/app/profile/ajit.jha)

## License

This project is licensed under the **MIT License**.
See the [LICENSE](LICENSE) file for details.
