# Retail Sales & Customer Analytics

**Portfolio project | Python • Pandas • SQL • SQLite • Tableau/Power BI-ready exports**

## Business problem
A retail business needs to understand sales performance, product mix, customer value, and regional performance. This project builds a reproducible analytics workflow that turns transaction-level data into clean analytical tables, SQL insights, and dashboard-ready CSVs.

> **Data transparency:** The included dataset is synthetically generated for learning and portfolio demonstration. It is not company, customer, or market data. Do not describe the findings as real-world business results.

## What the project does
1. Generates a deterministic retail dataset (orders, customers, products).
2. Validates and cleans data with Pandas.
3. Loads normalized source tables and an analytical fact table into SQLite.
4. Runs SQL analyses for revenue trends, category performance, customer value, and regional performance.
5. Exports clean CSVs and KPI summaries for Tableau or Power BI.
6. Creates static charts and a concise executive report.

## Tech stack
- Python 3, Pandas, NumPy
- SQL and SQLite
- Matplotlib / Seaborn for exploratory charts
- Tableau or Power BI for an optional interactive dashboard

## Quick start
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python src/run_pipeline.py
```
The pipeline creates `data/raw/`, `data/processed/`, `reports/charts/`, and `reports/summary.md` outputs.

## Repository structure
```text
retail_analytics_portfolio/
├── data/
│   ├── raw/                 # generated source CSVs
│   └── processed/           # clean fact table and dashboard extracts
├── docs/                    # data dictionary, dashboard brief, interview guide
├── reports/
│   ├── charts/              # generated charts
│   └── summary.md           # executive summary
├── sql/                     # reusable analytical SQL
├── src/
│   ├── generate_data.py     # reproducible synthetic data generation
│   ├── pipeline.py          # validation, cleaning, transformations, SQLite load
│   ├── analysis.py          # SQL analyses and exports
│   └── run_pipeline.py      # one-command runner
└── tests/
```

## Key business questions
- How does monthly revenue change over time?
- Which product categories contribute most to revenue and units sold?
- Which regions contribute the most revenue?
- What is the average order value (AOV)?
- How concentrated is revenue among repeat customers?
- Which products have high revenue but low order volume?

## Metric definitions
- **Gross sales:** `quantity × unit_price`
- **Discount amount:** `gross_sales × discount_pct`
- **Net sales:** `gross_sales − discount_amount`
- **Orders:** distinct `order_id` count
- **AOV:** net sales divided by distinct orders
- **Repeat customer:** customer with more than one distinct order

## Important analytical caveats
- Dataset is synthetic and deliberately contains missing values and duplicate rows for cleaning practice.
- There are no taxes, shipping costs, returns, or inventory constraints in the model.
- The synthetic patterns are designed for demonstration; do not claim they prove actual market behavior.
- Dashboard numbers should be refreshed by running the pipeline after changing the raw data.

## Suggested dashboard pages
1. **Executive Overview:** net sales, orders, AOV, units sold, monthly sales trend.
2. **Product Performance:** category sales, top products, units vs. net sales.
3. **Customer & Region:** repeat-customer share, top customers, regional contribution.

## How to explain this project
Use the interview guide in `docs/interview_guide.md`. Be transparent that you designed and built the workflow using generated practice data. You should be able to explain every metric, cleaning rule, SQL query, and design choice before listing it as completed work.
