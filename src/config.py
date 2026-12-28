"""Univers étudié et paramètres communs à toute l'application."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Instrument:
    """Série financière suivie, identifiée par son symbole Yahoo Finance."""

    name: str
    ticker: str


BENCHMARK = Instrument("CAC 40", "^FCHI")
INSTRUMENT_A = Instrument("Renault", "RNO.PA")
INSTRUMENT_B = Instrument("Stellantis", "STLAP.PA")

UNIVERSE = (BENCHMARK, INSTRUMENT_A, INSTRUMENT_B)

PERIOD = "1y"
INTERVAL = "1d"
