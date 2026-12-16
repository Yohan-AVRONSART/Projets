# -*- coding: utf-8 -*-
"""Mise en page des fiches de révision (style « Bootcamp SysAdmin · Jour 01 »).

Un fichier de contenu fait :

    import sys, pathlib
    sys.path.insert(0, str(pathlib.Path(__file__).parent))
    from fiches_lib import *

    page_titre("BOOTCAMP SYSADMIN", "Jour 01 — Debian · Sécurité", intro="...", techno="Debian 13 · ...")
    sommaire()
    H1("1", "Titre de la fiche")
    H2("Section") ; P("texte") ; CODE("...") ; BOX("warn", "...") ; TBL([...], [largeurs en mm])
    NEW()
    ...
    sources(["Nom — https://...", ...])
    build(sys.argv[1], pied="Bootcamp SysAdmin · Jour 01 · Fiches de révision", titre_pdf="...")

Largeur utile de la page : 174 mm (les largeurs de colonnes de TBL doivent faire 174 au total).
Texte des paragraphes : mini-HTML de reportlab (<b>, <i>, <br/>, <super>). Échapper & < > avec
&amp; &lt; &gt; dans P/L/BOX/TBL. c("...") échappe tout seul. CODE() ne s'échappe pas.
"""
import os
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.pdfmetrics import registerFontFamily
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    BaseDocTemplate, Frame, PageTemplate, Paragraph, Spacer, Table, TableStyle,
    Preformatted, PageBreak, KeepTogether, CondPageBreak,
)
from reportlab.platypus.tableofcontents import TableOfContents

__all__ = ["c", "escape", "mm", "S", "page_titre", "sommaire", "H1", "H2", "H3", "P", "L",
           "CODE", "BOX", "TBL", "NEW", "GARDER_ENSEMBLE", "sources", "build"]

# ------------------------------------------------------------------ polices
_FONT_DIRS = ["/usr/share/fonts/truetype/dejavu/", "/usr/share/fonts/dejavu/",
              "/usr/local/share/fonts/", os.path.expanduser("~/.fonts/")]
_FD = next((d for d in _FONT_DIRS if os.path.exists(os.path.join(d, "DejaVuSans.ttf"))), None)
if _FD is None:
    raise SystemExit("Polices DejaVu introuvables : installer le paquet fonts-dejavu (sudo apt install fonts-dejavu-core).")
for _name, _file in [("Sans", "DejaVuSans.ttf"), ("Sans-Bold", "DejaVuSans-Bold.ttf"),
                     ("Sans-Oblique", "DejaVuSans-Oblique.ttf"), ("Sans-BoldOblique", "DejaVuSans-BoldOblique.ttf"),
                     ("Mono", "DejaVuSansMono.ttf"), ("Mono-Bold", "DejaVuSansMono-Bold.ttf")]:
    pdfmetrics.registerFont(TTFont(_name, os.path.join(_FD, _file)))
registerFontFamily("Sans", normal="Sans", bold="Sans-Bold", italic="Sans-Oblique", boldItalic="Sans-BoldOblique")
registerFontFamily("Mono", normal="Mono", bold="Mono-Bold", italic="Mono", boldItalic="Mono-Bold")

# ------------------------------------------------------------------ couleurs et styles
BLUE = colors.HexColor("#1F3FD1")
DARK = colors.HexColor("#1B1F2A")
GREY = colors.HexColor("#5A6070")
CODEBG = colors.HexColor("#F3F4F7")
CODEBORDER = colors.HexColor("#D5D8E0")

st = {
    "title": ParagraphStyle("title", fontName="Sans-Bold", fontSize=26, leading=32, textColor=BLUE, alignment=TA_CENTER),
    "subtitle": ParagraphStyle("subtitle", fontName="Sans", fontSize=13, leading=18, textColor=GREY, alignment=TA_CENTER),
    "h1": ParagraphStyle("h1", fontName="Sans-Bold", fontSize=16, leading=20, textColor=colors.white),
    "h2": ParagraphStyle("h2", fontName="Sans-Bold", fontSize=12.5, leading=16, textColor=BLUE, spaceBefore=10, spaceAfter=4),
    "h3": ParagraphStyle("h3", fontName="Sans-Bold", fontSize=10.5, leading=14, textColor=DARK, spaceBefore=6, spaceAfter=2),
    "p": ParagraphStyle("p", fontName="Sans", fontSize=9.6, leading=13.6, textColor=DARK, spaceAfter=5),
    "li": ParagraphStyle("li", fontName="Sans", fontSize=9.6, leading=13.6, textColor=DARK, leftIndent=12, bulletIndent=2, spaceAfter=2),
    "cell": ParagraphStyle("cell", fontName="Sans", fontSize=8.6, leading=11.4, textColor=DARK),
    "cellh": ParagraphStyle("cellh", fontName="Sans-Bold", fontSize=8.6, leading=11.4, textColor=colors.white),
    "box": ParagraphStyle("box", fontName="Sans", fontSize=9.2, leading=13, textColor=DARK),
    "code": ParagraphStyle("code", fontName="Mono", fontSize=8.3, leading=11.2, textColor=DARK),
    "toc1": ParagraphStyle("toc1", fontName="Sans", fontSize=10.5, leading=17, leftIndent=6),
}

