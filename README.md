# AEG Presents Revenue Intelligence

A Streamlit analytics dashboard built as a portfolio project for the AEG Presents Data Analyst (Strategy Group) role. It simulates 2,000 live event records across arena, theater, festival, and club venues, fits a linear regression to identify revenue drivers, and surfaces over/underperforming events via residual analysis.

## Pages

| Page | Stakeholders | Key Decisions |
|---|---|---|
| Overview | CSO · Strategy Directors · Venue Leads | Market health pulse · Booking investment priorities |
| Revenue Drivers | CSO · Strategy Directors | Which genres and venue types drive margin · Where to invest |
| Performance Scorecard | Strategy Directors · Venue & Touring Leads | Chase overperformers · Investigate underperformers |

## Tech Stack

| Layer | Tools |
|---|---|
| Data | Python (pandas, NumPy), seeded simulator (SEED=42) |
| Modeling | scikit-learn LinearRegression, StandardScaler |
| Visualization | Plotly Express, Streamlit |
| SQL | `data/queries.sql` — 3 runnable queries with Python equivalents in `utils/metrics.py` |
| Testing | pytest (13 tests) |

## How to Run

```bash
pip install -r requirements.txt
streamlit run app.py
```

## SQL

`data/queries.sql` contains three analytical queries written for a relational `events` table:

1. Revenue and sell-through by genre
2. Capacity utilization by venue type
3. Top 20 events by revenue

Python equivalents with `# SQL equivalent:` comments are in `utils/metrics.py`.

## Project Structure

```
├── app.py                      # Overview: KPIs + revenue charts
├── pages/
│   ├── 1_Revenue_Drivers.py    # Regression coefficients + key takeaways
│   └── 2_Performance_Score.py  # Actual vs. predicted scatter + event table
├── data/
│   ├── simulate.py             # Seeded event data generator
│   └── queries.sql             # Standalone SQL queries
├── utils/
│   ├── model.py                # LinearRegression + residual flagging
│   └── metrics.py              # KPI aggregations with SQL comments
└── tests/
    ├── test_simulate.py        # 7 tests for data simulator
    └── test_model.py           # 6 tests for model utilities
```
