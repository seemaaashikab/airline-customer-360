"""
main.py
-------
Run the whole Customer 360 pipeline end to end:

    load raw data  ->  build unified view  ->  segment  ->  save outputs

Usage (from inside the Airline_Project folder):
    python main.py
"""

import os
from src import config
from src.load_data import load_raw, validate
from src.build_unified_view import build_unified_view
from src.segment import add_segments


def main():
    print("Step 1: Load raw data")
    raw = load_raw()
    validate(raw)

    print("\nStep 2: Build unified Customer 360 view")
    unified = build_unified_view(raw)

    print("\nStep 3: Assign segments")
    segmented = add_segments(unified)

    print("\nStep 4: Save outputs")
    os.makedirs(config.OUTPUT_DIR, exist_ok=True)

    view_path = os.path.join(config.OUTPUT_DIR, "customer_360_view.csv")
    segmented.to_csv(view_path, index=False)
    print(f"  saved unified view  -> {view_path}")

    # A small segment summary table, handy for the case study / dashboard.
    summary = (
        segmented.groupby("segment")
        .agg(
            customers=("customer_key", "count"),
            avg_age=("age", "mean"),
            avg_experience=("experience_score", "mean"),
            pct_satisfied=("is_satisfied", "mean"),
        )
        .round(2)
        .sort_values("customers", ascending=False)
    )
    summary_path = os.path.join(config.OUTPUT_DIR, "segment_summary.csv")
    summary.to_csv(summary_path)
    print(f"  saved segment summary -> {summary_path}")

    print("\nDone. Open the outputs folder to see the results.")


if __name__ == "__main__":
    main()
