"""Exports de consultation créés à partir des sources canoniques de Localeo."""

import re
import unicodedata
from collections.abc import Callable
from io import BytesIO
from itertools import zip_longest
from xml.sax.saxutils import escape

from reportlab.lib.colors import HexColor
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import KeepTogether, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle


_ROADMAP = "docs/roadmap"
_TABLEAU_ROADMAP = f"{_ROADMAP}/README.md"
_E85 = "docs/specifications/epic-85-parcours-organisateur/README.md"
_ETATS = (
    ("en cours", "En cours"),
    ("a faire", "À faire"),
    ("terminees", "Terminées"),
    ("abandonnees", "Abandonnées"),
    ("fusionnee", "Fusion"),
)

_LIEN = re.compile(r"\[([^\]\n]+)\]\(([^)\n]+)\)")
_BACKLOG = re.compile(r"epic-[\w-]+\.md(?:#[^ ]+)?", re.IGNORECASE)
_TITRE_EPIC = re.compile(r"(?:Backlog\s+)?(EPIC(?:\s+\d+|(?:-[\w]+)*-\d+))\s*[-:.]\s*(.+)", re.IGNORECASE)

_MARGE = 38
_LARGEUR = A4[0] - 2 * _MARGE
_ENCRE = HexColor("#172B39")
_SECONDAIRE = HexColor("#4C5F6A")
_ACCENT = HexColor("#A63F22")
_FOND = HexColor("#F3F6F7")
_LIGNE = HexColor("#DCE4E7")

_CORPS = ParagraphStyle("DriveCorps", fontName="Helvetica", fontSize=10.4, leading=14.5, textColor=_ENCRE)
_TITRE = ParagraphStyle("DriveTitre", parent=_CORPS, fontName="Helvetica-Bold", fontSize=23, leading=27, spaceAfter=8)
_INTRO = ParagraphStyle("DriveIntro", parent=_CORPS, textColor=_SECONDAIRE, spaceAfter=16)
_SECTION = ParagraphStyle("DriveSection", parent=_CORPS, fontName="Helvetica-Bold", fontSize=12, leading=16, spaceAfter=4)
_PETIT = ParagraphStyle("DrivePetit", parent=_CORPS, fontSize=9, leading=12.4, textColor=_SECONDAIRE)
_COMPTE = ParagraphStyle("DriveCompte", parent=_SECTION, fontSize=21, leading=25, textColor=_ACCENT, alignment=TA_CENTER)
_LIBELLE = ParagraphStyle("DriveLibelle", parent=_PETIT, alignment=TA_CENTER)
_CARTE_CORPS = ParagraphStyle("DriveCarteCorps", parent=_CORPS, fontSize=10, leading=13.8)
_ETIQUETTE = ParagraphStyle("DriveEtiquette", parent=_PETIT, fontName="Helvetica-Bold", textColor=_ACCENT, spaceAfter=4)


