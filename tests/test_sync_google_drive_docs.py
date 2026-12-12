from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from scripts import sync_google_drive_docs as sync


class TestSynchronisationDrive(unittest.TestCase):
    def setUp(self):
        environnement = TemporaryDirectory()
        self.addCleanup(environnement.cleanup)
        racine = Path(environnement.name).resolve()
        self.drive = racine / "10_LOCALEO"
        self.etat = racine / "etat"
        self.etat.mkdir()
        self.relatif = sync.GUIDES / "Guide quotidien Localeo Pro.pdf"
        self.cible = self.drive.joinpath(*self.relatif.parts)
        self.cible.parent.mkdir(parents=True)

    def publier(self, contenu=b"version une", appliquer=True):
        document = sync.Publication(self.relatif, "docs/guide.pdf", contenu)
        return sync.synchroniser(self.drive, self.etat, [document], appliquer)[0]["statut"]

    def test_simulation_sans_ecriture(self):
        self.assertEqual(self.publier(appliquer=False), "créer")
        self.assertFalse(self.cible.exists())
        self.assertEqual(list(self.etat.iterdir()), [])

    def test_creation_mise_a_jour_et_passage_identique(self):
        self.assertEqual(self.publier(), "créer")
        self.assertEqual(self.publier(b"version deux"), "actualiser")
        self.assertEqual(self.publier(b"version deux"), "identique")
        self.assertEqual(self.cible.read_bytes(), b"version deux")

    def test_copie_modifiee_protegee_et_autre_document_traite(self):
        self.publier()
        self.cible.write_bytes(b"modification Drive")
        autre = sync.GUIDES / "Guide quotidien Localeo Animation.pdf"
        documents = [sync.Publication(self.relatif, "docs/guide.pdf", b"version deux"),
                     sync.Publication(autre, "docs/animation.pdf", b"guide Animation")]
        rapport = sync.synchroniser(self.drive, self.etat, documents, True)
        self.assertEqual([ligne["statut"] for ligne in rapport], ["bloqué", "créer"])
        self.assertEqual(self.cible.read_bytes(), b"modification Drive")

    def test_interruption_de_la_copie_reprise_sans_ecrasement_partiel(self):
        self.publier()
        ecriture = sync.ecrire_atomiquement

        def simuler_erreur(cible, contenu, temporaire):
            if cible == self.cible:
                raise OSError("fichier indisponible")
            ecriture(cible, contenu, temporaire)

        with patch.object(sync, "ecrire_atomiquement", side_effect=simuler_erreur):
            self.assertEqual(self.publier(b"version deux"), "bloqué")
        self.assertEqual(self.cible.read_bytes(), b"version une")
        self.assertEqual(self.publier(b"version deux"), "actualiser")

    def test_seul_le_nouveau_sous_dossier_exploitation_est_cree(self):
        exploitation = self.drive.joinpath(*sync.EXPLOITATION.parts)
        exploitation.parent.mkdir()
        nouveau = sync.Publication(sync.EXPLOITATION / "Mode secours.pdf", "docs/guide.pdf", b"guide Ops")
        inconnu = sync.Publication(sync.PRODUIT / "Dossier absent/Autre guide.pdf", "docs/autre.pdf", b"autre")
        rapport = sync.synchroniser(self.drive, self.etat, [nouveau, inconnu], True)
        self.assertEqual([ligne["statut"] for ligne in rapport], ["créer", "bloqué"])
        self.assertTrue(exploitation.is_dir())
        self.assertFalse((exploitation.parent.parent / "Dossier absent").exists())

    def test_lecture_git_du_nom_accentue_par_identifiant_de_blob(self):
        chemin = "docs/juridique/live/Conditions Générales d'Utilisation.pdf"
        entree = b"100644 blob abcd\t" + chemin.encode("utf-8") + b"\0"
        depot = self.drive.parent
        with patch.object(sync, "git", side_effect=[entree, b"contenu PDF"]) as commande:
            lire = sync.lecteur_commit(depot, "revision")
            self.assertEqual(lire(chemin), b"contenu PDF")
        commande.assert_called_with(depot, "cat-file", "blob", "abcd")
