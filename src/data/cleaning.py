"""Normalisation et alignement des séries."""

import pandas as pd


def align_series(prices: pd.DataFrame) -> pd.DataFrame:
    """Garde les séances communes aux trois séries, sans reporter de cours entre dates.

    Pour une date en double, le dernier cours renseigné de chaque série fait foi.
    """
    if prices.empty:
        raise ValueError("Aucune date commune aux trois séries.")
    if prices.shape[1] != 3 or not prices.columns.is_unique:
        raise ValueError("Il faut trois séries distinctes pour comparer les cours.")
    if pd.api.types.is_numeric_dtype(prices.index.dtype):
        raise ValueError("Les cours doivent avoir un index de dates.")

    # Conserver le jour de cotation local, même à minuit en heure de Paris.
    dates = pd.to_datetime(prices.index, errors="coerce").tz_localize(None).normalize()
    aligned = prices.groupby(dates, sort=True).last().dropna()
    if aligned.empty:
        raise ValueError("Aucune date commune aux trois séries.")
    return aligned
