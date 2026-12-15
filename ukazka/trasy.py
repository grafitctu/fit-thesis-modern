"""Čtyři cesty v přístavu Třetí zvon. Python 3, pouze standardní knihovna."""
from pathlib import Path
import csv

# Hrany jsou jednosměrné. Délky v metrech jsou návrhové hodnoty.
HRANY = {
    "S": {"M": 18, "D": 14},
    "M": {"K": 12},
    "D": {"K": 10},
    "K": {"L": 8, "R": 18},
    "L": {"V": 12},
    "R": {"V": 14},
    "V": {},
}
STOPY = {"A": {"M", "R"}, "B": {"M", "K"}}
PRAH = 16


def cesty(uzel="S"):
    if uzel == "V":
        yield (uzel,)
    for dalsi in HRANY[uzel]:
        for konec in cesty(dalsi):
            yield (uzel,) + konec


def delka(cesta):
    return sum(HRANY[a][b] for a, b in zip(cesta, cesta[1:]))


def predstih(cesta, stopy):
    # První dostupná stopa je od vrat nejdál.
    for i, uzel in enumerate(cesta):
        if uzel in stopy:
            return delka(cesta[i:])
    return None


def pocet(stopy, prah):
    hodnoty = (predstih(cesta, stopy) for cesta in cesty())
    return sum(d is not None and d >= prah for d in hodnoty)


def vysledky():
    for cesta in cesty():
        a = predstih(cesta, STOPY["A"])
        b = predstih(cesta, STOPY["B"])
        yield ("-".join(cesta), delka(cesta), a, b)


if __name__ == "__main__":
    radky = list(vysledky())
    # Kontrolní příklady pro tuto konkrétní mapu.
    assert len(radky) == 4
    assert predstih(("S", "D", "K", "L", "V"), STOPY["A"]) is None
    assert pocet(STOPY["A"], PRAH) == 2
    assert pocet(STOPY["B"], PRAH) == 4
    with Path(__file__).with_name("trasy.csv").open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["cesta", "delka_m", "predstih_A_m", "predstih_B_m"])
        writer.writerows(radky)
    for prah in (12, 16, 20, 24, 32, 36):
        print(prah, pocet(STOPY["A"], prah), pocet(STOPY["B"], prah))
