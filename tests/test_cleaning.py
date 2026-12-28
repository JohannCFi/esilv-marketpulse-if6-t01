import pandas as pd
import pytest

from src.data.cleaning import align_series


def test_align_series_keeps_only_common_dates_in_order():
    dates = pd.to_datetime(["2026-01-05", "2026-01-06", "2026-01-07", "2026-01-08", "2026-01-09"])
    prices = pd.DataFrame(
        {
            "^FCHI": pd.Series([8000, 8010, 8020, 8030], index=dates[:4]),
            "RNO.PA": pd.Series([40, 41, 42, 43], index=dates[1:]),
            "STLAP.PA": pd.Series([10, 11, None, 12, 13], index=dates),
        }
    ).iloc[::-1]
    original = prices.copy()

    result = align_series(prices)

    # Le 7, il manque Stellantis. Les 5 et 9, les calendriers diffèrent.
    expected = prices.loc[dates[[1, 3]]]
    pd.testing.assert_frame_equal(result, expected, check_freq=False)
    pd.testing.assert_frame_equal(prices, original)


def test_duplicates_keep_last_available_price_per_ticker_on_the_same_day():
    prices = pd.DataFrame(
        {"index": [8000, 8010, 8020], "A": [40, None, 42], "B": [10, 11, None]},
        index=pd.to_datetime(["2026-01-05", "2026-01-05", "2026-01-06"]),
    )

    result = align_series(prices)

    assert result.index.tolist() == [pd.Timestamp("2026-01-05")]
    assert result.iloc[0].tolist() == [8010, 40, 11]


def test_mixed_iso_dates_and_timestamps_keep_all_sessions():
    prices = pd.DataFrame(
        {"index": [8000, 8010, 8020], "A": [40, 41, 42], "B": [10, 11, 12]},
        index=["2026-01-05", "2026-01-06 00:00", "2026-01-07"],
    )

    result = align_series(prices)

    expected = prices.set_axis(pd.date_range("2026-01-05", periods=3))
    pd.testing.assert_frame_equal(result, expected, check_freq=False)


def test_latest_price_per_ticker_wins_even_when_times_are_reversed():
    prices = pd.DataFrame(
        {"index": [8010, 8000], "A": [41, 40], "B": [None, 10]},
        index=pd.to_datetime(["2026-01-05 17:30", "2026-01-05 09:00"]),
    )

    result = align_series(prices)

    assert result.index.tolist() == [pd.Timestamp("2026-01-05")]
    assert result.iloc[0].tolist() == [8010, 41, 10]


@pytest.mark.parametrize("bad_date", ["2026-02-30", "illisible", None, pd.NaT])
def test_invalid_or_missing_dates_raise_an_explicit_error(bad_date):
    prices = pd.DataFrame(
        {"index": [8000, 8010], "A": [40, 41], "B": [10, 11]},
        index=["2026-01-05", bad_date],
    )

    with pytest.raises(ValueError, match="Date invalide ou manquante"):
        align_series(prices)


def test_local_trading_day_is_preserved_at_midnight_in_paris():
    prices = pd.DataFrame(
        {"index": [8000], "A": [40], "B": [10]},
        index=pd.DatetimeIndex(["2026-07-01 00:00"], tz="Europe/Paris"),
    )

    result = align_series(prices)

    assert result.index.tolist() == [pd.Timestamp("2026-07-01")]


def test_no_common_date_raises_an_explicit_error():
    prices = pd.DataFrame(
        {"index": [8000, 8010], "A": [40, None], "B": [None, 11]},
        index=["2026-01-05", "2026-01-06"],
    )

    with pytest.raises(ValueError, match="Aucune date commune"):
        align_series(prices)


def test_empty_table_has_no_common_date():
    with pytest.raises(ValueError, match="Aucune date commune"):
        align_series(pd.DataFrame())


@pytest.mark.parametrize("columns", [["index", "A"], ["index", "A", "A"]])
def test_requires_three_distinct_series(columns):
    prices = pd.DataFrame(1.0, columns=columns, index=["2026-01-05"])
    with pytest.raises(ValueError, match="trois séries distinctes"):
        align_series(prices)


def test_row_numbers_are_not_trading_dates():
    prices = pd.DataFrame({"index": [8000], "A": [40], "B": [10]})
    with pytest.raises(ValueError, match="index de dates"):
        align_series(prices)
