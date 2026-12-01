from pathlib import Path
import sqlite3
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
PROCESSED = ROOT / "data" / "processed"
DB_PATH = ROOT / "data" / "retail_analytics.db"

def build_analytics_table():
    PROCESSED.mkdir(parents=True, exist_ok=True)
    orders = pd.read_csv(RAW / "orders.csv")
    customers = pd.read_csv(RAW / "customers.csv")
    products = pd.read_csv(RAW / "products.csv")

    # Remove exact duplicate transactions.
    orders = orders.drop_duplicates(subset=["order_id"], keep="first").copy()
    # Parse dates and enforce sensible business rules.
    orders["order_date"] = pd.to_datetime(orders["order_date"], errors="coerce")
    orders["quantity"] = pd.to_numeric(orders["quantity"], errors="coerce")
    orders["discount_pct"] = pd.to_numeric(orders["discount_pct"], errors="coerce")
    orders = orders.dropna(subset=["order_date", "customer_id", "product_id", "quantity"])
    orders = orders.loc[(orders["quantity"] > 0) & orders["discount_pct"].between(0, 1)].copy()

    # Join transactional facts to customer and product dimensions.
    fact = (orders.merge(customers, on="customer_id", how="left", validate="many_to_one")
                  .merge(products, on="product_id", how="left", validate="many_to_one"))
    fact = fact.dropna(subset=["region", "product_name", "category", "unit_price"])
    fact["gross_sales"] = fact["quantity"] * fact["unit_price"]
    fact["discount_amount"] = fact["gross_sales"] * fact["discount_pct"]
    fact["net_sales"] = fact["gross_sales"] - fact["discount_amount"]
    fact["order_month"] = fact["order_date"].dt.to_period("M").astype(str)
    fact["order_date"] = fact["order_date"].dt.strftime("%Y-%m-%d")

    fact.to_csv(PROCESSED / "fact_sales.csv", index=False)
    # Load source dimensions and cleaned fact into SQLite.
    with sqlite3.connect(DB_PATH) as con:
        customers.to_sql("dim_customers", con, if_exists="replace", index=False)
        products.to_sql("dim_products", con, if_exists="replace", index=False)
        fact.to_sql("fact_sales", con, if_exists="replace", index=False)
    return fact

if __name__ == "__main__":
    df = build_analytics_table()
    print(f"Clean fact rows: {len(df):,}")
    print(f"SQLite database: {DB_PATH}")
