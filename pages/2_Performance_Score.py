import streamlit as st
import plotly.express as px

st.title("Performance Scorecard")
st.caption(
    "**Stakeholders:** Strategy Directors · Venue & Touring Leads  \n"
    "**Decisions:** Identify overperformers to replicate · Flag underperformers for investigation"
)
st.divider()

model_results = st.session_state.get("model_results")
if model_results is None:
    st.warning("Please navigate to the Overview page first to load data.")
    st.stop()

df = model_results["df"]

# Page-level filters
col1, col2, col3 = st.columns(3)
genre_opts = ["All"] + sorted(df["genre"].unique().tolist())
venue_opts = ["All"] + sorted(df["venue_type"].unique().tolist())
flag_opts = ["All", "Overperformer", "On Track", "Underperformer"]

genre_filter = col1.selectbox("Genre", genre_opts)
venue_filter = col2.selectbox("Venue Type", venue_opts)
flag_filter = col3.selectbox("Flag", flag_opts)

filtered = df.copy()
if genre_filter != "All":
    filtered = filtered[filtered["genre"] == genre_filter]
if venue_filter != "All":
    filtered = filtered[filtered["venue_type"] == venue_filter]
if flag_filter != "All":
    filtered = filtered[filtered["flag"] == flag_filter]

if filtered.empty:
    st.info("No events match the selected filters.")
    st.stop()

# Scatter: actual vs. predicted
FLAG_COLORS = {
    "Overperformer": "#003DA5",
    "Underperformer": "#E31837",
    "On Track": "#A7A9AC",
}

fig = px.scatter(
    filtered,
    x="predicted_revenue",
    y="revenue",
    color="flag",
    hover_data=["event_name", "venue_type", "genre"],
    title="Actual vs. Predicted Revenue — Overperformers Above the Line, Underperformers Below",
    labels={
        "predicted_revenue": "Predicted Revenue",
        "revenue": "Actual Revenue",
        "flag": "",
    },
    color_discrete_map=FLAG_COLORS,
)
max_val = max(filtered["revenue"].max(), filtered["predicted_revenue"].max())
fig.add_shape(
    type="line", x0=0, y0=0, x1=max_val, y1=max_val,
    line=dict(dash="dash", color="gray", width=1),
)
fig.update_xaxes(tickprefix="$", tickformat="~s")
fig.update_yaxes(tickprefix="$", tickformat="~s")
st.plotly_chart(fig, use_container_width=True)

# Detail table
FLAG_ICONS = {"Overperformer": "🟢", "Underperformer": "🔴", "On Track": "⚪"}
display = filtered.copy()
display["Flag"] = display["flag"].map(FLAG_ICONS) + " " + display["flag"]

st.subheader("Event Detail")
st.dataframe(
    display[["event_name", "venue_type", "genre", "revenue", "predicted_revenue", "residual", "Flag"]]
    .rename(columns={
        "event_name":        "Event",
        "venue_type":        "Venue Type",
        "genre":             "Genre",
        "revenue":           "Actual Revenue",
        "predicted_revenue": "Predicted Revenue",
        "residual":          "Residual ($)",
    })
    .sort_values("Residual ($)", ascending=False)
    .style.format({
        "Actual Revenue":    "${:,.0f}",
        "Predicted Revenue": "${:,.0f}",
        "Residual ($)":      "${:+,.0f}",
    }),
    use_container_width=True,
    hide_index=True,
)
