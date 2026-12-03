---
name: localeo-preparer-deploiement
description: Préparer une livraison Localeo vérifiable sur DEMO ou PROD, avec versions, configuration TARGET et migrations. Pour TEST, appliquer le parcours direct Render.
---

# Préparer une livraison Localeo

Lire le [guide transverse](../../../AGENTS.md) et le [parcours simple de livraison](../../../docs/exploitation/deploiement/deployer-localeo-github-actions.md#parcours-simple-test-demo-et-prod). Examiner uniquement les procédures des applications sélectionnées dans l'[index exploitation](../../../docs/exploitation/INDEX.md).

Pour TEST, utiliser le [déploiement direct dans Render](../../../docs/exploitation/deploiement/deployer-localeo-github-actions.md#déploiement-direct-sur-test). Appliquer les étapes de dossier ci-dessous aux livraisons DEMO et PROD.

## Examiner les epics avant de générer le dossier

1. Faire préciser ou déduire de la demande l'environnement (`demo` ou `prod`) et le sous-ensemble de `backend`, `marketplace`, `animation`, `commercant`. Relever les SHA candidats complets dans les dépôts Git indépendants et vérifier qu'ils correspondent aux sources propres. Ne pas qualifier de livrée une modification non committée.
2. Comparer les SHA candidats aux dernières versions effectivement déployées sur la cible et rapprocher les changements committés de la [roadmap commune](../../../docs/roadmap/README.md). Présenter à l'utilisateur les epics ouvertes comprises dans la livraison avec leur numéro, titre, statut, applications concernées et références qui prouvent leur inclusion. Préciser si la livraison couvre toute l'epic ou une partie. Signaler les inclusions qui restent à vérifier si une version déployée ou un rattachement manque.
3. Si des epics ouvertes sont comprises dans la livraison, obtenir la décision de l'utilisateur sur celles à clôturer avant de lancer `prepare_render_release.py init` ou de créer le dossier. Si sa décision reste à préciser, lui demander lesquelles il souhaite clôturer et attendre sa réponse.

   Appliquer [localeo-cloturer-epic](../localeo-cloturer-epic/SKILL.md) aux epics désignées, avec les versions candidates comme référence. Une demande explicite de forcer la clôture déclenche la clôture forcée prévue par ce skill. Restituer les verdicts et reporter dans le dossier les réserves qui touchent la livraison.

   Reprendre la préparation après les clôtures et vérifications autorisées ou si l'utilisateur choisit de poursuivre avec les epics ouvertes. Si aucune epic ouverte n'a été identifiée, communiquer le résultat et les limites éventuelles, puis poursuivre.

## Générer le dossier de déploiement

Dans `localeo-deploiement`, travailler exclusivement sur `main`. Pour une
[publication autorisée](../../../docs/exploitation/deploiement/installer-executeur-deploiement.md#3-fixer-le-dossier-et-la-révision-autorisés),
versionner le manifeste sur cette branche. Relever le commit du manifeste
pour `dossier_ref` et le SHA courant de `main` sur GitHub après le push pour
l’approbation de l’exécuteur.

1. Revérifier les SHA des applications et du dépôt Projet après les éventuels commits autorisés. Si le périmètre de livraison change, reprendre l'examen des epics avant de générer le dossier. Une clôture encore non committée dans Projet bloque la validation de la révision documentaire dans le dossier.
2. Générer `request.json` avec `prepare_render_release.py init`, puis le manifeste avec `prepare_render_release.py plan`. Si backend est retenu, fournir dans `--evidence` l'identité de la base et le registre réel des migrations pour calculer le plan ; ne pas inventer ces observations. Les reçus CI, DNS, Render et les rapports qualité locaux peuvent enrichir le dossier mais ne bloquent pas le parcours simple. Consigner explicitement leurs échecs ou absences.
3. Préparer un `TARGET_*_ENV_JSON` privé par service sélectionné, complet ou partiel ; `{}` signifie aucun changement. Comparer les clés lues par les sources de configuration de chaque commit candidat à celles de la version déjà livrée, y compris les lectures directes de variables dans le code applicatif. Distinguer une clé réellement utilisée d'un exemple historique. Pour chaque clé nouvelle, consulter les fichiers privés de l'environnement de référence s'ils existent, conserver une valeur PROD déjà présente, et ne déduire une autre valeur que du code ou du domaine cible avec sa justification. Ne pas recopier automatiquement les secrets ou identifiants cryptographiques d'un environnement à l'autre. Produire une revue des valeurs non secrètes proposées, des valeurs restées inactives et des décisions nécessaires, sans exposer de secret dans Codex ou dans Git. L'exécuteur lit Render, applique TARGET et conserve les clés non mentionnées ; ne pas demander de snapshot EXPECTED ni de listes publiques `prepared_keys`/`updated_keys`.
4. Remettre le manifeste, son SHA256, les blocages réels et l'ordre prévu : précontrôle, sauvegarde si backend, configuration, migrations si backend, déploiement et santé. La préparation n'autorise aucune écriture distante. Commit, push, activation de politique et lancement du workflow sont des actions distinctes, à faire seulement si la demande en cours les autorise. PROD garde son déclenchement explicite et l'isolation des droits de l'exécuteur.

Pour Commerçant et Animation, vérifier que le guide utilisateur correspondant à la version candidate est à jour et que sa copie embarquée égale le PDF canonique. Relier la preuve de synchronisation et d’accès au fichier servi selon la [maintenance des guides](../../../docs/organisation/maintenance-guides-utilisateurs.md). Une source actualisée sans PDF distribué à jour reste un écart à traiter dans le lot autorisé.
