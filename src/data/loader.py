"""Acquisition des cours depuis Yahoo Finance."""

import pandas as pd


def load_prices(tickers: list[str], period: str, interval: str) -> pd.DataFrame:
    """Retourne les cours de clôture : une ligne par date, une colonne par ticker."""
    raise NotImplementedError("À développer dans une Issue dédiée (jalon M2)")
