"""Normalisation et alignement des séries."""

import pandas as pd


def align_series(prices: pd.DataFrame) -> pd.DataFrame:
    """Garde les séances communes aux trois séries, sans reporter de cours entre dates.

    Une date absente ou illisible déclenche une ValueError. Pour chaque série,
    on retient le dernier cours renseigné du jour par ordre chronologique.
    """
    if prices.empty:
        raise ValueError("Aucune date commune aux trois séries.")
    if prices.shape[1] != 3 or not prices.columns.is_unique:
        raise ValueError("Il faut trois séries distinctes pour comparer les cours.")
    if pd.api.types.is_numeric_dtype(prices.index.dtype):
        raise ValueError("Les cours doivent avoir un index de dates.")

    date_error = "Date invalide ou manquante dans l'index des cours."
    try:
        timestamps = pd.to_datetime(prices.index, format="ISO8601", errors="raise")
    except (TypeError, ValueError, OverflowError) as exc:
        raise ValueError(date_error) from exc
    if timestamps.hasnans:
        raise ValueError(date_error)

    # Trier avant de retirer l'heure. À heure égale, garder l'ordre d'entrée.
    ordered = prices.set_axis(timestamps).sort_index(kind="stable")
    # Conserver le jour de cotation local, même à minuit en heure de Paris.
    dates = ordered.index.tz_localize(None).normalize()
    aligned = ordered.groupby(dates, sort=True).last().dropna()
    if aligned.empty:
        raise ValueError("Aucune date commune aux trois séries.")
    return aligned
