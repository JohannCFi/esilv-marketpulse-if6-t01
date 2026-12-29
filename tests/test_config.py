from src.config import BENCHMARK, UNIVERSE


def test_universe_has_three_distinct_series():
    assert len(UNIVERSE) == 3
    assert len({series.ticker for series in UNIVERSE}) == 3


def test_benchmark_is_allowed_and_aapl_is_excluded():
    assert BENCHMARK.name in {"S&P 500", "NASDAQ", "CAC 40"}
    assert "AAPL" not in {series.ticker for series in UNIVERSE}
