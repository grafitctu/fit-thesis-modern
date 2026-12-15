"""Sazba osmi variant z téže práce. Spuštění z kořene repozitáře."""
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from pathlib import Path
import argparse
import re
import shutil
import subprocess
from zipfile import ZipFile, ZIP_DEFLATED

from vydani import ROOT, OUT, SPOLECNE, ATLAS

GAL = ROOT / "galerie"
BUILD = OUT / "galerie"
ZIP = OUT / "Atlas-galerie.zip"
ODKAZ = "https://github.com/grafitctu/fit-thesis-modern"


@dataclass(frozen=True)
class Varianta:
    id: int
    slug: str
    nazev: str
    volby: str
    popis: str

    @property
    def soubor(self):
        return f"{self.id:02}-{self.slug}"

    @property
    def balicek(self):
        radky = self.volby.split()
        return "\\usepackage[\n  " + ",\n  ".join(radky) + "\n]{ctufit-thesis-modern}"

    @property
    def odkazy(self):
        layout = "TwoPageRight" if self.id == 8 else "OneColumn"
        barvy = "colorlinks=true" if self.volby.startswith("screen,") else "hidelinks"
        return r"\hypersetup{pdfpagelayout=" + layout + "," + barvy + "}"


VARIANTY = [
    Varianta(1, "seda", "Šedá klasika",
             "print,officialcover,cleantoc,tocsubsection "
             "originalchaptersgray,marginwidefigures,airy "
             "fontdefault,mutedbullets,codecolor",
             "Výchozí sazba. Šedá řada čtverečků vede k číslu kapitoly. Text písmem Latin Modern a obrázky mají na šířku 150 mm."),
    Varianta(2, "modra", "Modrá klasika",
             "print,officialcover,standardtoc,tocsection "
             "originalchaptersblue,marginstandard,compact "
             "fontdefault,mutedbullets,codebw",
             "Modré nadpisy a původní okraje FIT. Řádek má 130,5 mm. Stručný obsah vynechá pododdíly a výpisy používají odstíny šedi."),
    Varianta(3, "vlevo", "Linka a nadpis vlevo",
             "print,officialcover,cleantoc,tocsubsection "
             "linechapters,leftchapters,marginwidefigures,compact "
             "fontlibertinus,fontfira,mutedbullets,codecolor",
             "Pod číslem kapitoly se táhne tenká linka. Nadpis ve Fira Sans začíná vlevo. Odstavce jsou vysázené písmem Libertinus Serif a kód písmem Fira Mono."),
    Varianta(4, "stred", "Linka a nadpis uprostřed",
             "print,officialcover,cleantoc,tocsection "
             "linechapters,centerchapters,marginwidefigures,airy "
             "fontlibertinus,mutedbullets,codebw",
             "Větší odstupy kolem čísla a názvu zpomalí začátek kapitoly. Nadpis i text používají patkové písmo Libertinus Serif."),
    Varianta(5, "ctverec", "Čtverec a krátká linka",
             "print,officialcover,cleantoc,tocsubsection "
             "modernchapters,centerchapters,chapterrule "
             "marginwidefigures,compact,fontfira,mutedbullets,codecolor",
             "Výrazný čtverec sousedí s číslem kapitoly. Pod vystředěným nadpisem je krátká linka. Fira Sans doplňuje základní patkové písmo Latin Modern."),
    Varianta(6, "obrazovka", "Široká sazba pro obrazovku",
             "screen,moderncover,cleantoc,tocsubsection "
             "modernchapters,rightchapters,nochapterrule "
             "margintight,airy,fontlibertinus,fontfira,mutedbullets,codecolor",
             "Alternativní titulní list, nadpisy vpravo a 156 mm pro obrázky. Webové adresy v bibliografii jsou modré. Pro vlastní odevzdání ponechte oficiální titulní list."),
    Varianta(7, "poznamky", "Poznámky na okraji",
             "print,officialcover,cleantoc,tocsubsection "
             "linechapters,leftchapters,marginnotes,sidenotes,compact "
             "fontlibertinus,fontfira,mutedbullets,codecolor",
             "Vpravo je 31 mm pro poznámky. Porovnejte první kapitolu s variantou 3. Text i obrázky se zúží na 133 mm a do okraje přibude krátká vysvětlivka."),
    Varianta(8, "vazba", "Oboustranná sazba",
             "print,officialcover,cleantoc,tocsubsection "
             "originalchaptersgray,marginwidefigures,airy "
             "fontdefault,mutedbullets,codebw",
             "Vnitřní okraj je 36 mm, vnější 24 mm. V záhlaví se střídají čísla stran vlevo a vpravo. Před kapitolou se může objevit prázdná sudá strana."),
]

POZNAMKA = r"\sidenote{Příliv hráč uvidí až u vrat. Čára na madle naznačuje, kam voda vystoupí.}"
KOTVA = r"Na jednom z~madel zůstala světlá solná čára."


