"""
load_data.py
------------
Step 1 of the pipeline: read the raw CSVs and check they look right.

BA framing: before you can unify anything, you validate the inputs. This module
loads the train and test files, stacks them into one raw table, and verifies the
columns we expect are present, failing early with a clear message if not.
"""

import os
import pandas as pd
from . import config


def load_raw():
    """Load train + test CSVs from the data folder into one DataFrame."""
    train_path = os.path.join(config.DATA_DIR, config.TRAIN_FILE)
    test_path = os.path.join(config.DATA_DIR, config.TEST_FILE)

    frames = []
    for path in (train_path, test_path):
        if os.path.exists(path):
            frames.append(pd.read_csv(path))
        else:
            print(f"  note: {path} not found, skipping")

    if not frames:
        raise FileNotFoundError(
            f"No CSVs found in '{config.DATA_DIR}/'. "
            f"Expected {config.TRAIN_FILE} and/or {config.TEST_FILE}."
        )

    raw = pd.concat(frames, ignore_index=True)

    # Drop the index column Kaggle exports ('Unnamed: 0') if present.
    raw = raw.loc[:, ~raw.columns.str.startswith("Unnamed")]
    return raw


def validate(raw):
    """Check the columns we rely on exist. Print a clear report."""
    expected = (
        [config.CUSTOMER_KEY]
        + config.BOOKING_COLS
        + config.LOYALTY_COLS
        + config.PROFILE_COLS
        + config.SERVICE_COLS
    )
    missing = [c for c in expected if c not in raw.columns]

    print(f"  rows loaded: {len(raw):,}")
    print(f"  columns found: {len(raw.columns)}")
    if missing:
        print("  WARNING - these expected columns are missing:")
        for c in missing:
            print(f"    - {c}")
        print("  Fix: open src/config.py and correct the column names to match your CSV.")
    else:
        print("  all expected columns present")
    return missing


if __name__ == "__main__":
    df = load_raw()
    validate(df)
    print(df.head())
