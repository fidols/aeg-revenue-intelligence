import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import StandardScaler


def run_model(df: pd.DataFrame) -> dict:
    """
    Fit a linear regression predicting revenue.

    Returns a dict with:
        r_squared    - float, proportion of variance explained
        coefficients - pd.Series, feature -> standardized coefficient (sorted by abs value desc)
        residuals    - pd.Series, actual - predicted per row
        df           - pd.DataFrame, input + predicted_revenue, residual, flag columns
    """
    data = df.copy()

    # Feature engineering
    data["is_weekend"] = data["day_of_week"].isin([5, 6]).astype(int)
    genre_dummies = pd.get_dummies(data["genre"], prefix="genre", drop_first=True)
    venue_dummies = pd.get_dummies(data["venue_type"], prefix="venue", drop_first=True)

    feature_cols = ["venue_capacity", "avg_ticket_price", "months_in_advance", "is_weekend"]
    X = pd.concat([data[feature_cols], genre_dummies, venue_dummies], axis=1)
    y = data["revenue"]

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    model = LinearRegression()
    model.fit(X_scaled, y)

    predicted = model.predict(X_scaled)
    residuals = pd.Series(y.values - predicted, name="residual")

    std = residuals.std()
    flags = residuals.apply(
        lambda r: "Overperformer" if r > std else ("Underperformer" if r < -std else "On Track")
    )

    result_df = data.copy()
    result_df["predicted_revenue"] = predicted.round(2)
    result_df["residual"] = residuals.round(2)
    result_df["flag"] = flags.values

    coef_series = pd.Series(model.coef_, index=X.columns)
    coefficients = coef_series.reindex(coef_series.abs().sort_values(ascending=False).index)

    return {
        "r_squared":    round(float(model.score(X_scaled, y)), 4),
        "coefficients": coefficients,
        "residuals":    residuals,
        "df":           result_df,
    }
