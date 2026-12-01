# Data Dictionary

## Raw tables

### orders.csv
| Column | Meaning |
|---|---|
| order_id | Unique transaction identifier |
| order_date | Date of purchase |
| customer_id | Customer key |
| product_id | Product key |
| quantity | Units purchased |
| discount_pct | Discount fraction from 0 to 1 |

### customers.csv
| Column | Meaning |
|---|---|
| customer_id | Unique customer key |
| region | Synthetic sales region |
| signup_date | Customer signup date |

### products.csv
| Column | Meaning |
|---|---|
| product_id | Unique product key |
| product_name | Product label |
| category | Product category |
| unit_price | Selling price per unit in INR |

## Analytical table: fact_sales
Includes transaction fields joined with customer and product attributes, plus:
- `gross_sales = quantity × unit_price`
- `discount_amount = gross_sales × discount_pct`
- `net_sales = gross_sales − discount_amount`
- `order_month = YYYY-MM` derived from order date
