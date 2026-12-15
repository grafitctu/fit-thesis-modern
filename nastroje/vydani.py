"""Vytvoří samostatné projekty pro Overleaf, přeloží je a připraví přílohy vydání."""
import argparse
import hashlib
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from zipfile import ZipFile, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "build"
PDF = ROOT / "pdf"
SPOLECNE = [
    "ctufit-thesis.cls", "ctufit-thesis-modern.sty", "fit/LICENSE",
    "fit/README.md", "fit/changelog.md",
    "images/logos/logo_CVUT.pdf", "images/logos/logo_CVUT_bw.pdf",
    "images/logos/logo_CVUT_en.pdf", "images/logos/logo_CVUT_en_bw.pdf",
]
CISTE = [
    "START.md", "example-assignment-include.pdf", "text/text.tex",
    "text/medium.tex", "text/literatura.bib",
]
ATLAS = [
    "ukazka/README.md", "ukazka/zdroje.bib", "ukazka/trasy.py", "ukazka/trasy.csv",
    "ukazka/barvy.tex", "ukazka/zadani.tex", "ukazka/uvod.tex", "ukazka/navrh.tex",
    "ukazka/metoda.tex", "ukazka/vysledky.tex", "ukazka/zaver.tex", "ukazka/priloha.tex",
    "ukazka/obrazky/pristav.tex", "ukazka/obrazky/mapa.tex",
    "ukazka/obrazky/hladina.tex", "ukazka/obrazky/citlivost.tex",
    "ukazka/casti.tex", "ukazka/obrazy.tex", "ukazka/zabery.tex",
    "ukazka/rychlosti.tex", "ukazka/rychlosti.py", "ukazka/casy.tex",
    "ukazka/obrazky/priliv.tex", "ukazka/obrazky/priliv.pdf",
    "ukazka/obrazky/profily.tex", "ukazka/obrazky/profily.pdf",
]
SADY = [
    ("Sablona", "main.tex", CISTE),
    ("Atlas", "atlas.tex", ATLAS),
]


def preklad(slozka, jmeno, vystup):
    cmd = ["latexmk", "-xelatex", "-interaction=nonstopmode", "-halt-on-error",
           "-file-line-error", "-no-shell-escape", jmeno + ".tex"]
    protokol = OUT / (vystup + ".log")
    print("Překládám", vystup, flush=True)
    with protokol.open("wb") as log:
        proc = subprocess.run(cmd, cwd=slozka, stdout=log, stderr=subprocess.STDOUT)
    if proc.returncode:
        raise RuntimeError(f"Překlad selhal. Podrobnosti v {protokol}")
    logtex = (slozka / (jmeno + ".log")).read_text(encoding="utf-8", errors="replace")
    problemy = [r for r in logtex.splitlines() if any(
        k in r for k in ("Overfull", "Missing character:", "Warning:", "LaTeX Error:"))]
    if problemy:
        raise RuntimeError("\n".join(problemy))
    shutil.copyfile(slozka / (jmeno + ".pdf"), PDF / (vystup + ".pdf"))


def priprava(priznak):
    OUT.mkdir(exist_ok=True)
    PDF.mkdir(exist_ok=True)
    for nazev, hlavni, soubory in SADY:
        zipfile = OUT / (nazev + ".zip")
        with ZipFile(zipfile, "w", compression=ZIP_DEFLATED) as z:
            z.write(ROOT / hlavni, "main.tex")
            for f in SPOLECNE + soubory:
                z.write(ROOT / f, f)
        with tempfile.TemporaryDirectory(dir=OUT) as tmp:
            d = Path(tmp)
            with ZipFile(zipfile) as z:
                if z.testzip() is not None:
                    raise RuntimeError("Poškozený ZIP")
                z.extractall(d)
            if nazev == "Atlas":
                csv = d / "ukazka/trasy.csv"
                obsah = csv.read_text(encoding="utf-8")
                vysledky = subprocess.check_output(
                    [sys.executable, "ukazka/trasy.py"], cwd=d, text=True)
                if obsah != csv.read_text(encoding="utf-8") or vysledky.splitlines() != [
                        "12 3 4", "16 2 4", "20 2 4", "24 2 3", "32 2 3", "36 1 1"]:
                    raise ValueError("Čísla se liší od publikované ukázky.")
                casy = d / "ukazka/casy.tex"
                puvodni = casy.read_text(encoding="utf-8")
                subprocess.run([sys.executable, "ukazka/rychlosti.py"], cwd=d, check=True)
                if puvodni != casy.read_text(encoding="utf-8"):
                    raise ValueError("Přepočítejte tabulku skriptem ukazka/rychlosti.py.")
            if priznak != "zip":
                preklad(d, "main", nazev)
    if priznak == "vse":
        preklad(ROOT, "navod", "Navod")
    prilohy = [OUT / (s[0] + ".zip") for s in SADY]
    if priznak != "zip":
        prilohy += [PDF / (s[0] + ".pdf") for s in SADY]
    if priznak == "vse":
        prilohy.append(PDF / "Navod.pdf")
    otisky_vydani(prilohy)


def otisky_vydani(prilohy):
    for p in prilohy:
        print(p.relative_to(ROOT))
    otisky = [hashlib.sha256(p.read_bytes()).hexdigest() + "  " + p.name for p in prilohy]
    (OUT / "SHA256SUMS.txt").write_bytes(("\n".join(otisky) + "\n").encode("utf-8"))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jen", choices=["zip", "projekty", "vse"], default="vse")
    priprava(parser.parse_args().jen)
