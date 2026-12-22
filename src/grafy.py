"""Grafy úlohy 3: zobrazení a export do PDF.

Autoři: (doplň)
Datum:  22. 12. 2026
"""
import matplotlib.pyplot as plt

from src.konfigurace import SLOZKA_VYSTUPU


def uloz_graf(fig: plt.Figure, nazev: str):
    """Uloží obrázek jako PDF do složky SLOZKA_VYSTUPU (případně ji vytvoří).
    Volá se PŘED plt.show(), po zavření okna by byl obrázek prázdný."""
    SLOZKA_VYSTUPU.mkdir(exist_ok=True)
    cesta = SLOZKA_VYSTUPU / f"{nazev}.pdf"
    fig.savefig(cesta, bbox_inches="tight")
    print(f"Graf uložen: {cesta}")


# TODO: scatter matice, heatmapy párových a parciálních korelací vedle sebe
# TODO: rezidua, Q-Q graf, Cookova vzdálenost, lasso cesta, chyba CV
