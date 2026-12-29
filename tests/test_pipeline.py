import pandas as pd
import pytest

from src.app import pipeline

TICKERS = ["^FCHI", "RNO.PA", "STLAP.PA"]


@pytest.fixture(autouse=True)
def fake_analytics(monkeypatch):
    # Provisoire : à supprimer quand #9 et #11 seront dans main, pour tester les vrais calculs.
    def performance(prices):
        return prices.iloc[-1] / prices.iloc[0] - 1

    def relative(prices, benchmark):
        result = performance(prices)
        return result.drop(benchmark) - result[benchmark]

    monkeypatch.setattr(pipeline, "rebase_100", lambda prices: prices / prices.iloc[0] * 100)
    monkeypatch.setattr(pipeline, "cumulative_performance", performance)
    monkeypatch.setattr(pipeline, "relative_performance", relative)


def fake_loader(monkeypatch, result):
    """Remplace Yahoo Finance par un résultat ou une erreur, et note les appels."""
    calls = []

    def load(*args):
        calls.append(args)
        if isinstance(result, Exception):
            raise result
        return result

    monkeypatch.setattr(pipeline, "load_prices", load)
    return calls


def test_returns_everything_the_dashboard_displays(monkeypatch):
    # Renault n'a pas de cours le 6 janvier : cette séance doit disparaître partout.
    prices = pd.DataFrame(
        [[8000.0, 50.0, 10.0], [8100.0, None, 11.0], [8400.0, 44.0, 9.7]],
        index=pd.to_datetime(["2026-01-05", "2026-01-06", "2026-01-07"]),
        columns=TICKERS,
    )
    calls = fake_loader(monkeypatch, prices)

    data, error = pipeline.load_dashboard_data("6mo")

    assert error is None
    assert calls == [(TICKERS, "6mo", "1d")]
    assert list(data.base_100.index) == list(pd.to_datetime(["2026-01-05", "2026-01-07"]))
    assert data.base_100.iloc[0].tolist() == [100, 100, 100]
    assert data.performance[TICKERS].tolist() == pytest.approx([0.05, -0.12, -0.03])
    assert data.relative_performance["RNO.PA"] == pytest.approx(-0.17)
    assert data.relative_performance["STLAP.PA"] == pytest.approx(-0.08)


def test_default_period_is_one_year(monkeypatch):
    calls = fake_loader(monkeypatch, RuntimeError("panne"))

    pipeline.load_dashboard_data()

    assert calls == [(TICKERS, "1y", "1d")]


def test_source_failure_gives_a_readable_message(monkeypatch):
    fake_loader(monkeypatch, RuntimeError("Yahoo Finance est indisponible."))

    assert pipeline.load_dashboard_data() == (None, "Yahoo Finance est indisponible.")


def test_no_common_date_gives_a_readable_message(monkeypatch):
    prices = pd.DataFrame(
        [[8000.0, None, 10.0], [None, 50.0, None]],
        index=pd.to_datetime(["2026-01-05", "2026-01-06"]),
        columns=TICKERS,
    )
    fake_loader(monkeypatch, prices)

    data, error = pipeline.load_dashboard_data()

    assert data is None
    assert "Aucune date commune" in error


@pytest.mark.parametrize("bug", [KeyError("bug"), NotImplementedError("à développer")])
def test_programming_error_is_not_hidden(monkeypatch, bug):
    fake_loader(monkeypatch, bug)

    with pytest.raises(type(bug)):
        pipeline.load_dashboard_data()
