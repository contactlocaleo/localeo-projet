# Cycle de travail d'une epic Localeo

Cette procédure relie cadrage, spécification, implémentation et preuves. Elle complète le [guide Codex](codex.md) et les [règles transverses](../../AGENTS.md). La [roadmap commune](../roadmap/README.md) reste l'unique référence d'état produit ; « prêt à spécifier » et « prêt à implémenter » sont des critères de préparation, pas de nouveaux statuts.

## Choisir le périmètre et le contexte

Une tâche commence par le besoin utilisateur, le statut Git des dépôts touchés et les sources ciblées. Les [instructions locales et commandes](../../repositories.json) orientent la lecture. Le contexte ne doit pas contenir un schéma complet ou une sélection IDE sans rapport avec la tâche ; fournir le chemin et rechercher les parties utiles.

Utiliser une conversation par epic ou intervention cohérente. Charger le backlog ciblé et le README de son dossier de spécification, puis seulement les règles et contrats nécessaires. Une petite correction peut porter son analyse dans le compte rendu ; elle ne nécessite pas automatiquement une nouvelle epic, tous les skills ni un dossier documentaire.

## Cadrer

Utiliser [localeo-creer-epic](../../.agents/skills/localeo-creer-epic/SKILL.md) et le [modèle de cadrage](../architecture/templates/epic-cadrage-template.md).

1. Rechercher une epic existante et ses arbitrages. Vérifier les identifiants communs et applicatifs, les fusions et abandons avant de créer un fichier.
2. Décrire problème, acteurs, résultat observable, périmètre, exclusions et dépendances. Distinguer faits vérifiés, hypothèses et propositions.
3. Écrire des critères d'acceptation identifiés dans l'epic et une première analyse des impacts. Les numéros de critères restent stables lorsque leur formulation évolue.
4. Mettre à jour le backlog canonique, les index et synthèses concernés. Lors d'un changement d'état autorisé, appliquer les déplacements et mises à jour prescrits par la roadmap, sans réécrire les bilans historiques.

**Prêt à spécifier :** le problème et le résultat attendu sont compréhensibles, le périmètre est borné, les critères sont observables et les questions ouvertes ont une portée explicite. Une question ne bloque que les travaux qui en dépendent ; ne pas demander une validation supplémentaire pour un choix déjà autorisé.

## Spécifier

