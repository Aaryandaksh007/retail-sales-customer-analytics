from pathlib import Path
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DB = ROOT / "data" / "retail_analytics.db"
OUT = ROOT / "data" / "processed"
CHARTS = ROOT / "reports" / "charts"

QUERIES = {
"monthly_sales": """
SELECT order_month, ROUND(SUM(net_sales), 2) AS net_sales,
       COUNT(DISTINCT order_id) AS orders
FROM fact_sales GROUP BY order_month ORDER BY order_month;
""",
"category_performance": """
SELECT category, ROUND(SUM(net_sales), 2) AS net_sales,
       SUM(quantity) AS units_sold, COUNT(DISTINCT order_id) AS orders
FROM fact_sales GROUP BY category ORDER BY net_sales DESC;
""",
"regional_performance": """
SELECT region, ROUND(SUM(net_sales), 2) AS net_sales,
       COUNT(DISTINCT order_id) AS orders
FROM fact_sales GROUP BY region ORDER BY net_sales DESC;
""",
"top_products": """
SELECT product_name, category, ROUND(SUM(net_sales), 2) AS net_sales,
       SUM(quantity) AS units_sold
FROM fact_sales GROUP BY product_id, product_name, category
ORDER BY net_sales DESC LIMIT 10;
""",
"customer_value": """
SELECT customer_id, region, COUNT(DISTINCT order_id) AS orders,
       ROUND(SUM(net_sales), 2) AS net_sales
FROM fact_sales GROUP BY customer_id, region
ORDER BY net_sales DESC LIMIT 20;
""",
"repeat_customer_summary": """
WITH customer_orders AS (
  SELECT customer_id, COUNT(DISTINCT order_id) AS order_count
  FROM fact_sales GROUP BY customer_id
)
SELECT COUNT(*) AS customers,
       SUM(CASE WHEN order_count > 1 THEN 1 ELSE 0 END) AS repeat_customers,
       ROUND(100.0 * SUM(CASE WHEN order_count > 1 THEN 1 ELSE 0 END) / COUNT(*), 2) AS repeat_customer_pct
FROM customer_orders;
"""
}

def run_analysis():
    OUT.mkdir(parents=True, exist_ok=True)
    CHARTS.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(DB) as con:
        results = {name: pd.read_sql_query(query, con) for name, query in QUERIES.items()}
    for name, df in results.items():
        df.to_csv(OUT / f"{name}.csv", index=False)

    monthly = results["monthly_sales"]
    category = results["category_performance"]
    region = results["regional_performance"]
    repeat = results["repeat_customer_summary"].iloc[0]
    total_sales = float(monthly["net_sales"].sum())
    total_orders = int(monthly["orders"].sum())
    aov = total_sales / total_orders if total_orders else 0
    total_units = int(category["units_sold"].sum())

    fig, ax = plt.subplots(figsize=(9, 4.5))
    ax.plot(monthly["order_month"], monthly["net_sales"], marker="o")
    ax.set(title="Monthly Net Sales", xlabel="Month", ylabel="Net sales")
    ax.tick_params(axis="x", rotation=45)
    fig.tight_layout(); fig.savefig(CHARTS / "monthly_net_sales.png", dpi=160); plt.close(fig)

    fig, ax = plt.subplots(figsize=(8, 4.5))
    category.sort_values("net_sales").plot(kind="barh", x="category", y="net_sales", ax=ax, legend=False)
    ax.set(title="Net Sales by Category", xlabel="Net sales", ylabel="Category")
    fig.tight_layout(); fig.savefig(CHARTS / "category_sales.png", dpi=160); plt.close(fig)

    fig, ax = plt.subplots(figsize=(8, 4.5))
    region.sort_values("net_sales").plot(kind="barh", x="region", y="net_sales", ax=ax, legend=False)
    ax.set(title="Net Sales by Region", xlabel="Net sales", ylabel="Region")
    fig.tight_layout(); fig.savefig(CHARTS / "regional_sales.png", dpi=160); plt.close(fig)

    summary = f"""# Executive Summary — Retail Sales Analytics

## Dataset and method
The analysis uses a **synthetically generated** retail transaction dataset for calendar year 2025. The pipeline removes duplicate order IDs, invalid quantities, missing required fields, and invalid discount values before calculating sales measures.

## KPI snapshot
- **Net sales:** ₹{total_sales:,.2f}
- **Orders:** {total_orders:,}
- **Average order value:** ₹{aov:,.2f}
- **Units sold:** {total_units:,}
- **Customers represented in transactions:** {int(repeat['customers']):,}
- **Repeat customers:** {int(repeat['repeat_customers']):,} ({float(repeat['repeat_customer_pct']):.2f}%)

## Findings to validate in dashboard
- Highest-revenue category: **{category.iloc[0]['category']}** (₹{category.iloc[0]['net_sales']:,.2f}).
- Highest-revenue region: **{region.iloc[0]['region']}** (₹{region.iloc[0]['net_sales']:,.2f}).
- Best month by net sales: **{monthly.loc[monthly['net_sales'].idxmax(), 'order_month']}**.

## Business recommendations (based only on this synthetic exercise)
1. Compare category-level sales with units sold to distinguish high-value products from high-volume products.
2. Review monthly sales seasonality before planning promotions or inventory.
3. Segment repeat and one-time customers, then test retention campaigns with real business data.
4. Use regional contribution to prioritize deeper market research; do not assume the synthetic regional pattern reflects actual demand.

## Limitations
No returns, shipping, tax, inventory, cost of goods, or marketing spend are modeled. Therefore this project cannot calculate profit, customer acquisition cost, or true lifetime value.
"""
    (ROOT / "reports" / "summary.md").write_text(summary, encoding="utf-8")
    return summary

if __name__ == "__main__":
    print(run_analysis())
