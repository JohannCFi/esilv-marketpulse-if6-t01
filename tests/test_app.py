"""Tests unitaires et d'intégration du dashboard MarketPulse."""

import pandas as pd
import pytest

from src.app import pipeline
from src.app.main import create_app, render_dashboard
from src.config import UNIVERSE


@pytest.fixture
def sample_prices():
    """Cours fictifs permettant des vérifications manuelles."""
    return pd.DataFrame(
        {
            "^FCHI": [100.0, 100.0, 110.0],
            "RNO.PA": [50.0, 60.0, 66.0],
            "STLAP.PA": [20.0, 10.0, 8.0],
        },
        index=pd.date_range(
            "2026-01-05",
            periods=3,
        ),
    )


@pytest.fixture
def mock_prices(monkeypatch, sample_prices):
    """Simule Yahoo Finance sans connexion réseau."""
    calls = []

    def fake_loader(tickers, period, interval):
        calls.append(period)

        if period == "3mo":
            return sample_prices.iloc[1:].copy()

        return sample_prices.copy()

    monkeypatch.setattr(pipeline, "load_prices", fake_loader)

    return calls


def extract_kpi_values(components):
    """Récupère les valeurs affichées dans les cartes KPI."""
    return [card.children[1].children for card in components[0].children]


def test_home_page_names_the_three_series():
    page = str(create_app().layout)

    assert all(series.name in page for series in UNIVERSE)


def test_period_selector_is_available():
    page = str(create_app().layout)

    assert "period-selector" in page
    assert "1 mois" in page
    assert "3 mois" in page
    assert "6 mois" in page
    assert "1 an" in page


def test_dashboard_displays_three_curves_and_five_kpis(mock_prices):
    components, error = render_dashboard("1y")

    assert error == ""
    assert len(components) == 2
    assert len(components[0].children) == 5
    assert len(components[1].figure.data) == 3
    assert mock_prices == ["1y"]


def test_base_100_restarts_when_period_changes(mock_prices):
    for period in ("1y", "3mo"):
        components, error = render_dashboard(period)

        assert error == ""

        figure = components[1].figure

        for trace in figure.data:
            assert trace.y[0] == pytest.approx(100.0)

    assert mock_prices == ["1y", "3mo"]


def test_kpis_change_with_selected_period(mock_prices):
    annual, annual_error = render_dashboard("1y")
    quarterly, quarterly_error = render_dashboard("3mo")

    assert annual_error == ""
    assert quarterly_error == ""

    assert extract_kpi_values(annual) == [
        "+10,00 %",
        "+32,00 %",
        "-60,00 %",
        "+22,00 pts",
        "-70,00 pts",
    ]

    assert extract_kpi_values(quarterly) == [
        "+10,00 %",
        "+10,00 %",
        "-20,00 %",
        "+0,00 pts",
        "-30,00 pts",
    ]


def test_dashboard_displays_pipeline_error(monkeypatch):
    def failing_loader(*args):
        raise RuntimeError("Yahoo Finance est indisponible.")

    monkeypatch.setattr(
        pipeline,
        "load_prices",
        failing_loader,
    )

    components, error = render_dashboard("1y")

    assert components == []
    assert error == "Yahoo Finance est indisponible."


def test_period_callback_updates_dashboard(mock_prices):
    app = create_app()
    client = app.server.test_client()

    callback_id = next(iter(app.callback_map))

    response = client.post(
        "/_dash-update-component",
        json={
            "output": callback_id,
            "outputs": [
                {
                    "id": "dashboard-content",
                    "property": "children",
                },
                {
                    "id": "dashboard-error",
                    "property": "children",
                },
            ],
            "inputs": [
                {
                    "id": "period-selector",
                    "property": "value",
                    "value": "3mo",
                }
            ],
            "state": [],
            "changedPropIds": ["period-selector.value"],
        },
    )

    assert response.status_code == 200
    assert mock_prices == ["3mo"]

    result = response.get_json()["response"]

    assert result["dashboard-error"]["children"] == ""
    assert len(result["dashboard-content"]["children"]) == 2
