"""Publier une sélection documentaire depuis le dernier commit local de main."""

from __future__ import annotations

import argparse
from contextlib import contextmanager, nullcontext
from dataclasses import dataclass
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import subprocess
import sys
import tempfile


REPO = Path(__file__).resolve().parents[1]
REF = "refs/heads/main"
PRODUIT = PurePosixPath("05_Produit_et_production")
GUIDES = PRODUIT / "Guides_utilisateurs"
RESSOURCES = PRODUIT / "Modeles_de_parcours_et_ressources"
EXPLOITATION = PRODUIT / "Evolutions_et_documentation_technique/Exploitation_interne"
FORMATION = PurePosixPath("08_Equipe_et_coordination/04_Accueil_et_passations/06_Formation")
PILOTAGE = PurePosixPath("01_Gestion_et_pilotage/Objectifs_et_plans_d_action")
JURIDIQUE = PurePosixPath("02_Juridique_et_administration/CGV_modeles_de_contrats_et_RGPD")
CATALOGUE = "docs/juridique/publication/catalogue.json"

PDF_DIRECTS = (
    (GUIDES / "Guide quotidien Localeo Pro.pdf",
     "docs/produit/formation/commercant/guide-quotidien-localeo-commercant.pdf"),
    (GUIDES / "Guide quotidien Localeo Animation.pdf",
     "docs/produit/formation/animation/guide-quotidien-localeo-animation.pdf"),
    (RESSOURCES / "Book UX Localeo Live.pdf",
     "ateliers/ux-workshops/localeo-live/2026-12-08/Book-UX-Localeo-Live-V2.pdf"),
    (FORMATION / "Guide de formation back-office Localeo.pdf",
     "docs/exploitation/guides-pdf/localeo_ops_backoffice_localeo_guide_formation.pdf"),
    (EXPLOITATION / "Aide opérationnelle back-office.pdf",
     "docs/exploitation/guides-pdf/localeo_ops_backoffice_aide_operationnelle.pdf"),
    (EXPLOITATION / "Mode secours téléphonique.pdf",
     "docs/exploitation/guides-pdf/localeo_ops_mode_secours_telephonique.pdf"),
    (EXPLOITATION / "Guide d’exploitation de la plateforme.pdf",
     "docs/exploitation/guides-pdf/localeo_ops_exploitation.pdf"),
    (EXPLOITATION / "Ordonnancement des batchs.pdf",
     "docs/exploitation/guides-pdf/localeo_ops_ordonnancement_batchs.pdf"),
)

# Identifiants du catalogue et noms durables des copies de consultation.
PDF_JURIDIQUES = {
    "mentions-legales": ("communs", "Mentions légales.pdf"),
    "confidentialite": ("communs", "Politique de confidentialité.pdf"),
    "cookies": ("communs", "Politique de cookies.pdf"),
    "accessibilite": ("communs", "Déclaration d’accessibilité.pdf"),
    "cgv-marketplace": ("marketplace", "CGV Localeo Marketplace.pdf"),
    "retractation-marketplace": ("marketplace", "Formulaire de rétractation Marketplace.pdf"),
    "cgu-live": ("live", "CGU Localeo Live.pdf"),
    "confidentialite-live": ("live", "Notice de confidentialité Localeo Live.pdf"),
    "contrat-commercant": ("commercant", "Contrat type Localeo Pro avec fiche prestations.pdf"),
    "conditions-animation": ("animation", "Conditions particulières Localeo Animation.pdf"),
    "donnees-animation": ("animation", "Annexe de protection des données Localeo Animation.pdf"),
    "reglement-animation": ("animation", "Règlement type des animations locales.pdf"),
}


@dataclass(frozen=True)
class Publication:
    destination: PurePosixPath
    source: str
    contenu: bytes
    version: str | None = None

    @property
    def empreinte(self) -> str:
        return sha256(self.contenu)


def sha256(contenu: bytes) -> str:
    return hashlib.sha256(contenu).hexdigest()


def git(repo: Path, *arguments: str) -> bytes:
    options = subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0
    resultat = subprocess.run(["git", "-C", str(repo), *arguments], capture_output=True,
                              check=False, creationflags=options)
    if resultat.returncode:
        detail = resultat.stderr.decode("utf-8", errors="replace").strip()
        raise ValueError(f"Git ne peut pas lire {arguments[-1]} dans {repo}. {detail}")
    return resultat.stdout


