"""Rendements, base 100 et comparaison au benchmark."""

import pandas as pd


def daily_returns(prices: pd.DataFrame) -> pd.DataFrame:
    """Rendements simples d'une date à la suivante."""
    raise NotImplementedError("À développer dans une Issue dédiée (jalon M2)")


def rebase_100(prices: pd.DataFrame) -> pd.DataFrame:
    """Séries ramenées à 100 à la première date."""
    raise NotImplementedError("À développer dans une Issue dédiée (jalon M2)")


def cumulative_performance(prices: pd.DataFrame) -> pd.Series:
    """Performance totale de chaque série sur la période."""
    raise NotImplementedError("À développer dans une Issue dédiée (jalon M2)")


def relative_performance(prices: pd.DataFrame, benchmark: str) -> pd.Series:
    """Écart de performance de chaque instrument face au benchmark."""
    raise NotImplementedError("À développer dans une Issue dédiée (jalon M2)")