def zdroje():
    """Pouze explicitně vyjmenované soubory ukázky, žádné lokální sestavení."""
    vstup = (ROOT / "atlas.tex").read_text(encoding="utf-8")
    hlavicka = r"""% GALERIE | Změňte číslo 1 na 2 až 8 a znovu přeložte pomocí XeLaTeXu.
\def\varianta{1}
""" + "\n".join(f"% {v.id}  {v.nazev}" for v in VARIANTY) + r"""
% Po přepnutí zkontrolujte obsah a vyčkejte na ustálení číslování.
\ifnum\varianta=8\relax
  \documentclass[czech,bachelor,twoside]{ctufit-thesis}
\else
  \documentclass[czech,bachelor,oneside]{ctufit-thesis}
\fi
\input{styly/\varianta.tex}
"""
    assert VARIANTY[0].balicek in vstup and VARIANTY[0].odkazy in vstup
    tex = hlavicka + vstup[vstup.index(r"\usepackage[style=iso-numeric"):]
    tex = tex.replace(VARIANTY[0].odkazy, r"\nastavOdkazy")
    # Nad alternativním titulním listem musí zůstat volné místo na značku.
    tex = tex.replace(r"\put(0,-95)", r"\put(0,-52)")
    soubory = {p: (ROOT / p).read_bytes() for p in SPOLECNE + ATLAS}
    tex = tex.replace(r"\begin{document}", r"\AtBeginBibliography{\raggedright}" + "\n" + r"\begin{document}")
    soubory["main.tex"] = tex.encode("utf-8")
    # Po změně rozměrů nezakládat další list, pokud už následující
    # oddíl sám přešel na novou stránku před ručním zlomem.
    for kapitola in ("navrh", "vysledky"):
        cesta = f"ukazka/{kapitola}.tex"
        soubory[cesta] = soubory[cesta].replace(b"\\clearpage", br"\Needspace{.70\textheight}")
    # Držet obě krátké podsekce variant A a B pohromadě na užší stránce.
    navrh = "ukazka/navrh.tex"
    klic = br"\subsection{Varianta A."
    soubory[navrh] = soubory[navrh].replace(klic, br"\Needspace{238pt}" + b"\n" + klic)
    priloha = "ukazka/priloha.tex"
    klic = r"\section{Co se vypíše}".encode("utf-8")
    soubory[priloha] = soubory[priloha].replace(
        klic, br"\ifnum\varianta=4\relax\Needspace{20\baselineskip}\fi" + b"\n" + klic)
    uvod = soubory["ukazka/uvod.tex"].decode("utf-8")
    assert uvod.count(KOTVA) == 1
    soubory["ukazka/uvod.tex"] = uvod.replace(KOTVA, KOTVA + r"\poznamkaAtlas{}").encode("utf-8")
    for v in VARIANTY:
        poznamka = POZNAMKA if v.id == 7 else ""
        kod = (f"% {v.nazev}\n" + v.balicek + "\n" +
               r"\newcommand{\nastavOdkazy}{" + v.odkazy + "}\n" +
               r"\newcommand{\poznamkaAtlas}{" + poznamka + "}\n")
        soubory[f"styly/{v.id}.tex"] = kod.encode("utf-8")
    return soubory


def vyrob_zip():
    OUT.mkdir(exist_ok=True)
    with ZipFile(ZIP, "w", compression=ZIP_DEFLATED) as z:
        for jmeno, obsah in zdroje().items():
            z.writestr(jmeno, obsah)
    with ZipFile(ZIP) as z:
        if z.testzip() is not None:
            raise RuntimeError("Poškozený balíček galerie")
    print(ZIP.name, flush=True)


def preloz(v):
    adresar = BUILD / v.soubor
    adresar.mkdir(parents=True, exist_ok=True)
    with ZipFile(ZIP) as z:
        for jmeno in z.namelist():
            data = z.read(jmeno)
            if jmeno == "main.tex":
                data = data.replace(b"\\def\\varianta{1}", b"\\def\\varianta{%d}" % v.id)
            cesta = adresar / jmeno
            cesta.parent.mkdir(parents=True, exist_ok=True)
            if not cesta.exists() or cesta.read_bytes() != data:
                cesta.write_bytes(data)
    print("Překládám", v.soubor, flush=True)
    with (adresar / "preklad.txt").open("wb") as protokol:
        p = subprocess.run(["latexmk", "-xelatex", "-file-line-error", "-interaction=nonstopmode",
                            "-halt-on-error", "-no-shell-escape", "main.tex"], cwd=adresar,
                           stdout=protokol, stderr=subprocess.STDOUT)
    log = (adresar / "main.log").read_text(encoding="utf-8", errors="replace")
    starosti = [s for s in log.splitlines() if re.search(
        r"Overfull|Missing character:|Warning:|LaTeX Error:|^\./.*?:\d+: ", s)]
    if p.returncode or starosti:
        print(v.soubor, "chyba", p.returncode, starosti[:8], flush=True)
        return False
    (GAL / "pdf").mkdir(exist_ok=True, parents=True)
    shutil.copyfile(adresar / "main.pdf", GAL / "pdf" / (v.soubor + ".pdf"))
    print(v.soubor, "OK", log.count("Underfull"), "Underfull", flush=True)
    return True


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--jen", nargs="+", type=int, choices=range(1, 9))
    cli.add_argument("--vlakna", type=int, default=2)
    cli.add_argument("--zip", action="store_true")
    args = cli.parse_args()
    vyrob_zip()
    if not args.zip:
        vyber = [v for v in VARIANTY if not args.jen or v.id in args.jen]
        with ThreadPoolExecutor(args.vlakna) as pool:
            ok = list(pool.map(preloz, vyber))
        if not all(ok):
            raise SystemExit("Zkontrolujte protokoly překladů v build/galerie.")