def lecteur_commit(repo: Path, revision: str):
    # La tâche Windows sans console lit les noms Unicode via ls-tree -z.
    # Les seuls arguments passés à cat-file sont ensuite des identifiants ASCII.
    blobs = {}
    for ligne in git(repo, "ls-tree", "-r", "-z", revision).split(b"\0"):
        if not ligne:
            continue
        informations, chemin = ligne.split(b"\t", 1)
        mode, genre, objet = informations.split()
        if genre == b"blob" and mode in {b"100644", b"100755"}:
            blobs[chemin.decode("utf-8")] = objet.decode("ascii")

    def lire(chemin: str) -> bytes:
        if chemin not in blobs:
            raise ValueError(f"Source absente du commit {revision[:10]} : {chemin}")
        return git(repo, "cat-file", "blob", blobs[chemin])

    return lire


def publications(lire_source) -> list[Publication]:
    from exports_documentaires_drive import rendre_parcours_e85, rendre_roadmap

    resultat = [Publication(chemin, source, lire_source(source)) for chemin, source in PDF_DIRECTS]
    catalogue = json.loads(lire_source(CATALOGUE))
    documents = catalogue["documents"]
    par_identifiant = {document["id"]: document for document in documents}
    if catalogue["schema_version"] != 1 or len(par_identifiant) != len(documents):
        raise ValueError("Catalogue juridique invalide ou identifiants en double")
    for identifiant, (dossier, nom) in PDF_JURIDIQUES.items():
        document = par_identifiant.get(identifiant)
        if document is None:
            raise ValueError(f"Document juridique absent du catalogue : {identifiant}")
        chemin = PurePosixPath(document["source"])
        if (len(chemin.parts) != 2 or chemin.parts[0] != dossier or chemin.suffix.lower() != ".pdf"
                or "\\" in document["source"] or ".." in chemin.parts):
            raise ValueError(f"Source juridique inattendue : {identifiant}")
        source = (PurePosixPath("docs/juridique") / chemin).as_posix()
        fichier = Publication(JURIDIQUE / nom, source, lire_source(source), document["version"])
        if fichier.empreinte != document["pdf_sha256"]:
            raise ValueError(f"Empreinte juridique différente du catalogue : {identifiant}")
        resultat.append(fichier)

    resultat.extend((
        Publication(PILOTAGE / "Roadmap Localeo - synthèse des epics.pdf",
                    "docs/roadmap/README.md", rendre_roadmap(lire_source)),
        Publication(RESSOURCES / "E85 - Parcours organisateur Localeo Animation.pdf",
                    "docs/specifications/epic-85-parcours-organisateur/README.md", rendre_parcours_e85(lire_source)),
    ))
    destinations = {fichier.destination for fichier in resultat}
    if len(destinations) != len(resultat):
        raise ValueError("Noms de publication en double")
    for fichier in resultat:
        if not fichier.contenu.startswith(b"%PDF-") or b"%%EOF" not in fichier.contenu[-1024:]:
            raise ValueError(f"PDF illisible : {fichier.source}")
    return resultat


def ecrire_atomiquement(cible: Path, contenu: bytes, temporaire: Path) -> None:
    fichier = tempfile.NamedTemporaryFile(dir=temporaire, delete=False)
    staging = Path(fichier.name)
    try:
        with fichier:
            fichier.write(contenu)
            fichier.flush()
            os.fsync(fichier.fileno())
        os.replace(staging, cible)
    finally:
        staging.unlink(missing_ok=True)


def ecrire_json(cible: Path, contenu: dict) -> None:
    donnees = json.dumps(contenu, ensure_ascii=False, indent=2) + "\n"
    ecrire_atomiquement(cible, donnees.encode("utf-8"), cible.parent)


