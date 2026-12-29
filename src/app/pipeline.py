"""Enchaîne chargement, alignement et calculs pour le dashboard."""

import logging
from dataclasses import dataclass

import pandas as pd

from src.analytics.performance import cumulative_performance, rebase_100, relative_performance
from src.config import BENCHMARK, INTERVAL, PERIOD, UNIVERSE
from src.data.cleaning import align_series
from src.data.loader import load_prices

logger = logging.getLogger(__name__)


@dataclass(frozen=True)
class DashboardData:
    """Résultats à afficher. Les performances et les écarts sont en fraction."""

    base_100: pd.DataFrame
    performance: pd.Series
    relative_performance: pd.Series


def load_dashboard_data(period: str = PERIOD) -> tuple[DashboardData | None, str | None]:
    """Retourne (données, None) si tout va bien, sinon (None, message à afficher).

    La base 100 et les performances partent de la première séance commune de la période.
    """
    tickers = [instrument.ticker for instrument in UNIVERSE]
    try:
        prices = align_series(load_prices(tickers, period, INTERVAL))
        data = DashboardData(
            base_100=rebase_100(prices),
            performance=cumulative_performance(prices),
            relative_performance=relative_performance(prices, BENCHMARK.ticker),
        )
    except NotImplementedError:
        # Hérite de RuntimeError, mais signale du code manquant et non une panne.
        raise
    except (RuntimeError, ValueError) as exc:
        # Erreurs prévues par le chargeur, l'alignement et les calculs.
        # Les autres sont des bugs : on les laisse remonter.
        logger.warning("Données indisponibles pour la période %s", period, exc_info=True)
        return None, str(exc)
    return data, None
