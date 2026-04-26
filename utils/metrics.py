import pandas as pd


def overview_kpis(df: pd.DataFrame) -> dict:
    # SQL equivalent:
    # SELECT SUM(revenue), COUNT(*), AVG(revenue), AVG(sell_through_pct) FROM events
    if df.empty:
        return {
            "total_revenue": 0,
            "total_events": 0,
            "avg_revenue_per_event": 0.0,
            "avg_sell_through": 0.0,
        }
    return {
        "total_revenue":         float(df["revenue"].sum()),
        "total_events":          len(df),
        "avg_revenue_per_event": float(df["revenue"].mean()),
        "avg_sell_through":      float(df["sell_through_pct"].mean()),
    }


def revenue_by_genre(df: pd.DataFrame) -> pd.DataFrame:
    # SQL equivalent:
    # SELECT genre, SUM(revenue) AS total_revenue, AVG(avg_ticket_price) AS avg_ticket_price
    # FROM events GROUP BY genre ORDER BY total_revenue DESC
    return (
        df.groupby("genre")
        .agg(total_revenue=("revenue", "sum"), avg_ticket_price=("avg_ticket_price", "mean"))
        .reset_index()
        .sort_values("total_revenue", ascending=False)
    )


def revenue_by_venue_type(df: pd.DataFrame) -> pd.DataFrame:
    # SQL equivalent:
    # SELECT venue_type, SUM(revenue) AS total_revenue, COUNT(*) AS event_count
    # FROM events GROUP BY venue_type ORDER BY total_revenue DESC
    return (
        df.groupby("venue_type")
        .agg(total_revenue=("revenue", "sum"), event_count=("event_id", "count"))
        .reset_index()
        .sort_values("total_revenue", ascending=False)
    )
