# Sazba bakalářské a diplomové práce na FIT ČVUT

Použijte **XeLaTeX, TeX Live 2026 a Biber**. V Overleafu zvolte v nastavení položku Compiler a vyberte XeLaTeX. Při prvním překladu počkejte na doběhnutí bibliografie a seznamů. Při změnách obsahu a potížích s odkazy pomůže Clear cache and recompile.

## První úpravy

1. V souboru `main.tex` vyhledejte značky DOPLNIT. Zvolte typ práce, jazyk a rok obhajoby, vyplňte jméno, pracoviště, vedoucího, abstrakty a klíčová slova.
2. Vložte PDF zadání z ProjectsFIT. Nahraďte soubor `example-assignment-include.pdf` nebo upravte cestu v příkazu `\ctufitincludeassignment`.
3. Doplňte odpovídající [fakultní prohlášení](https://courses.fit.cvut.cz/SZZ/prace/licence.html). Zvolte právě jednu platnou variantu prohlášení o AI a odstraňte obě kurzívní nápovědy. Šablona žádnou volbu nepředjímá.
4. Nahraďte ukázku v `text/text.tex` a ukázkový zdroj v `text/literatura.bib`. V souboru `text/medium.tex` popište skutečné přílohy. Další kapitolu přidáte před příkaz `\appendix` například pomocí `\include{text/metodika}`.
5. Před odevzdáním projděte [pokyny na Courses](https://courses.fit.cvut.cz/SZZ/prace/index.html) a zkontrolujte výstup včetně zadání, obsahu, PDF/A, citací a všech odkazů.

## Sazba

Oficiální třída `ctufit-thesis.cls` pochází z [FIT 1.8.1](https://gitlab.fit.cvut.cz/theses-templates/FITthesis-LaTeX/-/tree/9323c94d57f054bd23875d4f825c8573a763eeb1). Její původní dokumentaci, licenci a historii najdete v souborech `fit/README.md`, `fit/LICENSE` a `fit/changelog.md`. Samostatný doplněk `ctufit-thesis-modern.sty` v33.0 upravuje vzhled BP a DP. Při aktualizaci třídy vždy kontrolujte i změny hlavního vzoru a log.

- Volba `oneside` připraví jednostranné PDF. Pro vazbu použijte `twoside` a změňte `pdfpagelayout=OneColumn` na `pdfpagelayout=TwoPageRight`.
- Volby `print` a `screen` ovlivňují barvy odkazů. V hlavním souboru je použito `hidelinks`. Pro barevné URL zvolte `screen` a změňte `hidelinks` na `colorlinks=true`.
- Výchozí profil používá `officialcover`, `originalchaptersgray`, `marginwidefigures` a `fontdefault`. Pro kapitoly s vodorovnou linkou nahraďte `originalchaptersgray` dvojicí `linechapters,leftchapters`. Volba `fontlibertinus,fontfira` místo `fontdefault` mění písma. `codebw` místo `codecolor` vypne barevné zvýraznění kódu.
- Příkaz `\ctufitmodernprintlists` za obsahem sází seznamy podle skutečných položek. Seznam vznikne po opakovaném překladu. Nečíslované obrázky bez popisku jej nevytvoří.
- Pro názvy funkcí lze použít `\fitcode{AudioServer.get_time_since_last_mix()}`. Pište syrová podtržítka. Zalomení za podtržítkem, tečkou nebo lomítkem a na rozhraní malého a velkého písmene nepřidá spojovník.
- Pro delší kód použijte `lstlisting` s volbou `language`, popiskem `caption` a identifikátorem `label`. Do tabulek s proměnlivou šířkou textu použijte `tabularx` podle ukázky.

## Místní překlad

`latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex`

Při ručním překladu spusťte XeLaTeX, poté Biber a opakovaně XeLaTeX až do ustálení odkazů a seznamů. Po změně titulních údajů zkontrolujte i metadata PDF.
