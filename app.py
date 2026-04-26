import streamlit as st
import plotly.express as px

from data.simulate import generate_events
from utils.metrics import overview_kpis, revenue_by_genre, revenue_by_venue_type
from utils.model import run_model

st.set_page_config(
    page_title="AEG Presents Revenue Intelligence",
    page_icon="🎵",
    layout="wide",
)


@st.cache_data
def load_data():
    df = generate_events()
    model_results = run_model(df)
    return df, model_results


events_df, model_results = load_data()

st.session_state["events_df"] = events_df
st.session_state["model_results"] = model_results

# Sidebar filters
st.sidebar.title("Filters")
genres = sorted(events_df["genre"].unique().tolist())
venue_types = sorted(events_df["venue_type"].unique().tolist())
years = sorted(events_df["year"].unique().tolist())

selected_genres = st.sidebar.multiselect("Genre", genres, default=genres)
selected_venues = st.sidebar.multiselect("Venue Type", venue_types, default=venue_types)
selected_year = st.sidebar.selectbox("Year", ["All"] + [str(y) for y in years])

st.session_state["selected_genres"] = selected_genres
st.session_state["selected_venues"] = selected_venues
st.session_state["selected_year"] = selected_year

filtered = events_df[
    events_df["genre"].isin(selected_genres)
    & events_df["venue_type"].isin(selected_venues)
]
if selected_year != "All":
    filtered = filtered[filtered["year"] == int(selected_year)]

# Header
st.title("AEG Presents Revenue Intelligence")
st.caption(
    "**Stakeholders:** Chief Strategy Officer · Strategy Directors · Venue & Touring Leads  \n"
    "**Decisions:** Booking investment priorities · Genre and venue mix strategy · Revenue benchmarking"
)
st.divider()

# KPI cards
kpis = overview_kpis(filtered)
col1, col2, col3, col4 = st.columns(4)

total_rev = kpis["total_revenue"]
rev_display = f"${total_rev / 1e6:.1f}M" if total_rev >= 1e6 else f"${total_rev:,.0f}"
col1.metric("Total Revenue", rev_display)
col2.metric("Total Events", f"{kpis['total_events']:,}")

avg_rev = kpis["avg_revenue_per_event"]
avg_display = f"${avg_rev / 1e3:.0f}K" if avg_rev >= 1e3 else f"${avg_rev:,.0f}"
col3.metric("Avg Revenue / Event", avg_display)
col4.metric("Avg Sell-Through", f"{kpis['avg_sell_through'] * 100:.1f}%")

# Charts
col_a, col_b = st.columns(2)

with col_a:
    genre_data = revenue_by_genre(filtered)
    fig1 = px.bar(
        genre_data,
        x="genre",
        y="total_revenue",
        title="Total Revenue by Genre",
        labels={"genre": "Genre", "total_revenue": "Revenue (USD)"},
        color_discrete_sequence=["#003DA5"],
    )
    fig1.update_yaxes(tickprefix="$", tickformat="~s")
    st.plotly_chart(fig1, use_container_width=True)

with col_b:
    venue_data = revenue_by_venue_type(filtered)
    fig2 = px.bar(
        venue_data,
        x="venue_type",
        y="total_revenue",
        title="Total Revenue by Venue Type",
        labels={"venue_type": "Venue Type", "total_revenue": "Revenue (USD)"},
        color_discrete_sequence=["#003DA5"],
    )
    fig2.update_yaxes(tickprefix="$", tickformat="~s")
    st.plotly_chart(fig2, use_container_width=True)
