# Insights & Recommendations — SaaS Customer Churn

**Dataset:** 6,985 customers · Dec 2024 – Nov 2026 · Reference date 11 Nov 2026
**Overall churn:** 37.19% (2,598 churned / 4,387 active)

---

## 1. The headline

The business is losing **more than one in three customers**, with **₹3.86M of monthly
recurring revenue already gone** and another **₹169K sitting in 48 high-risk active accounts**.
Churn is not random — it clusters tightly by plan, tenure, and disengagement.

---

## 2. What the data says

### Finding 1 — Plan tier is the single biggest churn driver

| Plan | Customers | Churn Rate | MRR Lost |
|---|---|---|---|
| Free | 1,411 | **60.88%** | ₹0 |
| Basic | 2,813 | **39.14%** | ₹1.93M |
| Pro | 2,086 | **25.41%** | ₹1.62M |
| Enterprise | 675 | **16.00%** | ₹0.31M |

A **3.8× spread** between Free and Enterprise. Free users behave like leads, not customers.

### Finding 2 — The 0–3 month window is the danger zone

| Tenure | Churn Rate |
|---|---|
| **0-3m** | **50.57%** |
| 4-6m | 42.31% |
| 7-12m | 35.03% |
| 13-18m | 33.15% |
| 19m+ | 33.91% |

**Half of new customers leave within 90 days.** Survival past month 3 drops churn by ~8
points and then flattens — the habit is formed or it isn't.

### Finding 3 — Inactivity is the loudest warning signal

| Signal | Churned avg | Active avg |
|---|---|---|
| DaysSinceLastActivity | **190.6** | **40.5** |
| FeatureUsageScore | 60.73 | 65.56 |
| SupportTickets | 3.49 | 3.10 |

Churned customers had been dark for roughly **6 months** before cancelling. Usage gap is
small; **recency gap is enormous.**

### Finding 4 — Paid acquisition buys churn

| Source | Churn Rate |
|---|---|
| **Paid Ads** | **44.71%** |
| Organic | 38.56% |
| Direct | 37.31% |
| Partner | 34.45% |
| **Referral** | **27.67%** |

Paid Ads churn **1.6× worse** than Referral. CAC payback on paid is likely negative at
this retention level.

### Finding 5 — The risk score works

| RiskScore | Customers | Churn Rate | MRR |
|---|---|---|---|
| 0 | 2,983 | 2.88% | ₹7.99M |
| 1 | 744 | 27.42% | ₹2.09M |
| 2 | 2,392 | 68.60% | ₹4.39M |
| 3 | 535 | 71.78% | ₹1.18M |
| 4 | 284 | 85.56% | ₹0.54M |
| 5 | 47 | 85.11% | ₹0.07M |

Monotonic, steep, and actionable: score 0→5 moves churn from 2.9% to 85%.

### Finding 6 — October 2026 was the worst month

Churned-customer counts rose through 2026, **peaked in October**, began falling in November.
MRR lost follows the same shape — investigate the Sept–Oct change (pricing, competitor,
product release, or support backlog).

---

## 3. What to do — ranked by impact

| # | Action | Segment | Why it's first |
|---|---|---|---|
| 1 | **90-day onboarding programme** (guided setup, check-ins at day 7/30/60, activation milestone) | New (<3 months) | Largest churn pool: 50.6% of it |
| 2 | **Save campaign on 48 high-risk active accounts** — CSM calls, usage review, retention offer | `RiskScore ≥ 4`, active | ~₹169K MRR recoverable *this month* |
| 3 | **Free → paid funnel redesign** — better paywall placement, in-product upgrade triggers | Free (60.9%) | Largest raw churn volume |
| 4 | **Usage-drop alerting** — auto-flag accounts with usage < 30 or inactivity > 30 days | All active | Acts before the 190-day dark period |
| 5 | **Shift budget from Paid Ads to Referral/Partner** | Acquisition | 44.7% vs 27.7% churn |
| 6 | **Root-cause review of the October spike** | Oct 2026 cohort | Prevents repeat |

---

## 4. How to measure success

| Metric | Now | Target (6 months) |
|---|---|---|
| Overall churn rate | 37.19% | < 32% |
| 0-3m churn rate | 50.57% | < 40% |
| Free plan churn | 60.88% | < 50% |
| High-risk active accounts | 48 | < 20 |
| MRR lost / month | ₹3.86M (cumulative) | −20% |

---

## 5. Caveats

- Data is **synthetic** — realistic relationships by design, but not a real company. These
  findings demonstrate method.
- `FeatureUsageScore` is a **snapshot**, not a trend — "usage declining" is inferred from
  inactivity, not measurement.
- Risk score is **rule-based**, not trained or holdout-validated. A logistic regression with
  AUC reporting is the natural next step.
