# Třetí zvon

Toto je fiktivní, pomocí AI vytvořená bakalářská práce pro výuku sazby. Autor Atlas I. Náznak, přístav a vstupní data jsou vymyšlené. Vedoucí je zástupný údaj. Výpočet je spustitelný. Příklad neobsahuje skutečnou uživatelskou studii ani předepsané formální náležitosti pro odevzdání.

Ve vlastní práci postupujte podle [přehledu požadavků FIT a ČVUT](../PREDPISY.md). Prohlášení z KOS a prohlášení FIT řeší čistý projekt. Tato zkrácená ukázka je záměrně vynechává.

V samostatném ZIPu přeložte `main.tex`, v celém repozitáři `atlas.tex`. Použijte XeLaTeX a Biber. Všechny podklady už jsou součástí balíčku. Python nepotřebujete pro překlad PDF.

## Kde začít

- V hlavním dokumentu najdete dva příkazy `\part`. Římské číslo, název a odkaz v obsahu zajišťuje LaTeX. V souboru `casti.tex` je sazba obou předělů s vlastní kresbou a otázkou. Při přidání třetí části upravte také podmínky pro kresbu a otázku.
- `obrazy.tex` ukazuje dva způsoby sazby na samostatnou stranu. `\fullbleedfigure` vyplní celou stránku včetně okrajů. Připravte proto obrázek v poměru A4. U grafu `\fullpagefigure` zachová proporce a omezí šířku i výšku. Krátký název jde do seznamu obrázků, delší popisek se značkou `\label` přímo k obrázku.
- V souboru `zabery.tex` je 24 návrhů záběrů. Tři sloupce mají pevné šířky a zalamují text. Při úpravě šířky počítejte i s mezerami mezi sloupci.
- `rychlosti.tex` načte 52 řádků z `casy.tex`. Příkaz `\\*` zabrání zlomu mezi trasami pro stejnou rychlost. Obě tabulky mají jednu číslovanou položku v seznamu a opakované záhlaví. V obou případech stojí `longtable` přímo v textu, bez obalu `table`.
- V souboru `navrh.tex` je dvojice záběrů a mapa se směry průchodu. Kresby vznikají v TikZu ve složce `obrazky/`.
- V souboru `metoda.tex` najdete rovnici a dva výpisy přímo ze skriptu. Při úpravě jeho délky zkontrolujte rozsahy řádků.
- V souboru `vysledky.tex` je tabulka a graf citlivosti. Při změně dat je přepočítejte.

## Jak znovu připravit podklady

Příkazy spouštějte z kořene projektu. Běžný překlad používá hotové podklady.

- Příkaz `python ukazka/trasy.py` spuštěný v kořeni projektu přepíše `ukazka/trasy.csv` a vypíše šest trojic (práh v metrech, počet cest A, počet cest B). Skript očekává acyklický graf.
- Příkaz `python ukazka/rychlosti.py` přepočítá z téhož grafu časy pro 13 rychlostí. Přepíše `ukazka/casy.tex`. Změníte-li délky úseků, upravte také popisky a ručně kreslené profily.
- Při změně vektorových ilustrací vstupte do `ukazka/obrazky` a spusťte `xelatex priliv.tex` a `xelatex profily.tex`. Oba zdrojové soubory používají TikZ a třídu `standalone`. Teprve poté přeložte hlavní dokument.

Při návratu k vlastní práci začněte čistým [balíčkem Sablona.zip](https://github.com/grafitctu/fit-thesis-modern/releases/latest/download/Sablona.zip).
