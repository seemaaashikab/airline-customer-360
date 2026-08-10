"""
segment.py
----------
Step 3: assign every customer to exactly one segment.

BA framing: each segment is a data rule tied to a business action. The priority
order matters, a customer who matches several rules gets the highest-priority one,
which satisfies the 'exactly one segment' acceptance criterion.
"""

from . import config


def assign_segment(row):
    """Return one segment label for a single customer row.

    Priority order (top wins):
      1. Frequent Business   - loyal + business travel  -> retention offers
      2. Dissatisfied Loyal  - loyal + not satisfied     -> service recovery
      3. At-Risk / Disloyal  - not loyal                 -> win-back campaign
      4. Standard            - everyone else             -> nurture
    """
    if row["is_loyal"] and row["travel_type"] == "Business travel":
        return "Frequent Business"
    if row["is_loyal"] and not row["is_satisfied"]:
        return "Dissatisfied Loyal"
    if not row["is_loyal"]:
        return "At-Risk / Disloyal"
    return "Standard"


def add_segments(unified):
    """Add a 'segment' column to the unified view."""
    unified = unified.copy()
    unified["segment"] = unified.apply(assign_segment, axis=1)

    # Print a quick distribution so you can sanity-check the split.
    print("  segment distribution:")
    counts = unified["segment"].value_counts()
    for name, n in counts.items():
        print(f"    {name:<22} {n:>6,}  ({n / len(unified):.0%})")
    return unified


if __name__ == "__main__":
    from .load_data import load_raw
    from .build_unified_view import build_unified_view
    view = add_segments(build_unified_view(load_raw()))
    print(view[["customer_key", "segment"]].head())
