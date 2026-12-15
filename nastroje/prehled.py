"""Vektorový katalog Atlasových sazeb, jeho náhledy pro GitHub a kontrola odkazů."""
import subprocess
import pymupdf as fitz

from galerie import VARIANTY, GAL, ROOT, ODKAZ, POZNAMKA, ZIP
from vydani import otisky_vydani

VERZE = "v33.3.1"
RELEASE = f"{ODKAZ}/releases/download/{VERZE}"
PROJECT = f"{RELEASE}/Atlas-galerie.zip"
V = {v.id: v for v in VARIANTY}
W, H = 1200, 840
M, G, CW = 48, 24, 540
INK, TEAL, ORANGE = "143449", "086862", "A04127"
SUB, BG, PAPER, LINE, SEA = "455F70", "EDF2F4", "FFFFFF", "CDDCE0", "DDEEEA"
FONT = {"sans": "FiraSans-Regular", "bold": "FiraSans-SemiBold",
        "mono": "FiraMono-Regular", "serif": "texgyrepagella-regular"}
R = fitz.Rect


def rgb(code):
    return tuple(int(code[i:i+2], 16) / 255 for i in (0, 2, 4))


def file_font(name):
    path = subprocess.check_output(["kpsewhich", name + ".otf"], text=True).strip()
    return fitz.Font(fontfile=path)


def read_docs():
    return {i: fitz.open(GAL / "pdf" / (v.soubor + ".pdf")) for i, v in V.items()}


def find(d, phrase, start=0):
    return next(i for i, p in enumerate(d) if i >= start and p.search_for(phrase))


def chapter(d):
    return find(d, "Zvon se ozve poprvé")


def opener(d, text=True):
    k = chapter(d)
    blocks = d[k].get_text("blocks")
    top = min(b[1] for b in blocks if 115 < b[1] < 265)
    if text:
        bottom = d[k].search_for("Zkusme scénu")[0].y0 - 0.9
    else:
        bottom = d[k].search_for("Třetí zvon")[0].y1 + 20
    return k, R(51, top - 4, 544, bottom)


def notes(d):
    k = chapter(d)
    p = d[k]
    y = p.search_for("Zvon se ozve")[0].y0 - 5
    stop = p.search_for("Rozsah práce")[0].y0 - 8
    return k, R(67, y, 571, stop)


def map_clip(d):
    k = find(d, "Dvě rozcestí", 7)
    rect = max((x["rect"] for x in d[k].get_drawings()), key=lambda r: r.get_area())
    return k, R(0, rect.y0 - 4, d[k].rect.width, rect.y1 + 4)


def code_clip(d):
    k = find(d, "def predstih")
    y = d[k].search_for("def predstih")[0].y0
    return k, R(80, y - 25, 515, y + 79)


def toc_clip(d):
    p = d[3]
    assert p.search_for("Obsah")
    bottom = p.search_for("Čtyři cesty k vratům")[0].y0 - 5
    return 3, R(60, p.search_for("Obsah")[0].y0 - 8, 535, bottom)


def source(v):
    return f"{ODKAZ}/blob/{VERZE}/galerie/pdf/{v.soubor}.pdf"


def badge(n):
    return f"{n:02}"


