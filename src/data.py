"""Bod 1: načtení, čištění a popis dat.

Autoři: (doplň)
Datum:  22. 12. 2026
"""

import pandas as pd

from src.konfigurace import PROMENNE, SOUBOR_DAT, URL_DAT


def nacti_data() -> pd.DataFrame:
    """Načte data z disku; při prvním spuštění je stáhne z UCI a uloží.
    Sloupce přejmenuje podle pořadí na krátké české názvy."""
    if not SOUBOR_DAT.exists():
        SOUBOR_DAT.parent.mkdir(exist_ok=True)
        pd.read_csv(URL_DAT).to_csv(SOUBOR_DAT, index=False)
    df = pd.read_csv(SOUBOR_DAT)
    if df.shape[1] != len(PROMENNE):
        raise ValueError(f"Očekáváno {len(PROMENNE)} sloupců, "
                         f"soubor jich má {df.shape[1]}.")
    print("Přejmenování sloupců:")
    for puvodni, novy in zip(df.columns, PROMENNE):
        print(f"  {puvodni} -> {novy}")
    df.columns = PROMENNE
    return df


def kontrola_dat(df: pd.DataFrame):
    """Vypíše rozměr, počet chybějících hodnot a opakovaných řádků."""
    print(f"\nRozměr dat: {df.shape}")
    print(f"Chybějící hodnoty: {int(df.isna().sum().sum())}")
    print(f"Opakované řádky: {int(df.duplicated().sum())}")


def popisna_statistika(df: pd.DataFrame) -> pd.DataFrame:
    """Popisná statistika všech proměnných včetně šikmosti."""
    tabulka = df.describe().T
    tabulka["sikmost"] = df.skew()
    return tabulka.round(2)


# TODO: rozhodnout, zda opakované řádky ponechat, a zdůvodnit to
