"""Přepočet řádků tabulky časů v příloze C. Stačí Python 3."""
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
from trasy import vysledky

INTERVAL = 4  # sekundy mezi první dostupnou stopou a vraty


def cislo(hodnota, mist):
    krok = Decimal(1).scaleb(-mist)
    return str(hodnota.quantize(krok, rounding=ROUND_HALF_UP)).replace(".", ",")


def cas(delka, rychlost):
    return "--" if delka is None else cislo(Decimal(delka) / rychlost, 2)


def radky():
    cesty = list(vysledky())
    for i in range(4, 17):
        v = Decimal(i) / 2
        prah = v * INTERVAL
        for j, (trasa, _, a, b) in enumerate(cesty):
            _, prvni, _, druha, _ = trasa.split("-")
            # Porovnáme přesné vzdálenosti. Čas se zaokrouhluje až pro tisk.
            vyhovi = [k for k, d in (("A", a), ("B", b)) if d is not None and d >= prah]
            popis = {"AB": "obě", "A": "jen A", "B": "jen B", "": "žádná"}["".join(vyhovi)]
            sloupce = [cislo(v, 1) if j == 0 else "", prvni + "--" + druha,
                       str(int(prah)) if j == 0 else "", cas(a, v), cas(b, v), popis]
            # Hvězdička drží první tři řádky s následujícím řádkem téže čtveřice.
            konec = r"\\" if j == len(cesty) - 1 else r"\\*"
            yield " & ".join(sloupce).strip() + konec
        if i < 16:
            yield r"\addlinespace[.6ex]"


if __name__ == "__main__":
    cil = Path(__file__).with_name("casy.tex")
    obsah = "% Vygenerováno skriptem ukazka/rychlosti.py\n" + "\n".join(radky()) + "\n"
    cil.write_bytes(obsah.encode("utf-8"))
