"""Point d'entrée du dashboard : python -m src.app.main"""

from dash import Dash, html

from src.config import BENCHMARK, INSTRUMENT_A, INSTRUMENT_B


def create_app() -> Dash:
    """Construit l'application Dash."""
    app = Dash(__name__, title="MarketPulse")
    app.layout = html.Main(
        [
            html.H1("MarketPulse"),
            html.P(f"{INSTRUMENT_A.name} et {INSTRUMENT_B.name} face au {BENCHMARK.name}"),
            html.P("Dashboard en construction : aucune donnée n'est encore affichée."),
        ]
    )
    return app


if __name__ == "__main__":
    create_app().run(host="127.0.0.1", port=8050)