S = []  # la liste des éléments du document, remplie par les fonctions ci-dessous


def c(t):
    """Code en ligne (rouge, police mono). Échappe le texte."""
    return '<font name="Mono" color="#B3261E">%s</font>' % escape(t)


# ------------------------------------------------------------------ titres et texte
def H1(num, title):
    """Bandeau bleu « Fiche N — Titre ». Ajouté au sommaire et aux signets du PDF."""
    txt = "Fiche %s — %s" % (num, title) if num else title
    p = Paragraph(txt, st["h1"])
    t = Table([[p]], colWidths=[174 * mm])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), BLUE),
        ("LEFTPADDING", (0, 0), (-1, -1), 8), ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 6), ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
    ]))
    t._toc_text = txt
    S.append(t)
    S.append(Spacer(1, 6))


def H2(t):
    """Titre de section bleu. Passe à la page suivante s'il reste moins de 40 mm."""
    S.append(CondPageBreak(40 * mm))
    S.append(Paragraph(t, st["h2"]))


def H3(t):
    """Sous-titre noir en gras."""
    S.append(Paragraph(t, st["h3"]))


def P(t):
    """Paragraphe."""
    S.append(Paragraph(t, st["p"]))


def L(*items):
    """Liste à puces : un argument par puce."""
    for it in items:
        S.append(Paragraph(it, st["li"], bulletText="•"))
    S.append(Spacer(1, 3))


def GARDER_ENSEMBLE(hauteur_mm=75):
    """Saut de page si moins de `hauteur_mm` restent (pour éviter un H3 orphelin en bas de page)."""
    S.append(CondPageBreak(hauteur_mm * mm))


# ------------------------------------------------------------------ blocs
def CODE(text, title=None):
    """Bloc de code gris. Les lignes > 88 caractères sont coupées avec « ↪ ». Titre gris optionnel."""
    text = text.strip("\n")
    rows = []
    if title:
        rows.append([Paragraph('<font name="Sans-Bold" size="8" color="#5A6070">%s</font>' % escape(title), st["cell"])])
    rows.append([Preformatted(text, st["code"], maxLineLength=88, newLineChars="    ↪ ")])
    t = Table(rows, colWidths=[174 * mm])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), CODEBG),
        ("BOX", (0, 0), (-1, -1), 0.6, CODEBORDER),
        ("LEFTPADDING", (0, 0), (-1, -1), 7), ("RIGHTPADDING", (0, 0), (-1, -1), 7),
        ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]))
    S.append(KeepTogether(t) if text.count("\n") < 45 else t)
    S.append(Spacer(1, 6))


BOXES = {
    "info": (colors.HexColor("#E8EEFF"), BLUE, "À retenir"),
    "warn": (colors.HexColor("#FFF1E6"), colors.HexColor("#D9590B"), "Piège"),
    "tip": (colors.HexColor("#E8F7EE"), colors.HexColor("#1E8A4C"), "Astuce"),
    "ex": (colors.HexColor("#F5F0FF"), colors.HexColor("#6A3FC4"), "Exemple"),
    "vu": (colors.HexColor("#FFF8DB"), colors.HexColor("#A07C00"), "Vécu aujourd'hui"),
}


def BOX(kind, text, label=None):
    """Encadré coloré. kind : info (bleu), warn (orange), tip (vert), ex (violet), vu (jaune).
    label remplace l'étiquette par défaut (« À retenir », « Piège », « Astuce », « Exemple », « Vécu aujourd'hui »)."""
    bg, fg, default = BOXES[kind]
    lab = label or default
    p = Paragraph('<font name="Sans-Bold" color="%s">%s — </font>%s' % (fg.hexval().replace("0x", "#"), escape(lab), text), st["box"])
    t = Table([[p]], colWidths=[174 * mm])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), bg),
        ("LINEBEFORE", (0, 0), (0, -1), 3, fg),
        ("LEFTPADDING", (0, 0), (-1, -1), 9), ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ]))
    S.append(KeepTogether(t))
    S.append(Spacer(1, 6))


