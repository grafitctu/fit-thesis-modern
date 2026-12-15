# Příprava vydání

Spouštějte v čisté pracovní kopii z kořene repozitáře. Skript používá standardní knihovnu Pythonu 3. Pro úplný překlad se předpokládá TeX Live 2026 s XeLaTeXem, Biberem, latexmk, TikZem, písmy Fira a TeX Gyre a balíčky požadovanými fakultní třídou a doplňkem.

| Příkaz | Výstup |
| --- | --- |
| `python nastroje/vydani.py --jen zip` | Sestaví dva ZIPy z explicitních seznamů souborů a přepočítá ukázková data v dočasné složce. |
| `python nastroje/vydani.py --jen projekty` | Navíc přeloží rozbalené ZIPy v samostatných dočasných složkách a zapíše obě PDF. |
| `python nastroje/vydani.py` | K oběma projektům přidá PDF příručky a součty všech pěti souborů. |

Balíčky a protokoly se zapisují do `build/`, výstupní PDF do `pdf/`. Skript při dalším spuštění tyto výstupy přepíše. Uvnitř každého ZIPu se hlavní dokument jmenuje `main.tex`. Překlad nespouští příkazy z dokumentu pomocí shell escape.

## Podklady Atlasovy práce

Při změně tras přepočítejte `python ukazka/trasy.py` a `python ukazka/rychlosti.py`. Skript pro vydání ověřuje výsledky obou výpočtů v rozbaleném archivu. Při úpravě samostatných ilustrací spusťte ve složce `ukazka/obrazky/` příkazy `xelatex priliv.tex` a `xelatex profily.tex`. Uložte zdroje i obě PDF. Třídu `standalone` potřebujete jen k jejich samostatnému překladu.

## Galerie Atlasovy práce

Po přípravě základních pěti souborů spusťte oba další příkazy z kořene repozitáře. Předpokládají Python 3.10 nebo novější. Pro druhý příkaz potřebujete také PyMuPDF (balíček `pymupdf`).

```sh
python nastroje/galerie.py
python nastroje/prehled.py
```

1. `galerie.py` načte `atlas.tex`, sestaví `build/Atlas-galerie.zip` a přeloží ho osmkrát v oddělených složkách. V každé mění jen číslo v `main.tex`. Hotové varianty se uloží do `galerie/pdf/`. Pouhý ZIP připraví volba `--zip`. Pro rychlý test variant 3 a 7 slouží `--jen 3 7`. Pro celé vydání přeložte všechny varianty.
2. `prehled.py` hledá ve vysázené práci začátek kapitoly, mapu, výpis programu, předěly částí, celostránkové ilustrace i pokračování tabulek. Z výsledných PDF sestaví `pdf/Galerie.pdf`, přehled v `galerie/README.md` a obrázky v `galerie/nahledy/`. Používá písma dostupná přes `kpsewhich`. Pokud jsou přítomny oba původní ZIPy, tři původní PDF a ZIP galerie, obnoví i součty všech sedmi příloh.
3. Po změně textu zkontrolujte výřezy jednotlivých stran v katalogu. Po změně voleb aktualizujte popisy v `VARIANTY`. Generované soubory v adresáři `galerie/` upravujte přes zdrojové skripty.

## Ověření úvodních listů

Pro testování použijte v samostatné rozbalené kopii `Sablona.zip` pouze fiktivní podklady. Publikovaná šablona vždy obsahuje nápovědy.

1. Přeložte projekt bez osobních PDF. Zkontrolujte dva listy s textem „PRACOVNÍ VERZE“ a samostatnou nápovědu k prohlášení FIT.
2. Vložte dvoustránková PDF `zadani.pdf` a `prohlaseni-kos.pdf` s odlišným, vyhledatelným textem na každé straně. Odkomentujte vložení zkušebního `zmena-zadani.pdf`. Po překladu ověřte pořadí všech pěti stran a zmizení obou náhradních listů.
3. Nastavte různé roky vytvoření a obhajoby. Zkontrolujte rok na titulním listu i v tiráži. Vyzkoušejte BP i DP, jednostranné i oboustranné rozvržení. Při volbě `slovak` zkontrolujte české titulní údaje, při `english` anglické. Zkontrolujte oba abstrakty.
4. Vydání sestavte jen z explicitního seznamu v `vydani.py`. Žádné skutečné ani testovací PDF zadání, změn a prohlášení v něm nemá být. V souboru `PREDPISY.md` ověřte data účinnosti, přechodná ustanovení a odkazy na aktuální podklady. Číslované odkazy na vydání zkontrolujte také v `prirucka/predpisy.tex`.

## Před označením verze

1. Zkontrolujte verzi doplňku a fakultní třídy, odkazy na stažení v `prirucka/sazba.tex` a příklady v `START.md`. Ověřte značku vydání v `nastroje/prehled.py` a odkazy u nezměněných podkladů. Upravte přehled změn v `HISTORIE.md`.
2. Spusťte úplnou přípravu vydání včetně obou příkazů pro galerii. Překlad zastaví chyba, varování, chybějící znak nebo přesah sazby. Projděte vzhled dokumentů, obsah a cíle odkazů. Srovnejte odkazy na strany PDF v hlavním README.
3. Ověřte výsledná PDF šablony, ukázkové BP i jednotlivých variant nástrojem [veraPDF](https://verapdf.org/) s profilem PDF/A-3b. Příručka a srovnávací katalog jsou samostatné elektronické dokumenty.
4. Připojte k vydání `build/Sablona.zip`, `build/Atlas.zip`, `build/Atlas-galerie.zip`, čtyři PDF z `pdf/` a `build/SHA256SUMS.txt`. Po stažení uložte soubory vedle sebe. Příkaz `sha256sum -c SHA256SUMS.txt` ověří jejich integritu. V PowerShellu získáte otisk konkrétního souboru příkazem `Get-FileHash -Algorithm SHA256 .\Atlas.zip`.

Při přidání souboru do šablony nebo ukázky upravte seznamy v `vydani.py`. Soubory z jiných projektů se do vydání nepřibírají automaticky.
