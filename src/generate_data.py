from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"

def generate(seed: int = 42, n_orders: int = 5000):
    """Create reproducible synthetic retail source tables."""
    rng = np.random.default_rng(seed)
    RAW.mkdir(parents=True, exist_ok=True)

    regions = ["North", "South", "East", "West", "Central"]
    categories = {
        "Electronics": ["Wireless Mouse", "Keyboard", "Headphones", "Monitor", "Webcam"],
        "Home": ["Desk Lamp", "Storage Box", "Water Bottle", "Bedsheet", "Cookware Set"],
        "Fashion": ["Backpack", "T-Shirt", "Sneakers", "Wallet", "Jacket"],
        "Books": ["Data Science Handbook", "Fiction Novel", "Business Strategy", "Cookbook", "Biography"],
        "Sports": ["Yoga Mat", "Dumbbell Set", "Football", "Running Bottle", "Resistance Band"],
    }
    product_rows = []
    pid = 1
    for category, names in categories.items():
        for name in names:
            product_rows.append({
                "product_id": f"P{pid:03d}", "product_name": name,
                "category": category, "unit_price": round(float(rng.uniform(180, 8500)), 2)
            })
            pid += 1
    products = pd.DataFrame(product_rows)

    n_customers = 1200
    customers = pd.DataFrame({
        "customer_id": [f"C{i:04d}" for i in range(1, n_customers + 1)],
        "region": rng.choice(regions, n_customers, p=[.22, .24, .16, .20, .18]),
        "signup_date": pd.to_datetime(rng.choice(pd.date_range("2023-01-01", "2025-12-31"), n_customers)).strftime("%Y-%m-%d")
    })

    dates = pd.to_datetime(rng.choice(pd.date_range("2025-01-01", "2025-12-31"), n_orders))
    cust_ids = rng.choice(customers["customer_id"], n_orders)
    prod_ids = rng.choice(products["product_id"], n_orders)
    qty = rng.integers(1, 5, n_orders)
    discounts = rng.choice([0, .05, .10, .15, .20], n_orders, p=[.30, .20, .25, .15, .10])
    orders = pd.DataFrame({
        "order_id": [f"O{i:06d}" for i in range(1, n_orders + 1)],
        "order_date": dates.strftime("%Y-%m-%d"),
        "customer_id": cust_ids, "product_id": prod_ids,
        "quantity": qty, "discount_pct": discounts
    })
    # Deliberate data-quality issues for cleaning practice.
    orders.loc[rng.choice(orders.index, 18, replace=False), "discount_pct"] = np.nan
    orders.loc[rng.choice(orders.index, 12, replace=False), "quantity"] = 0
    orders = pd.concat([orders, orders.sample(15, random_state=seed)], ignore_index=True)

    customers.to_csv(RAW / "customers.csv", index=False)
    products.to_csv(RAW / "products.csv", index=False)
    orders.to_csv(RAW / "orders.csv", index=False)
    return orders, customers, products

if __name__ == "__main__":
    generate()
