# Airline Customer 360

A portfolio business-analysis project that unifies fragmented airline customer data
into a single view, defines actionable segments, and produces the BA artefacts
(data mappings, user stories, journey maps) needed to deliver a Customer 360
initiative.

Built on the public [Airline Passenger Satisfaction](https://www.kaggle.com/datasets/teejmahal20/airline-passenger-satisfaction)
dataset (~130K passenger records). No confidential data is used.

The insights can be observed in https://seemaaashikab.github.io/airline-customer-360/docs/Airline_Customer360_Insight_Brief.html

## The problem

The airline's customer information is scattered across booking, loyalty, and
profile systems, so no team can see a single, complete view of a customer. This
blocks personalization, targeted communications, and data-driven decisions. This
project builds that unified view and demonstrates the analysis behind it.

## What it does

1. **Loads** the raw passenger data and validates the expected columns.
2. **Unifies** it into one row per customer, treating three column groups as if
   they came from three separate source systems (booking, loyalty, profile).
3. **Segments** every customer into exactly one actionable group.
4. **Exports** the unified view and a segment summary for reporting.

## The "three sources" idea

The dataset is a single CSV, but a real Customer 360 combines several systems. So
we treat groups of columns as if they were separate feeds and unify them, which is
the pattern the project demonstrates:

| Logical source | Example columns                        | Represents            |
|----------------|----------------------------------------|-----------------------|
| Booking        | Class, Flight Distance, delays         | the trip              |
| Loyalty        | Customer Type, satisfaction            | the relationship      |
| Profile        | Gender, Age                            | who the customer is   |

## Project structure

```
Airline_Project/
├── data/                     <- put train.csv and test.csv here (from Kaggle)
│   ├── train.csv
│   └── test.csv
├── src/
│   ├── config.py             <- all column names and the source split (edit here)
│   ├── load_data.py          <- Step 1: read + validate the CSVs
│   ├── build_unified_view.py <- Step 2: build the one-row-per-customer 360 view
│   └── segment.py            <- Step 3: assign each customer one segment
├── outputs/                  <- generated results (created on first run)
│   ├── customer_360_view.csv
│   └── segment_summary.csv
├── main.py                   <- runs the whole pipeline
├── requirements.txt
└── README.md
```

## How to run

From inside the `Airline_Project` folder:

```bash
pip install -r requirements.txt
python main.py
```

You'll see each step print its progress, and two files appear in `outputs/`.

## The segments

| Segment              | Rule (data-driven)                | Business action     |
|----------------------|-----------------------------------|---------------------|
| Frequent Business    | loyal + business travel           | retention offers    |
| Dissatisfied Loyal   | loyal + not satisfied             | service recovery    |
| At-Risk / Disloyal   | not a loyal customer              | win-back campaign   |
| Standard             | everyone else                     | nurture             |

Priority order resolves customers who match more than one rule to a single
segment, satisfying the "exactly one segment per customer" acceptance criterion.

## How the code works (file by file)

- **`config.py`** — the only file you edit if your column names differ. It defines
  the customer key and which columns belong to each logical source. Keeping this
  in one place is itself a BA decision: the source split is documented, not buried.

- **`load_data.py`** — reads `train.csv` and `test.csv`, stacks them, drops the
  stray Kaggle index column, and checks every expected column is present. It fails
  with a clear message rather than a confusing error deep in the pipeline.

- **`build_unified_view.py`** — the core. Produces one clean row per customer,
  applying transformation rules: standardising the messy `disloyal Customer` label
  to a boolean flag, summing departure and arrival delay (treating missing as 0),
  banding age, and collapsing the 14 service ratings into one experience score.
  Then deduplicates on the customer key.

- **`segment.py`** — assigns exactly one segment per customer using a priority
  order, so the rules can't produce a customer in two groups.

- **`main.py`** — runs the four steps in order and writes the outputs.

## BA artefacts

The full business-analysis pack (data mapping, user stories with acceptance
criteria, customer-journey maps, and outcomes) lives alongside this repo. The code
here implements the mapping and segmentation those artefacts describe.

## Notes

This is a portfolio project on public data. It demonstrates the Customer 360
pattern (unify sources, define one customer key, segment, map journeys) rather
than a production deployment.
