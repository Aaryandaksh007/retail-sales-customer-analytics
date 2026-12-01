from generate_data import generate
from pipeline import build_analytics_table
from analysis import run_analysis

def main():
    generate()
    fact = build_analytics_table()
    print(f"Built fact table with {len(fact):,} valid transaction rows.")
    print(run_analysis())
    print("Pipeline complete. See reports/summary.md and data/processed/.")

if __name__ == "__main__":
    main()
