---
name: localeo-preparer-deploiement
description: Préparer une release Localeo avec promotion Git, revue de configuration, note de version et dossier publié. Remettre les paramètres de lancement GitHub Actions pour DEMO ou PROD, ou les références Render pour TEST.
---

# Préparer une release Localeo

Lire le [guide transverse](../../../AGENTS.md) et le [parcours simple de livraison](../../../docs/exploitation/deploiement/deployer-localeo-github-actions.md#parcours-simple-test-demo-et-prod). Sélectionner les procédures des applications concernées dans l'[index exploitation](../../../docs/exploitation/INDEX.md).

## Fixer la cible et le périmètre

Demander l’environnement si l’utilisateur n’a pas explicitement indiqué TEST, DEMO ou PROD pour cette release. Déterminer les applications à livrer parmi Backend, Marketplace et Live, Animation et Commerçant. Inclure les services que l’utilisateur veut relivrer, même s’ils servent déjà le SHA candidat.

La demande de préparation complète couvre les commits et push nécessaires au dossier, puis la remise des paramètres à l’opérateur qui lance le déploiement. Une demande limitée au manifeste, à une revue locale ou à une étape isolée garde son périmètre. L'invocation explicite de [localeo-deployer en mode plan](../localeo-deployer/SKILL.md) produit un diagnostic et un rapport local ignoré, avec les décisions de clôture à signaler. Pendant la préparation, Render et PostgreSQL sont consultés en lecture seule. Les valeurs TARGET restent dans des fichiers privés et l’opérateur renseigne les secrets et la révision approuvée de l’exécuteur.

Pour DEMO et PROD, GitHub Actions exécute la sauvegarde PostgreSQL, l’application des valeurs TARGET, les migrations et le déploiement des services. Avec le backend, le job `backup` crée l’export au lancement et attend qu’il soit prêt avant les écritures. L’opération de sauvegarde appartient au workflow. [Sauvegarde et reprise](../../../docs/exploitation/deploiement/deployer-localeo-github-actions.md#5-sauvegarder-postgresql-et-préparer-la-reprise)

Pour une fonctionnalité suivie par une fiche d'epic, exécuter `python scripts/quality.py check-epic --lot <fiche> --phase dossier` sur les versions acceptées sur TEST, avant de générer le dossier DEMO ou PROD. Renouveler les preuves affectées si le lot ou son contenu change. [Mode opératoire de la fiche du lot](../../../docs/organisation/utiliser-workflows-codex.md#tenir-et-vérifier-la-fiche-du-lot)

## Relever les versions, examiner les epics et promouvoir les branches

1. Relever les SHA complets des `main` distants, des branches de livraison et des versions réellement servies par Render. Comparer les versions servies aux candidats pour identifier le lot. Signaler les changements locaux. Vérifier l’effet d’un push sur TEST avant de publier les commits locaux compris dans le lot. Si le push déclenche un déploiement, rendre cet effet visible à l’opérateur et attendre son action explicite.
2. Rapprocher le lot de la [roadmap commune](../../../docs/roadmap/README.md). Pour chaque epic ouverte incluse, présenter son numéro, titre, statut, applications, preuves et couverture partielle ou complète. Signaler les rattachements incertains. Pour un dossier DEMO ou PROD, reprendre la décision de clôture déjà donnée pour le lot ou la demander avant de générer la demande ou le dossier de préparation complète. Appliquer [localeo-cloturer-epic](../localeo-cloturer-epic/SKILL.md) aux epics choisies dans ce parcours et consigner les verdicts. La clôture forcée exige une demande explicite.
3. Pour une release complète sur DEMO ou PROD, vérifier le déclenchement manuel des services et le delta complet de `main` avant le push de promotion. Demander un arbitrage si la fusion élargit sensiblement le périmètre demandé. Les pushes de préparation portent sur les branches à déclenchement manuel. Dans chaque dépôt applicatif sélectionné, fusionner le `main` publié dans `demo` ou `prod` selon la cible et pousser la branche résultante. Utiliser un arbre propre ou un worktree isolé. Conserver l’historique de la cible et utiliser un push normal. Si `main` est déjà intégré, relever le SHA existant.
4. Relire les SHA distants après le push et vérifier l’inclusion du `main` attendu et le contenu du résultat. Expliquer tout écart de contenu propre à la cible. Un commit de fusion peut donner à la branche de livraison un SHA différent alors que les arbres sont identiques.

Pour TEST, la branche source et cible est `main`. Vérifier les commits publiés et préparer le [parcours direct Render](../../../docs/exploitation/deploiement/deployer-localeo-github-actions.md#déploiement-direct-sur-test). Remettre la note, les services, les SHA et les paramètres de lancement Render. Les dossiers avec manifeste et le formulaire GitHub Actions sont réservés à DEMO et PROD.

## Comparer la configuration

Comparer les clés lues aux SHA candidats et aux SHA servis, y compris les lectures directes, les clés construites dynamiquement et les changements de valeur par défaut. Confronter les écarts aux variables présentes dans l’environnement. Utiliser le [collecteur de configuration Render](../../../docs/exploitation/deploiement/preparer-manifeste-render.md#lecture-des-noms-de-variables-render) et l’option `--deployed-shas` pour compléter la preuve. Une clé d’exemple, une clé inactive et une clé requise par le code appellent des traitements différents.

Pour chaque évolution ou correctif qui introduit un besoin, relever la clé, le service, la justification et la valeur non sensible proposée ou l’arbitrage restant. Consulter la configuration privée de référence si elle est accessible. Conserver les valeurs PROD propres à leur environnement et gérer les secrets dans le stockage privé prévu. Pour DEMO ou PROD, préparer un `TARGET_*_ENV_JSON` privé par service sélectionné. `{}` conserve la configuration actuelle. Les valeurs TARGET restent dans le stockage privé et les clés omises sont conservées sur Render.

## Écrire et publier la note de version

Créer ou actualiser la note Markdown du lot dans `localeo-projet/releases/` et la référencer dans [l’index des releases](../../../releases/INDEX.md). Reprendre le delta entre les versions servies et les SHA retenus. Donner la cible, les applications, les changements et correctifs visibles, les preuves, les points de configuration et migration et les réserves. Les décisions de clôture des epics figurent dans la note ou dans le dossier.

Pour Animation et Commerçant, vérifier la concordance des PDF canoniques et embarqués ainsi que les preuves d’accès dans les applications selon la [maintenance des guides](../../../docs/organisation/maintenance-guides-utilisateurs.md). Pour une release complète, commiter et pousser la note et les modifications documentaires du lot sur `main` de `localeo-projet`, puis relever le SHA documentaire exact. Inscrire les références du manifeste et de l’exécuteur dans la fiche de lancement après publication.

## Générer, vérifier et publier le dossier DEMO ou PROD

1. Revérifier les SHA finaux des applications et du Projet. Reprendre l’examen des epics si le périmètre a changé. Construire et vérifier le bundle documentaire nécessaire. Les checkouts utilisés par le préparateur suivent les chemins de [`repositories.json`](../../../repositories.json), avec `--root` pour un workspace isolé. Aux SHA retenus, lancer `scripts/prepare_render_release.py init`, vérifier les SHA de `request.json` et générer le manifeste avec `plan`. Quand le backend est inclus, relever l’identité de la base et le registre réel des migrations en lecture. Ces deux éléments font partie des contrôles bloquants du manifeste. Les reçus facultatifs CI, DNS, Render et qualité enrichissent le rapport et y gardent leur résultat ou leur absence explicite.
2. Vérifier que l’ordre des jobs GitHub Actions est compatible avec le schéma et les versions réellement servies. Si une migration ou une fermeture d’écrivains exige une bascule avant la fin des migrations, préparer le [dossier avec une phase intermédiaire](../../../docs/exploitation/deploiement/preparer-manifeste-render.md#déploiement-avec-une-phase-intermédiaire). Vérifier que la révision approuvée de l’exécuteur prend en charge ce plan, puis consigner les preuves techniques et les contrôles que l’opérateur doit constater pendant le run. Pour un dossier standard, une compatibilité préalable exigée doit être prouvée avant publication.
3. Assembler la note, les SHA, le manifeste et son empreinte, les preuves utiles, les liens vers les fichiers de configuration privés et l’ordre des opérations. Le [dossier de préparation](../../../docs/exploitation/deploiement/preparer-livraison.md) précise les preuves, la reprise et la recette.
4. Vérifier l’intégrité du manifeste avec `prepare_render_release.py verify`. Le statut `prepared_for_review` atteste les contrôles bloquants du préparateur. Pour une release complète, vérifier aussi les prérequis de publication et garder la preuve de la revue `production_isolation` dans le dossier privé en PROD. Dans `localeo-deploiement`, commiter les octets exacts dans `dossiers/<manifest_sha256>.json` sur `main` et pousser via le canal Git autorisé pour la cible. Si l’isolation réserve cette écriture à l’opérateur, lui remettre le manifeste vérifié. Après le push, vérifier sur GitHub le commit du fichier, son empreinte et la tête de `main`. [Publication du dossier](../../../docs/exploitation/deploiement/installer-executeur-deploiement.md#3-fixer-le-dossier-et-la-révision-autorisés)

## Remettre les paramètres de lancement

Donner les liens vers la note, le dossier et le workflow, les SHA à livrer et l’expiration du manifeste. Présenter les valeurs exactes dans ce tableau pour une publication DEMO ou PROD vérifiée. Remplacer `<PREFIX>` par `DEMO` ou `PROD` dans les noms des secrets.

| Emplacement | Champ | Valeur |
| --- | --- | --- |
| GitHub Actions | Branche | `main` |
| GitHub Actions | `environment` | `demo` ou `prod` selon la demande |
| GitHub Actions | `dossier_ref` | SHA complet du commit qui contient le manifeste publié |
| GitHub Actions | `manifest_sha256` | SHA256 des octets publiés du manifeste |
| GitHub Actions | `production_confirmation` | Vide pour DEMO ou `DEPLOY_PROD:<manifest_sha256>` pour PROD |
| Variable GitHub | `DEMO_APPROVED_EXECUTOR_SHA` ou `PROD_APPROVED_EXECUTOR_SHA` | SHA complet de `main` relevé après publication |
| Secrets GitHub | `<PREFIX>_TARGET_RENDER_ENV_JSON`, `<PREFIX>_TARGET_MARKETPLACE_ENV_JSON`, `<PREFIX>_TARGET_ANIMATION_ENV_JSON`, `<PREFIX>_TARGET_COMMERCANT_ENV_JSON` selon le périmètre | Liens vers les fichiers privés préparés |

Remettre cette fiche à l’opérateur habilité pour l’approbation de la révision de l’exécuteur et le lancement du workflow. Pour une bascule intermédiaire, joindre les conditions de confirmation et de réouverture que l’opérateur vérifiera pendant la fenêtre. Avec le backend, les jobs `backup` et `migrate` prennent en charge la sauvegarde et le registre au lancement. Pour une livraison d’interfaces seules, le workflow réserve puis déploie les services sélectionnés. Si la préparation reste bloquée, indiquer le prérequis et laisser en attente les paramètres de publication concernés. Relire les SHA des branches si elles avancent avant le lancement.