def _cle(texte: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFD", texte.casefold()) if not unicodedata.combining(c))


def _texte(texte: str) -> str:
    texte = _LIEN.sub(r"\1", texte).replace("**", "").replace("`", "").replace("\\|", "|")
    return texte.translate(str.maketrans({"—": "-", "–": "-", "‑": "-", "→": ">", "\u202f": " "})).strip()


def _paragraphe(texte: str, style: ParagraphStyle = _CORPS) -> Paragraph:
    return Paragraph(escape(_texte(texte)), style)


def _cellules(ligne: str) -> list[str]:
    return [cellule.strip() for cellule in re.split(r"(?<!\\)\|", ligne.strip().strip("|"))]


def _tableau(lignes: list[str], colonnes: tuple[str, ...], source: str) -> tuple[list[list[str]], int]:
    for i, ligne in enumerate(lignes):
        if not ligne.strip().startswith("|") or tuple(map(_cle, _cellules(ligne))) != colonnes:
            continue
        separateur = _cellules(lignes[i + 1]) if i + 1 < len(lignes) else []
        if len(separateur) != len(colonnes) or any(not re.fullmatch(r":?-{3,}:?", cellule) for cellule in separateur):
            raise ValueError(f"Séparateur de tableau invalide dans {source}")
        index = i + 2
        valeurs = []
        while index < len(lignes) and lignes[index].strip().startswith("|"):
            cellules = _cellules(lignes[index])
            if len(cellules) != len(colonnes) or not all(cellules):
                raise ValueError(f"Ligne de tableau invalide dans {source}")
            valeurs.append(cellules)
            index += 1
        if valeurs:
            return valeurs, index
        break
    raise ValueError(f"Tableau introuvable ou vide dans {source}")


def _liste_epics(lire_source: Callable[[str], bytes], etat: str, attendu: int) -> list[str]:
    source = f"{_ROADMAP}/{etat}/README.md"
    titres = {}
    for ligne in lire_source(source).decode("utf-8-sig").splitlines():
        if not ligne.startswith("- "):
            continue
        lien = next((lien for lien in _LIEN.finditer(ligne) if _BACKLOG.fullmatch(lien[2])), None)
        if lien is None:
            continue
        backlog = lien[2].split("#", 1)[0].casefold()
        if backlog in titres:
            continue
        titre = _TITRE_EPIC.fullmatch(_texte(lien[1]))
        if titre is None:
            texte_avant = ligne[2:lien.start()].strip()
            if texte_avant.startswith("**"):
                texte_avant = texte_avant[2:].partition("**")[0]
            titre = _TITRE_EPIC.fullmatch(_texte(texte_avant))
        if titre is None:
            raise ValueError(f"Libellé d’epic introuvable pour {lien[2]} dans {source}")
        titres[backlog] = f"{titre[1].upper()} - {titre[2].rstrip('.')}"
    if len(titres) != attendu:
        raise ValueError(f"{source} contient {len(titres)} epics classées, le tableau en annonce {attendu}")
    return list(titres.values())


def _pied_de_page(canvas, document) -> None:
    canvas.setStrokeColor(_LIGNE)
    canvas.line(_MARGE, 34, A4[0] - _MARGE, 34)
    canvas.setFillColor(_SECONDAIRE)
    canvas.setFont("Helvetica", 8.5)
    canvas.drawString(_MARGE, 22, "Localeo Projet")
    canvas.drawRightString(A4[0] - _MARGE, 22, f"{document.page}")


def _pdf(titre: str, blocs: list) -> bytes:
    sortie = BytesIO()
    # SimpleDocTemplate ajoute 6 points de retrait de chaque côté du cadre.
    document = SimpleDocTemplate(
        sortie,
        pagesize=A4,
        leftMargin=_MARGE - 6,
        rightMargin=_MARGE - 6,
        topMargin=36,
        bottomMargin=45,
        author="Localeo",
        title=titre,
        invariant=1,
    )
    document.build(blocs, onFirstPage=_pied_de_page, onLaterPages=_pied_de_page)
    return sortie.getvalue()


def rendre_roadmap(lire_source: Callable[[str], bytes]) -> bytes:
    """Présente les compteurs d’épics et les périmètres à suivre par état."""
    lignes = lire_source(_TABLEAU_ROADMAP).decode("utf-8-sig").splitlines()
    etats, _ = _tableau(lignes, ("etat", "epics", "dossier"), _TABLEAU_ROADMAP)
    totaux = {_cle(etat): int(compte) for etat, compte, _ in etats}
    if len(totaux) != len(etats) or totaux.keys() != dict(_ETATS).keys() or any(compte < 0 for compte in totaux.values()):
        raise ValueError(f"États ou compteurs inattendus dans {_TABLEAU_ROADMAP}")
    en_cours = _liste_epics(lire_source, "en-cours", totaux["en cours"])
    a_faire = _liste_epics(lire_source, "a-faire", totaux["a faire"])
    abandonnees = _liste_epics(lire_source, "abandonnees", totaux["abandonnees"])

    totaux_table = Table(
        [[[_paragraphe(str(totaux[etat]), _COMPTE), _paragraphe(libelle, _LIBELLE)] for etat, libelle in _ETATS]],
        colWidths=[_LARGEUR / len(_ETATS)] * len(_ETATS),
        style=TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), _FOND),
            ("TOPPADDING", (0, 0), (-1, -1), 8),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 9),
        ]),
    )
    lignes_suivi = [[_paragraphe("En cours", _SECTION), _paragraphe("À faire", _SECTION)]]
    lignes_suivi.extend(
        [_paragraphe(ouverte), _paragraphe(a_prioriser)] for ouverte, a_prioriser in zip_longest(en_cours, a_faire, fillvalue="")
    )
    suivi_table = Table(
        lignes_suivi,
        colWidths=[_LARGEUR / 2] * 2,
        repeatRows=1,
        style=TableStyle([
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LINEBELOW", (0, 0), (-1, 0), 0.8, _LIGNE),
            ("LINEAFTER", (0, 0), (0, -1), 0.5, _LIGNE),
            ("BOTTOMPADDING", (0, 1), (-1, -1), 5),
        ]),
    )
    fusions = [detail for etat, _, detail in etats if _cle(etat).startswith("fusionnee") and totaux["fusionnee"]]
    blocs = [
        _paragraphe("Roadmap produit", _TITRE),
        _paragraphe("Synthèse des états d’epic issus de la roadmap commune.", _INTRO),
        totaux_table,
        Spacer(1, 18),
        suivi_table,
        Spacer(1, 18),
        _paragraphe("Abandons et fusions", _SECTION),
        *[_paragraphe(titre) for titre in (*abandonnees, *fusions)],
        Spacer(1, 12),
        _paragraphe("Les bilans des epics terminées consignent les preuves et les réserves de livraison.", _PETIT),
        _paragraphe(f"Références dans le dépôt ({_TABLEAU_ROADMAP} et ses index par état).", _PETIT),
    ]
    return _pdf("Localeo - Roadmap produit", blocs)


