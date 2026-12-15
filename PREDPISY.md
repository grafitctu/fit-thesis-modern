# Co zkontrolovat před odevzdáním BP nebo DP na FIT ČVUT

**Stav k 15. 12. 2026.** Tento přehled připravil GRAFIT pro práci se šablonou. Jde o výukovou pomůcku. Rozhodující je znění předpisů pro konkrétní práci. Před odevzdáním otevřete [aktuální předpisy FIT](https://fit.cvut.cz/cs/studium/informacni-servis/studijni-oddeleni/predpisy), [legislativu ČVUT](https://www.cvut.cz/legislativa-tykajici-se-studia) a [postup FIT na Courses](https://courses.fit.cvut.cz/SZZ/prace/index.html).

## Který postup platí pro mou práci

Pro BP a DP vycházíme ze [směrnice děkana FIT_SD_2025_03_V02](https://fit.cvut.cz/studenti/bakalar-magistr/predpisy/zaverecne-prace-a-zkousky-2025-03-v02.pdf) účinné od 19. 12. 2025 a z [metodického pokynu ČVUT č. 6/2023, verze 05](https://www.cvut.cz/sites/default/files/content/d1dc93cd-5894-4521-b799-c7e715d3c59e/cs/20251031-cvutmp202306v05.pdf) účinného od 1. 12. 2025. Směrnice FIT v čl. 1.1 upravuje přednost fakultního postupu při odlišnostech.

Podle [čl. 13.1 pokynu ČVUT](https://www.cvut.cz/sites/default/files/content/d1dc93cd-5894-4521-b799-c7e715d3c59e/cs/20251031-cvutmp202306v05.pdf#page=12) se tento postup vztahuje na práce zadané po začátku jeho účinnosti a obhajované od letního semestru 2025/2026. **U staršího zadání** ověřte konkrétní postup u referentky nebo referenta pro SZZ. Samotný rok obhajoby o režimu nerozhoduje.

## Úvodní listy

| Co do práce patří | Co udělat v čistém projektu |
| --- | --- |
| Titulní list | Podle schváleného zadání vyplňte název v jazyce práce, případný podnázev, jméno a příjmení autora i vedoucího, druh práce, celý název katedry, program a specializaci. Ověřte úplný název školy a fakulty, logo ČVUT a rok vytvoření. V `main.tex` před odevzdáním nastavte `\rokVytvoreni` na konkrétní rok. `\ctufityear` používá tiráž a lze jej kvůli roku obhajoby zadat zvlášť. |
| Zadání | FIT na Courses požaduje stažení schváleného PDF z ProjectsFIT. Čl. 11.2 písm. b) pokynu ČVUT uvádí KOS. Ověřte shodu s evidencí v KOS. Při rozdílu řešte verzi s FIT. Vložte celé PDF jako `zadani.pdf`. Případné změnové listy přiložte také. |
| Prohlášení z KOS | V KOS vyplňte a podepište prohlášení o samostatnosti a použití AI. Stáhněte jej a jeho prostou elektronickou kopii zahrňte do práce. Soubor pojmenujte `prohlaseni-kos.pdf`. Samotná věta vysázená makrem o AI dokument z KOS nenahrazuje. Elektronický originál se eviduje v systému. |
| Prohlášení FIT | Z [variant FIT](https://courses.fit.cvut.cz/SZZ/prace/licence.html) vyberte celé odpovídající znění o zdrojích a dalším užití díla. V prostředí `declarationpage` nahraďte kurzívní nápovědu. Vyplňte místo a datum. Volba licence závisí na skutečném režimu práce. |
| Abstrakty a klíčová slova | U programu akreditovaného v češtině vložte českou a anglickou verzi. Pro každý abstrakt platí **150–4 000 znaků**, pro česká klíčová slova dohromady **20–1 000**, pro anglická **30–1 000**. Počítejte výsledný text bez příkazů LaTeXu. Do KOS přeneste stejné údaje. |

U práce psané česky nebo slovensky použijte české prohlášení z KOS a české titulní údaje. V ostatních jazycích použijte anglickou verzi. Samotný název zůstává vždy v jazyce práce. U jinak akreditovaného programu nebo dalšího jazyka zkontrolujte kombinaci abstraktů podle čl. 11.2 písm. d). Jazyk práce musí odpovídat schválenému zadání.

Podklady najdete v [čl. 16 odst. 4 studijního a zkušebního řádu ČVUT](https://www.cvut.cz/sites/default/files/content/74c76d2e-7f4d-4cb1-ac28-b0765c7f88f2/cs/20260915-studijni-a-zkusebni-rad-pro-studenta-xiii-uplne-zneni-ucinnost-od-14092026.pdf#page=15), [čl. 5.3–5.4](https://www.cvut.cz/sites/default/files/content/d1dc93cd-5894-4521-b799-c7e715d3c59e/cs/20251031-cvutmp202306v05.pdf#page=8) a [čl. 11 pokynu ČVUT](https://www.cvut.cz/sites/default/files/content/d1dc93cd-5894-4521-b799-c7e715d3c59e/cs/20251031-cvutmp202306v05.pdf#page=12) a [čl. 3 směrnice FIT](https://fit.cvut.cz/studenti/bakalar-magistr/predpisy/zaverecne-prace-a-zkousky-2025-03-v02.pdf#page=6).

## Text, obrázky, kód a přílohy

- Popište řešení úkolu, zpravidla včetně rešerše. V závěru zhodnoťte výsledky vůči cílům zadání. Zkontrolujte odkazy, seznam použité literatury a obsah včetně všech příloh. Uveďte seznamy obrázků, tabulek a použitých symbolů podle obsahu práce.
- U převzatých myšlenek, překladu, dat i obrázků odkazujte na původní zdroj. U převzatého grafu nebo tabulky určete i přesné místo v něm. V celé práci dodržte jednotný styl. [Pokyn č. 2/2024, čl. 5](https://www.cvut.cz/sites/default/files/content/d1dc93cd-5894-4521-b799-c7e715d3c59e/cs/20240221-metodicky-pokyn-c-22024.pdf#page=6) doporučuje ČSN ISO 690, pokud vedoucí neurčí jinak.
- Rozsah použití AI domluvte s vedoucím. **Každou část vygenerovanou AI označte tam, kde se používá**, včetně grafiky nebo kódu. Zaznamenejte nástroj a účel. Ověřte fakta i citované zdroje, teze a výsledky zpracujte sami. Pravidla rozlišují běžnou gramatickou kontrolu a generování obsahu. Podrobnosti uvádí [čl. 5.11–5.12 pokynu ČVUT](https://www.cvut.cz/sites/default/files/content/d1dc93cd-5894-4521-b799-c7e715d3c59e/cs/20251031-cvutmp202306v05.pdf#page=9) a [pokyn č. 5/2023, čl. 4](https://www.cvut.cz/sites/default/files/content/d1dc93cd-5894-4521-b799-c7e715d3c59e/cs/20240130-metodicky-pokyn-c-52023.pdf#page=5).
- Do KOS nahrajte rovněž přílohy potřebné k posouzení výsledku včetně zdrojových kódů, dokumentace a návodu, pokud jsou součástí řešení. Zkontrolujte, že seznam odpovídá odevzdaným souborům. U softwaru se seznamte také s [doporučeními k licencím příloh](https://courses.fit.cvut.cz/SZZ/prace/licence.html). Podle [čl. 4.6 směrnice FIT](https://fit.cvut.cz/studenti/bakalar-magistr/predpisy/zaverecne-prace-a-zkousky-2025-03-v02.pdf#page=7) je neodevzdání všech požadovaných příloh důvodem k hodnocení F.

## Export a obhajoba

- Do KOS odevzdejte strojově čitelné PDF. Ve finálním exportu vyhledejte a zkopírujte českou větu, zkontrolujte vložené listy a čitelnost popisků. Celé textové stránky nepřevádějte na obrázky ani křivky. Profil PDF/A-3b ověřujeme navíc. Po vložení vlastních PDF se výsledek může změnit.
- [Čl. 2.4 pokynu ČVUT](https://www.cvut.cz/sites/default/files/content/d1dc93cd-5894-4521-b799-c7e715d3c59e/cs/20251031-cvutmp202306v05.pdf#page=6) stanoví dohromady nejvýše **50 souborů a 1 GB včetně samotné práce**. Při překročení limitu nebo technické překážce požádejte před termínem referenta SZZ o odkaz na určené úložiště podle [čl. 4.5 směrnice FIT](https://fit.cvut.cz/studenti/bakalar-magistr/predpisy/zaverecne-prace-a-zkousky-2025-03-v02.pdf#page=7).
- [Courses FIT](https://courses.fit.cvut.cz/SZZ/prace/index.html) pro KOS uvádí `oneside`. Pro oboustrannou vazbu lze použít `twoside`. Volba `print` v doplňku upravuje vzhled odkazů, jednostrannost určuje třída. K obhajobě vezměte **jeden obsahově shodný pracovní výtisk textové části** v libovolné vazbě dle [čl. 4.8 směrnice FIT](https://fit.cvut.cz/studenti/bakalar-magistr/predpisy/zaverecne-prace-a-zkousky-2025-03-v02.pdf#page=8).

## Co si lze přizpůsobit

[Čl. 3.3–3.5 směrnice FIT](https://fit.cvut.cz/studenti/bakalar-magistr/predpisy/zaverecne-prace-a-zkousky-2025-03-v02.pdf#page=7) doporučuje aktuální fakultní šablonu a 30–100 stran obsahového textu u BP, 50–150 u DP. Automatické rejstříky a přílohy se do rozsahu nepočítají. [Čl. 11.1 pokynu ČVUT](https://www.cvut.cz/sites/default/files/content/d1dc93cd-5894-4521-b799-c7e715d3c59e/cs/20251031-cvutmp202306v05.pdf#page=11) doporučuje titulní list podle [grafického manuálu](https://www.cvut.cz/logo-a-graficky-manual). Pro odevzdání doporučujeme `officialcover`.

V posuzovaných předpisech pro BP a DP na FIT jsme nenašli zákaz částí `\part`, dlouhých tabulek, celostránkových ilustrací, barevných nadpisů nebo změny okrajů. Dodržte čitelnost, číslování a vazbu na text. Kresbu až k okraji před tiskem vyzkoušejte. Významné části a text nechte mimo ořez. Pro vazbu ponechte prostor u hřbetu. Další typografická doporučení obsahuje [příručka Ústřední knihovny ČVUT, str. 11–15](https://knihovna.cvut.cz/files/VSKP/VSKP.pdf#page=11).

Atlasova práce a galerie jsou zkrácené fiktivní příklady sazby vytvořené pomocí AI. Nepředstavují kompletní práci k odevzdání. Pro vlastní práci použijte [čistý projekt](https://github.com/grafitctu/fit-thesis-modern/releases/latest/download/Sablona.zip).
