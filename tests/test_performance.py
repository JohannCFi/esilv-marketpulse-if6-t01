import pandas as pd
import pytest

from src.analytics.performance import (
    cumulative_performance,
    daily_returns,
    rebase_100,
    relative_performance,
)
from src.config import BENCHMARK

DATES = pd.to_datetime(["2026-01-05", "2026-01-06", "2026-01-08"])


@pytest.fixture
def prices():
    """Cours choisis pour que tous les résultats se calculent à la main."""
    return pd.DataFrame(
        {
            "^FCHI": [8000.0, 8400.0, 8820.0],  # +5 %, puis +5 %
            "RNO.PA": [50.0, 55.0, 44.0],  # +10 %, puis -20 %
            "STLAP.PA": [10.0, 9.0, 9.9],  # -10 %, puis +10 %
        },
        index=DATES,
    )


def test_daily_returns_match_hand_calculation(prices):
    expected = pd.DataFrame(
        {"^FCHI": [0.05, 0.05], "RNO.PA": [0.10, -0.20], "STLAP.PA": [-0.10, 0.10]},
        index=DATES[1:],
    )
    pd.testing.assert_frame_equal(daily_returns(prices), expected)


def test_base_100_matches_hand_calculation(prices):
    expected = pd.DataFrame(
        {
            "^FCHI": [100.0, 105.0, 110.25],
            "RNO.PA": [100.0, 110.0, 88.0],
            "STLAP.PA": [100.0, 90.0, 99.0],
        },
        index=DATES,
    )
    pd.testing.assert_frame_equal(rebase_100(prices), expected)


def test_cumulative_performance_matches_hand_calculation(prices):
    # Stellantis : -10 % puis +10 % donnent -1 %, et non 0 %.
    expected = pd.Series({"^FCHI": 0.1025, "RNO.PA": -0.12, "STLAP.PA": -0.01})
    pd.testing.assert_series_equal(cumulative_performance(prices), expected)


def test_three_calculations_are_consistent(prices):
    performance = cumulative_performance(prices)

    from_base_100 = rebase_100(prices).iloc[-1] / 100 - 1
    from_returns = (1 + daily_returns(prices)).prod() - 1

    pd.testing.assert_series_equal(from_base_100, performance, check_names=False)
    pd.testing.assert_series_equal(from_returns, performance, check_names=False)


def test_base_100_restarts_at_the_beginning_of_a_shorter_period(prices):
    result = rebase_100(prices.iloc[1:])
    assert result.iloc[0].tolist() == [100.0, 100.0, 100.0]
    assert result["RNO.PA"].iloc[-1] == pytest.approx(80)


def test_single_session_has_no_return_and_no_performance(prices):
    one_day = prices.iloc[:1]
    assert daily_returns(one_day).empty
    assert rebase_100(one_day).iloc[0].tolist() == [100.0, 100.0, 100.0]
    assert cumulative_performance(one_day).tolist() == [0.0, 0.0, 0.0]


CALCULATIONS = pytest.mark.parametrize(
    "calculate", [daily_returns, rebase_100, cumulative_performance]
)


@CALCULATIONS
def test_input_prices_are_not_modified(prices, calculate):
    original = prices.copy()
    calculate(prices)
    pd.testing.assert_frame_equal(prices, original)


@CALCULATIONS
@pytest.mark.parametrize("bad_price", [0.0, -1.0, float("inf"), float("nan")])
def test_invalid_price_names_the_ticker(prices, calculate, bad_price):
    prices.loc[DATES[1], "RNO.PA"] = bad_price
    with pytest.raises(ValueError, match=r"pour RNO\.PA\."):
        calculate(prices)


@CALCULATIONS
def test_empty_prices_are_rejected(calculate):
    with pytest.raises(ValueError, match="Aucun cours"):
        calculate(pd.DataFrame())


@CALCULATIONS
@pytest.mark.parametrize("order", [[2, 1, 0], [0, 1, 1]])
def test_unsorted_or_duplicate_dates_are_rejected(prices, calculate, order):
    with pytest.raises(ValueError, match="croissantes et sans doublon"):
        calculate(prices.iloc[order])


def test_gaps_to_the_benchmark_can_be_positive_or_negative(prices):
    # Face aux +10,25 % de l'indice : Renault fait +20 %, Stellantis -1 %.
    prices["RNO.PA"] = [50.0, 55.0, 60.0]

    result = relative_performance(prices, BENCHMARK.ticker)

    expected = pd.Series({"RNO.PA": 0.0975, "STLAP.PA": -0.1125})
    pd.testing.assert_series_equal(result, expected)


def test_falling_less_than_the_benchmark_is_a_positive_gap(prices):
    prices["^FCHI"] = [8000.0, 7600.0, 6400.0]  # -20 %, contre -12 % pour Renault
    result = relative_performance(prices, BENCHMARK.ticker)
    assert result["RNO.PA"] == pytest.approx(0.08)


def test_same_performance_as_the_benchmark_gives_a_zero_gap(prices):
    prices["RNO.PA"] = prices["^FCHI"] / 100
    assert relative_performance(prices, BENCHMARK.ticker)["RNO.PA"] == pytest.approx(0)


def test_missing_benchmark_is_named(prices):
    with pytest.raises(ValueError, match=r"L'indice \^FCHI est absent"):
        relative_performance(prices.drop(columns="^FCHI"), BENCHMARK.ticker)
