"""Rendements, base 100 et comparaison au benchmark."""

from math import inf

import pandas as pd


def _check_prices(prices: pd.DataFrame) -> None:
    """Refuse les cours qui donneraient un résultat faux sans provoquer d'erreur."""
    if prices.empty:
        raise ValueError("Aucun cours à analyser.")
    if not (prices.index.is_monotonic_increasing and prices.index.is_unique):
        raise ValueError("Les dates doivent être croissantes et sans doublon.")

    # Un cours manquant (NaN) échoue aussi à cette comparaison.
    valid = (prices > 0) & (prices < inf)
    if not valid.all(axis=None):
        tickers = ", ".join(prices.columns[~valid.all()])
        raise ValueError(f"Cours manquant, infini, nul ou négatif pour {tickers}.")


def daily_returns(prices: pd.DataFrame) -> pd.DataFrame:
    """Rendements simples d'une séance à la suivante, en fraction : P_t / P_(t-1) - 1.

    La première séance n'a pas de cours précédent : elle est absente du résultat.
    """
    _check_prices(prices)
    return (prices / prices.shift(1) - 1).iloc[1:]


def rebase_100(prices: pd.DataFrame) -> pd.DataFrame:
    """Séries ramenées à 100 à la première date : 100 * P_t / P_0."""
    _check_prices(prices)
    return prices / prices.iloc[0] * 100


def cumulative_performance(prices: pd.DataFrame) -> pd.Series:
    """Performance totale de chaque série sur la période, en fraction : P_T / P_0 - 1."""
    _check_prices(prices)
    return prices.iloc[-1] / prices.iloc[0] - 1


def relative_performance(prices: pd.DataFrame, benchmark: str) -> pd.Series:
    """Écart de performance cumulée face à l'indice, en fraction : 0.05 = +5 points.

    Le résultat contient une valeur par instrument, sans l'indice lui-même.
    """
    if benchmark not in prices.columns:
        raise ValueError(f"L'indice {benchmark} est absent des données.")
    performance = cumulative_performance(prices)
    return performance.drop(benchmark) - performance[benchmark]