@contextmanager
def verrou(cible: Path):
    with cible.open("a+b") as fichier:
        fichier.seek(0)
        if os.name == "nt":
            import msvcrt

            msvcrt.locking(fichier.fileno(), msvcrt.LK_NBLCK, 1)
        else:
            import fcntl

            fcntl.flock(fichier.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        yield


def lire_etat(cible: Path) -> dict:
    if not cible.exists():
        return {"schema_version": 1, "fichiers": {}}
    etat = json.loads(cible.read_bytes())
    if etat["schema_version"] != 1 or not isinstance(etat["fichiers"], dict):
        raise ValueError("État local de synchronisation invalide")
    return etat


def cible_locale(racine: Path, relatif: PurePosixPath) -> Path:
    cible = racine.joinpath(*relatif.parts)
    if cible.resolve() != cible or not cible.is_relative_to(racine):
        raise ValueError(f"Destination Drive redirigée : {relatif}")
    dossier = cible.parent
    if dossier.is_dir():
        return cible
    if relatif.parent == EXPLOITATION and dossier.parent.is_dir() and not dossier.exists():
        return cible
    raise ValueError(f"Dossier Drive absent : {relatif.parent}")


def synchroniser(drive: Path, dossier_etat: Path, documents: list[Publication], appliquer: bool) -> list[dict]:
    chemin_etat = dossier_etat / "fichiers.json"
    etat = lire_etat(chemin_etat)
    connus = etat["fichiers"]
    actions = []
    for document in documents:
        relatif = document.destination.as_posix()
        empreinte = document.empreinte
        action = {"destination": relatif, "source": document.source, "sha256": empreinte,
                  "md5": hashlib.md5(document.contenu, usedforsecurity=False).hexdigest(),
                  "octets": len(document.contenu)}
        if document.version:
            action["version"] = document.version
        actions.append(action)
        try:
            cible = cible_locale(drive, document.destination)
            actuelle = sha256(cible.read_bytes()) if cible.exists() else None
            dernier = connus.get(relatif, {})
            if actuelle == empreinte:
                action["statut"] = "identique"
            elif actuelle is None:
                action["statut"] = "créer"
            elif actuelle in {dernier.get("sha256"), dernier.get("en_cours")}:
                action["statut"] = "actualiser"
            else:
                raise ValueError("Copie Drive modifiée en dehors de la synchronisation")
            if not appliquer:
                continue
            if action["statut"] != "identique":
                # En cas d'interruption, reconnaître l'ancienne copie et celle qui allait la remplacer.
                connus[relatif] = {"sha256": actuelle, "en_cours": empreinte}
                ecrire_json(chemin_etat, etat)
                cible.parent.mkdir(exist_ok=True)
                ecrire_atomiquement(cible, document.contenu, dossier_etat)
                if sha256(cible.read_bytes()) != empreinte:
                    raise ValueError("Empreinte locale différente après copie")
            if connus.get(relatif) != {"sha256": empreinte}:
                connus[relatif] = {"sha256": empreinte}
                ecrire_json(chemin_etat, etat)
        except (OSError, ValueError) as erreur:
            action.update(statut="bloqué", erreur=str(erreur))
    return actions


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--drive-root", type=Path, required=True, help="Dossier 10_LOCALEO synchronisé par Drive")
    parser.add_argument("--state-dir", type=Path, required=True, help="État local hors de Drive, sur le même volume")
    parser.add_argument("--apply", action="store_true", help="Publier les PDF. Sans cette option, simuler.")
    args = parser.parse_args(argv)
    drive, etat = args.drive_root.resolve(), args.state_dir.resolve()

    rapport = {"date_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
               "mode": "publication" if args.apply else "simulation", "reference": REF}
    try:
        if not drive.is_dir() or drive.name.casefold() != "10_localeo" or etat.is_relative_to(drive):
            raise ValueError("Dossier 10_LOCALEO absent ou état local situé dans Drive")
        if args.apply:
            etat.mkdir(parents=True, exist_ok=True)
            if drive.stat().st_dev != etat.stat().st_dev:
                raise ValueError("L’état local doit être sur le même volume que 10_LOCALEO pour les copies atomiques")
        with verrou(etat / "publication.lock") if args.apply else nullcontext():
            try:
                revision = git(REPO, "rev-parse", "--verify", f"{REF}^{{commit}}").decode().strip()
                rapport["commit"] = revision
                documents = publications(lecteur_commit(REPO, revision))
                rapport["fichiers"] = synchroniser(drive, etat, documents, appliquer=args.apply)
            except (OSError, ValueError, ImportError, KeyError) as erreur:
                rapport["erreur"] = str(erreur)
            if args.apply:
                ecrire_json(etat / "dernier-passage.json", rapport)
    except (OSError, ValueError) as erreur:
        rapport["erreur"] = str(erreur)
    if sys.stdout is not None:
        print(json.dumps(rapport, ensure_ascii=False, indent=2))
    return int("erreur" in rapport or any(item["statut"] == "bloqué" for item in rapport.get("fichiers", [])))


if __name__ == "__main__":
    sys.exit(main())
