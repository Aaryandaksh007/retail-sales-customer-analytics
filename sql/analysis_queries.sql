-- 1. Monthly net sales and order count
SELECT order_month, ROUND(SUM(net_sales), 2) AS net_sales,
       COUNT(DISTINCT order_id) AS orders
FROM fact_sales
GROUP BY order_month
ORDER BY order_month;

-- 2. Category contribution
SELECT category, ROUND(SUM(net_sales), 2) AS net_sales,
       SUM(quantity) AS units_sold,
       ROUND(100.0 * SUM(net_sales) / (SELECT SUM(net_sales) FROM fact_sales), 2) AS sales_share_pct
FROM fact_sales
GROUP BY category
ORDER BY net_sales DESC;

-- 3. Regional performance
SELECT region, ROUND(SUM(net_sales), 2) AS net_sales,
       COUNT(DISTINCT order_id) AS orders
FROM fact_sales
GROUP BY region
ORDER BY net_sales DESC;

-- 4. Top 10 products
SELECT product_name, category, ROUND(SUM(net_sales), 2) AS net_sales,
       SUM(quantity) AS units_sold
FROM fact_sales
GROUP BY product_id, product_name, category
ORDER BY net_sales DESC
LIMIT 10;

-- 5. Repeat customer rate
WITH customer_orders AS (
  SELECT customer_id, COUNT(DISTINCT order_id) AS order_count
  FROM fact_sales
  GROUP BY customer_id
)
SELECT COUNT(*) AS customers,
       SUM(CASE WHEN order_count > 1 THEN 1 ELSE 0 END) AS repeat_customers,
       ROUND(100.0 * SUM(CASE WHEN order_count > 1 THEN 1 ELSE 0 END) / COUNT(*), 2) AS repeat_customer_pct
FROM customer_orders;

-- 6. Average order value
SELECT ROUND(SUM(net_sales) / COUNT(DISTINCT order_id), 2) AS average_order_value
FROM fact_sales;
