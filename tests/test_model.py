import numpy as np
import pytest
from data.simulate import generate_events
from utils.model import run_model


@pytest.fixture(scope="module")
def events():
    return generate_events()


@pytest.fixture(scope="module")
def result(events):
    return run_model(events)


def test_run_model_returns_expected_keys(result):
    assert set(result.keys()) == {"r_squared", "coefficients", "residuals", "df"}


def test_r_squared_in_range(result):
    assert 0 <= result["r_squared"] <= 1


def test_residuals_length_matches_input(result, events):
    assert len(result["residuals"]) == len(events)


def test_flag_values_valid(result):
    valid = {"Overperformer", "Underperformer", "On Track"}
    assert set(result["df"]["flag"].unique()).issubset(valid)


def test_residuals_approx_zero_sum(result):
    # OLS with intercept: residuals sum to ~0 relative to total revenue
    assert abs(result["residuals"].sum()) / result["df"]["revenue"].sum() < 0.01


def test_df_has_predicted_and_residual_columns(result):
    assert "predicted_revenue" in result["df"].columns
    assert "residual" in result["df"].columns
    assert "flag" in result["df"].columns
