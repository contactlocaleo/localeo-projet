# Localeo — projet transverse

Ce dépôt rassemble la connaissance produit, les décisions, les spécifications et les livrables des quatre applications Localeo. Les quatre applications et leur référentiel transverse gardent leurs historiques Git et leurs règles de livraison. Deux dépôts indépendants complètent cet ensemble pour les déploiements et la console personnelle.

Ouvrir [localeo.code-workspace](localeo.code-workspace) dans VS Code, avec les six dossiers voisins. Le workspace organise l’éditeur sans modifier les permissions des outils. Pour travailler sur plusieurs dépôts, démarrer l’agent dans un environnement autorisant explicitement les dossiers concernés.

| Dépôt | Responsabilité | Entrée locale |
|---|---|---|
| localeo-projet | Documentation, coordination, agents et skills Localéo | [Équipe de Léo](docs/organisation/equipe-agentique/README.md) · [Plan par agent](docs/organisation/equipe-agentique/plan-agents.md) · [Registre des 44 profils](docs/organisation/equipe-agentique/agents.json) · [Lots et calendrier](docs/organisation/equipe-agentique/backlog.md) |
| localeo-backend | API FastAPI, domaine, données, ERP et traitements | [README](../localeo-backend/README.md) |
| localeo-marketplace | Marketplace publique et Localeo Live | [README](../localeo-marketplace/README.md) |
| localeo-commercant | Application et PWA commerçant | [README](../localeo-commercant/README.md) |
| localeo-animation | Interface des partenaires d’animation | [README](../localeo-animation/README.md) |
| localeo-deploiement | Manifestes de déploiement DEMO et PROD | [Procédure](docs/exploitation/deploiement/preparer-livraison.md) |
| localeo-ai | Console personnelle de démonstration sous Ubuntu, dépôt privé | [Recette et démarrage](docs/organisation/equipe-agentique/recette-lot-11.md) |

- [Sommaire de la documentation](docs/README.md) et [livrables](docs/livrables.md)
- [Roadmap commune](docs/roadmap/README.md) et [spécifications](docs/specifications/INDEX.md)
- [Exploitation](docs/exploitation/INDEX.md) et [releases](releases/INDEX.md)
- [Travailler avec Codex](docs/organisation/codex.md) et [utiliser les workflows Codex](docs/organisation/utiliser-workflows-codex.md)

## Modifier la documentation

Prérequis : Git et Python dans un environnement activé. Les vérificateurs de ce dépôt utilisent la bibliothèque standard. Le hook de contexte Codex utilise également Node.

Éditer les sources dans ce dépôt. Les contrats OpenAPI documentaires du backend sont également centralisés ici ; leurs générateurs restent dans le backend. Les lecteurs de l’ERP et les outils juridiques utilisent directement ce dépôt voisin ou la racine définie par `LOCALEO_DOCUMENTATION_ROOT`.

```console
python scripts/sync_documentation.py --check-sources
python scripts/check_guidance.py
```

Pour un changement des outils, ajouter leurs tests ciblés. Les contrôles `python scripts/check_workspace.py` et `python -m unittest discover -s tests` vérifient respectivement les cinq racines Git et l’ensemble des outils/corpus locaux. Le contrôle des destinations historiques est séparé : `python scripts/check_workspace.py --historical-migration` ; ses absences peuvent correspondre à des retraits ultérieurs légitimes. Ne pas confondre un contrôle de liens réussi avec une validation métier.

Pour livrer le backend seul, préparer un bundle non versionné puis vérifier ses empreintes. Les commandes, chemins et modalités de déploiement sont dans le [guide de documentation centralisée](docs/exploitation/deploiement/reference-documentation-centralisee.md). Le synchroniseur refuse d’écraser un bundle modifié localement. La CI backend teste les lecteurs et le contrôle d’intégrité sur des fixtures indépendantes ; le bundle réel se vérifie lors de la préparation du déploiement.

## Livrer une évolution

Identifier les applications affectées dans la spécification ; garder les détails propres à chaque moteur ou interface dans le même dossier métier. Réutiliser les identifiants d’arbitrage existants. Vérifier séparément chaque dépôt concerné. Si des commits sont demandés, les créer par dépôt. Pour DEMO et PROD, renseigner les SHA dans un manifeste. Pour TEST, suivre le [parcours direct sur Render](docs/exploitation/deploiement/deployer-localeo-github-actions.md#déploiement-direct-sur-test). Un commit local ne constitue ni un push ni un déploiement. Aucun sous-module ni dépôt Git parent n’est requis.

[repositories.json](repositories.json) décrit les chemins relatifs et les commandes. [Le manifeste initial](releases/reorganisation-2026-09-18.json) enregistre les HEAD avant réorganisation ; il ne représente pas une release déployée.
