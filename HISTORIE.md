# Verze šablony

Číslo vydání GRAFIT je nezávislé na verzi fakultní třídy. Gitové značky v30 a v32 zachycují původní soubory stylů z vývojových projektů. Datum importu do Gitu se liší od data v hlavičce původního souboru.

## [v33.3.1](https://github.com/grafitctu/fit-thesis-modern/releases/tag/v33.3.1) · 15. 12. 2026

Označení „Obrázek“ a jeho číslo se sázejí černě i v barevném okolí. Stejnou barvu používá ukázka v návodu a galerie. Pro tuto úpravu ve stávajícím projektu s verzí 33.3.0 stačí aktualizovat `ctufit-thesis-modern.sty`.

## [v33.3.0](https://github.com/grafitctu/fit-thesis-modern/releases/tag/v33.3.0) · 15. 12. 2026

[Kontrola podle předpisů FIT a ČVUT](PREDPISY.md) rozlišuje požadavky na obsah, doporučení k sazbě a postup u starších zadání. Čistý projekt vkládá celé zadání i podepsané prohlášení z KOS. Prohlášení FIT o použitých zdrojích a licenci se doplňuje samostatně. Na chybějící PDF upozorňují náhradní stránky. Přibyl příklad závěrečného zhodnocení.

Rok vytvoření lze nastavit nezávisle na roce obhajoby. Slovenská práce dostává české titulní údaje. Fakultní třída 1.8.1 i doplněk v33.0 zůstávají beze změny. Pro aktualizaci staršího projektu postupujte podle [START.md](START.md).

Návod, Atlasova ukázka i galerie zdůrazňují rozdíl mezi výukovým příkladem a odevzdávanou prací. Nefunkční webový odkaz na kapitolu Henryho Jenkinse nahrazuje bibliografický záznam knižního vydání podle [MIT OpenCourseWare](https://ocw.mit.edu/courses/cms-300-introduction-to-videogame-studies-fall-2011/pages/readings/).

## [v33.2.0](https://github.com/grafitctu/fit-thesis-modern/releases/tag/v33.2.0) · 15. 12. 2026

[Atlasova práce](pdf/Atlas.pdf) má dvě ilustrované části. Příliv zaplní celou stránku A4, graf čtyř cest zachovává poměr stran i místo pro popisek. Zdrojové kresby v TikZu i hotová PDF jsou v obou projektech pro Overleaf.

Přílohy B a C ukazují, jak se sází 24 popisů záběrů a 52 řádků s časy průchodu. Tabulky opakují záhlaví. Čtyři trasy pro stejnou rychlost zůstávají na jedné straně. Při přípravě vydání se časy znovu přepočítají z grafu přístavu.

Aktualizováno je všech osm variant, [galerie](pdf/Galerie.pdf) i [návod](pdf/Navod.pdf). Čistá šablona, doplněk v33.0 a třída FIT 1.8.1 zůstávají stejné.

## [v33.1.0](https://github.com/grafitctu/fit-thesis-modern/releases/tag/v33.1.0) · 15. 12. 2026

[Galerie sazby](galerie/README.md) ukazuje osm zpracování stejné práce. U každé varianty je k dispozici celé PDF a nastavení doplňku. [Katalog s aktivními odkazy](pdf/Galerie.pdf) navíc porovnává titulní listy, hloubku obsahu, velikost ilustrací, výpisy kódu, poznámky a knižní vazbu.

V novém [projektu pro Overleaf](https://github.com/grafitctu/fit-thesis-modern/releases/download/v33.1.0/Atlas-galerie.zip) se vzhled přepíná jedinou číslicí. Toto vydání rozšiřuje výukové podklady. Doplněk v33.0, třída FIT 1.8.1, čistá šablona i původní ukázka zůstávají stejné.

## [v33.0.0](https://github.com/grafitctu/fit-thesis-modern/releases/tag/v33.0.0) · 15. 12. 2026

První kompletní vydání v tomto repozitáři. Styl má interní verzi v33.0. Základem je [FIT 1.8.1 z 27. 10. 2026](https://gitlab.fit.cvut.cz/theses-templates/FITthesis-LaTeX/-/tree/9323c94d57f054bd23875d4f825c8573a763eeb1). Původní soubor třídy, fakultní příklad zadání a loga doplňují [dokumentace a licence FIT](fit/).

- Základní profil používá oficiální titulní stranu, šedé nadpisy kapitol, černé odkazy a šířku sazby 150 mm při jednostranném tisku na A4.
- Příkaz `\ctufitmodernprintlists` vytváří seznamy podle skutečných položek, včetně kapitol načtených přes `\include`.
- Kód podporuje českou a slovenskou diakritiku. Příkaz `\fitcode` dovoluje zalomit dlouhý identifikátor. Nastavení mikrotypografie respektuje možnosti XeLaTeXu.
- U oboustranného tisku odpovídají začátky kapitol lichým fyzickým stranám. V běžném textu se poznámky na stejném okraji řadí pod sebe. Uvnitř uzavřených rámečků mají pevnou polohu.
- Součástí vydání jsou dva projekty pro Overleaf, návod v PDF, fiktivní ukázka s vektorovými kresbami a přepočitatelná data.

**Přechod ze starší verze.** Začněte kopií práce. Zachovejte její texty, obrázky, bibliografii a zadání. Porovnejte hlavičku s aktuálním `main.tex`. Nahraďte odkaz na starý doplněk novým názvem `ctufit-thesis-modern`. Při změně fakultní třídy zkontrolujte také její ukázkový hlavní soubor, loga a úvodní strany. Ověřte překlad a stránkování.

## [v32.0.0](https://github.com/grafitctu/fit-thesis-modern/tree/v32.0.0) · archiv

Styl z vývojové sady pro kontrolu sazby. Původní soubor `ctufit-thesis-modern-clean-v32.sty` je zachovaný pro srovnání. S aktuálním prostředím XeLaTeXu může původní nastavení expanze písma vyvolat chybu.

## [v30.0.0](https://github.com/grafitctu/fit-thesis-modern/tree/v30.0.0) · archiv

Starší doplněk z ukázkového projektu s barevnými profily a dlouhým kódem. Je uložen pod názvem `ctufit-thesis-modern-clean-v30.sty` podle své hlavičky. Obě archivní značky obsahují pouze doplněk a popis jeho původu.
