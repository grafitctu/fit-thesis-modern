# Osm podob jedné práce

**[Prolistovat galerii v PDF](../pdf/Galerie.pdf)** · **[Stáhnout projekt s přepínačem pro Overleaf](https://github.com/grafitctu/fit-thesis-modern/releases/download/v33.3.0/Atlas-galerie.zip)** · [Čistá šablona](https://github.com/grafitctu/fit-thesis-modern/releases/download/v33.3.0/Sablona.zip)

Jak vypadá stejná kapitola s jinými nadpisy? Kolik místa získá mapa? Všechny ukázky vycházejí z fiktivní bakalářské práce *Foreshadowing v level designu* od Atlase I. Náznaka. Obrázky níže jsou výřezy ze skutečného překladu.

## Jak vyzkoušet všech osm variant

1. Nahrajte [Atlas-galerie.zip](https://github.com/grafitctu/fit-thesis-modern/releases/download/v33.3.0/Atlas-galerie.zip) do nového projektu v Overleafu. Nastavte XeLaTeX, TeX Live 2026 a hlavní dokument `main.tex`.
2. Na začátku `main.tex` změňte číslo v `\def\varianta{1}`. Například `\def\varianta{7}` zapne poznámky na okraji. Zadejte jedinou číslici od 1 do 8 a spusťte překlad.
3. Pro vlastní práci otevřete [čistou šablonu](https://github.com/grafitctu/fit-thesis-modern/releases/download/v33.3.0/Sablona.zip). Pod vybranou variantou rozbalte nastavení a **nahraďte** jím stávající blok `\usepackage[...]{ctufit-thesis-modern}`. U variant 6 až 8 si přečtěte i kroky pod blokem.

Při výběru pomůže [srovnání po jednotlivých prvcích](#detaily). Při odevzdání dodržte [pokyny k úvodním listům a přílohám](../PREDPISY.md). Pro KOS použijte `oneside`, pro vazbu můžete použít `twoside`. Vlastní dokument přeložte s titulním listem FIT a ověřte zalomení stran.


## Šedé a modré nadpisy

![Vlevo Šedá klasika, vpravo Modrá klasika](nahledy/dvojice-1.png)

### 01 · Šedá klasika

Výchozí sazba. Šedá řada čtverečků vede k číslu kapitoly. Text písmem Latin Modern a obrázky mají na šířku 150 mm.

[Celá ukázková práce v PDF · 25 stran](pdf/01-seda.pdf)

<details>
<summary>Zobrazit a zkopírovat nastavení 01</summary>

```tex
\usepackage[
  print,officialcover,cleantoc,tocsubsection,
  originalchaptersgray,marginwidefigures,airy,
  fontdefault,mutedbullets,codecolor
]{ctufit-thesis-modern}
```

</details>

### 02 · Modrá klasika

Modré nadpisy a původní okraje FIT. Řádek má 130,5 mm. Stručný obsah vynechá pododdíly a výpisy používají odstíny šedi.

[Celá ukázková práce v PDF · 26 stran](pdf/02-modra.pdf)

<details>
<summary>Zobrazit a zkopírovat nastavení 02</summary>

```tex
\usepackage[
  print,officialcover,standardtoc,tocsection,
  originalchaptersblue,marginstandard,compact,
  fontdefault,mutedbullets,codebw
]{ctufit-thesis-modern}
```

</details>

## Linka přes celou šířku

![Vlevo Linka a nadpis vlevo, vpravo Linka a nadpis uprostřed](nahledy/dvojice-2.png)

### 03 · Linka a nadpis vlevo

Pod číslem kapitoly se táhne tenká linka. Nadpis ve Fira Sans začíná vlevo. Odstavce jsou vysázené písmem Libertinus Serif a kód písmem Fira Mono.

[Celá ukázková práce v PDF · 25 stran](pdf/03-vlevo.pdf)

<details>
<summary>Zobrazit a zkopírovat nastavení 03</summary>

```tex
\usepackage[
  print,officialcover,cleantoc,tocsubsection,
  linechapters,leftchapters,marginwidefigures,compact,
  fontlibertinus,fontfira,mutedbullets,codecolor
]{ctufit-thesis-modern}
```

</details>

### 04 · Linka a nadpis uprostřed

Větší odstupy kolem čísla a názvu zpomalí začátek kapitoly. Nadpis i text používají patkové písmo Libertinus Serif.

[Celá ukázková práce v PDF · 26 stran](pdf/04-stred.pdf)

<details>
<summary>Zobrazit a zkopírovat nastavení 04</summary>

```tex
\usepackage[
  print,officialcover,cleantoc,tocsection,
  linechapters,centerchapters,marginwidefigures,airy,
  fontlibertinus,mutedbullets,codebw
]{ctufit-thesis-modern}
```

</details>

## Číslo kapitoly se čtvercem

![Vlevo Čtverec a krátká linka, vpravo Široká sazba pro obrazovku](nahledy/dvojice-3.png)

### 05 · Čtverec a krátká linka

Výrazný čtverec sousedí s číslem kapitoly. Pod vystředěným nadpisem je krátká linka. Fira Sans doplňuje základní patkové písmo Latin Modern.

[Celá ukázková práce v PDF · 25 stran](pdf/05-ctverec.pdf)

<details>
<summary>Zobrazit a zkopírovat nastavení 05</summary>

```tex
\usepackage[
  print,officialcover,cleantoc,tocsubsection,
  modernchapters,centerchapters,chapterrule,
  marginwidefigures,compact,fontfira,mutedbullets,codecolor
]{ctufit-thesis-modern}
```

</details>

### 06 · Široká sazba pro obrazovku

Alternativní titulní list, nadpisy vpravo a 156 mm pro obrázky. Webové adresy v bibliografii jsou modré. Pro vlastní odevzdání ponechte oficiální titulní list.

[Celá ukázková práce v PDF · 25 stran](pdf/06-obrazovka.pdf)

<details>
<summary>Zobrazit a zkopírovat nastavení 06</summary>

```tex
\usepackage[
  screen,moderncover,cleantoc,tocsubsection,
  modernchapters,rightchapters,nochapterrule,
  margintight,airy,fontlibertinus,fontfira,mutedbullets,codecolor
]{ctufit-thesis-modern}
```

V existujícím příkazu `\hypersetup` nahraďte `hidelinks` za `colorlinks=true`. Při odevzdání změňte `moderncover` na `officialcover`.

```tex
\hypersetup{pdfpagelayout=OneColumn,colorlinks=true}
```

</details>

## Vnější okraj a knižní vazba

![Vlevo Poznámky na okraji, vpravo Oboustranná sazba](nahledy/dvojice-4.png)

### 07 · Poznámky na okraji

Vpravo je 31 mm pro poznámky. Porovnejte první kapitolu s variantou 3. Text i obrázky se zúží na 133 mm a do okraje přibude krátká vysvětlivka.

[Celá ukázková práce v PDF · 25 stran](pdf/07-poznamky.pdf)

<details>
<summary>Zobrazit a zkopírovat nastavení 07</summary>

```tex
\usepackage[
  print,officialcover,cleantoc,tocsubsection,
  linechapters,leftchapters,marginnotes,sidenotes,compact,
  fontlibertinus,fontfira,mutedbullets,codecolor
]{ctufit-thesis-modern}
```

Do odstavce přidejte vysvětlivku za větu, ke které patří. Pro nečíslovanou poznámku slouží `\marginnoteplain{...}`.

```tex
\sidenote{Příliv hráč uvidí až u vrat. Čára na madle naznačuje, kam voda vystoupí.}
```

</details>

### 08 · Oboustranná sazba

Vnitřní okraj je 36 mm, vnější 24 mm. V záhlaví se střídají čísla stran vlevo a vpravo. Před kapitolou se může objevit prázdná sudá strana.

[Celá ukázková práce v PDF · 34 stran](pdf/08-vazba.pdf)

<details>
<summary>Zobrazit a zkopírovat nastavení 08</summary>

```tex
\usepackage[
  print,officialcover,cleantoc,tocsubsection,
  originalchaptersgray,marginwidefigures,airy,
  fontdefault,mutedbullets,codebw
]{ctufit-thesis-modern}
```

Změňte také dvě existující nastavení. V příkazu `\documentclass` zachovejte jazyk a typ své práce. Při čtení v režimu dvou stran zobrazte první stranu samostatně vpravo.

```tex
\documentclass[czech,bachelor,twoside]{ctufit-thesis}
\hypersetup{pdfpagelayout=TwoPageRight,hidelinks}
```

</details>

## Detaily

Rozbalte dvojici, kterou chcete porovnat. V [PDF s aktivními odkazy](../pdf/Galerie.pdf) jsou tyto detaily na stranách 6 až 14.

Prohlédněte si také zdroje pro [předěly částí](../ukazka/casti.tex), [obě celostránkové ilustrace](../ukazka/obrazy.tex), [tabulku s popisy](../ukazka/zabery.tex) a [tabulku se skupinami čtyř tras](../ukazka/rychlosti.tex).

<details>
<summary>Titulní list</summary>

![Oficiální a alternativní titulní list](nahledy/titul.png)

</details>

<details>
<summary>Hloubka obsahu</summary>

![Pododdíly 2.3.1 a 2.3.2 v podrobném a stručném obsahu](nahledy/obsah.png)

</details>

<details>
<summary>Šířka ilustrací</summary>

![Stejná mapa při šířce sazby 130,5 a 156 mm](nahledy/mapa.png)

</details>

<details>
<summary>Písmo a barvy kódu</summary>

![Python ve Fira Mono a Libertinus Mono](nahledy/kod.png)

</details>

<details>
<summary>Poznámky na okraji</summary>

![První kapitola s vysvětlivkou a bez ní](nahledy/poznamky.png)

</details>

<details>
<summary>Oboustranná sazba</summary>

![Vnitřní a vnější okraj otevřené knihy](nahledy/vazba.png)

</details>

<details>
<summary>Předěly částí</summary>

![Zvon a graf tras na úvodních listech dvou částí práce](nahledy/casti.png)

</details>

<details>
<summary>Celostránkové obrázky</summary>

![Příliv až k okrajům a diagram se zachovaným poměrem stran](nahledy/listy.png)

</details>

<details>
<summary>Vícestránkové tabulky</summary>

![Konec první a začátek druhé strany tabulek B.1 a C.1](nahledy/tabulky.png)

</details>

## Co při porovnání sledovat

- `compact` a `airy` mění rozložení začátku kapitoly ve variantách s linkou nebo čtvercem. Pro malé šedé a modré čtverečky platí původní rozvržení kapitol.
- `codebw` se týká výpisů. Ilustrace si ponechají své barvy.
- `tocsection` skryje pododdíly v obsahu. Číslování a text kapitol zůstávají zachované.
- Varianta 7 přidává jednu poznámku k větě o solné čáře. Varianta 8 vkládá prázdné sudé strany tam, kde je potřeba začít další kapitolu vpravo.
- Ukázka používá místo dvou pevných zlomů podmíněné zalomení, aby se odstavce a obrázky přizpůsobily šířce stránky. Počet stran se podle zvolené sazby liší.

[Zpět k šabloně](../README.md) · [Český návod](../pdf/Navod.pdf) · [Jak galerii znovu sestavit](../nastroje/README.md)
