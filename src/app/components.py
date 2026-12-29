"""Reusable visual components for the MarketPulse dashboard."""

import pandas as pd
import plotly.graph_objects as go
from dash import html

from src.config import BENCHMARK, INSTRUMENT_A, INSTRUMENT_B, UNIVERSE

COLORS = {
    BENCHMARK.ticker: "#64748B",
    INSTRUMENT_A.ticker: "#2563EB",
    INSTRUMENT_B.ticker: "#F59E0B",
}


def build_performance_chart(
    base_100: pd.DataFrame,
) -> go.Figure:
    """Build a comparative performance chart from rebased series."""
    if base_100.empty:
        raise ValueError("Aucune donnée disponible pour la période sélectionnée.")

    fig = go.Figure()

    for instrument in UNIVERSE:
        fig.add_trace(
            go.Scatter(
                x=base_100.index,
                y=base_100[instrument.ticker],
                mode="lines",
                name=instrument.name,
                line={
                    "color": COLORS[instrument.ticker],
                    "width": 2.5,
                },
                hovertemplate=(
                    "%{x|%d/%m/%Y}<br>Base 100: %{y:.2f}<extra>%{fullData.name}</extra>"
                ),
            )
        )

    start = pd.Timestamp(base_100.index[0]).strftime("%d/%m/%Y")
    end = pd.Timestamp(base_100.index[-1]).strftime("%d/%m/%Y")

    fig.add_hline(
        y=100,
        line_dash="dash",
        line_color="#94A3B8",
        opacity=0.6,
    )

    fig.update_layout(
        title={
            "text": (
                "Comparaison des performances"
                f"<br><sup>{start} - {end} | Fréquence quotidienne</sup>"
            ),
        },
        xaxis_title="Date",
        yaxis_title="Performance en base 100",
        template="plotly_white",
        hovermode="x unified",
        legend={
            "orientation": "h",
            "y": -0.2,
        },
        margin={
            "l": 60,
            "r": 30,
            "t": 85,
            "b": 90,
        },
        height=450,
    )

    fig.update_yaxes(fixedrange=True)
    fig.update_xaxes(tickformat="%d/%m/%Y")

    return fig


def build_kpi_card(
    title: str,
    value: float,
    unit: str = "%",
) -> html.Div:
    """Build an individual financial KPI card."""
    color = "#16A34A" if value > 0 else "#DC2626" if value < 0 else "#64748B"

    formatted_value = f"{value * 100:+.2f}".replace(".", ",") + f" {unit.strip()}"

    return html.Div(
        [
            html.P(
                title,
                style={
                    "fontSize": "14px",
                    "color": "#64748B",
                    "margin": "0 0 10px",
                },
            ),
            html.H2(
                formatted_value,
                style={
                    "color": color,
                    "fontSize": "28px",
                    "margin": "0",
                },
            ),
        ],
        style={
            "backgroundColor": "#FFFFFF",
            "border": "1px solid #E2E8F0",
            "borderRadius": "10px",
            "padding": "20px",
            "boxShadow": "0 2px 6px rgba(0,0,0,0.05)",
        },
    )


def build_kpis(
    performance: pd.Series,
    relative_performance: pd.Series,
) -> html.Div:
    """Display absolute and benchmark-relative performance KPIs."""
    cards = [
        build_kpi_card(
            f"Performance cumulée : {instrument.name}",
            performance[instrument.ticker],
        )
        for instrument in UNIVERSE
    ]

    for instrument in (INSTRUMENT_A, INSTRUMENT_B):
        cards.append(
            build_kpi_card(
                f"{instrument.name} face au {BENCHMARK.name}",
                relative_performance[instrument.ticker],
                unit=" pts",
            )
        )

    return html.Div(
        cards,
        style={
            "display": "grid",
            "gridTemplateColumns": ("repeat(auto-fit, minmax(180px, 1fr))"),
            "gap": "16px",
            "marginBottom": "24px",
        },
    )
