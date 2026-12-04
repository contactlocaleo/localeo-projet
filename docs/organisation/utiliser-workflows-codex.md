# Développer et corriger Localeo avec Codex

Ce guide explique les demandes à formuler et les résultats à attendre. Le [guide technique Codex](codex.md) décrit les mécanismes ; le [cycle d'epic](cycle-epic.md) et le [cycle de correctif](cycle-correctif.md) portent les règles du travail.

## Préparer sa session

1. Ouvrir le workspace Localeo avec ses cinq dépôts. Pour un travail transverse, démarrer Codex dans `localeo-projet`, avec accès aux applications concernées. Cela rend les skills locaux découvrables. Depuis une application, demander explicitement de lire le skill dans le dépôt voisin ; les `AGENTS.md` locaux indiquent ce routage.
2. Garder la sélection IDE sur le code ou la spécification utile. Retirer une sélection volumineuse sans rapport avec la demande. Donner les chemins plutôt que recopier un schéma entier à chaque message.
3. Donner l'objectif, le comportement attendu et les contraintes connues. Il n'est pas nécessaire de recopier les règles du projet ni de citer tous les skills.
4. Pour un nouveau sujet, ouvrir une conversation distincte. Pour poursuivre le même travail, garder la conversation ou fournir la note courte de reprise décrite plus bas.

Les skills sont sélectionnés selon la demande ou appelés explicitement avec `$nom-du-skill`. Le pilote `localeo-deployer` exige une invocation explicite et ne propose actuellement que le mode plan. Les skills n'imposent pas de nouvelle confirmation pour une action déjà autorisée. Une question produit réellement bloquante reste une question : Codex ne doit pas inventer l'arbitrage.

## Exemple : du besoin à la livraison

### 1. Cadrer une epic

> Utilise $localeo-creer-epic pour cadrer ce besoin : [problème et utilisateurs]. Vérifie d'abord si une epic existante couvre ce besoin. Périmètre souhaité : […]. Contraintes : […].

Résultat attendu : epic créée ou existante enrichie, objectif observable, exclusions, dépendances et critères d'acceptation. Codex vérifie les identifiants et les états de la roadmap ; il ne crée pas un doublon pour suivre la conversation.

### 2. Spécifier

> Utilise $localeo-specifier-epic sur [chemin de l'epic]. Décris les règles, les comportements, les erreurs, les contrats et les tests attendus. Analyse les impacts sur les cinq dépôts, le générateur et l'exploitation. Signale les décisions manquantes.

Résultat attendu : spécification fonctionnelle et architecture cohérentes, règle portée par le domaine, critères reliés aux scénarios de test. Les critères « prêts à implémenter » du cycle d'epic doivent être satisfaits. Une décision bloquante non tranchée limite seulement la partie dépendante ; le reste peut avancer.

### 3. Implémenter et vérifier

> Utilise $localeo-implementer-epic pour réaliser [chemin de la spécification]. Implémente les critères [identifiants ou tout le périmètre], ajoute les tests appropriés et actualise les documents affectés. Vérifie les consommateurs et le générateur s'ils sont concernés.

Résultat attendu : changements par dépôt, tests des comportements, documentation à jour et compte rendu des preuves. Codex peut déléguer une revue indépendante sur une évolution transverse. Il conserve les fichiers déjà modifiés et les contrats de chaque application.

Pour demander explicitement la vérification du jeu généré :

> Utilise $localeo-verifier-demonstration pour vérifier la compatibilité du générateur avec [évolution]. Exécute les tests ciblés et, si les bases jetables requises sont disponibles, le cycle PostgreSQL complet. Distingue les contrôles non exécutés.

### 4. Clôturer l'epic

> Utilise $localeo-cloturer-epic sur [numéro ou chemin de l'epic]. Vérifie la documentation utilisateur, backoffice, ops et les spécifications, la couverture par le code et les tests réellement exécutés. Si les critères sont satisfaits, passe l'epic en Terminée et déplace son backlog. Prépare le commit par dépôt et donne les actions de configuration nécessaires au déploiement.

Le bilan détaille les preuves et les limites par critère. En clôture ordinaire, une preuve requise manquante ou un critère en échec maintient l'epic dans son état actuel. Une demande limitée à « vérifier si on peut clôturer » produit un bilan d'audit et conserve le statut.

Pour appliquer la clôture malgré les écarts, demander « Force la clôture de [epic] ». Le skill passe l'epic en « Terminée », déplace son backlog et consigne dans le bilan la décision et les actions restantes.

Le lot de commit contient les fichiers et un message proposé. La mise à jour de l'index Git et la création du commit suivent la demande de l'utilisateur. La synthèse de déploiement précise variables, valeurs non sensibles ou valeurs à renseigner, migrations, ordre des opérations et contrôles. Le bilan indique séparément l'état de déploiement et les résultats des recettes sur la cible.

### 5. Préparer une release

> Utilise $localeo-preparer-deploiement pour préparer la release de [epic/correctif] vers DEMO. Donne-moi le tableau des valeurs à saisir dans GitHub Actions.

Le parcours complet fusionne les `main` applicatifs vers la branche cible, relève les écarts de configuration, rédige la note de version et prépare le dossier. Il crée et pousse les commits du lot, puis remet le tableau de lancement et les prérequis encore ouverts. Codex demande la cible si l’environnement est absent de la demande. [Contrôles et livrables](../exploitation/deploiement/preparer-livraison.md)

Pour une préparation sans publication, demander « Prépare un dossier local de revue pour DEMO ». L’approbation et le lancement du workflow relèvent d’une action distincte. TEST suit le parcours direct dans Render depuis `main`.

### 6. Préparer le plan Render

> Utilise $localeo-deployer en mode plan pour préparer le déploiement sur test. Examine les quatre applications, les versions candidates et les blocages.

Le [pilote Render](../exploitation/deploiement/piloter-deploiement-render.md) utilise
l'inventaire déclaré (`test` suit `main`) et distingue celui-ci des observations
fournisseurs. Sans manifeste, les HEAD sont seulement candidats. Les accès absents
et les écarts DNS/configuration restent explicites ; aucune ressource n'est modifiée.
Le rapport est conservé dans un nouveau dossier ignoré `.artifacts/deploiement/`.
Le mode exécution et le verrou externe de production ne sont pas encore disponibles.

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
