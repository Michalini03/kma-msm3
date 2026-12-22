"""Pomocné statistické funkce: rozhodnutí o H0 a Holmova korekce.

Autoři: (doplň)
Datum:  22. 12. 2026
"""
import numpy as np

from src.konfigurace import ALPHA


def rozhodnuti(p: float) -> str:
    """Rozhodnutí o H0 na hladině ALPHA: zamítáme, pokud p < ALPHA."""
    return "zamítáme" if p < ALPHA else "nezamítáme"


def holm(p_hodnoty: np.ndarray) -> np.ndarray:
    """Holmova korekce p-hodnot pro mnohonásobné testování.
    Seřadí p-hodnoty vzestupně a i-tou (od 1) vynásobí (m - i + 1);
    poté zajistí, aby upravené hodnoty neklesaly, a omezí je shora 1."""
    p = np.asarray(p_hodnoty, dtype=float)
    m = len(p)
    poradi = np.argsort(p)
    upravene = np.minimum(1.0, (m - np.arange(m)) * p[poradi])
    upravene = np.maximum.accumulate(upravene)
    vysledek = np.empty(m)
    vysledek[poradi] = upravene
    return vysledek
