"""Acquisition des cours depuis Yahoo Finance."""

from math import inf

import pandas as pd
import yfinance as yf


def load_prices(tickers: list[str], period: str, interval: str) -> pd.DataFrame:
    """Charge les clôtures hors dividendes, dans l'ordre des trois symboles.

    L'index de dates et les trous ponctuels sont conservés pour align_series.
    Un prix fourni doit être fini et strictement positif.
    """
    if len(tickers) != 3 or len(set(tickers)) != 3:
        raise ValueError("Il faut trois symboles distincts.")

    # La borne de fin est exclue. Le cours du jour peut encore évoluer à Paris.
    end = pd.Timestamp.now(tz="Europe/Paris").date()
    try:
        data = yf.download(
            tickers=tickers,
            period=period,
            interval=interval,
            end=end,
            auto_adjust=False,
            group_by="column",
            threads=False,  # Évite les accès concurrents au cache local de yfinance.
            progress=False,
            timeout=10,
        )
    except Exception as exc:
        raise RuntimeError("Yahoo Finance est indisponible. Réessayez plus tard.") from exc

    if not isinstance(data, pd.DataFrame) or data.empty:
        raise RuntimeError(
            "Yahoo Finance n'a renvoyé aucun cours : service indisponible ou période sans données."
        )

    # Yahoo renvoie deux niveaux de colonnes (champ, symbole).
    close = data.get("Close")
    if not isinstance(close, pd.DataFrame) or not close.columns.is_unique:
        raise RuntimeError("Le champ Close de Yahoo Finance est absent ou mal formé.")

    if not isinstance(close.index, pd.DatetimeIndex) or close.index.hasnans:
        raise RuntimeError("Yahoo Finance a renvoyé un index de dates invalide.")

    prices = close.reindex(columns=tickers)
    missing = prices.columns[prices.isna().all()]
    if len(missing):
        raise RuntimeError(f"Yahoo Finance ne fournit aucun cours pour {', '.join(missing)}.")

    for ticker in tickers:
        raw = prices[ticker]
        values = pd.to_numeric(raw, errors="coerce")
        # Une absence ponctuelle est permise, une valeur fournie mais invalide ne l'est pas.
        invalid = raw.notna() & (values.isna() | (values <= 0) | (values == inf))
        if invalid.any():
            day = prices.index[invalid][0].date()
            raise RuntimeError(
                f"Cours invalide pour {ticker} le {day}. "
                "Le prix doit être fini et strictement positif."
            )
        prices[ticker] = values
    return prices
