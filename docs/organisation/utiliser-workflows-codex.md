# Développer et corriger Localeo avec Codex

Ce guide explique les demandes à formuler et les résultats à attendre. Le [guide technique Codex](codex.md) décrit les mécanismes ; le [cycle d'epic](cycle-epic.md) et le [cycle de correctif](cycle-correctif.md) portent les règles du travail.

## Préparer sa session

1. Ouvrir le workspace Localeo avec ses cinq dépôts. Pour un travail transverse, démarrer Codex dans `localeo-projet`, avec accès aux applications concernées. Cela rend les skills locaux découvrables. Depuis une application, demander explicitement de lire le skill dans le dépôt voisin ; les `AGENTS.md` locaux indiquent ce routage.
2. Garder la sélection IDE sur le code ou la spécification utile. Retirer une sélection volumineuse sans rapport avec la demande. Donner les chemins plutôt que recopier un schéma entier à chaque message.
3. Donner l'objectif, le comportement attendu et les contraintes connues. Il n'est pas nécessaire de recopier les règles du projet ni de citer tous les skills.
4. Pour un nouveau sujet, ouvrir une conversation distincte. Pour poursuivre le même travail, garder la conversation ou fournir la note courte de reprise décrite plus bas.

Les skills sont sélectionnés selon la demande ou appelés explicitement avec `$nom-du-skill`. Le pilote `localeo-deployer` exige une invocation explicite et ne propose actuellement que le mode plan. Les skills n'imposent pas de nouvelle confirmation pour une action déjà autorisée. Une question produit réellement bloquante reste une question : Codex ne doit pas inventer l'arbitrage.

## Mode opératoire pour une nouvelle fonctionnalité

Garder une conversation Codex par epic. À chaque demande, indiquer le périmètre et le point jusqu'auquel avancer. Les validations de l'utilisateur portent sur le cadrage, la spécification fonctionnelle et l'acceptation sur TEST. Codex enchaîne les travaux autorisés entre ces points et remonte les décisions nouvelles qui changent le besoin ou le périmètre. Les passages sont pilotés par ces messages. Les hooks rappellent le contexte et les preuves à restituer.

Rattacher au bilan de l'epic les critères, leurs scénarios et les rapports réellement exécutés. Relier la note de reprise à la fiche du lot qui rassemble les validations et les preuves courantes. La note indique les décisions ouvertes, les travaux actifs et la prochaine action. [Matrice de traçabilité](cycle-epic.md#matrice-de-traçabilité) · [Fiche du lot](#tenir-et-vérifier-la-fiche-du-lot) · [Note de reprise](cycle-epic.md#reprendre-une-tâche-longue)

### 1. Cadrer et valider le besoin

> Utilise `$localeo-creer-epic` pour cadrer ce besoin. [Décrire le problème, les utilisateurs et le résultat attendu.] Vérifie si une epic couvre déjà ce besoin. Présente le périmètre, les premiers critères d'acceptation, les impacts à valider et les questions qui changent la cible. Arrête-toi à la validation du cadrage.

Codex crée ou enrichit le backlog de référence. L'utilisateur tranche les questions qui changent le besoin. Reporter les décisions dans l'epic avant de poursuivre.

### 2. Rédiger et valider la spécification fonctionnelle

> Je valide le cadrage de [epic] avec les décisions suivantes [décisions]. Utilise `$localeo-specifier-epic` en mode fonctionnel. Décris les acteurs, les parcours, les préconditions, les résultats attendus, les refus et les critères observables. Soumets la spécification à ma validation avant la conception technique.

Conserver les identifiants des critères d'acceptation dans le dossier de spécification. Au passage suivant, nommer l'epic et la version ou le chemin de la spécification validée.

### 3. Concevoir, implémenter et qualifier le lot avant TEST

> Je valide la spécification fonctionnelle de [epic, version]. Avance jusqu'à la préparation de TEST. Utilise `$localeo-specifier-epic` en mode conception et délègue les revues nécessaires. Identifie les migrations et les combinaisons de versions à vérifier. Contrôle la fiche au passage vers l'implémentation. Implémente avec `$localeo-implementer-epic`, exécute les tests prévus et fais une recette par critère avec `$localeo-verifier-exigence`. Exécute la comparaison de charge E59 sur la cible de recette autorisée [cible] si les prérequis sont réunis. Rends un verdict prêt pour TEST ou bloqué avec les preuves, les versions et l'ordre des opérations. Arrête-toi avant le push sur `main` et la mise sur TEST.

Codex suit cet ordre dans le périmètre autorisé.

1. **Conception.** Préciser le propriétaire des règles, les interfaces et contrats touchés et les preuves attendues. Confier une question et des sources précises à chaque profil utile. Les revues portent selon le besoin sur les invariants, les contrats, l'UX, la sécurité, le coût d'une exécution, la volumétrie et la concurrence. Intégrer les constats et consigner les sources réellement examinées ainsi que les limites. [Profils de revue](codex.md#profils-de-revue) · [Contrôles selon le risque](cycle-epic.md#choisir-les-contrôles-et-la-revue-selon-le-risque)
2. **Plan de migration.** Identifier le schéma de départ, les données héritées, les versions du code et les consommateurs qui peuvent coexister, l'ordre de bascule et la reprise en cas d'échec. Prévoir les combinaisons critiques à tester sur PostgreSQL jetable. [Déploiement du schéma](../exploitation/deploiement/deployer-et-verifier-schema.md)
3. **Implémentation et tests.** Au début de la réalisation, mettre à jour le [classement de l’epic dans la roadmap](cycle-epic.md#actualiser-le-classement-dans-la-roadmap). Implémenter le périmètre validé et exécuter les contrôles ciblés des applications, contrats et migrations affectés. Si le jeu généré est affecté, vérifier génération et restauration avec `$localeo-verifier-demonstration`. Sélectionner les commandes à partir du registre qualité et des guides applicatifs. Vérifier les impacts sur les guides Commerçant et Animation et actualiser les guides affectés. [Commandes de contrôle](#commandes-de-contrôle) · [Maintenance des guides utilisateur](maintenance-guides-utilisateurs.md)
4. **Recette fonctionnelle.** Relire les assertions et relier chaque critère aux preuves de succès et de refus utiles. Indiquer le dépôt, le SHA ou l'arbre local testé, le scénario, le résultat et le rapport. Distinguer une couverture complète, une preuve partielle, un échec et un contrôle non exécuté. [Noyau des preuves](cycle-epic.md#documenter-les-preuves-et-préparer-la-livraison)
5. **Non-régression de performance.** Comparer la référence et le candidat sur une cible de recette éphémère autorisée, avec jeu de données et conditions comparables. Mesurer le nouveau parcours selon son budget et comparer un parcours existant témoin. Fixer la tolérance avant les mesures. Ajouter les mesures de volumétrie à N puis 10N, de charge mixte ou de rendu navigateur selon le risque. Conserver les références des campagnes, le verdict et les limites. [Preuves de performance, section P08](../architecture/general/performance-volumetrie.md) · [Procédure E59](../exploitation/recette/executer-campagne-tests-performance-api.md)

Figer les commits locaux du lot selon la demande et rattacher les preuves finales aux versions candidates. Contrôler la fiche avec la phase `test` avant de remettre un verdict **prêt pour TEST**. Joindre l'ordre des migrations et déploiements, les paramètres à renseigner et les parcours à recetter. Un verdict **bloqué** indique la preuve ou le prérequis manquant et la prochaine action.

#### Déléguer l’implémentation d’un lot

Reprendre les références et les critères de la [fiche du lot](#tenir-et-vérifier-la-fiche-du-lot). Donner à [localeo-software-developer](codex.md#profil-dimplémentation) un lot indépendant, des fichiers attribués et des ressources de test isolées. Les règles d’attribution et d’intégration sont celles du [cycle d’epic](cycle-epic.md#implémenter-et-vérifier).

> Délègue à `localeo-software-developer` le lot [fiche et spécification validée]. Indique les critères, le propriétaire métier, les contrats concernés, les dépôts et les fichiers ou le worktree autorisés. Attribue les ressources de test nécessaires et précise les exclusions. Demande le diff par dépôt, les commandes, les résultats liés aux critères, les rapports et les blocages. Le lot s’arrête à la remise des preuves, avant commit, push ou déploiement.

L’agent principal relit le diff et les preuves, fait intervenir les relecteurs selon le risque et valide l’intégration.

### 4. Déployer et recetter sur TEST

L'utilisateur déclenche la mise sur TEST depuis les commits publiés sur `main` et suit l'ordre applicable aux services et migrations. Attendre la mise en service et relever les SHA réellement servis. Vérifier le schéma et la révision du bundle documentaire si le backend est concerné. Jouer les scénarios prévus sur TEST et conserver leur résultat dans la matrice. [Déploiement direct sur TEST](../exploitation/deploiement/deployer-localeo-github-actions.md#déploiement-direct-sur-test)

> TEST sert [SHA par application]. Voici le registre ou sa preuve si le schéma est concerné, et les résultats de la recette [références]. Rapproche ces preuves des critères de [epic]. Indique les écarts restants et attends mon acceptation du lot.

### 5. Accepter le lot et préparer DEMO ou PROD

> J'accepte [epic, lot et SHA servis] sur TEST. Utilise `$localeo-cloturer-epic` si les critères sont satisfaits, puis `$localeo-preparer-deploiement` pour préparer le dossier local de revue de [DEMO ou PROD]. Donne-moi le manifeste et les prérequis de lancement selon les preuves disponibles. Arrête-toi avant publication du dossier et lancement du workflow.

Rattacher l'acceptation au bilan et aux versions réellement recettées. Contrôler la fiche avec la phase `dossier` avant la préparation. Si les branches de livraison avancent ou que la promotion modifie le lot, rapprocher le contenu des versions retenues des preuves et renouveler les contrôles affectés. Une clôture ordinaire exige les preuves requises. Une clôture forcée suit une demande explicite et consigne les écarts. [Clôture de l'epic](cycle-epic.md#clôturer) · [Préparation de livraison](../exploitation/deploiement/preparer-livraison.md)

Pour publier le dossier, demander la préparation complète vers une cible explicite. Ce parcours promeut les branches applicatives concernées, vérifie la configuration, publie la note et le manifeste puis remet les paramètres de lancement, selon les autorisations du lot. L'opérateur déclenche le workflow DEMO ou PROD. [Dossier DEMO ou PROD](../exploitation/deploiement/deployer-localeo-github-actions.md#déploiement-avec-dossier-sur-demo-et-prod)

## Tenir et vérifier la fiche du lot

Copier le modèle dans le support de travail du lot, par exemple `.artifacts/codex/<epic>/lot.json`, et relier la fiche à la note de reprise. Conserver les sources fonctionnelle et technique dans le même dossier de spécification, avec des fichiers distincts pour conserver l'empreinte du fonctionnel validé pendant la conception. Les critères et décisions produit restent dans les sources de l'epic. Les chemins relatifs de la fiche sont résolus depuis la racine `localeo-projet`. [Modèle de fiche](../templates/epic-lot-template.json)

| Passage | Informations à renseigner |
| --- | --- |
| `implementation` | Références et empreintes SHA-256 du fonctionnel et de la conception, décision liée à l'empreinte fonctionnelle, critères stables, plan de migration si requis et justification des contrôles sans objet. |
| `test` | SHA complets des candidats utiles au lot, contrôles qualité requis et preuves de chaque critère. Lorsque requis, ajouter la preuve de migration et le résultat de comparaison de charge. |
| `dossier` | Reçu des versions et des scénarios vérifiés sur TEST, révision documentaire si le Projet fait partie des candidats, registre vérifié en cas de migration et décision d'acceptation liée à l'empreinte du reçu. |

Depuis `localeo-projet`, remplacer le chemin par celui de la fiche et choisir la phase à vérifier.

```console
python scripts/quality.py check-epic --lot .artifacts/codex/epic-exemple/lot.json --phase implementation
python scripts/quality.py check-epic --lot .artifacts/codex/epic-exemple/lot.json --phase test
python scripts/quality.py check-epic --lot .artifacts/codex/epic-exemple/lot.json --phase dossier
```

Le résultat JSON donne `ready` ou `blocked` avec les raisons de blocage. Utiliser des SHA et empreintes hexadécimales en minuscules. Les décisions de validation portent l'état `accepted`, leur auteur dans `by`, leur date ISO 8601 avec fuseau dans `at` et l'empreinte `sha256` du fonctionnel ou du reçu TEST validé. La recette vérifie la pertinence des scénarios et l'opérateur atteste les observations sur la cible.

- **Critères et contrôles.** Pour un critère réussi, renseigner `status: passed` et une preuve avec `case` qui identifie le scénario vérifié. Référencer un rapport qualité avec `report` et `check`, ou une preuve manuelle avec `path`, `sha256` et `candidates`. Les rapports qualité reprennent la fenêtre de fraîcheur de 24 heures du runner. Déclarer les contrôles requis par leur identifiant du registre dans `required_checks`. Les contrôles techniques du lot peuvent être référencés dans `quality_proofs` avec `report` et `check`. Indiquer `test_required: true` pour les critères à rejouer sur TEST.
- **Migrations.** Renseigner `plan` avec `path` et `sha256` si `required` vaut `true`. Avant TEST, joindre `proof` avec `status: passed`, `repo`, `sha`, `path` et `sha256`. Pour une migration hors périmètre, renseigner `reason`.
- **Performance.** Si `required` vaut `true`, référencer dans `performance.report` le chemin et l'empreinte d'un fichier JSON de synthèse E59. La fiche et ce fichier reprennent `verdict`, `comparable`, `repo` et les objets `baseline` et `candidate`, chacun avec `run_id` et `sha`. Le passage exige le verdict `ACCEPTE` sur une comparaison exploitable. Pour une campagne hors périmètre, renseigner `reason`.
- **Recette TEST.** Référencer dans `test.receipt` le chemin et l'empreinte d'un reçu JSON. Reporter `environment: TEST` et les SHA observés dans `served`, ainsi que `documentation_sha` si `localeo-projet` est candidat. Le reçu reprend ces observations et, si une migration est requise, `migration_registry` avec `status: verified`, `repo` et `sha`. Son champ `scenarios` indexe les résultats par identifiant de critère avec `status`, `case` et `reference`. Le passage exige au moins un scénario réussi pour un lot applicatif et un résultat `passed` documenté pour chaque critère marqué `test_required`.

Sur le premier lot, relever le délai jusqu'au verdict, les contrôles rejoués, les reprises et les constats confirmés des relecteurs. Tester le passage à blanc avec une preuve partielle, un SHA remplacé et une comparaison de charge non comparable. Utiliser ces résultats pour choisir les contrôles à systématiser. [Évaluation du harnais](cycle-epic.md#évaluer-les-skills-sur-des-cas-représentatifs)

## Préparer un plan Render

> Utilise $localeo-deployer en mode plan pour préparer le déploiement sur test. Examine les quatre applications, les versions candidates et les blocages.

Le pilote utilise l'inventaire déclaré et les observations disponibles en lecture seule. Il indique les versions candidates, les accès manquants et les écarts de configuration. Le résultat est un rapport de plan dans un nouveau dossier ignoré sous `.artifacts/deploiement/`. [Procédure du pilote Render](../exploitation/deploiement/piloter-deploiement-render.md)

## Exemple : faire évoluer une epic existante

Le skill [localeo-faire-evoluer-epic](../../.agents/skills/localeo-faire-evoluer-epic/SKILL.md)
coordonne le cadrage de l'écart, la spécification et l'implémentation selon la
demande. Les exigences du [cycle d'epic](cycle-epic.md) restent applicables :
principes d'architecture et invariants, contrats, documentation, démonstration,
exploitation et preuves de non-régression.

Pour une évolution complète :

> Utilise $localeo-faire-evoluer-epic sur [référence ou chemin de l'epic]. Aujourd'hui [comportement], je souhaite [cible]. À préserver : […]. Actualise la spécification, implémente l'évolution et vérifie les tests, les consommateurs, la documentation fonctionnelle et d'exploitation ainsi que le générateur lorsqu'ils sont concernés.

Pour préparer la conception sans coder :

> Utilise $localeo-faire-evoluer-epic sur [epic]. Spécifie seulement cette évolution : […]. Identifie les critères modifiés, les impacts et les preuves à produire ; n'implémente pas encore.

Résultat attendu : évolution identifiée dans le suivi canonique, description
avant/après, critères stables, décisions remplacées tracées et matrice d'impact.
Pour une implémentation, chaque critère est relié aux preuves exécutées et aux
limites éventuelles ; les documents et le générateur affectés sont mis à jour.
« Sans impact » exige une justification et « à vérifier » reste un travail ouvert.

Une epic terminée conserve son bilan et son état historique. L'évolution a une
section datée distincte, avec son propre reste à faire ; elle n'est pas considérée
livrée parce que l'epic d'origine est terminée. Codex ne crée pas automatiquement
une nouvelle epic et ne modifie pas implicitement les états de la roadmap.

Si la demande décrit une violation du comportement déjà attendu, Codex la
rattache à `localeo-corriger`. Si elle mêle anomalie et nouveau besoin, il sépare
leurs critères. Une décision produit manquante bloque seulement les travaux
qui en dépendent. Commit, push et déploiement suivent la demande courante.

## Exemple : vérifier la prise en compte d'une exigence

> Utilise $localeo-verifier-exigence pour vérifier cette exigence : [formulation ou identifiant]. Source connue : [document ou epic, si disponible]. Vérifie sa prise en compte dans les spécifications, les applications concernées et les tests. Exécute les contrôles ciblés disponibles et rends un verdict par critère avec les preuves, les écarts et les vérifications manquantes.

Le skill [localeo-verifier-exigence](../../.agents/skills/localeo-verifier-exigence/SKILL.md) suit le comportement jusqu'aux consommateurs concernés. Il distingue ce qui est documenté, implémenté et réellement vérifié. Une exigence sans identifiant peut être examinée à partir de sa formulation ; une ambiguïté produit reste explicite.

Par exemple : « Vérifie que chaque étape de la chasse est illustrée par une image adaptée à sa scène. Distingue les consignes du prompt, les contrôles d'import, l'affichage joueur et les preuves sur les images réellement générées. »

Résultat attendu : verdict **vérifié**, **partiel**, **non satisfait** ou **non vérifiable en l'état**, par critère, avec chemins et résultats des contrôles. Les éléments sans objet sont justifiés. Une vérification locale ne prouve pas un déploiement et un prompt ne garantit pas la qualité de sa sortie. La demande de vérification seule ne déclenche pas de correction ni de changement de statut de roadmap ; les suites recommandées sont rattachées aux écarts constatés.

## Exemple : corriger une anomalie

> Utilise $localeo-corriger. Dans [écran/API], quand [étapes], j'obtiens [erreur exacte]. J'attends [résultat]. Environnement/version : […]. Référence d'erreur : […]. Reproduis, identifie la cause, corrige et vérifie la non-régression. Voici les chemins ou fichiers utiles : […].

Les informations inconnues peuvent être indiquées comme telles. Éviter les accès privés, données personnelles et secrets dans le message.

Codex doit :

1. Retrouver le comportement attendu et distinguer l'observation d'une hypothèse.
2. Reproduire l'erreur avec une entrée minimale ou préciser pourquoi elle n'est pas reproduite.
3. Ajouter un test de régression utile : échec avant correction, succès après, lorsque le défaut s'y prête.
4. Corriger la cause et vérifier les autres points d'entrée concernés.
5. Actualiser les documents, contrats et données affectés ; indiquer les tests exécutés et les limites.

Une correction limitée n'exige pas une nouvelle epic. Si elle révèle une décision produit ou une refonte plus large, Codex expose cette dépendance au lieu de l'introduire implicitement. Pour une urgence, préciser la contrainte ; le rapport doit conserver les vérifications manquantes, même si le correctif est petit.

Pour reprendre un diagnostic :

> Poursuis le correctif [référence]. La reproduction est [test/commande]. La cause établie est […]. Restent [contrôle ou comportement]. Préserve les changements déjà présents et vérifie leur état avant de reprendre.

## Commandes de contrôle

Depuis `localeo-projet`, avec Python et Node disponibles :

```console
python scripts/quality.py plan --profile documentation-local
python scripts/quality.py run --profile documentation-workspace
python scripts/quality.py run --profile backend
python scripts/quality.py run --profile animation
python scripts/quality.py plan --profile workspace
python scripts/quality.py release --help
```

`plan` annonce les commandes, il ne les exécute pas. `run` conserve chaque tentative dans un dossier unique de `.artifacts/quality/` et actualise atomiquement son rapport pendant l'exécution. `--output` accepte uniquement un chemin inexistant ; `--retry-of <rapport>` relie une reprise de même profil sans recycler ses succès. Lire `--help` et le plan avant une exécution complète. Les profils applicatifs nécessitent leurs dépendances installées et ne remplacent pas les tests spécifiques d'une epic. PostgreSQL et les parcours connectés ont leurs prérequis propres.

Les rapports distinguent échec et non-exécution. Un rapport préparatoire, partiel, ancien ou obtenu avant une modification ne devient pas automatiquement une preuve de livraison. Ne pas réduire la sélection pour masquer un test qui échoue.

## Comprendre les mécanismes

| Mécanisme | Rôle | Ce qu'il ne prouve pas |
| --- | --- | --- |
| `AGENTS.md` | Règles durables et liens utiles au périmètre | Leur respect effectif par le code |
| Skill | Procédure de cadrage, spécification, réalisation, correctif ou livraison | La réussite des tests |
| Hook Codex de début | Repérage des dépôts et rappel du contexte utile | La lecture de toutes les spécifications |
| Hook Codex de fin | Rappel des preuves à exposer si le workspace est modifié/incomplet | Une validation ou une interdiction de terminer |
| Hook Git local | Liens des Markdown modifiés dans l'index, liens entrants après suppression et configuration Codex indexée lorsqu'elle change | La conformité métier ou l'activation native des hooks |
| CI | Exécution reproductible des contrôles configurés | Les usages d'une cible réelle non testée |
| Revue indépendante | Recherche d'écarts de domaine, contrat ou preuve | Une garantie absolue d'absence de défaut |

Le hook Git se configure avec `python scripts/install_hooks.py --install` ; le script refuse de remplacer des hooks existants. `python scripts/install_hooks.py` affiche la configuration locale. Ne pas cumuler cette installation avec un second gestionnaire de hooks sans les intégrer explicitement.

Pour les hooks Codex, ouvrir `/hooks` dans une session du projet et examiner la définition versionnée. L'activation native exige la confiance de cette définition exacte ; elle ne peut pas être remplacée par une déclaration dans un document. Une nouvelle session peut être nécessaire pour découvrir les nouveaux skills.

## Reprendre sans recharger toute l'histoire

Pour une tâche à plusieurs lots ou interrompue, tenir la
[note de reprise du cycle d'epic](cycle-epic.md#reprendre-une-tâche-longue) aux
changements de phase : lot courant, critères restants, rapports, agents et
ressources attribuées, processus actifs et prochaine action. Relire le statut
Git et les sources à la reprise avant de redémarrer un test. La note n'est ni
une deuxième roadmap ni une preuve plus récente que le code. Poursuivre les
lots et phases déjà autorisés sans demander une permission à chaque transition.

## Reconnaître une tâche terminée

Le compte rendu permet de répondre à quatre questions : qu'est-ce qui a changé, quels critères sont couverts, quelles preuves ont été exécutées, qu'est-ce qui reste incertain ? « Build réussi » seul ne valide pas une règle métier ; « tests écrits » ne signifie pas « tests exécutés » ; « commit créé » ne signifie pas « déployé ».
