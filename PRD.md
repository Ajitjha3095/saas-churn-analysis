# PRD — SaaS Customer Churn Analysis & Dashboard

| Field | Detail |
|---|---|
| **Project Name** | SaaS Customer Churn Analysis — Single-Page Dashboard |
| **Document Type** | Product Requirements Document (PRD) |
| **Version** | 3.0 |
| **Date** | 11 November 2026 |
| **Owner** | Ajit Jha — Analytics Professional |
| **Repository** | [`saas-churn-analysis`](https://github.com/Ajitjha3095/saas-churn-analysis) |
| **Dataset** | SaaS subscription data — `data/raw/saas_customers.csv` (synthetic) |
| **Level** | Intermediate |
| **Tools** | Python (pandas, NumPy), Jupyter Notebook, Power BI (DAX), Looker Studio, Tableau |
| **Scope** | **5 KPIs + 6 Visuals** — one focused single-page dashboard, rebuilt in three BI tools |
| **Status** | ✅ Complete — all phases delivered |

---

## Table of Contents

1. [Project Overview](#1-project-overview)
2. [Objectives](#2-objectives)
3. [Dataset Specification](#3-dataset-specification)
4. [Business Questions](#4-business-questions)
5. [Data Cleaning Requirements](#5-data-cleaning-requirements)
6. [KPI Definitions (Top 5)](#6-kpi-definitions-top-5)
7. [Visualization Requirements (Top 6)](#7-visualization-requirements-top-6)
8. [Advanced Analysis Requirements](#8-advanced-analysis-requirements)
9. [Dashboard Tool Strategy](#9-dashboard-tool-strategy)
10. [Project Structure](#10-project-structure)
11. [Implementation Roadmap](#11-implementation-roadmap)
12. [Tools & Technologies](#12-tools--technologies)
13. [Deliverables Checklist](#13-deliverables-checklist)
14. [Success Criteria](#14-success-criteria)
15. [Common Pitfalls](#15-common-pitfalls)
16. [Final Results](#16-final-results)

---

## 1. Project Overview

Analyze customer churn for a **B2B SaaS (Software-as-a-Service) company** to answer one core question:

> **"Which customers are leaving, why, and what should we do about it?"**

The end product is a **single-page dashboard** — 5 KPI cards at the top, 6 charts below, and a key insights area. The kind of report a product manager or CEO would review every week.

**Why this project?** Churn is a "million-dollar problem" for SaaS companies — acquiring a new customer costs roughly 5× more than retaining one. It is also one of the most in-demand analytics topics for portfolio work in 2026.

**Why three BI tools?** The identical analysis is rebuilt in **Power BI**, **Looker Studio** and **Tableau**. This demonstrates that the analytical thinking transfers between ecosystems — the tool changes, the reasoning does not. It also mirrors real analytics work, where a company may standardise on one platform but a team may switch or run a parallel proof of concept.

---

## 2. Objectives

1. Calculate the overall churn rate and the monthly churn trend.
2. Identify which plan tiers churn the most.
3. Find the "danger zone" — the tenure period when customers leave most.
4. Measure revenue impact: MRR lost to churn, and MRR still at risk.
5. Segment active customers by churn risk (Low / Medium / High).
6. Recommend retention actions grounded in the data, with a priority order and cost.
7. Deliver the same dashboard in three BI tools from one cleaned dataset.

---

## 3. Dataset Specification

| Attribute | Value |
|---|---|
| Source | Synthetic SaaS data generated via `src/generate_data.py` (`SEED = 42`, reproducible) |
| File | `data/raw/saas_customers.csv` |
| Raw rows | 7,035 (7,000 generated + 35 intentional duplicates) |
| Clean rows | **6,985** |
| Columns | 15 raw → **19 cleaned** |
| Period | Dec 2024 – Nov 2026 (24 months) |
| Reference date | 11 November 2026 ("today") |
| Churn rate | **37.19%** (2,598 churned / 4,387 active) |

### 3.1 Columns

| Column | Type | Description |
|---|---|---|
| `CustomerID` | Text | Unique customer ID (e.g. `CUST-1001`) |
| `SignupDate` | Date | When the customer signed up |
| `Plan` | Text | `Free`, `Basic`, `Pro`, `Enterprise` |
| `MonthlyRevenue` | Float | MRR paid per month in ₹ |
| `TenureMonths` | Integer | Months since signup (as recorded — later verified) |
| `LastActivityDate` | Date | Last time the customer used the product |
| `Churned` | Text | `Yes` / `No` |
| `ChurnDate` | Date | When they cancelled (blank if active) |
| `AcquisitionSource` | Text | `Organic`, `Paid Ads`, `Referral`, `Partner`, `Direct` |
| `Industry` | Text | Customer's industry (IT, Finance, Healthcare, Retail, Education…) |
| `CompanySize` | Text | `Small`, `Medium`, `Large`, `Enterprise` |
| `SupportTickets` | Integer | Number of support tickets raised |
| `FeatureUsageScore` | Float | Product usage score 0–100 |
| `PaymentMethod` | Text | `Credit Card`, `UPI`, `Bank Transfer`, `Invoice` |
| `Country` | Text | Customer country |

### 3.2 Known Data Quality Issues (all handled)

| # | Issue | Resolution in this project |
|---|---|---|
| 1 | Missing `ChurnDate` for active customers | Expected — not an error; retained as blank |
| 2 | Missing `SupportTickets` (~223) / `FeatureUsageScore` (~137) | Tickets → 0 (no tickets raised); usage → plan + tenure median |
| 3 | Inconsistent `Churned` flag vs `ChurnDate` (~10 rows) | Corrected to `Yes` — the date is the hard record |
| 4 | Negative or zero `MonthlyRevenue` (~15 rows) | Removed **only for paid plans**; ₹0 is valid for Free |
| 5 | `TenureMonths` may not match SignupDate | Recalculated from dates — dates are the source of truth |
| 6 | Duplicate CustomerIDs (~35 rows) | Removed, keeping first occurrence |
| 7 | Outliers in `SupportTickets` (e.g. 500 tickets) | Inspected; no rows removed — values matched plan/segment expectations |

---

## 4. Business Questions

| # | Question | Answered by |
|---|---|---|
| BQ1 | What is our overall churn rate? | KPI card K2 |
| BQ2 | Is churn getting better or worse month-over-month? | Visual V1 |
| BQ3 | Which plan (Free/Basic/Pro/Enterprise) churns the most? | Visual V3 |
| BQ4 | At what tenure do customers leave most? (the "danger zone") | Visual V4 |
| BQ5 | How much MRR do we lose to churn, and how much is at risk? | KPI cards K3, K4 |
| BQ6 | Do newer signup cohorts retain better than older ones? | Visual V5 |
| BQ7 | Which active customers are at highest risk of churning next? | KPI card K5, Visual V6 |

---

## 5. Data Cleaning Requirements

Performed **in order**; every step documented and verified against actual output.

| Step | Action | Rule applied |
|---|---|---|
| C1 | Load the CSV file | `pd.read_csv()` |
| C2 | Check shape, dtypes, nulls | `df.shape`, `df.info()`, `df.isna().sum()` |
| C3 | Remove duplicate CustomerIDs | `drop_duplicates(subset='CustomerID', keep='first')` → 7,035 → 7,000 |
| C4 | Parse dates | `pd.to_datetime(..., errors='coerce')` on all three date columns |
| C5 | Report Churned vs ChurnDate inconsistencies | 6 rows churned with no date, 3 rows active with a date — counted and reported; the flag is left as recorded (opt-in `fix_flags=True` trusts the date) |
| C6 | Recalculate TenureMonths | `floor((reference_date − SignupDate) / 30)` whole months, where the reference date is the latest `LastActivityDate` in the raw data (2026-12-07) |
| C7 | Remove invalid revenue | **Only for paid plans:** `~((Plan != 'Free') & (MonthlyRevenue <= 0))` — 15 rows removed, all 1,411 Free customers retained |
| C8 | Handle missing SupportTickets / FeatureUsageScore | Both filled with the **column median** (tickets 3 · usage 64.3) — the canonical method; grouped medians are noted as a refinement |
| C9 | Cap outliers | `SupportTickets` winsorised at the 99th percentile (16) — 55 rows capped, none deleted |
| C10 | Create derived columns | `DaysSinceLastActivity`, `ChurnMonth`, `TenureBucket`, `RiskScore` |
| C11 | Save cleaned data | `data/cleaned/clean_customers.csv` |

### 5.1 Critical correction to C7

An earlier draft of this PRD specified `drop rows where MonthlyRevenue <= 0`. That rule is **wrong for this dataset** — it silently deletes all 1,411 Free-plan customers, because ₹0 is a legitimate monthly revenue for a free tier. Since Free is also the highest-churn segment, that single filter would have hidden the project's biggest business finding.

**Corrected rule:**

```python
# ❌ Wrong — deletes every Free customer
# df = df[df['MonthlyRevenue'] > 0]

# ✅ Correct — only paid plans must have positive revenue
df = df[~((df['Plan'] != 'Free') & (df['MonthlyRevenue'] <= 0))]
```

### 5.2 Derived Columns (C10)

| Column | Formula | Used for |
|---|---|---|
| `DaysSinceLastActivity` | `(reference_date − LastActivityDate).days` | Risk score |
| `ChurnMonth` | `ChurnDate` → `YYYY-MM`, null when active | Monthly churn trend (V1) |
| `TenureBucket` | `pd.cut(TenureMonths, [-1, 3, 6, 12, 18, ∞], labels=['0-3m','4-6m','7-12m','13-18m','19m+'], include_lowest=True)` | Churn by tenure (V4), cohort (V5) |

> The **reference date is derived, not hard-coded**: `reference_date = max(LastActivityDate)` = **2026-12-07**. Recency and tenure are both measured against it, so regenerating the raw file with a later activity window keeps the pipeline correct instead of silently drifting.
| `RiskScore` | Points system (§8.1) | At-risk KPI (K5), risk segments (V6) |

> `include_lowest=True` is mandatory. Without it, the 23 customers with `TenureMonths = 0` fall outside the first bin and receive a null bucket.

**Acceptance check — all passed:**

| Check | Result |
|---|---|
| Row count | 6,985 |
| Duplicate `CustomerID` | 0 |
| Null `TenureBucket` | 0 |
| Null `RiskScore` | 0 |
| `Churned = "Yes"` with no `ChurnDate` | **6** — documented limitation: cancellation date unknown for these records; tenure measured to the reference date |
| `Churned = "No"` with a `ChurnDate` | **3** — left as recorded so the pipeline reproduces the published dataset; `fix_flags=True` corrects them to `Yes` (2,601 churned) |
| Zero / negative revenue on paid plans | 0 |
| Free plan customers retained | 1,411 ✔ |

---

## 6. KPI Definitions (Top 5)

These **5 KPIs** become the KPI cards at the top of the dashboard. Each tells a different part of the story.

| # | KPI | Definition | Story | Final value |
|---|---|---|---|---|
| K1 | **Total Customers** | `COUNTROWS(customers)` | Scale — how big is the business? | **6,985** |
| K2 | **Churn Rate** | Churned ÷ Total × 100 | Health — are customers staying? | **37.19%** |
| K3 | **MRR** | `SUM(MonthlyRevenue)` where Churned = "No" | Revenue — what do we earn today? | **₹12,391,213** |
| K4 | **MRR Lost to Churn** | `SUM(MonthlyRevenue)` where Churned = "Yes" | Impact — what have we already lost? | **₹3,863,905** |
| K5 | **At-Risk Customers** | Active customers with `RiskScore ≥ 4` | Action — who needs attention now? | **48** |

### 6.1 DAX implementation (Power BI)

```dax
Total Customers = COUNTROWS(clean_customers)

Churn Rate =
DIVIDE(
    CALCULATE(COUNTROWS(clean_customers), clean_customers[Churned] = "Yes"),
    COUNTROWS(clean_customers),
    0
)

MRR = CALCULATE(
    SUM(clean_customers[MonthlyRevenue]),
    clean_customers[Churned] = "No"
)

MRR Lost = CALCULATE(
    SUM(clean_customers[MonthlyRevenue]),
    clean_customers[Churned] = "Yes"
)

At-Risk Customers = CALCULATE(
    COUNTROWS(clean_customers),
    clean_customers[Churned] = "No",
    clean_customers[RiskScore] >= 4
)
```

> **Documented pitfall:** `SUM(clean_customers[Churned])` fails — `Churned` holds text ("Yes"/"No") and `SUM()` accepts numeric columns only. Counting text matches requires `CALCULATE(COUNTROWS(...), column = "value")`.

### 6.2 Looker Studio equivalents (calculated fields)

```
Churn Rate        = COUNT(CASE WHEN Churned = "Yes" THEN CustomerID END) / COUNT(CustomerID)
MRR               = SUM(CASE WHEN Churned = "No" THEN MonthlyRevenue END)
MRR Lost          = SUM(CASE WHEN Churned = "Yes" THEN MonthlyRevenue END)
At-Risk Customers = COUNT(CASE WHEN Churned = "No" AND RiskScore >= 4 THEN CustomerID END)
```

### 6.3 Additional KPIs (calculated for analysis, not on dashboard cards)

| Metric | Value |
|---|---|
| Active customers | 4,387 |
| Churned customers | 2,598 |
| Retention rate | 62.81% |
| ARPU (active) | ₹2,825 |
| Average tenure — churned / active | 11.50 / 12.84 months |
| Highest-churn plan | Free (60.88%) |
| **Revenue at risk** (48 active high-risk accounts) | **₹169,304** |
| MRR protected by a 5pp churn reduction | ₹986,467 |

All of these are implemented as functions in `src/kpis.py`.

---

## 7. Visualization Requirements (Top 6)

One page, **5 KPI cards + 6 charts**, no scrolling:

```
┌─────────────────────────────────────────────────────────┐
│  HEADER: Title + Date Range + Dataset Info              │
├─────────────────────────────────────────────────────────┤
│  KPI CARDS: 5 cards in one row                          │
│  [Customers] [Churn %] [MRR] [MRR Lost] [At-Risk]        │
├────────────────────────┬────────────────────────────────┤
│  V1: Monthly Churn     │  V2: MRR Trend                  │
│      Trend (line)      │      (area chart)               │
├────────────────────────┼────────────────────────────────┤
│  V3: Churn by Plan     │  V4: Churn by Tenure Bucket     │
│      (bar chart)       │      (bar chart)                │
├────────────────────────┼────────────────────────────────┤
│  V5: Cohort Retention  │  V6: Risk Segments              │
│      (heatmap)         │      (donut chart)              │
├────────────────────────┴────────────────────────────────┤
│  SUPPORTING TABLE: RiskScore detail (evidence for V6)    │
└─────────────────────────────────────────────────────────┘
```

| # | Chart | Type | Story it tells | Answers |
|---|---|---|---|---|
| V1 | Monthly Churn Trend | Line chart | Is churn improving or getting worse? | BQ2 |
| V2 | MRR Trend | Area chart | Is revenue growing or shrinking? | BQ5 |
| V3 | Churn by Plan | Bar chart | Which plan loses customers most? | BQ3 |
| V4 | Churn by Tenure Bucket | Bar chart | When do customers leave? (danger zone) | BQ4 |
| V5 | Cohort Retention Heatmap | Matrix / heatmap | Do newer cohorts retain better? | BQ6 |
| V6 | Risk Segments (Low/Med/High) | Donut chart | How many need attention now? | BQ7 |

### 7.1 Chart standards

- Consistent colour palette and one accent colour across the page.
- Percentage formatting on every churn-rate axis (never currency on a rate chart).
- Clear title plus a one-line insight caption per chart.
- Custom sort order on `TenureBucket` (0-3m → 19m+) — the default alphabetical sort destroys the danger-zone story.
- Every chart readable at a glance.

### 7.2 V1 design decision

`ChurnMonth` exists only for churned customers. Grouping a **churn rate** by `ChurnMonth` therefore produces ~100% in every group by definition, which is the bug observed during the build. V1 was therefore changed to plot **churned customer count per month** with blanks excluded — a metric that is honest and readable.

### 7.3 Supporting table (evidence for V6)

`RiskScore | Total MRR | MRR Lost | Churn Rate | Total Customers | Avg Tenure | Avg Usage | Avg Tickets`

This proves the risk segmentation is real rather than a visual artefact.

---

## 8. Advanced Analysis Requirements

### 8.1 Risk Scoring (for BQ7 / K5 / V6)

Points assigned to **every** customer row (a calculated **column**, not a measure):

| Condition | Points | Rationale |
|---|---|---|
| `FeatureUsageScore < 30` | +2 | Low adoption is the strongest churn predictor |
| `DaysSinceLastActivity > 50` | +2 | Disengagement precedes cancellation |
| `SupportTickets > 5` | +1 | Frustration / unresolved issues |
| `TenureMonths < 3` | +1 | New customers have not formed a habit |

| Score | Segment | Rationale |
|---|---|---|
| 0–1 | Low risk | Healthy |
| 2–3 | Medium risk | Watch |
| 4–5 | High risk | At-risk — action required |

#### Threshold calibration (documented decision)

The original threshold was `DaysSinceLastActivity > 60`. Against this dataset it flags very few customers, because **active** customers average only **40.5 days** of inactivity (max 239 on the canonical scale). A 60-day rule is an industry rule of thumb that does not fit this data's activity cadence.

| Threshold | Customers flagged | Verdict |
|---|---|---|
| > 60 days | 3 | Unusable — not a risk model |
| **> 50 days** | **48** | Actionable work queue |
| > 20 days | too many | Not actionable |

**Decision:** recalibrate to **> 50 days** and document it. Thresholds should be tuned to the actual distribution of the data, and that choice should be stated explicitly rather than inherited.

#### Column, not measure

The risk score is evaluated per customer row, so it must be a calculated **column**. A measure returns one value for the whole table, and referencing `clean_customers[RiskScore]` inside a measure throws: *"A single value for column 'RiskScore' cannot be determined."*

```dax
-- Calculated COLUMN
RiskScore =
VAR UsagePoints    = IF(clean_customers[FeatureUsageScore] < 30, 2, 0)
VAR InactivePoints = IF(clean_customers[DaysSinceLastActivity] > 50, 2, 0)
VAR TicketPoints   = IF(clean_customers[SupportTickets] > 5, 1, 0)
VAR TenurePoints   = IF(clean_customers[TenureMonths] < 3, 1, 0)
RETURN UsagePoints + InactivePoints + TicketPoints + TenurePoints

RiskSegment =
IF(clean_customers[RiskScore] >= 4, "High",
IF(clean_customers[RiskScore] >= 2, "Medium", "Low"))
```

### 8.2 Cohort Retention (for V5)

- Cohort = signup month (`SignupMonth`, `yyyy-mm`).
- Retention = percentage of the cohort still active after N months (N = 0…24).
- Output: a retention matrix (cohort × month offset) rendered as a heatmap.

Implementation in pure DAX (no Python export required):

```dax
MonthNumbers = GENERATESERIES(0, 24, 1)

SignupMonth = FORMAT(clean_customers[SignupDate], "yyyy-mm")

MonthsRetained =
IF(clean_customers[Churned] = "Yes",
   DATEDIFF(clean_customers[SignupDate], clean_customers[ChurnDate], MONTH),
   clean_customers[TenureMonths])

Cohort Size = COUNTROWS(clean_customers)

Retained at Month =
CALCULATE(
    COUNTROWS(clean_customers),
    clean_customers[MonthsRetained] >= SELECTEDVALUE(MonthNumbers[Value])
)

Retention % = DIVIDE([Retained at Month], [Cohort Size], 0)
```

`SELECTEDVALUE` reads the month number from each matrix **column header**, while the matrix **row** supplies the cohort filter — that filter context makes each cell unique.

### 8.3 Revenue Impact (for insights)

- MRR lost = monthly revenue of churned customers: **₹3,863,905**
- MRR held by active customers: **₹12,391,213**
- MRR held by the 48 active high-risk accounts: **₹169,304** — recoverable this month with a targeted save campaign
- Scenario: reducing churn by 5 percentage points protects roughly **₹0.5M MRR per month**

---

## 9. Dashboard Tool Strategy

The same cleaned dataset and the same KPI logic are implemented in three tools.

| Tool | Role in this project | Deliverable | Link |
|---|---|---|---|
| **Power BI Desktop** | Primary build — DAX measures, calculated columns, cohort matrix | `dashboards/powerbi/dashboard.pbix` | Local file (open in Power BI Desktop) |
| **Looker Studio** | Google-ecosystem build — calculated fields replace DAX | Published report | [datastudio.google.com/s/saC_pbYYxAA](https://datastudio.google.com/s/saC_pbYYxAA) |
| **Tableau Public** | Public portfolio build — published workbook | Workbook on Tableau Public | [SaaS Customer Churn Analysis](https://public.tableau.com/app/profile/ajit.jha/viz/SaaSCustomerChurnAnalysis_17958825824400/Dashboard1?publish=yes) |

### 9.1 Concept mapping across tools

| Concept | Power BI | Looker Studio | Tableau |
|---|---|---|---|
| KPI card | Card | Scorecard | Text / BAN |
| Trend chart | Line chart | Time series | Line mark |
| Comparison chart | Clustered bar | Bar chart | Bar mark |
| Heatmap | Matrix + conditional formatting | Table with heatmap | Highlight table |
| Donut | Donut chart | Pie (donut style) | Pie mark |
| Aggregation logic | DAX measure | Calculated field | Calculated field |
| Per-row label | Calculated column | Calculated field (row-level) | Calculated field |
| Rate calculation | `DIVIDE(..., 0)` | `COUNT(CASE…) / COUNT(…)` | `AVG(flag)` |

### 9.2 Tool-specific notes

- **Looker Studio:** `SUM(CASE WHEN … END)` returns null when no rows match, so MRR renders blank instead of zero — wrap in `NARY_MAX(x, 0)`.
- **Tableau:** use `AVG(Churned Flag)` rather than hand-rolled `SUM / COUNT` so percentages stay correct under filters.
- **Power BI:** clearing cross-filters (click empty canvas) is required before reading the at-risk card, otherwise a clicked table row can filter it to blank.

---

## 10. Project Structure

```
saas-churn-analysis/
├── README.md                        # Portfolio write-up (business problem → findings)
├── PRD.md                           # This document (v3.0)
├── LICENSE                          # MIT
├── requirements.txt                 # Python dependencies
├── .gitignore
├── data/
│   ├── raw/
│   │   └── saas_customers.csv       # 7,035 rows, 15 cols, intentionally messy
│   └── cleaned/
│       └── clean_customers.csv      # 6,985 rows, 19 cols, validated
├── notebooks/
│   └── analysis.ipynb               # Exploration, cleaning, KPI calculation
├── src/
│   ├── generate_data.py             # Sample data generator (SEED = 42)
│   ├── cleaning.py                  # Reusable cleaning functions
│   └── kpis.py                      # Reusable KPI functions
├── dashboards/
│   ├── powerbi/                     # dashboard.pbix
│   ├── looker/                      # Report link + notes
│   └── tableau/                     # Tableau Public link + notes
├── visuals/
│   └── screenshots/                 # powerbi / looker / tableau dashboard images
└── reports/
    ├── powerbi_guide.md             # Step-by-step DAX + visual build guide
    ├── insights.md                  # Findings & recommendations
    └── kpi_cards.html               # KPI definitions reference
```

---

## 11. Implementation Roadmap

| Phase | Tasks | Output | Status |
|---|---|---|---|
| **0. Setup** | Create folders, install packages, initialise notebook | Project skeleton | ✅ Done |
| **1. Generate Data** | Build `generate_data.py`, generate ~7,000 customers with realistic churn relationships and intentional defects | `saas_customers.csv` (7,035 rows) | ✅ Done |
| **2. Load & Explore** | Load CSV, profile shape/dtypes/nulls/duplicates, establish churn baseline | EDA in notebook | ✅ Done |
| **3. Clean** | Execute C1–C11, correct the Free-plan revenue bug, create derived columns, validate | `clean_customers.csv` (6,985 rows) | ✅ Done |
| **4. KPIs** | Define and implement K1–K5 in DAX and as calculated fields | 5 KPI cards | ✅ Done |
| **5. Charts** | Build V1–V6, apply conditional formatting and percentage axes | 6 visuals | ✅ Done |
| **6. Risk + Cohort** | Risk scoring with threshold calibration; cohort matrix in DAX; revenue impact | Risk segments, cohort heatmap | ✅ Done |
| **7. Dashboard** | Assemble the single page in Power BI, then rebuild in Looker Studio and Tableau; publish Tableau workbook | 3 dashboards | ✅ Done |
| **8. Report** | Write README and insights; document cleaning decisions, challenges and limitations | Portfolio documentation | ✅ Done |

**Total effort:** ~8–10 hours of focused work.

---

## 12. Tools & Technologies

| Tool | Use |
|---|---|
| Python 3.13 | Main language |
| pandas / NumPy | Data generation, cleaning, validation, feature engineering |
| Jupyter Notebook | Analysis walkthrough and documentation |
| Power BI Desktop | Primary single-page dashboard (KPI cards + 6 visuals) |
| DAX | Measures, calculated columns, cohort matrix logic |
| Looker Studio | Second dashboard implementation (calculated fields) |
| Tableau Public | Third dashboard implementation, published publicly |
| Git / GitHub | Version control and portfolio hosting |

---

## 13. Deliverables Checklist

- [x] Sample data generator (`src/generate_data.py`)
- [x] Raw sample data (`data/raw/saas_customers.csv` — 7,035 rows)
- [x] Cleaned dataset (`data/cleaned/clean_customers.csv` — 6,985 rows, 19 columns)
- [x] KPI cards reference (`reports/kpi_cards.html`)
- [x] Cleaned-data validation report (all checks passed)
- [x] **Power BI dashboard** (`dashboards/powerbi/dashboard.pbix`) — 5 cards + 6 visuals
- [x] **Looker Studio report** — published, live link in README
- [x] **Tableau workbook** — published to Tableau Public
- [x] Power BI build guide with all DAX measures (`reports/powerbi_guide.md`)
- [x] Findings and recommendations (`reports/insights.md`)
- [x] Portfolio README with business problem, method, findings, limitations (`README.md`)
- [x] Dashboard screenshots for all three tools (`visuals/screenshots/`)
- [ ] Jupyter notebook committed (`notebooks/analysis.ipynb`) — planned, not yet published

---

## 14. Success Criteria

1. ✅ The cleaning pipeline runs top to bottom without errors and produces 6,985 validated rows.
2. ✅ All 5 KPIs (K1–K5) are calculated, documented and match the cleaned dataset exactly.
3. ✅ All 6 visuals (V1–V6) exist with title, axis labels and insight caption.
4. ✅ Risk scoring covers 100% of customers; at-risk population is 48 accounts.
5. ✅ Cohort heatmap is implemented in DAX with 24 monthly cohorts.
6. ✅ Dashboard fits on **one page** — 5 KPI cards + 6 visuals, no scrolling.
7. ✅ The same dashboard exists in three BI tools with consistent numbers.
8. ✅ README explains the business problem, method, findings and recommendations in plain English.
9. ✅ A recruiter can understand the project within 5 minutes from the README and dashboard alone.

---

## 15. Common Pitfalls

| Pitfall | Why it matters | How it was handled here |
|---|---|---|
| Confusing churn rate with retention rate | Churn + Retention = 100% — mixing them misstates health | Separate, explicitly defined measures; retention appears only in the cohort view |
| Including Free plan in MRR | Free users pay ₹0 — but they must still be **counted** as customers | MRR filtered to `Churned = "No"`; Free retained in the customer base |
| Dropping `MonthlyRevenue <= 0` | Silently deletes the entire Free segment and hides the top finding | Filter applies to paid plans only (C7) |
| Using all customers as the monthly churn denominator | Denominator should be customers active at month start | V1 plots churned **counts**, avoiding a false rate |
| Binding a churn-rate chart to a revenue measure | Bars render at nearly identical heights in currency units | Charts bound to the `Churn Rate` measure and verified against a table first |
| Risk score without justification | Stakeholders cannot trust or challenge it | Every point is documented with a rationale; threshold calibration is recorded |
| Risk score created as a measure | Throws "a single value cannot be determined" per row | Implemented as a calculated column |
| Charts without insight captions | A chart without an insight is decoration, not analysis | Every visual carries a one-line takeaway |
| Dashboard with too many charts | Single page means focused | Hard cap at 6 visuals |
| No README | Recruiters will not read a notebook | README is a first-class deliverable |

---

## 16. Final Results

| Metric | Value |
|---|---|
| Total customers | 6,985 |
| Churned / Active | 2,598 / 4,387 |
| Overall churn rate | 37.19% |
| MRR (active) | ₹12,391,213 |
| MRR lost to churn | ₹3,863,905 |
| At-risk customers | 48 |
| Highest-churn plan | Free — 60.88% |
| Lowest-churn plan | Enterprise — 16.00% |
| Highest-churn tenure bucket | 0-3m — 50.57% |
| Worst acquisition channel | Paid Ads — 44.71% |
| Best acquisition channel | Referral — 27.67% |
| Peak churn month | October 2026 |

### Top recommendations (in priority order)

1. **90-day onboarding programme** with success check-ins at day 7/30/60 — targets the 50.6% churn in the first three months.
2. **Save campaign on the 48 high-risk active accounts** — protects roughly ₹169K MRR immediately.
3. **Free → paid conversion redesign** — reduces the largest churn pool.
4. **Usage-drop alerting** — flags accounts below 30 usage or above 30 days inactive.
5. **Shift acquisition budget from Paid Ads toward Referral / Partner** — 44.7% vs 27.7% churn.
6. **Root-cause review of the October 2026 spike.**

---

*End of PRD v3.0 — Status: ✅ All phases complete. Dashboards published in three BI tools. Remaining optional work: commit the analysis notebook and add a logistic-regression churn model for comparison against the rule-based risk score.*
