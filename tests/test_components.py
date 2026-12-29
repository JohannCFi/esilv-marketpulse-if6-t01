"""Offline tests for MarketPulse dashboard components."""

import pandas as pd
import pytest

from src.app.components import (
    build_kpi_card,
    build_kpis,
    build_performance_chart,
)
from src.config import BENCHMARK, INSTRUMENT_A, INSTRUMENT_B, UNIVERSE


@pytest.fixture
def sample_data():
    """Return three indexed financial series."""
    return pd.DataFrame(
        {
            BENCHMARK.ticker: [100.0, 105.0, 110.0],
            INSTRUMENT_A.ticker: [100.0, 110.0, 120.0],
            INSTRUMENT_B.ticker: [100.0, 90.0, 80.0],
        },
        index=pd.date_range("2026-01-05", periods=3),
    )


@pytest.fixture
def sample_performance():
    return pd.Series(
        {
            BENCHMARK.ticker: 0.10,
            INSTRUMENT_A.ticker: 0.20,
            INSTRUMENT_B.ticker: -0.20,
        }
    )


@pytest.fixture
def sample_relative_performance():
    return pd.Series(
        {
            INSTRUMENT_A.ticker: 0.10,
            INSTRUMENT_B.ticker: -0.30,
        }
    )


def test_chart_has_three_traces(sample_data):
    figure = build_performance_chart(sample_data)

    assert len(figure.data) == 3


def test_chart_labels(sample_data):
    figure = build_performance_chart(sample_data)

    actual = {trace.name for trace in figure.data}
    expected = {instrument.name for instrument in UNIVERSE}

    assert actual == expected


def test_chart_values(sample_data):
    figure = build_performance_chart(sample_data)

    for trace, instrument in zip(
        figure.data,
        UNIVERSE,
        strict=True,
    ):
        assert list(trace.y) == list(sample_data[instrument.ticker])


def test_chart_dates(sample_data):
    figure = build_performance_chart(sample_data)

    for trace in figure.data:
        assert list(pd.to_datetime(trace.x)) == list(sample_data.index)


def test_chart_units_and_frequency(sample_data):
    figure = build_performance_chart(sample_data)

    assert "base 100" in figure.layout.yaxis.title.text
    assert "Fréquence quotidienne" in figure.layout.title.text


def test_chart_displays_period(sample_data):
    figure = build_performance_chart(sample_data)

    assert "05/01/2026" in figure.layout.title.text
    assert "07/01/2026" in figure.layout.title.text


def test_empty_chart_raises_error():
    with pytest.raises(ValueError, match="Aucune donnée disponible"):
        build_performance_chart(pd.DataFrame())


def test_positive_kpi():
    card = build_kpi_card("Renault", 0.20)

    assert card.children[1].children == "+20,00 %"


def test_negative_kpi():
    card = build_kpi_card("Stellantis", -0.20)

    assert card.children[1].children == "-20,00 %"


def test_relative_kpi():
    card = build_kpi_card(
        "Performance relative",
        -0.30,
        unit=" pts",
    )

    assert card.children[1].children == "-30,00 pts"


def test_kpis_count(
    sample_performance,
    sample_relative_performance,
):
    kpis = build_kpis(
        sample_performance,
        sample_relative_performance,
    )

    assert len(kpis.children) == 5


def test_kpi_values(
    sample_performance,
    sample_relative_performance,
):
    kpis = build_kpis(
        sample_performance,
        sample_relative_performance,
    )

    values = [card.children[1].children for card in kpis.children]

    assert values == [
        "+10,00 %",
        "+20,00 %",
        "-20,00 %",
        "+10,00 pts",
        "-30,00 pts",
    ]


def test_chart_vertical_zoom_is_disabled(sample_data):
    figure = build_performance_chart(sample_data)

    assert figure.layout.yaxis.fixedrange is True


def test_chart_uses_french_date_format(sample_data):
    figure = build_performance_chart(sample_data)

    assert figure.layout.xaxis.tickformat == "%d/%m/%Y"
