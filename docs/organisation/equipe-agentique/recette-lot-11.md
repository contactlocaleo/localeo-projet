# LOT-11 · Première recette de la console personnelle

[Programme](README.md) · [Backlog](backlog.md#lot-11) · [Démarrage](demarrage-localeo-ai.md) · [Scénarios](missions.md)

## Livraison locale

Codex a réalisé la démonstration pour AG-10 Pilotéo — Responsable de réalisation. Référence documentaire `4ebad7e`. Dépôt neuf `/home/localeo/Projets/Localeo/localeo-ai`, branche locale `feat/lot-11-console-personnelle`, premier commit `be8ecc861783` sur le dépôt privé. La recette porte sur cette version du code. Le workspace permet d’ouvrir les deux projets côte à côte.

- **OA-11.1** — Serveur Python de la bibliothèque standard sur la boucle locale IPv4. L’ouverture exige le fichier privé régénéré au démarrage puis un cookie de session. Le catalogue des 44 responsabilités provient du fichier [roles.md](roles.md). Les autorisations et affectations sont fictives.
- **OA-11.2** — SQLite version 2, migrations dans `migrations/`, contrôles et sauvegarde dans `storage.py`. Le serveur refuse une seconde instance sur la même base. Une transaction lie la version relue, l’équipe figée, la mission unique et le journal. Le répertoire `var/` est exclu de Git.
- **OA-11.3** — Vue mixte, filtre de portefeuille, fiche et arbitrage, journal, entretien guidé au clavier, formulaire et huit modèles. Un seul brouillon actif, confirmation explicite, suspension, reprise et synthèse fictive. Le README de `localeo-ai` décrit le lancement et la restauration sur une copie.

## Vérifications réalisées

Edge sans fenêtre sous Windows, serveur de recette Ubuntu sur `127.0.0.1:8766`, base distincte `var/recette/localeo-ai.sqlite3`. Essais aux largeurs de 1 260 et 390 pixels, hauteur de 890 pixels. Vérification du débordement horizontal lors des transitions. Il s’agit d’un affichage étroit simulé sur le poste, sans téléphone ni accès distant.

| Critère | Manipulation | Résultat observé |
|---|---|---|
| CA-11.1 · M13 | Corriger l’idée, préciser le public, enregistrer, recharger, différer les deux autres réponses et clore à la reformulation. | Le public et l’idée corrigée sont retrouvés. Aucun brouillon actif après clôture, nombre de missions inchangé. |
| CA-11.1 · M14 | Conversation, formulaire, aperçu et application d’un modèle, relecture puis modification du livrable. Confirmer l’ancienne et deux fois la nouvelle révision. | Besoin préservé. Refus HTTP 409 de la version obsolète. Une seule nouvelle mission, même identifiant renvoyé. Une décision fictive sur le retour en boutique est également enregistrée. |
| CA-11.1 · M17 | Suspendre, rouvrir dans le navigateur, reprendre et terminer. Interrompre ensuite le processus de recette pendant M003 et M002, puis relancer sur la même base. | Les deux missions en cours passent de la version 2 à la version 3. Journal observé pour chacune : en file → en cours → à vérifier → suspendue après vérification → reprise → suspendue. La reprise directe est indisponible avant vérification. |
| CA-11.2 · Isolation | Ouvrir depuis le fichier privé. Tester une autre session, un hôte incorrect, une origine étrangère et une tentative d’accès aux fichiers privés. | Lecture et commande sans session refusées (401), hôte et origine refusés (403), fichiers privés hors des routes HTTP (404). Les seules transitions sont simulées, sans appel au moteur, GitHub, microphone, e-mail ou service métier. |

Depuis la racine Ubuntu de `localeo-ai`, lancer `python3 -B -m unittest discover -s tests -v`. Les douze tests de `tests/test_demo.py` ont réussi sur bases temporaires. Huit confirmations concurrentes produisent une mission et un premier événement. L’échec provoqué de l’écriture du journal annule toute la commande. La migration depuis la version 1 conserve une sauvegarde. La restauration sur un nouveau chemin restitue les mêmes missions, décisions et événements. Une divergence volontaire du dernier état et du journal empêche le démarrage.

## Portée

Le serveur de recette a été arrêté. La démo personnelle utilise le port 8765 et une autre base. L’accès dépend de la confidentialité du compte système, du fichier d’ouverture et de la session du navigateur. Les essais ne couvrent pas deux personnes partageant le même compte système. Données fictives uniquement, sans purge automatique. La collecte audio, le dialogue IA, l’orchestration, la publication et le service permanent restent hors de cette livraison.
