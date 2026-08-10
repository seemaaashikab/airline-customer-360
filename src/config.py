"""
config.py
---------
Central place for all column names and settings.

WHY THIS FILE EXISTS:
In a real Customer 360 project the data comes from several systems. This dataset
is a single CSV, so we treat groups of its columns AS IF they came from three
separate source systems. Defining that split here (not scattered through the code)
is itself a business-analysis decision and keeps the whole project readable.

If your downloaded columns differ slightly, this is the ONLY file you edit.
"""

# ---- File locations -------------------------------------------------------
DATA_DIR = "data"
TRAIN_FILE = "train.csv"
TEST_FILE = "test.csv"
OUTPUT_DIR = "outputs"

# ---- The customer key -----------------------------------------------------
# The field that identifies a customer. In this dataset each row already is a
# passenger record, so 'id' is our customer key.
CUSTOMER_KEY = "id"

# ---- Logical "source systems" ---------------------------------------------
# We pretend these three groups arrive from three different systems and unify
# them. This is the core Customer 360 pattern.

# 1. BOOKING source: anything about the flight/trip itself.
BOOKING_COLS = [
    "Type of Travel",
    "Class",
    "Flight Distance",
    "Departure Delay in Minutes",
    "Arrival Delay in Minutes",
]

# 2. LOYALTY source: the customer's relationship with the airline.
LOYALTY_COLS = [
    "Customer Type",   # Loyal / disloyal
    "satisfaction",    # satisfied / neutral or dissatisfied
]

# 3. PROFILE source: who the customer is.
PROFILE_COLS = [
    "Gender",
    "Age",
]

# Service-rating columns (0-5). Used to build a single experience score.
SERVICE_COLS = [
    "Inflight wifi service",
    "Departure/Arrival time convenient",
    "Ease of Online booking",
    "Gate location",
    "Food and drink",
    "Online boarding",
    "Seat comfort",
    "Inflight entertainment",
    "On-board service",
    "Leg room service",
    "Baggage handling",
    "Checkin service",
    "Inflight service",
    "Cleanliness",
]
