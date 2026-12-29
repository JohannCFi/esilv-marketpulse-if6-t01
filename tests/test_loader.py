from datetime import date
from unittest.mock import patch

import pandas as pd
import pytest

from src.config import INTERVAL, PERIOD, UNIVERSE
from src.data.cleaning import align_series
from src.data.loader import load_prices

TICKERS = [instrument.ticker for instrument in UNIVERSE]


@pytest.fixture
def download():
    """Réponse fictive au format (Price, Ticker) de yfinance, sans réseau."""
    index = pd.to_datetime(["2026-01-05", "2026-01-06", "2026-01-07"])
    closes = pd.DataFrame(
        {"RNO.PA": [40.0, None, 42.0], "STLAP.PA": [10.0, 11.0, 12.0], "^FCHI": [8000, 8010, 8020]},
        index=index,
    )
    data = pd.concat({"Close": closes, "Adj Close": closes * 0.9}, axis=1)
    with patch("src.data.loader.yf.download", return_value=data) as mock:
        yield mock


def test_loads_unadjusted_closes_in_requested_order(download):
    requested = TICKERS[::-1]
    prices = load_prices(requested, PERIOD, INTERVAL)

    download.assert_called_once()
    options = download.call_args.kwargs
    assert options["tickers"] == requested
    assert (options["period"], options["interval"]) == ("1y", "1d")
    assert options["auto_adjust"] is False
    assert isinstance(options["end"], date)
    assert options["threads"] is False
    assert isinstance(prices.index, pd.DatetimeIndex)
    expected = download.return_value["Close"][requested]
    pd.testing.assert_frame_equal(prices, expected)


def test_missing_session_is_left_for_alignment(download):
    # L'index de Paris passe de l'heure d'hiver à l'heure d'été entre les deux séances.
    dates = pd.DatetimeIndex(["2026-03-27", "2026-03-30", "2026-03-31"], tz="Europe/Paris")
    download.return_value.index = dates

    prices = load_prices(TICKERS, PERIOD, INTERVAL)

    pd.testing.assert_index_equal(prices.index, dates)
    assert pd.isna(prices.loc["2026-03-30", "RNO.PA"])
    aligned = align_series(prices)
    assert aligned.index.tolist() == [pd.Timestamp("2026-03-27"), pd.Timestamp("2026-03-31")]
    assert aligned.columns.tolist() == TICKERS


def test_network_error_is_explained_and_keeps_its_cause(download):
    download.side_effect = TimeoutError("timeout")
    with pytest.raises(RuntimeError, match="Yahoo Finance") as error:
        load_prices(TICKERS, PERIOD, INTERVAL)
    assert isinstance(error.value.__cause__, TimeoutError)


@pytest.mark.parametrize("response", [None, pd.DataFrame()])
def test_empty_response_is_explained(download, response):
    download.return_value = response
    with pytest.raises(RuntimeError, match="service indisponible"):
        load_prices(TICKERS, PERIOD, INTERVAL)


def test_missing_close_never_falls_back_to_adjusted_prices(download):
    download.return_value = download.return_value.drop(columns="Close", level=0)
    with pytest.raises(RuntimeError, match="Close"):
        load_prices(TICKERS, PERIOD, INTERVAL)


def test_missing_ticker_is_named(download):
    download.return_value = download.return_value.drop(columns="RNO.PA", level=1)
    with pytest.raises(RuntimeError, match=r"RNO\.PA"):
        load_prices(TICKERS, PERIOD, INTERVAL)


def test_empty_ticker_is_named(download):
    download.return_value[("Close", "STLAP.PA")] = None
    with pytest.raises(RuntimeError, match=r"aucun cours pour STLAP\.PA"):
        load_prices(TICKERS, PERIOD, INTERVAL)


@pytest.mark.parametrize("bad_price", [0, -1, float("inf"), float("-inf"), "indisponible"])
def test_one_invalid_close_reports_ticker_and_date(download, bad_price):
    download.return_value[("Close", "STLAP.PA")] = [10.0, bad_price, 12.0]
    with pytest.raises(RuntimeError, match=r"STLAP\.PA le 2026-01-06"):
        load_prices(TICKERS, PERIOD, INTERVAL)


def test_first_price_cannot_be_zero_before_base_100(download):
    download.return_value[("Close", "^FCHI")] = [0, 8010, 8020]
    with pytest.raises(RuntimeError, match=r"\^FCHI le 2026-01-05"):
        load_prices(TICKERS, PERIOD, INTERVAL)


@pytest.mark.parametrize("index", [pd.RangeIndex(3), pd.to_datetime(["2026-01-05", None, None])])
def test_malformed_date_index_is_rejected(download, index):
    download.return_value.index = index
    with pytest.raises(RuntimeError, match="index de dates"):
        load_prices(TICKERS, PERIOD, INTERVAL)


@pytest.mark.parametrize("tickers", [["^FCHI", "RNO.PA", "RNO.PA"], TICKERS + ["^FCHI"]])
def test_duplicate_ticker_is_rejected_before_download(download, tickers):
    with pytest.raises(ValueError, match="trois symboles distincts"):
        load_prices(tickers, PERIOD, INTERVAL)
    download.assert_not_called()
