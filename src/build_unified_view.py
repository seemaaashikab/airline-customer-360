"""
build_unified_view.py
---------------------
Step 2: build the single Customer 360 view.

This is the heart of the project and the part you spend interview time on. We take
the raw table and produce ONE clean row per customer, pulling fields from the three
logical sources (booking, loyalty, profile) into a single record, applying the
transformation rules documented in the data-mapping artefact.
"""

import pandas as pd
from . import config


def build_unified_view(raw):
    """Return a tidy one-row-per-customer Customer 360 table."""

    # Start the unified table with the customer key.
    unified = pd.DataFrame()
    unified["customer_key"] = raw[config.CUSTOMER_KEY]

    # --- PROFILE source ----------------------------------------------------
    unified["gender"] = raw["Gender"]
    unified["age"] = raw["Age"]
    # Derived field: age band (a transformation, good to show in the mapping).
    unified["age_band"] = pd.cut(
        raw["Age"],
        bins=[0, 25, 40, 60, 200],
        labels=["under_25", "25_40", "40_60", "over_60"],
    )

    # --- BOOKING source ----------------------------------------------------
    unified["travel_type"] = raw["Type of Travel"]
    unified["travel_class"] = raw["Class"]
    unified["flight_distance"] = raw["Flight Distance"]
    # Rule: total delay = departure + arrival delay. Missing arrival delay -> 0.
    unified["total_delay_mins"] = (
        raw["Departure Delay in Minutes"].fillna(0)
        + raw["Arrival Delay in Minutes"].fillna(0)
    )

    # --- LOYALTY source ----------------------------------------------------
    # Standardise the messy 'disloyal Customer' label to a clean flag.
    unified["is_loyal"] = (
        raw["Customer Type"].str.strip().str.lower() == "loyal customer"
    )
    unified["is_satisfied"] = (
        raw["satisfaction"].str.strip().str.lower() == "satisfied"
    )

    # --- Derived experience score -----------------------------------------
    # Collapse the 14 service ratings (0-5) into one average experience score.
    service = raw[config.SERVICE_COLS].replace(0, pd.NA)  # 0 means "not rated"
    unified["experience_score"] = service.mean(axis=1).round(2)

    # --- Deduplicate on the customer key ----------------------------------
    # Acceptance-criteria rule: one row per customer. Keep the first occurrence.
    before = len(unified)
    unified = unified.drop_duplicates(subset="customer_key", keep="first")
    after = len(unified)

    print(f"  built unified view: {after:,} customers "
          f"({before - after:,} duplicate keys removed)")
    return unified.reset_index(drop=True)


if __name__ == "__main__":
    from .load_data import load_raw
    view = build_unified_view(load_raw())
    print(view.head())
