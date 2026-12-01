# Tableau / Power BI Dashboard Build Brief

Connect to `data/processed/fact_sales.csv` or the SQLite `fact_sales` table.

## Page 1 — Executive Overview
KPI cards: Net Sales, Orders, Average Order Value, Units Sold.
Charts: monthly net sales line chart; sales by region bar chart.
Filters: order date, region, category.

## Page 2 — Product Performance
Charts: net sales by category; top 10 products by net sales; units sold vs. net sales.
Filters: category, product.

## Page 3 — Customer Insights
Charts: top 20 customers by net sales; repeat vs. one-time customer count; region contribution.
Use distinct count of `order_id` for order count. Use `customer_id` for customer count.

## Dashboard QA checklist
- KPI totals reconcile to `fact_sales.csv`.
- Date filter changes every relevant chart.
- Currency formatting is INR.
- Titles state the metric and aggregation.
- No chart implies profit: cost data is not available.
