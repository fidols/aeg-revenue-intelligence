import streamlit as st
import plotly.express as px
import pandas as pd

st.title("Revenue Drivers")
st.caption(
    "**Stakeholders:** Chief Strategy Officer · Strategy Directors  \n"
    "**Decisions:** Where to invest booking budget · Which genres and venue types drive margin"
)
st.divider()

model_results = st.session_state.get("model_results")
if model_results is None:
    st.warning("Please navigate to the Overview page first to load data.")
    st.stop()

r_squared = model_results["r_squared"]
coefficients = model_results["coefficients"]

# R² KPI card
st.metric(
    "Model Fit (R²)",
    f"{r_squared:.1%}",
    help="Proportion of revenue variance explained by the regression model",
)
st.caption(
    f"The model explains **{r_squared:.1%}** of the variance in event revenue "
    f"across {len(coefficients)} features (venue capacity, ticket price, genre, venue type, timing)."
)
st.divider()

# Coefficient chart
coef_df = pd.DataFrame({"Feature": coefficients.index, "Coefficient": coefficients.values})
coef_df["Direction"] = coef_df["Coefficient"].apply(lambda x: "Positive" if x >= 0 else "Negative")
coef_df = coef_df.sort_values("Coefficient")

fig = px.bar(
    coef_df,
    x="Coefficient",
    y="Feature",
    orientation="h",
    color="Direction",
    title="What Drives Event Revenue — Standardized Feature Coefficients",
    labels={"Coefficient": "Effect on Revenue (standardized)", "Feature": ""},
    color_discrete_map={"Positive": "#003DA5", "Negative": "#E31837"},
)
fig.update_layout(showlegend=False)
st.plotly_chart(fig, use_container_width=True)

# Plain-English takeaways
st.subheader("Key Takeaways")
st.caption(
    "Each coefficient shows the change in predicted revenue for a one standard deviation "
    "increase in that feature, holding all others constant."
)
top3 = coefficients.abs().nlargest(3).index.tolist()
for feat in top3:
    val = coefficients[feat]
    direction = "increases" if val > 0 else "decreases"
    st.markdown(
        f"- **{feat.replace('_', ' ').title()}**: A one-SD increase "
        f"{direction} predicted revenue by **${abs(val):,.0f}**"
    )