def TBL(rows, widths, header=True):
    """Tableau. rows = liste de lignes (listes de textes mini-HTML). widths = largeurs en mm (total 174).
    La 1re ligne est l'en-tête (fond noir) si header=True ; elle est répétée en cas de saut de page."""
    data = []
    for i, r in enumerate(rows):
        style = st["cellh"] if (header and i == 0) else st["cell"]
        data.append([Paragraph(x, style) for x in r])
    t = Table(data, colWidths=[w * mm for w in widths], repeatRows=1 if header else 0)
    ts = [
        ("GRID", (0, 0), (-1, -1), 0.4, CODEBORDER),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 5), ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]
    if header:
        ts.append(("BACKGROUND", (0, 0), (-1, 0), DARK))
    for i in range(1 if header else 0, len(rows)):
        if i % 2 == 0:
            ts.append(("BACKGROUND", (0, i), (-1, i), colors.HexColor("#F7F8FB")))
    t.setStyle(TableStyle(ts))
    S.append(t)
    S.append(Spacer(1, 7))


def NEW():
    """Saut de page (à mettre à la fin de chaque fiche)."""
    S.append(PageBreak())


# ------------------------------------------------------------------ pages spéciales
def page_titre(titre, sous_titre, intro, techno, sur_titre="Fiches de révision"):
    """Page de couverture : bandeaux bleus haut et bas, titre, sous-titre, « Fiches de révision », intro, ligne techno."""
    S.append(Spacer(1, 55 * mm))
    S.append(Paragraph(titre, st["title"]))
    S.append(Spacer(1, 4 * mm))
    S.append(Paragraph(sous_titre, st["subtitle"]))
    S.append(Spacer(1, 10 * mm))
    S.append(Paragraph(sur_titre, ParagraphStyle("x", parent=st["title"], fontSize=18, textColor=DARK)))
    S.append(Spacer(1, 18 * mm))
    S.append(Paragraph(intro, ParagraphStyle("intro", parent=st["p"], alignment=TA_CENTER, fontSize=10.5, leading=15, textColor=GREY)))
    S.append(Spacer(1, 30 * mm))
    S.append(Paragraph(techno, ParagraphStyle("y", parent=st["subtitle"], fontSize=9)))
    NEW()


def sommaire(*encadres):
    """Page « Sommaire » (table des matières automatique des H1), suivie des encadrés donnés.
    Chaque encadré : (kind, texte, label). Le rappel de lecture des « ↪ » est ajouté automatiquement à la fin."""
    S.append(Paragraph("Sommaire", ParagraphStyle("som", parent=st["title"], alignment=TA_LEFT, fontSize=20)))
    S.append(Spacer(1, 6 * mm))
    toc = TableOfContents()
    toc.levelStyles = [st["toc1"]]
    toc.dotsMinLevel = 0
    S.append(toc)
    S.append(Spacer(1, 8 * mm))
    for kind, text, label in encadres:
        BOX(kind, text, label)
    BOX("tip", "Dans les blocs de code, une ligne qui commence par " + c("↪") + " est la <b>suite de la ligne précédente</b> : la commande se tape sur une seule ligne.", "Lecture des blocs de code")
    NEW()


def sources(liste):
    """Section « Sources » : une puce par source (texte brut, échappé automatiquement)."""
    H2("Sources")
    for src in liste:
        S.append(Paragraph(escape(src), st["li"], bulletText="•"))


# ------------------------------------------------------------------ construction
class _Doc(BaseDocTemplate):
    def __init__(self, fn, pied, **kw):
        super().__init__(fn, **kw)
        self.pied = pied
        frame = Frame(18 * mm, 16 * mm, 174 * mm, 263 * mm, id="f", leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
        self.addPageTemplates([PageTemplate(id="p", frames=[frame], onPage=self.deco)])

    def deco(self, canv, doc):
        if doc.page == 1:
            canv.saveState()
            canv.setFillColor(BLUE)
            canv.rect(0, A4[1] - 14 * mm, A4[0], 14 * mm, stroke=0, fill=1)
            canv.rect(0, 0, A4[0], 10 * mm, stroke=0, fill=1)
            canv.restoreState()
            return
        canv.saveState()
        canv.setStrokeColor(CODEBORDER)
        canv.setLineWidth(0.5)
        canv.line(18 * mm, 12 * mm, 192 * mm, 12 * mm)
        canv.setFont("Sans", 7.5)
        canv.setFillColor(GREY)
        canv.drawString(18 * mm, 8 * mm, self.pied)
        canv.drawRightString(192 * mm, 8 * mm, "%d" % doc.page)
        canv.restoreState()

    def afterFlowable(self, f):
        txt = getattr(f, "_toc_text", None)
        if txt:
            key = "k%d" % id(f)
            self.canv.bookmarkPage(key)
            self.canv.addOutlineEntry(txt, key, level=0)
            self.notify("TOCEntry", (0, txt, self.page, key))


def build(out, pied, titre_pdf, sujet=""):
    """Génère le PDF `out`. pied = texte en bas à gauche de chaque page (sauf la couverture)."""
    doc = _Doc(out, pied, pagesize=A4, title=titre_pdf, author="Fiches de révision", subject=sujet)
    doc.multiBuild(S)
    print("OK", out)
