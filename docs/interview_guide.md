# Interview Preparation Guide

## 60-second project explanation
"I built a retail sales analytics workflow to demonstrate how I would turn raw transaction data into business reporting. I generated a clearly labelled synthetic dataset with orders, customers, and products; used Pandas to remove duplicate orders, handle invalid quantities and missing fields, and join the tables; calculated gross sales, discounts, and net sales; loaded the cleaned fact table into SQLite; and wrote SQL queries for monthly trends, category and regional performance, top products, average order value, and repeat-customer rate. Finally, I exported dashboard-ready data and charts, with a dashboard specification for Tableau or Power BI. The dataset is synthetic, so the project demonstrates the workflow rather than claiming real commercial findings."

## Be ready to explain
1. Why did you create a fact table? It provides one row per valid order line with dimensions needed for analysis.
2. Why remove duplicates using `order_id`? The generator creates one line per order; the duplicate rows are intentional quality issues. In a real multi-line order model, the key would need to include order line ID instead.
3. Why use a left join? Preserve valid order records while enriching them with customer and product attributes; then remove rows missing required dimension data.
4. What is AOV? Net sales divided by distinct order count.
5. Why use `COUNT(DISTINCT order_id)`? To avoid counting the same order multiple times if the data model later expands to multiple lines per order.
6. What is a CTE? A named temporary result set used to structure a query.
7. What are the limitations? Synthetic data; no returns, costs, tax, shipping, stock, or marketing spend.
8. What would you improve with real data? Add order-line IDs, returns, costs, product inventory, campaign data, data validation tests, and scheduled refresh.

## Do not claim
- That the data came from a real retailer.
- That the dashboard is interactive until you build it in Tableau or Power BI.
- That the project improved actual revenue or business performance.
- That you used advanced SQL/Python features you cannot explain.