def rendre_parcours_e85(lire_source: Callable[[str], bytes]) -> bytes:
    """Extrait les situations, gestes et résultats observables du parcours E85."""
    source = lire_source(_E85).decode("utf-8-sig")
    section = re.search(r"^## De la création à l[’']archive\s*\n(.*?)(?=^#{1,6} |\Z)", source, re.M | re.S)
    if not section:
        raise ValueError(f"Parcours de la création à l’archive introuvable dans {_E85}")
    lignes = section[1].splitlines()
    etapes, fin = _tableau(lignes, ("situation", "informations et geste du gestionnaire", "resultat observable et suite"), _E85)

    blocs = [
        _paragraphe("Piloter une animation", _TITRE),
        _paragraphe("Parcours organisateur de la création à l’archive, extrait de la spécification E85.", _INTRO),
    ]
    for numero, (situation, geste, resultat) in enumerate(etapes, 1):
        carte = Table(
            [
                [_paragraphe(f"{numero}. {situation}", _SECTION), ""],
                [
                    [_paragraphe("Geste du gestionnaire", _ETIQUETTE), _paragraphe(geste, _CARTE_CORPS)],
                    [_paragraphe("Résultat et suite", _ETIQUETTE), _paragraphe(resultat, _CARTE_CORPS)],
                ],
            ],
            colWidths=[_LARGEUR / 2] * 2,
            style=TableStyle([
                ("SPAN", (0, 0), (1, 0)),
                ("BACKGROUND", (0, 0), (-1, 0), _FOND),
                ("BOX", (0, 0), (-1, -1), 0.6, _LIGNE),
                ("LINEAFTER", (0, 1), (0, 1), 0.5, _LIGNE),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 10),
                ("RIGHTPADDING", (0, 0), (-1, -1), 10),
                ("TOPPADDING", (0, 0), (-1, -1), 6),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
            ]),
        )
        blocs.append(KeepTogether([carte, Spacer(1, 9)]))
    precisions = "\n".join(lignes[fin:]).strip()
    if precisions:
        blocs.append(_paragraphe(precisions, _PETIT))
        blocs.append(Spacer(1, 5))
    blocs.append(_paragraphe(f"Section « De la création à l’archive » de {_E85}.", _PETIT))
    return _pdf("Localeo - Piloter une animation (E85)", blocs)
