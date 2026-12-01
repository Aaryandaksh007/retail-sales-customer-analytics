from pathlib import Path
import sqlite3

ROOT = Path(__file__).resolve().parents[1]

def test_fact_table_has_valid_sales():
    db = ROOT / "data" / "retail_analytics.db"
    assert db.exists(), "Run python src/run_pipeline.py first"
    with sqlite3.connect(db) as con:
        rows = con.execute("""
            SELECT COUNT(*), MIN(quantity), MIN(discount_pct), MIN(net_sales)
            FROM fact_sales
        """).fetchone()
    assert rows[0] > 0
    assert rows[1] > 0
    assert 0 <= rows[2] <= 1
    assert rows[3] >= 0
