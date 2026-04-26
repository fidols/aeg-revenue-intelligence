import numpy as np
import pandas as pd

SEED = 42
N = 2000

VENUE_TYPES = ["Arena", "Theater", "Festival", "Club"]
GENRES = ["Pop", "Rock", "Hip-Hop", "EDM", "Country", "Other"]
YEARS = [2022, 2023, 2024]

ARTIST_NAMES = [
    "Taylor Swift", "Drake", "Beyoncé", "Coldplay", "Bad Bunny",
    "The Weeknd", "Billie Eilish", "Kendrick Lamar", "Ed Sheeran", "Doja Cat",
    "Post Malone", "Ariana Grande", "Harry Styles", "Olivia Rodrigo", "SZA",
    "Morgan Wallen", "Luke Combs", "Zach Bryan", "Karol G", "Bruno Mars",
]

_CAPACITY_RANGE = {
    "Arena":    (15000, 80000),
    "Theater":  (1000,  5000),
    "Festival": (10000, 60000),
    "Club":     (500,   2000),
}


def generate_events() -> pd.DataFrame:
    """Generate N simulated live event records, seeded for reproducibility."""
    rng = np.random.default_rng(SEED)

    venue_types = rng.choice(VENUE_TYPES, size=N, p=[0.30, 0.25, 0.25, 0.20])
    genres = rng.choice(GENRES, size=N, p=[0.25, 0.20, 0.20, 0.15, 0.12, 0.08])
    years = rng.choice(YEARS, size=N)
    months = rng.integers(1, 13, N)
    days = rng.integers(1, 29, N)  # 1–28 safe for all months
    event_dates = [f"{y}-{str(m).zfill(2)}-{str(d).zfill(2)}" for y, m, d in zip(years, months, days)]

    capacities = np.array([
        int(rng.integers(*_CAPACITY_RANGE[v])) for v in venue_types
    ])

    sell_through = np.clip(rng.normal(0.72, 0.15, N), 0.30, 1.00).round(4)
    tickets_sold = (capacities * sell_through).astype(int)

    avg_ticket_price = np.clip(rng.normal(95, 45, N), 25, 500).round(2)
    revenue = (tickets_sold * avg_ticket_price).round(2)

    artists = rng.choice(ARTIST_NAMES, size=N)
    event_names = [
        f"{a} World Tour" if rng.random() > 0.4 else f"{a} Festival Set"
        for a in artists
    ]

    return pd.DataFrame({
        "event_id":          [f"EVT{str(i).zfill(4)}" for i in range(N)],
        "event_name":        event_names,
        "venue_type":        venue_types,
        "venue_capacity":    capacities,
        "genre":             genres,
        "day_of_week":       rng.integers(0, 7, N),
        "months_in_advance": rng.integers(1, 13, N),
        "avg_ticket_price":  avg_ticket_price,
        "sell_through_pct":  sell_through,
        "tickets_sold":      tickets_sold,
        "revenue":           revenue,
        "year":              years,
        "event_date":        event_dates,
    })
