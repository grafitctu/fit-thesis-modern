# Příprava vydání

Spouštějte v čisté pracovní kopii z kořene repozitáře. Skript používá standardní knihovnu Pythonu 3. Pro úplný překlad se předpokládá TeX Live 2026 s XeLaTeXem, Biberem, latexmk, TikZem, písmy Fira a TeX Gyre a balíčky požadovanými fakultní třídou a doplňkem.

| Příkaz | Výstup |
| --- | --- |
| `python nastroje/vydani.py --jen zip` | Sestaví dva ZIPy z explicitních seznamů souborů a přepočítá ukázková data v dočasné složce. |
| `python nastroje/vydani.py --jen projekty` | Navíc přeloží rozbalené ZIPy v samostatných dočasných složkách a zapíše obě PDF. |
| `python nastroje/vydani.py` | K oběma projektům přidá PDF příručky a součty všech pěti souborů. |

Balíčky a protokoly se zapisují do `build/`, výstupní PDF do `pdf/`. Skript při dalším spuštění tyto výstupy přepíše. Uvnitř každého ZIPu se hlavní dokument jmenuje `main.tex`. Překlad nespouští příkazy z dokumentu pomocí shell escape.

## Před označením verze

1. Zkontrolujte verzi doplňku a fakultní třídy, odkazy na stažení v `prirucka/sazba.tex` a příklady v `START.md`. Upravte přehled změn v `HISTORIE.md`.
2. Spusťte úplnou přípravu vydání. Překlad zastaví chyba, varování, chybějící znak nebo přesah sazby. Projděte vzhled dokumentů, obsah a cíle odkazů. Srovnejte odkazy na strany PDF v hlavním README.
3. Ověřte výsledná PDF šablony a ukázkové BP nástrojem [veraPDF](https://verapdf.org/) s profilem PDF/A-3b. Příručka je samostatný elektronický dokument.
4. Připojte k vydání `build/Sablona.zip`, `build/Atlas.zip`, tři PDF z `pdf/` a `build/SHA256SUMS.txt`. Po stažení uložte soubory vedle sebe. Příkaz `sha256sum -c SHA256SUMS.txt` ověří jejich integritu. V PowerShellu získáte otisk konkrétního souboru příkazem `Get-FileHash -Algorithm SHA256 .\Atlas.zip`.

Při přidání souboru do šablony nebo ukázky upravte seznamy v `vydani.py`. Soubory z jiných projektů se do vydání nepřibírají automaticky.
