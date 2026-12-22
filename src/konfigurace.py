"""Společné konstanty úlohy (data, proměnné, hladina významnosti, výstupy).

Autoři: (doplň)
Datum:  22. 12. 2026
"""
from pathlib import Path

ALPHA = 0.05
SLOZKA_VYSTUPU = Path("results")

# UCI, Yeh (1998): Concrete Compressive Strength
URL_DAT = "https://archive.ics.uci.edu/static/public/165/data.csv"
SOUBOR_DAT = Path("data/concrete.csv")

VYSVETLOVANA = "pevnost"
REGRESORY = ["cement", "struska", "popilek", "voda", "plastifikator",
             "hrube_kamenivo", "jemne_kamenivo", "stari"]
PROMENNE = REGRESORY + [VYSVETLOVANA]   # pořadí odpovídá sloupcům v souboru

# české popisky pro osy grafů
POPISKY = {"cement": "Cement [kg/m³]",
           "struska": "Struska [kg/m³]",
           "popilek": "Popílek [kg/m³]",
           "voda": "Voda [kg/m³]",
           "plastifikator": "Plastifikátor [kg/m³]",
           "hrube_kamenivo": "Hrubé kamenivo [kg/m³]",
           "jemne_kamenivo": "Jemné kamenivo [kg/m³]",
           "stari": "Stáří [dny]",
           "pevnost": "Pevnost v tlaku [MPa]"}
