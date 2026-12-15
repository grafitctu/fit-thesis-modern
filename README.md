# LaTeX pro bakalářské a diplomové práce na FIT ČVUT

**[Stáhnout čistou šablonu pro Overleaf](https://github.com/grafitctu/fit-thesis-modern/releases/latest/download/Sablona.zip)** · **[Český návod v PDF](pdf/Navod.pdf)** · **[Galerie osmi variant](galerie/README.md)** · **[Požadavky FIT a ČVUT](PREDPISY.md)** · **[Všechna vydání](https://github.com/grafitctu/fit-thesis-modern/releases)**

Výukový doplněk GRAFIT v33 upravuje nadpisy, obsah, sazbu kódu a práci s obrázky. Vzhled je soustředěný v [jednom doplňku](ctufit-thesis-modern.sty). Oficiální [třída FIT 1.8.1](https://gitlab.fit.cvut.cz/theses-templates/FITthesis-LaTeX/-/tree/9323c94d57f054bd23875d4f825c8573a763eeb1) zůstává beze změny.

| Co potřebuji | Prohlédnout | Stáhnout |
| --- | --- | --- |
| Začít vlastní BP nebo DP | [Vzor sazby](pdf/Sablona.pdf) · [První úpravy](START.md) | [Sablona.zip](https://github.com/grafitctu/fit-thesis-modern/releases/latest/download/Sablona.zip) |
| Najít příkaz nebo opravit chybu | [Praktický návod](pdf/Navod.pdf) | [Navod.pdf](https://github.com/grafitctu/fit-thesis-modern/releases/latest/download/Navod.pdf) |
| Prozkoumat celou ukázkovou práci | [Foreshadowing v level designu](pdf/Atlas.pdf) | [Atlas.zip](https://github.com/grafitctu/fit-thesis-modern/releases/latest/download/Atlas.zip) |

## [Galerie sazby na Atlasově práci](galerie/README.md)

[![Osm variant stejné kapitoly od šedých nadpisů přes číslování se čtvercem po okrajové poznámky a oboustranný tisk](galerie/nahledy/prehled.png)](galerie/README.md)

**[Porovnat ukázky a zkopírovat nastavení](galerie/README.md)** · **[Galerie v PDF](pdf/Galerie.pdf)** · **[Vyzkoušet všech osm variant v Overleafu](https://github.com/grafitctu/fit-thesis-modern/releases/latest/download/Atlas-galerie.zip)**

V galerijním ZIPu změňte v souboru `main.tex` číslo v `\def\varianta{1}` na číslici od 1 do 8. Třeba **3** zarovná nadpisy vlevo a **7** uvolní místo pro poznámky na okraji. V galerii najdete kompletní PDF každé varianty i postup pro přenesení vzhledu do vlastní práce.

## Které dokumenty nahrát

Vedle `main.tex` uložte **`zadani.pdf`** z ProjectsFIT a **`prohlaseni-kos.pdf`** podepsané v KOS. Projekt vloží všechny jejich stránky. Pro případný změnový list je připravený samostatný příkaz. Do `declarationpage` doplňte také [schválené prohlášení FIT o použitých zdrojích a licenci](https://courses.fit.cvut.cz/SZZ/prace/licence.html).

**[Požadavky FIT a ČVUT, včetně starších zadání](PREDPISY.md)** · **[Postup při aktualizaci](START.md)**

## První překlad

1. V Overleafu zvolte **New Project → Upload Project** a nahrajte **Sablona.zip**. Archiv je připravený přímo k importu. GitHub nabízí také archiv celého repozitáře, který navíc obsahuje příručku a vývojové soubory.
2. Vyberte hlavní soubor `main.tex`, překladač **XeLaTeX** a **TeX Live 2026**. Spusťte překlad. Bibliografii zpracovává Biber.
3. Projděte značky `DOPLNIT` a [návod k první úpravě](START.md). Pro diplomovou práci přepněte `bachelor` na `master`. Zadejte rok vytvoření, ověřte vložené listy a odstraňte nápovědy. Vygenerované části označte přímo v práci.
4. Zdrojové soubory vlastní práce ukládejte do svého projektu. Před odevzdáním si projděte [pokyny FIT](https://courses.fit.cvut.cz/SZZ/prace/index.html) a [požadavky na prohlášení](https://courses.fit.cvut.cz/SZZ/prace/licence.html).

## Atlas I. Náznak · Foreshadowing v level designu

[![Přístav Třetí zvon s měřidlem přílivu, zvonicí a vraty](prirucka/pristav.png)](pdf/Atlas.pdf)

Při třetím úderu zvonu zaplaví voda nádvoří. Může každá cesta k vratům nabídnout hráči stopu aspoň šestnáct metrů předem? Fiktivní bakalářská práce porovnává dvě rozmístění stop na čtyřech trasách. Práci dělí dvě ilustrované části. Přístav zabírá celý list A4, graf tras zachovává okraje. V přílohách jsou dvě tabulky přes více stran.

[![Celostránkový výjev přílivu a srovnání čtyř tras přístavem](galerie/nahledy/listy.png)](pdf/Atlas.pdf)

Čísla v posledním sloupci odpovídají pořadí stránek ve [výchozím PDF](pdf/Atlas.pdf) včetně titulního listu. Při změně sazby se mohou posunout.

| Příklad | Zdroj v LaTeXu | Strana PDF |
| --- | --- | ---: |
| Předěly obou částí pomocí `\part` | [Vložení částí](atlas.tex) a [sazba s kresbami](ukazka/casti.tex) | 8 a 13 |
| Dva záběry vedle sebe | [Podobrázky](ukazka/navrh.tex) a [kresba hladiny](ukazka/obrazky/hladina.tex) | 10 |
| Orientovaný graf | [Mapa v TikZu](ukazka/obrazky/mapa.tex) | 11 |
| Přístav až k okraji A4 | [`\fullbleedfigure`](ukazka/obrazy.tex) a [kresba přílivu](ukazka/obrazky/priliv.tex) | 12 |
| Rovnice a načtení výpisu z Pythonu | [Metoda](ukazka/metoda.tex) | 14–15 |
| Tabulka a graf výsledků | [Výsledky](ukazka/vysledky.tex) a [sloupcový graf](ukazka/obrazky/citlivost.tex) | 16–17 |
| Celostránkový graf s mezí šířky i výšky | [`\fullpagefigure`](ukazka/obrazy.tex) a [profily tras](ukazka/obrazky/profily.tex) | 18 |
| Citace a příloha | [Bibliografie](ukazka/zdroje.bib) a [načtení CSV](ukazka/priloha.tex) | 20–21 |
| Vícestránková tabulka s dlouhými popisy | [24 kontrolních záběrů](ukazka/zabery.tex) | 22–23 |
| Vícestránková tabulka se skupinami řádků | [52 časů průchodu](ukazka/rychlosti.tex) a [jejich výpočet](ukazka/rychlosti.py) | 24–25 |

Na stranách 10 a 11 [návodu](pdf/Navod.pdf) najdete krátké příklady. [Galerie](galerie/README.md#detaily) ukazuje podobu předělů, obou ilustrací a zalomení tabulek.

Atlas je smyšlený autor. Text a ilustrace vznikly pro výuku pomocí AI. Vstupy jsou modelové, výsledky lze [přepočítat](ukazka/README.md) a žádné testování s lidmi neproběhlo. Tato zkrácená ukázka ilustruje sazbu. Pro vlastní práci použijte čistou šablonu a doplňte všechny povinné části.

## Vlastní překlad a verze

V úplné instalaci TeX Live spusťte z kořene repozitáře vybraný příkaz. Pro samotný překlad stačí LaTeX, Biber a přiložené podklady.

```sh
latexmk -xelatex -halt-on-error main.tex
latexmk -xelatex -halt-on-error atlas.tex
latexmk -xelatex -halt-on-error navod.tex
```

Pro přípravu obou samostatných ZIPů a kontrolu modelových dat slouží `python nastroje/vydani.py --jen zip`. Úplný postup popisuje [příprava vydání](nastroje/README.md).

- [Historie doplňku a archivní značky](HISTORIE.md)
- [Fakultní dokumentace](fit/README.md), [změny třídy](fit/changelog.md) a [původní licence LPPL](fit/LICENSE)
- [Nahlásit problém s doplňkem](https://github.com/grafitctu/fit-thesis-modern/issues) · Do veřejného hlášení vložte malý anonymní příklad a část protokolu.