class Katalog:
    def __init__(self, docs):
        self.fonts = {k: file_font(v) for k, v in FONT.items()}
        self.docs = docs
        self.pdf = fitz.open()
        self.pending = []
        self.toc = []

    def box(self, x, y, w, h, fill, border=None):
        self.p.draw_rect(R(x, y, x + w, y + h), color=rgb(border) if border else None,
                         fill=rgb(fill), width=.8)

    def label(self, x, y, s, size=16, font="sans", color=INK, align="left", limit=None):
        face = self.fonts[font]
        width = face.text_length(s, fontsize=size)
        if limit and width > limit + .5:
            raise ValueError(f"{s!r} má šířku {width:.1f} místo {limit}")
        x -= {"right": width, "left": 0, "center": width/2}[align]
        if x < 0 or x + width > W or y > H:
            raise ValueError(s)
        key = "GF" + font
        self.p.insert_font(fontname=key, fontbuffer=face.buffer)
        self.p.insert_text((x, y), s, fontsize=size, fontname=key, color=rgb(color))
        return R(x, y-size-2, x+width, y+5)

    def text(self, x, y, s, w, size=16, dy=22, color=SUB, maxlines=4):
        lines = []
        for word in s.split():
            if lines and self.fonts["sans"].text_length(lines[-1] + " " + word, fontsize=size) <= w:
                lines[-1] += " " + word
            else:
                lines.append(word)
        if len(lines) > maxlines:
            raise ValueError((s, lines))
        for line in lines:
            self.label(x, y, line, size, color=color, limit=w)
            y += dy

    def link(self, rect, target):
        self.pending.append((self.p.number, rect, target))

    def nav(self, x, y, s, target, align="left", size=14):
        r = self.label(x, y, s, size, "bold", TEAL, align)
        self.link(r, target)

    def start(self, title, sub, category="SROVNÁNÍ"):
        self.p = self.pdf.new_page(width=W, height=H)
        self.toc.append([1, title, self.p.number + 1])
        self.box(0, 0, W, H, BG)
        self.box(0, 0, W, 6, TEAL)
        for i in range(3):
            self.box(M+i*7, 37-3*i, 4, 6+i*3, TEAL)
        self.label(M+31, 43, "GRAFIT     /     FIT ČVUT     /     GALERIE SAZBY", 13, "bold", TEAL)
        self.label(W-M, 43, f"ATLAS I. NÁZNAK     /     {category}", 13, "bold", SUB, "right")
        self.label(M-1, 96, title, 37, "serif", limit=875)
        self.label(M, 128, sub, 16, color=SUB, limit=W-2*M)
        self.box(W-M-214, 65, 214, 40, TEAL)
        self.label(W-M-107, 90, "Stáhnout ZIP pro Overleaf", 14, "bold", PAPER, "center")
        self.link(R(W-M-214, 65, W-M, 105), PROJECT)
        self.box(M, H-58, W-2*M, .9, LINE)
        self.nav(M, H-25, "Přehled variant", 0)
        self.nav(M+153, H-25, "Zdrojové soubory", f"{ODKAZ}/tree/{VERZE}/galerie")
        self.label(W/2, H-25, "Foreshadowing v level designu", 14, "sans", SUB, "center")
        k = self.p.number
        if k:
            self.nav(W-322, H-25, "Předchozí", k-1)
        if k < 13:
            self.nav(W-208, H-25, "Další", k+1)
        self.label(W-M, H-25, f"{k+1:02}  /  14", 14, "bold", INK, "right")

    def draw(self, num, k, dest, cut=None):
        d = self.docs[num]
        self.p.show_pdf_page(dest, d, k, keep_proportion=True, clip=cut)

    def spread(self, dest):
        d = self.docs[8]
        k = find(d, "Výpočet nad grafem", 7)
        assert k % 2 == 1 and d[k+1].search_for("Výsledky a jejich meze")
        w = min((dest.width-4)/2, dest.height/d[k].rect.height*d[k].rect.width)
        h = w * d[k].rect.height/d[k].rect.width
        x, y = (dest.x0+dest.x1)/2, (dest.y0+dest.y1-h)/2
        for j in (0, 1):
            left = x-w-2 if not j else x+2
            self.box(left-1, y-1, w+2, h+2, PAPER, LINE)
            self.draw(8, k+j, R(left, y, left+w, y+h))

    def head(self, x, i, y=157):
        self.box(x, y, CW, 50, PAPER)
        self.box(x+18, y+14, 33, 23, SEA)
        self.label(x+34.5, y+31, badge(i), 14, "bold", TEAL, "center")
        self.label(x+64, y+32, V[i].nazev, 19, "bold", limit=305)
        self.nav(x+CW-18, y+31, f"Celá BP  /  {len(self.docs[i])} stran", source(V[i]), "right", 13)
        self.box(x+18, y+49, CW-36, .8, LINE)

    def home(self):
        self.start("Osm podob jedné práce",
                   r"Vyberte si vzhled. V projektu pro Overleaf změňte v souboru main.tex číslo v \def\varianta{1} a spusťte překlad.",
                   "PŘEHLED")
        for i in V:
            x, y = M + (i-1)%4 * 281, 162 + (i-1)//4 * 225
            self.box(x, y, 261, 205, PAPER, LINE)
            self.box(x+15, y+14, 30, 21, SEA)
            self.label(x+30, y+29, badge(i), 13, "bold", TEAL, "center")
            self.label(x+55, y+30, V[i].nazev, 14.3, "bold", limit=197)
            self.box(x+15, y+46, 231, .7, LINE)
            dest = R(x+6, y+60, x+255, y+189)
            if i == 8:
                self.spread(dest)
            else:
                k, clip = notes(self.docs[i]) if i == 7 else opener(self.docs[i], False)
                self.draw(i, k, dest, clip)
            self.link(R(x, y, x+261, y+205), (i-1)//2+1)
        self.label(M, 642, "PROHLÉDNOUT DETAIL", 13, "bold", ORANGE)
        for j, s in enumerate(("Titulní list", "Obsah", "Šířka mapy", "Kód", "Poznámky",
                               "Vazba", "Části", "Celý list", "Tabulky")):
            x = M+j*124
            self.box(x, 661, 112, 42, SEA)
            self.label(x+10, 689, "›", 22, "bold", TEAL)
            self.label(x+25, 688, s, 14, "bold", INK, limit=81)
            self.link(R(x, 661, x+112, 703), j+5)
        self.text(M, 739, "Všechny náhledy pocházejí z překladu stejné fiktivní bakalářské práce pomocí XeLaTeXu. Pro vlastní práci přeneste vybrané volby do čisté šablony. Doplňte skutečné zadání, prohlášení z KOS i prohlášení FIT.", W-2*M-25, 15, 20)

    def pair(self, first, title, sub):
        self.start(title, sub, "NASTAVENÍ")
        for col, i in enumerate((first, first+1)):
            x = M + col * (CW+G)
            v = V[i]
            self.box(x, 157, CW, 605, PAPER)
            self.head(x, i)
            dest = R(x+12, 223, x+CW-12, 492)
            if i == 8:
                self.spread(dest)
            else:
                k, clip = notes(self.docs[i]) if i == 7 else opener(self.docs[i])
                self.draw(i, k, dest, clip)
            self.text(x+20, 522, v.popis, CW-40, 15.4, 20.5, maxlines=4)
            self.box(x+15, 603, CW-30, 144, "F0F6F5")
            self.box(x+15, 603, 3, 144, TEAL)
            lines = v.balicek.splitlines()
            if i == 6:
                lines.append(v.odkazy)
            if i == 7:
                lines.append(r"% V textu použijte \sidenote{...}")
            if i == 8:
                lines = [r"\documentclass[czech,bachelor,twoside]{ctufit-thesis}"] + lines + [v.odkazy]
            for j, line in enumerate(lines):
                self.label(x+29, 625+j*18.2, line, 12.2, "mono", INK, limit=CW-52)

    def compare(self, title, sub, ids, kind):
        self.start(title, sub)
        for col, i in enumerate(ids):
            x = M + col * (CW+G)
            d = self.docs[i]
            self.box(x, 157, CW, 603, PAPER)
            self.head(x, i)
            if kind == "cover":
                cut = R(0, 0, d[0].rect.width, d[0].rect.height)
                self.box(x+104, 221, CW-208, 470, PAPER, LINE)
                self.draw(i, 0, R(x+105, 222, x+CW-105, 690), cut)
                label = "officialcover" if i == 1 else "moderncover"
                self.label(x+CW/2, 732, label, 15, "mono", TEAL, "center")
            if kind == "toc":
                k, cut = toc_clip(d)
                self.draw(i, k, R(x+21, 220, x+CW-21, 681), cut)
                label = "cleantoc, tocsubsection" if i == 1 else "standardtoc, tocsection"
                self.label(x+CW/2, 731, label, 15, "mono", TEAL, "center")
            if kind == "map":
                k, cut = map_clip(d)
                self.draw(i, k, R(x+2, 285, x+CW-2, 449), cut)
                left, width, info = ((39.5, 130.5, "130,5 mm") if i == 2 else (27, 156, "156 mm"))
                a, b = x+2+left*536/210, width*536/210
                self.box(a, 487, b, 1, TEAL)
                for edge in (a, a+b):
                    self.box(edge, 481, 1, 13, TEAL)
                self.label(a+b/2, 521, info, 21, "bold", TEAL, "center")
                self.label(x+24, 582, "marginstandard" if i == 2 else "margintight", 16, "mono", TEAL)
                desc = ("Okraje fakultní třídy jsou vlevo 39,5 mm a vpravo 40 mm. Širší okraj zmenší i popisky uvnitř kresby."
                        if i == 2 else "Okraje po 27 mm uvolní pro mapu dalších 25,5 mm. Před tiskem ověřte, že zůstalo dost místa pro vazbu.")
                self.text(x+24, 612, desc, CW-48, 16, 23)
                self.label(x+24, 721, "Obrázek 2.2   /   PDF  " + str(k+1), 13, "bold", "000000")
            if kind == "notes":
                k, cut = notes(d)
                self.draw(i, k, R(x+9, 237, x+CW-9, 466), cut)
                self.label(x+20, 512, "marginwidefigures" if i == 3 else "marginnotes, sidenotes", 16, "mono", TEAL)
                if i == 3:
                    self.text(x+20, 549, "V běžné kapitole můžete ponechat šířku 150 mm. Bez volby sidenotes se příkaz \\sidenote vysází jako poznámka pod čarou.", CW-40)
                    self.text(x+20, 654, "Na této straně je původní odstavec. Vpravo je navíc jedna vysvětlivka za větou o solné čáře.", CW-40)
                else:
                    self.text(x+20, 549, "Vložte příkaz hned za slovo nebo větu, ke které se vztahuje. Druhý příkaz vytvoří nečíslovanou poznámku.", CW-40)
                    for j, line in enumerate([r"\sidenote{Příliv hráč uvidí až u vrat.",
                                               "Čára na madle naznačuje, kam voda vystoupí.}",
                                               r"\marginnoteplain{Nečíslovaná poznámka.}"]):
                        self.label(x+20, 650+j*28, line, 14, "mono", TEAL, limit=CW-40)

    def code(self):
        self.start("Stejný výpis ve dvou písmech",
                   "Kód se načítá přímo ze souboru ukazka/trasy.py. Podívejte se na klíčová slova, odsazení a český komentář.")
        for row, i in enumerate((3, 4)):
            x, y = M, 159+row*308
            self.box(x, y, W-2*M, 288, PAPER)
            self.label(x+25, y+38, badge(i) + "   /   " + ("Fira Mono" if i==3 else "Libertinus Mono"), 19, "bold")
            self.label(x+25, y+81, "codecolor" if i==3 else "codebw", 15, "mono", TEAL)
            self.text(x+25, y+115, "Barvy oddělí klíčová slova od komentářů a názvů funkcí." if i==3 else "Komentář je vysázený kurzívou. Rozlišíte ho i bez barvy.", 207, 15, 21)
            self.nav(x+25, y+250, "Otevřít celou práci", source(V[i]))
            k, clip = code_clip(self.docs[i])
            self.draw(i, k, R(x+249, y+22, W-M-23, y+262), clip)

    def binding(self):
        self.start("Dvě strany otevřené knihy",
                   "Ve variantě 8 je větší okraj vždy u hřbetu. Porovnejte polohu čísla na levé a pravé straně a odsazení textu.")
        self.spread(R(M, 165, 842, 723))
        self.box(868, 162, 284, 567, PAPER)
        self.label(890, 202, "08   /   Tisk a vazba", 18, "bold")
        self.text(890, 242, "Ve třídě změňte volbu oneside na twoside. Prohlížeči PDF pak doporučte zobrazení po dvojicích s první stranou vpravo.", 238, 15.5, 22)
        for i, line in enumerate(["twoside", "marginwidefigures", "pdfpagelayout=TwoPageRight"]):
            self.label(890, 401+24*i, line, 14, "mono", TEAL)
        self.text(890, 505, "Kapitoly začínají vpravo. Vyrovnávací strany jsou proto záměrně prázdné. Pro KOS ponechte jednostranné rozvržení.", 236, 15.5, 22, maxlines=7)
        self.nav(890, 695, "Otevřít oboustranné PDF", source(V[8]))
        self.label(445, 754, "vnější 24 mm      /      vnitřní 36 mm      +      vnitřní 36 mm      /      vnější 24 mm", 14, "bold", TEAL, "center")

    def listy(self, title, sub, soubor, dvojice):
        self.start(title, sub, "UKÁZKY")
        for col, (phrase, label, cmd) in enumerate(dvojice):
            k = find(self.docs[1], phrase, 7)
            x = M + col * (CW+G)
            self.box(x, 157, CW, 603, PAPER)
            self.label(x+22, 189, label, 18, "bold", limit=355)
            self.nav(x+CW-20, 188, f"PDF  /  str. {k+1}", source(V[1]), "right")
            self.box(x+104, 206, CW-208, 470, PAPER, LINE)
            self.draw(1, k, R(x+105, 207, x+CW-105, 675))
            self.label(x+CW/2, 710, cmd, 15, "mono", INK, "center", CW-30)
            self.nav(x+CW/2, 739, "Zdroj v LaTeXu  /  "+soubor,
                     f"{ODKAZ}/blob/{VERZE}/ukazka/{soubor}", "center")

    def tabulky(self):
        self.start("Co přenést na další stránku",
                   "Nahoře končí první strana tabulky. Pod předělem pokračuje stejná tabulka s číslem a záhlavím. V seznamu má jediný záznam.",
                   "UKÁZKY")
        d = self.docs[1]
        for col, (ozn, popis, soubor, info) in enumerate([
            ("B.1", "24 záběrů přístavu", "zabery.tex",
             "Každý řádek obsahuje místo, záběr a otázku ke kontrole. Dlouhý text se ve sloupci zalomí, celý řádek zůstane pohromadě."),
            ("C.1", "Časy na čtyřech trasách", "rychlosti.tex",
             r"Rychlost platí vždy pro čtyři řádky. Zápis \\* za prvními třemi dovolí přejít na další stranu až po čtvrté trase."),
        ]):
            x = M + col * (CW+G)
            k = next(i for i, p in enumerate(d) if p.search_for("Tabulka " + ozn)
                     and p.search_for("Pokračování na další straně"))
            assert d[k+1].search_for("(pokračování)")
            self.box(x, 157, CW, 603, PAPER)
            self.label(x+20, 188, ozn + "   /   " + popis, 18, "bold", limit=CW-180)
            self.nav(x+CW-20, 188, f"PDF  /  str. {k+1}–{k+2}", source(V[1]), "right")
            self.box(x+20, 205, CW-40, .9, LINE)
            # Vlevo jsou poslední tři záběry, vpravo poslední dvě celé čtveřice tras.
            konec = d[k].search_for("Rozcestí" if not col else "M–L")[-3 if not col else -2].y0
            zacatek = d[k+1].search_for("Rampa" if not col else "M–L")[0 if not col else 2].y0
            self.draw(1, k, R(x+20, 222, x+CW-20, 380), R(80, konec-2, 515, 765))
            self.box(x, 389, CW, 29, SEA)
            self.label(x+CW/2, 409, "ZLOM STRÁNKY", 12, "bold", TEAL, "center")
            self.draw(1, k+1, R(x+20, 425, x+CW-20, 610), R(80, 90, 515, zacatek-2))
            self.box(x+20, 618, CW-40, .9, LINE)
            self.text(x+22, 648, info, CW-44, 16, 22)
            self.nav(x+22, 736, "Zdroj v LaTeXu  /  "+soubor, f"{ODKAZ}/blob/{VERZE}/ukazka/{soubor}")

    def build(self):
        self.home()
        self.pair(1, "Šedé a modré nadpisy", "Obě varianty zachovávají tečkovanou linku. Změna okrajů ovlivní i délku řádku a počet stran.")
        self.pair(3, "Linka přes celou šířku", "Obě varianty používají linechapters. Volby compact a airy mění velikost čísla a mezery kolem názvu kapitoly.")
        self.pair(5, "Číslo kapitoly se čtvercem", "Sledujte zarovnání názvu a krátkou linku pod ním. Příkaz pro barvy odkazů patří do hlavičky za načtení balíčků.")
        self.pair(7, "Vnější okraj a knižní vazba", "Vlevo je ukázka poznámky. Vpravo je dvojstrana pro tisk. U varianty 8 změňte také volbu třídy a zobrazení PDF.")
        self.compare("Dvě podoby titulního listu", "První varianta přebírá titulní list FIT. Druhá je návrh pro prohlížení na obrazovce. Pro vlastní práci použijte oficiální vzor.", (1, 6), "cover")
        self.compare("Kolik úrovní zobrazit v obsahu", "Porovnejte začátek kapitoly 2 a její pododdíly 2.3.1 a 2.3.2. V samotné práci zůstávají při obou nastaveních.", (1, 2), "toc")
        self.compare("Kolik místa zbývá na obrázek", r"Obě mapy jsou zobrazené ve stejném měřítku stránky A4. Šířku kresby určuje \linewidth a s ní se zvětší i písmena.", (2, 6), "map")
        self.code()
        self.compare("Kam patří krátká vysvětlivka", "Stejný úvod ve variantách 3 a 7. Při užší sazbě se odstavec zalomí jinak a v pravém okraji vznikne prostor pro poznámku.", (3, 7), "notes")
        self.binding()
        self.listy("Dvě části jedné práce",
                   r"Příkaz \part rozdělí práci nad úrovní kapitol. Každou část uvádí kresba a otázka. Číslování kapitol pokračuje přes předěl.",
                   "casti.tex", [
                       ("ČÁST I", "I   /   Návrh přístavu", r"\part{Přístav před přílivem}"),
                       ("ČÁST II", "II   /   Měření předstihu", r"\part{Čtyři cesty k vratům}")])
        self.listy("Dva způsoby sazby na celou stránku",
                   "Vlevo má kresba stejný poměr stran jako papír. Vpravo určují šířka řádku a 86 % výšky sazby největší přípustné rozměry grafu.",
                   "obrazy.tex", [
                       ("Z dolních schodů", "Ilustrace až k okraji A4", r"\fullbleedfigure"),
                       ("Vzdálenost k vratům", "Graf s popiskem pod obrázkem", r"\fullpagefigure[\linewidth][.86\textheight]")])
        self.tabulky()
        assert len(self.pdf) == 14
        for n, rect, target in self.pending:
            attrs = (dict(kind=fitz.LINK_GOTO, page=target, to=fitz.Point(0, 0))
                     if isinstance(target, int) else dict(kind=fitz.LINK_URI, uri=target))
            self.pdf[n].insert_link({"from": rect, **attrs})
        self.pdf.set_toc(self.toc)
        self.pdf.set_metadata({"title": "Osm podob jedné práce | Galerie sazby FIT",
                               "author": "GRAFIT", "subject": "Atlas I. Náznak • Foreshadowing v level designu"})
        soubor = ROOT / "pdf/Galerie.pdf"
        self.pdf.save(soubor, garbage=4, deflate=True)
        return soubor



def export_png(p, name, cut, scale):
    target = GAL / "nahledy" / (name + ".png")
    target.parent.mkdir(exist_ok=True)
    p.get_pixmap(matrix=fitz.Matrix(scale, scale), clip=cut, alpha=False).save(target)


def web_images(catalog):
    # Náhledy pro GitHub se vždy vykreslí ze stejných PDF jako katalog.
    with fitz.open(catalog) as d:
        export_png(d[0], "prehled", R(33, 146, 1167, 608), 1.65)
        for k in range(1, 5):
            export_png(d[k], f"dvojice-{k}", R(33, 145, 1167, 500), 1.65)
        for k, name in enumerate(("titul", "obsah", "mapa", "kod", "poznamky", "vazba",
                                  "casti", "listy", "tabulky"), 5):
            export_png(d[k], name, R(34, 144, 1166, 770), 1.5)
        for p in d:
            for a in p.get_links():
                if a["kind"] == fitz.LINK_GOTO:
                    assert 0 <= a["page"] < len(d)
                else:
                    assert a["uri"].startswith(ODKAZ + "/")
        assert len(d[0].get_links()) == 21


def varianta_md(v, d):
    dalsi = ""
    if v.id == 6:
        dalsi = ("\nV existujícím příkazu `" + chr(92) + "hypersetup` nahraďte `hidelinks` za `colorlinks=true`. "
                 "Při odevzdání změňte `moderncover` na `officialcover`.\n\n```tex\n" + v.odkazy + "\n```\n")
    if v.id == 7:
        dalsi = ("\nDo odstavce přidejte vysvětlivku za větu, ke které patří. Pro nečíslovanou poznámku slouží "
                 r"`\marginnoteplain{...}`." + "\n\n```tex\n" + POZNAMKA + "\n```\n")
    if v.id == 8:
        dalsi = ("\nZměňte také dvě existující nastavení. V příkazu `" + chr(92) + "documentclass` zachovejte jazyk a typ své práce. "
                 "Při čtení v režimu dvou stran zobrazte první stranu samostatně vpravo.\n\n```tex\n" +
                 r"\documentclass[czech,bachelor,twoside]{ctufit-thesis}" + "\n" + v.odkazy + "\n```\n")
    return f"""### {badge(v.id)} · {v.nazev}

{v.popis}

[Celá ukázková práce v PDF · {len(d)} stran](pdf/{v.soubor}.pdf)

<details>
<summary>Zobrazit a zkopírovat nastavení {badge(v.id)}</summary>

```tex
{v.balicek}
```
{dalsi}
</details>
"""


def write_md(docs):
    text = [r"""# Osm podob jedné práce

**[Prolistovat galerii v PDF](../pdf/Galerie.pdf)** · **[Stáhnout projekt s přepínačem pro Overleaf](%ZIP%)** · [Čistá šablona](%CLEAN%)

Jak vypadá stejná kapitola s jinými nadpisy? Kolik místa získá mapa? Všechny ukázky vycházejí z fiktivní bakalářské práce *Foreshadowing v level designu* od Atlase I. Náznaka. Obrázky níže jsou výřezy ze skutečného překladu.

## Jak vyzkoušet všech osm variant

1. Nahrajte [Atlas-galerie.zip](%ZIP%) do nového projektu v Overleafu. Nastavte XeLaTeX, TeX Live 2026 a hlavní dokument `main.tex`.
2. Na začátku `main.tex` změňte číslo v `\def\varianta{1}`. Například `\def\varianta{7}` zapne poznámky na okraji. Zadejte jedinou číslici od 1 do 8 a spusťte překlad.
3. Pro vlastní práci otevřete [čistou šablonu](%CLEAN%). Pod vybranou variantou rozbalte nastavení a **nahraďte** jím stávající blok `\usepackage[...]{ctufit-thesis-modern}`. U variant 6 až 8 si přečtěte i kroky pod blokem.

Při výběru pomůže [srovnání po jednotlivých prvcích](#detaily). Při odevzdání dodržte [pokyny k úvodním listům a přílohám](../PREDPISY.md). Pro KOS použijte `oneside`, pro vazbu můžete použít `twoside`. Vlastní dokument přeložte s titulním listem FIT a ověřte zalomení stran.

""".replace("%ZIP%", PROJECT).replace("%CLEAN%", RELEASE + "/Sablona.zip")]
    for pair, title in enumerate(("Šedé a modré nadpisy", "Linka přes celou šířku",
                                  "Číslo kapitoly se čtvercem", "Vnější okraj a knižní vazba"), 1):
        a = pair * 2 - 1
        b = a + 1
        text.append(f"## {title}\n\n![Vlevo {V[a].nazev}, vpravo {V[b].nazev}](nahledy/dvojice-{pair}.png)\n")
        text.extend(varianta_md(V[i], docs[i]) for i in (a, b))
    text.append("""## Detaily

Rozbalte dvojici, kterou chcete porovnat. V [PDF s aktivními odkazy](../pdf/Galerie.pdf) jsou tyto detaily na stranách 6 až 14.

Prohlédněte si také zdroje pro [předěly částí](../ukazka/casti.tex), [obě celostránkové ilustrace](../ukazka/obrazy.tex), [tabulku s popisy](../ukazka/zabery.tex) a [tabulku se skupinami čtyř tras](../ukazka/rychlosti.tex).
""")
    for title, name, desc in [
        ("Titulní list", "titul", "Oficiální a alternativní titulní list"),
        ("Hloubka obsahu", "obsah", "Pododdíly 2.3.1 a 2.3.2 v podrobném a stručném obsahu"),
        ("Šířka ilustrací", "mapa", "Stejná mapa při šířce sazby 130,5 a 156 mm"),
        ("Písmo a barvy kódu", "kod", "Python ve Fira Mono a Libertinus Mono"),
        ("Poznámky na okraji", "poznamky", "První kapitola s vysvětlivkou a bez ní"),
        ("Oboustranná sazba", "vazba", "Vnitřní a vnější okraj otevřené knihy"),
        ("Předěly částí", "casti", "Zvon a graf tras na úvodních listech dvou částí práce"),
        ("Celostránkové obrázky", "listy", "Příliv až k okrajům a diagram se zachovaným poměrem stran"),
        ("Vícestránkové tabulky", "tabulky", "Konec první a začátek druhé strany tabulek B.1 a C.1"),
    ]:
        text.append(f"<details>\n<summary>{title}</summary>\n\n![{desc}](nahledy/{name}.png)\n\n</details>\n")
    text.append("""## Co při porovnání sledovat

- `compact` a `airy` mění rozložení začátku kapitoly ve variantách s linkou nebo čtvercem. Pro malé šedé a modré čtverečky platí původní rozvržení kapitol.
- `codebw` se týká výpisů. Ilustrace si ponechají své barvy.
- `tocsection` skryje pododdíly v obsahu. Číslování a text kapitol zůstávají zachované.
- Varianta 7 přidává jednu poznámku k větě o solné čáře. Varianta 8 vkládá prázdné sudé strany tam, kde je potřeba začít další kapitolu vpravo.
- Ukázka používá místo dvou pevných zlomů podmíněné zalomení, aby se odstavce a obrázky přizpůsobily šířce stránky. Počet stran se podle zvolené sazby liší.

[Zpět k šabloně](../README.md) · [Český návod](../pdf/Navod.pdf) · [Jak galerii znovu sestavit](../nastroje/README.md)
""")
    (GAL / "README.md").write_text("\n".join(text), encoding="utf-8", newline="\n")


if __name__ == "__main__":
    docs = read_docs()
    katalog = Katalog(docs).build()
    web_images(katalog)
    write_md(docs)
    zaklad = [ROOT / "build" / p for p in ("Sablona.zip", "Atlas.zip")]
    zaklad.extend(ROOT / "pdf" / p for p in ("Sablona.pdf", "Atlas.pdf", "Navod.pdf"))
    if all(p.is_file() for p in [*zaklad, ZIP]):
        otisky_vydani([*zaklad, ZIP, katalog])
    print(katalog)
