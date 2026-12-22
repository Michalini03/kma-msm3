"""
Pevnost betonu: korelace, regrese a výběr proměnných
Autoři: (doplň)
Datum:  22. 12. 2026

Popis:
    Popis a modelování vztahů mezi proměnnými: párové a parciální korelace,
    lineární regrese, multikolinearita a výběr proměnných.

Vstupy:  Concrete Compressive Strength (UCI); při prvním spuštění se stáhne
         do data/concrete.csv.
Výstupy: tabulky na obrazovku a grafy (PDF ve složce results).
"""

import pandas as pd

from src.data import kontrola_dat, nacti_data, popisna_statistika


def nastav_zobrazeni():
    """Pandas nebude zkracovat široké tabulky."""
    pd.set_option("display.width", 200)
    pd.set_option("display.max_columns", None)


def priprav_data() -> pd.DataFrame:
    """Bod 1: načtení, kontrola a popisná statistika."""
    df = nacti_data()
    kontrola_dat(df)
    print("\nPopisná statistika:")
    print(popisna_statistika(df))
    return df


def main():
    """Spustí analýzu po bodech zadání (doplňuje se postupně)."""
    nastav_zobrazeni()
    priprav_data()
    # dále: 2. korelace -> 3. parcialni -> 5. regrese
    # -> 6. multikolinearita -> 7. vyber


if __name__ == "__main__":
    main()
