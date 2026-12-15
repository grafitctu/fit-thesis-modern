# Sazba bakalářské a diplomové práce na FIT ČVUT

Použijte **XeLaTeX, TeX Live 2026 a Biber**. V Overleafu zvolte v nastavení položku Compiler a vyberte XeLaTeX. Při prvním překladu počkejte na doběhnutí bibliografie a seznamů. Při změnách obsahu a potížích s odkazy pomůže Clear cache and recompile.

## První úpravy

Nejdřív si ověřte, který postup platí pro vaše zadání. [Přehled předpisů a přechodné pravidlo](PREDPISY.md) vysvětluje aktuální postup a uvádí zdroje.

1. V `main.tex` vyhledejte značky DOPLNIT. Vyberte typ práce a jazyk. Vyplňte titulní údaje podle zadání. Do `\rokVytvoreni` před odevzdáním zapište pevný rok vytvoření. V `\ctufityear` lze pro tiráž nastavit jiný rok obhajoby. Doplňte oba abstrakty a klíčová slova.
2. Vedle `main.tex` uložte schválené zadání z ProjectsFIT jako `zadani.pdf`. Porovnejte je s údaji v KOS. Máte-li samostatný změnový list, přidejte `zmena-zadani.pdf` a odkomentujte jeho vložení v `main.tex`. Pro další listy příkaz zopakujte s jiným názvem.
3. Podepsané prohlášení o samostatnosti a použití AI stáhněte z KOS jako `prohlaseni-kos.pdf`. Zvlášť do `declarationpage` vložte [celé schválené prohlášení FIT o zdrojích a licenci](https://courses.fit.cvut.cz/SZZ/prace/licence.html). Doplňte místo a datum. Rozsah použití AI dohodněte s vedoucím a označte každou vygenerovanou část přímo v práci.
4. Nahraďte ukázku v `text/text.tex` a ukázkový zdroj v `text/literatura.bib`. V souboru `text/medium.tex` popište skutečné přílohy. Další kapitolu přidáte před příkaz `\appendix` například pomocí `\include{text/metodika}`.
5. Ověřte úplnost práce včetně závěrečného zhodnocení a seznamu příloh. V PDF vyhledejte `DOPLNIT` a `PRACOVNÍ VERZE`. Nápovědy k oběma PDF zmizí po vložení souborů. Šablona kontroluje pouze jejich přítomnost. Ověřte obsah, čitelnost, citace a odkazy, poté v KOS odevzdejte práci i potřebné přílohy. K obhajobě vezměte obsahově shodný výtisk.

Při přechodu z verze 33.2 nebo starší porovnejte na kopii svůj `main.tex` s novým vzorem. Přidejte `uvod-fit.tex`, upravte rok, zadání a oba bloky prohlášení. Samotná výměna souboru `.sty` tyto úpravy nezavede. Před zveřejněním zdrojů prověřte, co smí být veřejné. Osobní PDF šablona neobsahuje.

## Sazba

Oficiální třída `ctufit-thesis.cls` pochází z [FIT 1.8.1](https://gitlab.fit.cvut.cz/theses-templates/FITthesis-LaTeX/-/tree/9323c94d57f054bd23875d4f825c8573a763eeb1). Její původní dokumentaci, licenci a historii najdete v souborech `fit/README.md`, `fit/LICENSE` a `fit/changelog.md`. Samostatný doplněk `ctufit-thesis-modern.sty` v33.3.1 upravuje vzhled BP a DP. Při aktualizaci třídy vždy kontrolujte i změny hlavního vzoru a log.

- Do KOS připravte jednostranné PDF s volbou `oneside`. Pro vazbu použijte `twoside` a změňte `pdfpagelayout=OneColumn` na `pdfpagelayout=TwoPageRight`.
- Volby `print` a `screen` ovlivňují barvy odkazů. V hlavním souboru je použito `hidelinks`. Pro barevné URL zvolte `screen` a změňte `hidelinks` na `colorlinks=true`.
- Výchozí profil používá `officialcover`, `originalchaptersgray`, `marginwidefigures` a `fontdefault`. Pro kapitoly s vodorovnou linkou nahraďte `originalchaptersgray` dvojicí `linechapters,leftchapters`. Volba `fontlibertinus,fontfira` místo `fontdefault` mění písma. `codebw` místo `codecolor` vypne barevné zvýraznění kódu.
- Příkaz `\ctufitmodernprintlists` za obsahem sází seznamy podle skutečných položek. Seznam vznikne po opakovaném překladu. Nečíslované obrázky bez popisku jej nevytvoří.
- Pro názvy funkcí lze použít `\fitcode{AudioServer.get_time_since_last_mix()}`. Pište syrová podtržítka. Zalomení za podtržítkem, tečkou nebo lomítkem a na rozhraní malého a velkého písmene nepřidá spojovník.
- Pro delší kód použijte `lstlisting` s volbou `language`, popiskem `caption` a identifikátorem `label`. Do tabulek s proměnlivou šířkou textu použijte `tabularx` podle ukázky.

## Místní překlad

`latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex`

Při ručním překladu spusťte XeLaTeX, poté Biber a opakovaně XeLaTeX až do ustálení odkazů a seznamů. Po změně titulních údajů zkontrolujte i metadata PDF.
