"""Point d'entrée du dashboard MarketPulse."""

from dash import Dash, Input, Output, dcc, html

from src.app.components import build_kpis, build_performance_chart
from src.app.pipeline import load_dashboard_data
from src.config import BENCHMARK, INSTRUMENT_A, INSTRUMENT_B, PERIOD

# Périodes proposées à l'utilisateur.
PERIOD_OPTIONS = [
    {"label": "1 mois", "value": "1mo"},
    {"label": "3 mois", "value": "3mo"},
    {"label": "6 mois", "value": "6mo"},
    {"label": "1 an", "value": "1y"},
]


def render_dashboard(period: str):
    """Charge les données et construit les composants du dashboard."""

    data, error = load_dashboard_data(period)

    # Gestion des erreurs du pipeline.
    if error is not None:
        return [], error

    if data is None:
        return [], "Aucune donnée disponible pour cette période."

    # Construction des indicateurs financiers.
    kpis = build_kpis(
        data.performance,
        data.relative_performance,
    )

    # Construction du graphique en base 100.
    figure = build_performance_chart(data.base_100)

    # Format numérique français dans le graphique.
    figure.update_layout(separators=", ")

    graph = dcc.Graph(
        figure=figure,
        config={
            "displaylogo": False,
            "modeBarButtonsToRemove": [
                "zoomIn2d",
                "zoomOut2d",
            ],
        },
    )

    return [kpis, graph], ""


def create_app() -> Dash:
    """Construit l'application Dash MarketPulse."""

    app = Dash(
        __name__,
        title="MarketPulse",
    )

    app.layout = html.Main(
        [
            # En-tête du dashboard.
            html.H1(
                "MarketPulse",
                style={
                    "color": "#0F172A",
                    "fontSize": "36px",
                    "marginBottom": "8px",
                },
            ),
            html.P(
                f"{INSTRUMENT_A.name} et {INSTRUMENT_B.name} face au {BENCHMARK.name}",
                style={
                    "color": "#64748B",
                    "fontSize": "18px",
                },
            ),
            # Sélecteur de période.
            html.Div(
                [
                    html.Label(
                        "Période d'analyse",
                        htmlFor="period-selector",
                        style={
                            "fontWeight": "bold",
                            "color": "#334155",
                        },
                    ),
                    dcc.Dropdown(
                        id="period-selector",
                        options=PERIOD_OPTIONS,
                        value=PERIOD,
                        clearable=False,
                        searchable=False,
                        style={
                            "width": "220px",
                            "marginTop": "8px",
                        },
                    ),
                ],
                style={
                    "marginTop": "25px",
                    "marginBottom": "25px",
                },
            ),
            # Zone d'affichage des erreurs.
            html.Div(
                id="dashboard-error",
                role="alert",
                style={
                    "color": "#DC2626",
                    "fontWeight": "bold",
                    "marginBottom": "15px",
                },
            ),
            # KPI et graphique avec indicateur de chargement.
            dcc.Loading(
                children=html.Div(
                    id="dashboard-content",
                ),
                type="circle",
            ),
            # Informations sur les données.
            html.P(
                "Source : Yahoo Finance | Fréquence quotidienne | Cours de clôture hors dividendes",
                style={
                    "color": "#64748B",
                    "fontSize": "13px",
                    "marginTop": "24px",
                },
            ),
        ],
        style={
            "maxWidth": "1400px",
            "margin": "auto",
            "padding": "30px",
            "fontFamily": "Arial, sans-serif",
            "backgroundColor": "#F8FAFC",
            "minHeight": "100vh",
        },
    )

    # Actualisation du dashboard lors du changement de période.
    @app.callback(
        Output("dashboard-content", "children"),
        Output("dashboard-error", "children"),
        Input("period-selector", "value"),
    )
    def update_dashboard(period):
        """Actualise simultanément les KPI et le graphique."""

        return render_dashboard(period)

    return app


# Lancement de l'application.
if __name__ == "__main__":
    create_app().run(
        host="127.0.0.1",
        port=8050,
    )
