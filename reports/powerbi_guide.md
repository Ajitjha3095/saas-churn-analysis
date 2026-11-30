# Power BI Dashboard Guide — SaaS Churn Analysis

> Step-by-step guide to build your single-page dashboard in Power BI.

---

## Prerequisites

1. **Download Power BI Desktop** (free): https://powerbi.microsoft.com/desktop/
2. **Your cleaned data**: `data/cleaned/clean_customers.csv` (6,985 rows, 19 columns)

---

## Step 1: Import Data

1. Open Power BI Desktop
2. Click **Get Data → Text/CSV**
3. Select `data/cleaned/clean_customers.csv`
4. Click **Load** (not Transform — data is already clean!)
5. Verify: 6,985 rows, 19 columns in the Data view

---

## Step 2: Create DAX Measures (5 KPIs)

In Power BI, KPIs are calculated using **DAX formulas** (not Python). Create these measures:

### K1: Total Customers
```dax
Total Customers = COUNTROWS('Clean Customers')
```

### K2: Churn Rate
```dax
Churn Rate = 
DIVIDE(
    CALCULATE(COUNTROWS('Clean Customers'), 'Clean Customers'[Churned] = "Yes"),
    COUNTROWS('Clean Customers'),
    0
)
```
> Format as **Percentage** (1 decimal place)

### K3: MRR (Active Customers Only)
```dax
MRR = 
CALCULATE(
    SUM('Clean Customers'[MonthlyRevenue]),
    'Clean Customers'[Churned] = "No"
)
```
> Format as **Currency** (₹)

### K4: MRR Lost to Churn
```dax
MRR Lost = 
CALCULATE(
    SUM('Clean Customers'[MonthlyRevenue]),
    'Clean Customers'[Churned] = "Yes"
)
```
> Format as **Currency** (₹)

### K5: At-Risk Customers
```dax
At-Risk Customers = 
CALCULATE(
    COUNTROWS('Clean Customers'),
    'Clean Customers'[Churned] = "No",
    'Clean Customers'[RiskScore] >= 4
)
```

---

## Step 3: Build KPI Cards (Top Row)

1. Add **5 Card visuals** in a row at the top
2. Drag each measure into one card:
   - Card 1 → `Total Customers`
   - Card 2 → `Churn Rate`
   - Card 3 → `MRR`
   - Card 4 → `MRR Lost`
   - Card 5 → `At-Risk Customers`
3. Format: large font, bold, consistent colors
4. Add titles above each card

---

## Step 4: Build 6 Visuals

### V1: Monthly Churn Trend (Line Chart)
- **X-axis:** `ChurnMonth`
- **Y-axis:** `Churn Rate` measure
- **Filter:** Churned = "Yes" (or use a churn count measure)
- Shows: is churn improving over time?

### V2: MRR Trend (Area Chart)
- **X-axis:** `ChurnMonth` (or SignupDate month)
- **Y-axis:** `MRR` measure
- Shows: is revenue growing?

### V3: Churn by Plan (Bar Chart)
- **X-axis:** `Plan`
- **Y-axis:** `Churn Rate` measure
- Shows: Free churns most, Enterprise least

### V4: Churn by Tenure Bucket (Bar Chart)
- **X-axis:** `TenureBucket`
- **Y-axis:** `Churn Rate` measure
- Shows: the "danger zone" (0-3 months)

### V5: Cohort Retention Heatmap (Matrix)
- **Rows:** Signup month (create a `SignupMonth` column)
- **Columns:** Months since signup (0, 1, 2, 3...)
- **Values:** Retention %
- Conditional formatting: color scale (red → green)

### V6: Risk Segments (Donut Chart)
- **Legend:** Risk segment (create a `RiskSegment` column: Low/Medium/High)
- **Values:** Count of active customers
- Shows: how many need attention

---

## Step 5: Layout (Single Page)

```
┌─────────────────────────────────────────────┐
│  Title: SaaS Churn Dashboard                │
│  Subtitle: Dec 2024 – Nov 2026 | 6,985 users │
├─────────────────────────────────────────────┤
│  [Card] [Card] [Card] [Card] [Card]         │  ← 5 KPI cards
├──────────────────┬──────────────────────────┤
│  V1: Churn Trend │  V2: MRR Trend           │
├──────────────────┼──────────────────────────┤
│  V3: By Plan     │  V4: By Tenure           │
├──────────────────┼──────────────────────────┤
│  V5: Heatmap     │  V6: Risk Donut          │
├──────────────────┴──────────────────────────┤
│  Key Insights (text box)                    │
└─────────────────────────────────────────────┘
```

---

## Step 6: Add Insights Text Box

Add a text box at the bottom with 3-5 key findings:
- "Free plan churns at 60.9% — 4× higher than Enterprise"
- "Customers in their first 3 months are the highest risk"
- "₹3.86M MRR is lost to churn every month"
- "48 active customers are high-risk and need immediate attention"

---

## Step 7: Save & Export

1. **Save** as `reports/dashboard.pbix`
2. **Export** screenshots of the dashboard for your portfolio
3. **Document** in README.md with screenshots

---

## DAX Quick Reference

| Function | What it does |
|---|---|
| `COUNTROWS(table)` | Count rows in a table |
| `SUM(column)` | Sum a numeric column |
| `CALCULATE(expr, filter)` | Calculate with filters applied |
| `DIVIDE(num, den, alt)` | Safe division (returns alt if den=0) |
| `FILTER(table, condition)` | Filter rows by condition |

---

## Tips

- **Slicers:** Add slicers for Plan, Industry, Country — makes dashboard interactive!
- **Bookmarks:** Create bookmarks for different views (e.g., "By Plan", "By Tenure")
- **Themes:** Use a consistent color theme across all visuals
- **Tooltips:** Add detail tooltips on hover for extra info

---

*Next: Build the dashboard in Power BI Desktop. Save as `reports/dashboard.pbix`.*