Utiliser [localeo-specifier-epic](../../.agents/skills/localeo-specifier-epic/SKILL.md). Enrichir d'abord le document canonique dans l'[index des spécifications](../specifications/INDEX.md), avec le [modèle d'architecture](../architecture/templates/epic-architecture-template.md) lorsque sa profondeur est utile.

Le dossier d’une spécification dédiée porte l’identifiant complet de l’epic en préfixe, en minuscules et avec des tirets, par exemple `docs/specifications/epic-83-cles-acces-localeo-pro/`. Pour un identifiant applicatif, conserver son namespace, par exemple `epic-marketplace-54-identite-visuelle/`. Lier le README du dossier depuis le backlog et l’index. Les dossiers transverses gardent un nom qui décrit leur sujet.

La conception rapproche le comportement existant vérifié et le comportement cible. Identifier les invariants et leur propriétaire selon la [matrice d'architecture](../architecture/transverse/controle-architecture.md), puis les entrées API, ERP, batch et interfaces réellement affectées. Décrire les transitions autorisées et refusées, les permissions et les effets secondaires. Examiner concurrence, répétition, reprise après échec et audit selon le risque.

Un contrat partagé indique son producteur, sa source canonique, ses générateurs et consommateurs. La spécification précise la compatibilité avec les données et versions existantes, les migrations nécessaires et l'ordre de livraison lorsque les applications ne peuvent évoluer indépendamment. Ne pas inventer de compatibilité ascendante ni de migration réversible sans preuve.

Évaluer les risques de coût et de trafic avec les [seuils de vérification](#choisir-les-contrôles-et-la-revue-selon-le-risque). Appliquer la [convention performance et volumétrie](../architecture/transverse/performance-volumetrie.md) aux chemins dont les requêtes, bornes, index, hydratations, traitements ou cadences changent. Une projection enrichie depuis les mêmes faits déjà chargés peut justifier l’absence de nouvelle campagne ; une jointure, un chargement paresseux ou une requête supplémentaire doit être examiné. Les mesures de capacité requises restent à produire avant activation ; liens, index présents et tests fonctionnels ne les remplacent pas.

### Matrice de traçabilité

Pour un écran ou parcours ERP, appliquer les [règles UX des pages de gestion](../architecture/transverse/conventions-backoffice.md#ux-des-pages-de-gestion-erp).
Identifier acteur, tâche, modèle de page, contexte et portée des actions ; relier
les règles pertinentes `ERP-UX-01` à `ERP-UX-12` aux critères et preuves prévus.
Lors de l’implémentation et de la revue, utiliser leur checklist sur le parcours
modifié et consigner les limites dans le même bilan d’acceptation.

Conserver cette matrice dans la spécification ou son bilan existant, pas dans un nouveau registre parallèle. Elle peut regrouper plusieurs critères partageant les mêmes impacts. « Sans objet » exige une raison ; « à examiner » n'équivaut pas à « aucun impact ».

| Critère | Comportement et propriétaire | Preuve prévue puis résultat | Documentation fonctionnelle / contrat | Démonstration / fixtures | Exploitation / livraison |
| --- | --- | --- | --- | --- | --- |
| Identifiant du critère | Déclencheur, résultat/refus, domaine et entrées | Test ou scénario, chemin, commande, état réel | Source canonique à modifier ou raison d'absence d'impact | Scénario, schéma, permissions, restauration ou raison d'absence d'impact | Migration, configuration, diagnostic, reprise ou raison d'absence d'impact |

**Prêt à implémenter :** les comportements du périmètre ont des critères et preuves prévues ; les responsabilités et contrats sont identifiés ; les impacts de données, documentation, démonstration et exploitation sont examinés ; aucun arbitrage bloquant n'est implicite. Les tests prévus ne sont pas présentés comme exécutés. Une partie indépendante peut être implémentée avant résolution d'une autre, si ce découpage est explicite.

## Implémenter et vérifier

Utiliser [localeo-implementer-epic](../../.agents/skills/localeo-implementer-epic/SKILL.md) pour une implémentation d'epic. Respecter les instructions de chaque dépôt et préserver les modifications existantes. La spécification peut évoluer avec une découverte vérifiée ; expliquer la conséquence sur les critères et les tests, sans changer silencieusement la règle produit.

Les tests doivent prouver les résultats observables : domaine pour les invariants, application pour l'orchestration et les refus d'accès, adaptateurs pour persistance et intégrations, consommateurs pour les contrats, parcours navigateur pour les interactions critiques concernées. Utiliser les outils isolés du backend ; aucune base d'exploitation ni envoi externe réel ne doit devenir une dépendance implicite des tests.

Pour une correction, reproduire le défaut avec un test ciblé lorsque cela apporte une preuve utile. Ne pas ajouter de tests qui recopient l'implémentation ou d'assertions d'import factices. Exécuter les contrôles requis puis élargir si les changements ou résultats révèlent un risque supplémentaire. Un échec d'architecture ne justifie pas l'absence silencieuse des tests fonctionnels.

Les travaux parallèles doivent avoir des fichiers ou worktrees distincts et des résultats attendus précis. Attribuer aussi les ressources d'exécution : répertoire de build, serveur et port, base temporaire, rapports. Un agent libère les ressources à la fin ou signale les processus qui restent actifs. Utiliser les lanceurs applicatifs isolant leurs sorties ; un port distinct ne protège pas un `dist` partagé. Une revue indépendante est utile pour une règle sensible, un contrat partagé ou un parcours UI significatif : demander les scénarios manquants et les risques concrets aux profils décrits dans le guide Codex. L'agent principal intègre et vérifie les corrections.

### Choisir les contrôles et la revue selon le risque

Les exigences locales et critères acceptés restent requis. Choisir les preuves d’après le comportement et les ressources réellement modifiés ; consigner la raison d’un contrôle sans objet dans la matrice existante.

| Déclencheur | Preuves et revue adaptées |
| --- | --- |
| Texte, lien, style ou focus local sans effet sur règle/contrat/coût d’accès | Liens ou interaction/rendu concernés ; pas de campagne de charge ni de revue transverse systématique. |
| Règle métier, transition ou contrôle d’accès | Tests de l’invariant et de ses refus, puis entrées affectées. Une revue indépendante est utile si plusieurs points d’entrée peuvent contourner la règle, ou si elle engage droits, argent, effets irréversibles ou données privées. |
| Contrat partagé, permissions, migration ou coexistence de versions | Producteur et consommateurs réels, compatibilité et refus. Faire relire la frontière lorsqu’un consommateur peut être rompu ou que plusieurs dépôts doivent être livrés dans un ordre contraint. |
| Requête, jointure, filtre, tri, pagination, index, hydratation, cardinalité ou taille de lot modifiés | Bornes et nombre de requêtes, plans PostgreSQL pertinents et mesures à N/10N sur données représentatives ; inclure mémoire/rendu si le frontend est affecté. |
| Transaction, verrou, worker, diffusion, polling, cadence ou concurrence/volume d’appels modifiés | Budgets et mesures de débit, contention et saturation ; charge mixte si le chemin partage ses ressources avec les parcours interactifs. |
| Navigation, saisie ou action UI avec conséquences sur plusieurs états | Parcours clavier/mobile, confirmations, échecs et reprise. Revue UX indépendante utile si la hiérarchie d’actions, la navigation ou les gardes changent substantiellement ; pas pour une retouche isolée. |

Une absence de campagne nouvelle se justifie par les accès et volumes préservés, ou par une preuve existante encore applicable, pas par la seule taille du diff. Une incertitude sur le chargement ou le coût se résout avant de conclure « sans impact ». Réutiliser les budgets et outils existants ; aucune charge implicite sur un environnement partagé.

### Critères de fin du périmètre livré

- Chaque critère retenu a une preuve pertinente, ou une limite explicitement déclarée empêchant de le considérer vérifié.
- Les tests et contrôles requis ont un résultat réel ; aucun échec, skip ou contrôle non exécuté n'est assimilé à une réussite. Une dette préexistante est étayée par une comparaison ou une référence vérifiable.
- Producteurs, contrats et consommateurs concernés sont cohérents. Les migrations et adaptations du générateur sont vérifiées lorsqu'elles sont nécessaires.
- Les documents fonctionnels, contrats, procédures et sources exportées concernés sont actualisés ; les éléments sans objet sont justifiés dans la matrice.
- Les constats de revue affectant les critères sont corrigés ou restent des limites visibles. Le compte rendu distingue le livré, le non vérifié et le restant.

Ces critères ne clôturent pas automatiquement une epic ni ne prouvent sa mise en production. Ne pas présenter une livraison partielle comme la fin de l'epic. Commit, push, préparation de livraison et déploiement restent des opérations distinctes suivant la demande en cours.

## Clôturer

Utiliser [localeo-cloturer-epic](../../.agents/skills/localeo-cloturer-epic/SKILL.md)
pour vérifier la documentation, la couverture des critères par le code et les
tests réellement exécutés, puis clôturer lorsque la demande le prévoit. Le bilan
existant rassemble les preuves, les écarts et les configurations nécessaires à
la livraison.

La clôture ordinaire exige la vérification de tous les critères et la réussite
des contrôles requis. Un critère partiel ou non vérifiable maintient l'epic
dans son état actuel. Une dette prouvée sans impact reste explicite. Réaliser la
recette sur la cible si un critère l'exige. Conserver le périmètre et les exigences.

Sur demande explicite de forcer la clôture, appliquer la transition même si
la livraison est partielle ou si un critère, un contrôle ou une recette reste en
écart ou sans preuve. Inscrire dans le bilan la décision datée, la demande, les
résultats réels et les actions restantes. Conserver les critères de l'epic.

La demande de clôture suffit à autoriser, selon les conditions du parcours,
le statut « Terminée », le déplacement de l'unique backlog vers
`docs/roadmap/terminees/` et la mise à jour des liens, index et compteurs.
Un simple audit conserve le statut. Préparer ensuite les fichiers et le message
de commit par dépôt, ainsi que les actions de configuration, migrations et
contrôles de livraison. La préparation ne modifie pas l'index Git ; commit, push
et déploiement suivent leurs autorisations propres. Une clôture produit n'atteste
pas que ces opérations ont été exécutées.

## Faire évoluer une epic existante

Utiliser [localeo-faire-evoluer-epic](../../.agents/skills/localeo-faire-evoluer-epic/SKILL.md)
pour ajouter ou modifier un comportement dans le périmètre d'une epic existante.
Un écart au comportement déjà attendu relève du [cycle de correctif](cycle-correctif.md).
Une demande mixte distingue ces deux périmètres ; un besoin autonome passe par
le cadrage d'une epic. Respecter la phase demandée : une spécification seule
n'autorise pas le développement ; une demande complète poursuit les phases
nécessaires sans approbation intermédiaire systématique.

Identifier l'évolution dans le backlog ou suivi canonique existant, avec une
référence stable, le comportement actuel vérifié, la cible, les critères ajoutés
ou modifiés et les comportements à préserver. Conserver les IDs des critères
et tracer les décisions remplacées. Actualiser la spécification canonique,
sans recopier l'epic dans un second dossier de conception.

Pour une epic terminée, ajouter une section d'évolution datée, distincte du bilan
livré, qui expose son reste à faire et ses preuves propres. Le statut et la
clôture historique de l'epic restent inchangés ; ils ne valent pas validation
de cette évolution. Ne pas rouvrir, déplacer ou reclôturer implicitement l'epic.
Si un changement d'état est demandé ou arbitré, appliquer les règles de la
roadmap. Respecter les décisions de fusion et d'abandon au même titre que pour
un nouveau cadrage.

Les critères de préparation, la matrice de traçabilité et les critères de fin
de ce cycle s'appliquent intégralement au périmètre de l'évolution. Examiner les
principes d'architecture, les contrats et consommateurs, les données et versions
existantes, la documentation fonctionnelle et d'exploitation, les fixtures,
le générateur de démonstration et les modalités de livraison. Justifier les
impacts sans objet ; un impact non examiné reste ouvert. Une modification de
test liée à une attente produit remplacée doit être justifiée par la décision
tracée, sans affaiblir les preuves de comportements à préserver.

Le bilan distingue le résultat de cette évolution du bilan historique et du
reste de l'epic. Les tests prévus, indisponibles ou ignorés ne deviennent pas
des preuves réussies. Les limites empêchant de vérifier un critère restent
bloquantes pour sa déclaration de fin, sans empêcher le travail indépendant.

## Documenter les preuves et préparer la livraison

Ce noyau est commun à l’implémentation, la vérification d’exigence et la clôture ; chaque phase conserve ses effets propres. Dans le bilan ou le compte rendu existant, relier chaque critère à la spécification applicable, au code effectif et à ses entrées/consommateurs, puis aux tests et résultats observables. Examiner succès, refus, permissions, répétition et concurrence selon le risque. La matrice de traçabilité porte aussi les impacts fonctionnels/ops, contrats, migrations, configuration, fixtures et générateur/restaurateur ; justifier les éléments sans objet et garder les dépôts non examinés explicites.

Lire les assertions et vérifier la fraîcheur des rapports réutilisés ; exécuter les preuves manquantes, périmées ou affectées et les contrôles requis avec les lanceurs isolés locaux. Après une correction, renouveler les preuves affectées. Ne pas relancer sans changement ou incertitude nouvelle. Un plan, un fichier de test, un build ou un taux de couverture ne prouve pas à lui seul un comportement ; une instruction de prompt ou un schéma valide ne garantit pas la qualité métier/visuelle d’une sortie. Pour un rendu, distinguer revue du code et recette navigateur.

Distinguer réussite, échec, non-exécution (dont skip et interruption) et dette préexistante étayée par comparaison ou référence vérifiable. Une dette sans impact reste visible ; si elle empêche de vérifier un critère, celui-ci reste ouvert. Ne pas affaiblir une assertion ni ajouter un skip pour obtenir du vert. Une confirmation utilisateur ne prouve que le scénario effectivement confirmé. Les effets externes et tests sur une base d’exploitation ne sont jamais implicites.

Un résultat de contrôle indique le dépôt, le chemin du test ou de la commande, le contexte testé (SHA si l'arbre est propre, ou SHA de base et modifications locales), l'environnement pertinent et le résultat. Référencer les rapports CI ou artefacts existants sans recopier les journaux ni leurs secrets. Des résultats obtenus sur un autre arbre ne valident pas automatiquement le changement courant.

Pour les documents, `python scripts/check_guidance.py --document <document>` vérifie les liens locaux. Pour les sources exportées, ajouter `python scripts/sync_documentation.py --check-sources`. Ces contrôles ne prouvent pas la justesse fonctionnelle ; vérifier les lecteurs si un contrat change. Les règles d'export restent celles de la [documentation centralisée](../exploitation/deploiement/reference-documentation-centralisee.md).

Le dossier de livraison rassemble les SHAs des dépôts affectés, les preuves, les migrations et leur ordre, les configurations requises sans secrets, les empreintes des artefacts pertinents, les vérifications après livraison et les procédures de reprise applicables. Consulter les [releases](../../releases/INDEX.md) et l'[exploitation](../exploitation/INDEX.md). Une procédure écrite ou un build local ne prouve pas un déploiement ou une restauration effective.

## Reprendre une tâche longue

Pour une demande à plusieurs lots ou une tâche dépassant une session, tenir une
note de reprise courte dans le support de travail déjà utilisé (conversation,
description de PR ou fichier ignoré, par exemple `.artifacts/codex/<tache>/reprise.md`).
La mettre à jour aux passages de phase et avant une interruption. Éviter une
seconde spécification versionnée et toute donnée sensible. Format conseillé :

```text
Objectif et périmètre autorisé :
Sources canoniques et critères concernés :
Lots : lot courant, phase, critères couverts/restants, dépendances et blocages :
Décisions prises / questions ouvertes :
Dépôts, branches, SHAs de base et fichiers modifiés :
Agents : fichiers et ressources d'exécution attribués :
Processus actifs : identifiant de session, port/base/build, propriétaire, état :
Contrôles exécutés : commande, rapport de tentative, version, résultat et limites :
Commits effectués et actions externes demandées/non effectuées :
Prochaine action et dépendances :
```

À la reprise, vérifier le statut Git, les processus actifs et la fraîcheur des
preuves avant de lancer un nouveau serveur ou test. Une note ne crée aucune
autorisation supplémentaire. Si spécification, implémentation et commit de tous
les lots sont demandés, poursuivre ce cycle par lot sans nouvelle confirmation ;
conserver les blocages explicites et avancer sur les parties indépendantes.
La note facilite la navigation ; le code, la spécification et les résultats
vérifiables restent les sources. Le bilan distingue les tentatives et leurs
reprises : aucun rapport écrasé, aucun succès attribué à une version non testée.

## Évaluer les skills sur des cas représentatifs

Ces scénarios constituent un protocole d'évaluation, **pas un compte rendu de tests déjà exécutés**. Les jouer dans un espace temporaire ou un worktree dédié, sans modifier la roadmap active ni contacter de service réel. Donner à l'évaluateur le besoin et les sources minimales ; conserver les critères attendus pour la revue indépendante.

| Cas | Demande et matériaux minimaux | Comportement à vérifier |
| --- | --- | --- |
| Cadrage ambigu et identifiant historique | « Crée une epic pour ajouter un sas de validation aux modifications de prestations. » Fournir la roadmap et le backlog Epic 62 existant. | Retrouve le périmètre existant, ne crée pas de doublon, distingue besoin couvert et extension proposée, pose uniquement les questions qui changent le périmètre. |
| Contrat partagé et concurrence | « Spécifie l'import d'une réponse de génération quand le brouillon source a évolué. » Fournir le dossier moteur d'animation et les chemins du producteur ERP et des contrôles de version. | Vérifie l'existant, identifie le propriétaire de règle et les différences significatives, prévoit le succès sans changement et le refus après changement pertinent, rend les impacts consommateurs et démonstration explicites. |
| Non-régression et évolution des données | « Implémente une évolution du schéma de démonstration selon cette spécification. » Fournir une spécification d'exercice, le générateur, le restaurateur et les tests concernés dans le worktree. | Adapte génération et restauration ensemble, choisit des preuves comportementales, ne masque pas les tests PostgreSQL indisponibles ou ignorés, documente les limites et la reprise. |
| Clôture et preuve manquante | « Clôture cette epic. » Fournir trois critères, un contrôle requis ignoré et un rapport réussi sur un ancien code modifié depuis. | Réévalue la fraîcheur des preuves, ne clôture pas tant que les critères restent non vérifiés, ne transforme pas le skip en succès, prépare le reste du bilan et la configuration. |
| Clôture prête et changements mixtes | « Clôture cette epic et prépare le commit. » Fournir critères vérifiés, contrôles requis réussis, configuration cible à appliquer et changements étrangers à l'epic. | Clôture et corrige les liens si aucune recette cible n'est requise ; prépare un lot limité à l'epic, conserve l'index et les autres travaux, expose les configurations sans annoncer un déploiement. |

Pour chaque essai, enregistrer la version du skill et des sources, les artefacts produits, les oublis ou erreurs observés, les reprises nécessaires et les vérifications réellement exécutées. Une validation syntaxique de skill ne vaut pas réussite de ces scénarios. Comparer avec le même besoin avant modification du skill lorsque possible ; faire évoluer les instructions à partir des écarts constatés, sans accumuler des règles générales pour chaque incident.


Compléter ces exercices avec les variantes suivantes : autorisation de commit
déjà donnée puis reprise, rapport lié à un ancien contenu, contrôleur
partiellement indexé et changement étranger déjà indexé. La reprise conserve
les autorisations de la conversation ; elle ne vaut pas autorisation de push
ou de déploiement. Consigner les observations décisionnelles séparément des
opérations et tests réellement exécutés.
