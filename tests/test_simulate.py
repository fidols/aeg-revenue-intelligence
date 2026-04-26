import pandas as pd
import pytest
from data.simulate import generate_events


REQUIRED_COLUMNS = {
    "event_id", "event_name", "venue_type", "venue_capacity",
    "genre", "day_of_week", "months_in_advance", "avg_ticket_price",
    "sell_through_pct", "tickets_sold", "revenue", "year", "event_date",
}


def test_shape():
    df = generate_events()
    assert len(df) == 2000
    assert REQUIRED_COLUMNS.issubset(df.columns)


def test_no_nulls():
    df = generate_events()
    assert df.isnull().sum().sum() == 0


def test_revenue_equals_tickets_times_price():
    df = generate_events()
    expected = (df["tickets_sold"] * df["avg_ticket_price"]).round(2)
    pd.testing.assert_series_equal(df["revenue"], expected, check_names=False)


def test_tickets_sold_lte_capacity():
    df = generate_events()
    assert (df["tickets_sold"] <= df["venue_capacity"]).all()


def test_sell_through_pct_range():
    df = generate_events()
    assert df["sell_through_pct"].between(0.30, 1.00).all()


def test_avg_ticket_price_range():
    df = generate_events()
    assert df["avg_ticket_price"].between(25, 500).all()


def test_reproducible():
    df1 = generate_events()
    df2 = generate_events()
    pd.testing.assert_frame_equal(df1, df2)
