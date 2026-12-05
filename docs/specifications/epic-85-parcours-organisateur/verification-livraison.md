# E85 — Implémentation et vérification locale

Le gestionnaire retrouve l’édition à traiter depuis le tableau de bord ou une liste filtrée. La fiche identifie séparément son étape métier et la rubrique ouverte. Une édition Juste Prix ou Vitrines suspendue apparaît parmi les priorités du gestionnaire. La recommandation ouvre le suivi où il peut lire le motif détaillé et les actions permises. La fermeture des participations, l’attribution des lots, leur remise et la fin de l’édition sont des décisions distinctes.

Le périmètre exécutable comprend Passeport commerçant, Tombola locale, Tombola publique, Chasse au trésor commerçante, Juste Prix Local et Jeu des vitrines. Les trois modèles prospectifs restent au stade des maquettes conformément au cadrage. [Variantes par modèle](modeles.md)

## Preuves par critère

Les scénarios navigateur exercent le portail avec des réponses API fictives, notamment les pannes et les droits restreints. Les essais PostgreSQL exercent les règles et les écritures réelles dans une base locale jetable. Les deux types de preuve sont complémentaires.

| Critère | Comportement exercé | Preuve ou limite |
| --- | --- | --- |
| CA-01 | Consulter une priorité puis retrouver commune, étape, rubrique et geste du dossier. | `productivity-workspace.mjs`, `po-organisateur.mjs` et `animation-workspace-ux.mjs`. |
| CA-02 | « Préparer le tirage » ouvre directement la revue. Éligibles et lots sont visibles avant toute attribution. | Parcours intégrés de la fiche à 390 et 1280 px, entrée directe et ancienne recommandation. |
| CA-03 | Annuler, confirmer, relire après perte de réponse et rouvrir l’édition. | `tirage-workflow.mjs` et services PostgreSQL. Deux confirmations concurrentes retrouvent le même tirage et les mêmes gains. |
| CA-04 | Présenter un refus, une lecture seule, une dotation sans lot ou un ancien résultat. | PostgreSQL et navigateur. Le fait de tirage enregistré prime sur une ancienne configuration incomplète. Le domaine refuse une nouvelle attribution sans lot. |
| CA-05 | Ouvrir les inscrits, les qualifiés ou une autre population documentée par le modèle, puis consulter le dossier individuel. | `e85-populations.mjs`, six modèles à 320 et 1280 px. Le détail conserve l’édition et le périmètre du compteur. |
| CA-06 | Chercher, filtrer, paginer, consulter puis revenir au déclencheur. | `productivity-workspace.mjs`, listes globales et populations spécialisées. Le total filtré est lu au serveur. Un total absent reste indéterminé. |
| CA-07 | Conserver la saisie et le dernier résultat confirmé, puis réessayer la seule lecture concernée. | Réessai catalogue et populations. Un seul bouton relit les données communes de configuration. Les produits, le contact et la dotation conservent leur lecture dédiée. `section-refresh-juste-prix.mjs` vérifie qu’une relecture pendant une clôture en cours ne la relance pas. |
| CA-08 | Ouvrir les destinations fréquentes, les anciens liens et le menu mobile, y compris depuis un formulaire modifié. | Bancs de navigation, d’en-tête et de bilan/diffusion. Retour du focus au déclencheur et protection de la saisie. |
| CA-09 | Créer ou demander la préparation, vérifier la publication, suivre la preuve propre au modèle et contrôler la population à la clôture. | Douze parcours continus du portail sur API synthétique, six modèles à 390 et 1280 px, dans le [banc de continuité des six modèles](../../../../localeo-animation/tests/browser/e85-parcours-modeles.mjs). Chaque parcours passe par le catalogue, le brouillon (réutilisation pour la Chasse), un blocage de publication, le dossier qualifié, la clôture, le tirage, le gain, la résolution du dossier et le bilan relu depuis les archives. La demande accompagnée de la Chasse, son accusé et sa reprise sont aussi exercés dans le banc de préparation. La correction du blocage côté producteur et les gestes des commerçants sont simulés dans le banc de continuité. Les preuves transactionnelles PostgreSQL sont exécutées séparément. |
| CA-10 | Tirer les Coffrets, les lots à remettre ou les bons numériques, puis consulter le gain et traiter les conditions de fin. | Bancs tirage, file globale et `suivi-animation.mjs fin-dossiers`. Contrôles PostgreSQL de concurrence pour les commandes de tirage et de fin. |
| CA-11 | Lire la fiche en pleine largeur et sur téléphone, utiliser le clavier, agrandir le texte et consulter les tableaux. | Bancs à 320, 390 et 1600 px, dont 320 px avec texte à 200 %. [Capture de la fiche Participants](../../produit/formation/animation/illustrations/guide-quotidien/participants-1600.png) |
| CA-12 | Depuis une liste filtrée, examiner une publication en attente, une vitrine suspendue puis une tombola prête au tirage. | Scénario multi-éditions automatisé à 320 et 1280 px, avec retour au filtre et au bouton d’origine, sans écriture. La comparaison chronométrée et l’observation des hésitations avec des gestionnaires restent à réaliser. [Protocole de recette](recette.md) |

## Contrats et exploitation

- La fiche accepte un fait optionnel `tirage_applicable`. Une ancienne édition de nature inconnue garde l’accès à la consultation autorisée. La projection de la file tient compte d’un tirage existant.
- Les listes de participants du Juste Prix et des Vitrines acceptent `avec_total`. La lecture de la Tombola publique demande aussi le total filtré. Le coût du comptage reste limité aux requêtes qui le demandent. [OpenAPI canonique](../epic-41-api/openapi.json)
- La reprise d’un jeu spécialisé suspendu tient compte de la période publiée. La lecture et la commande contrôlent la même règle. Avant confirmation de la clôture, le gestionnaire peut consulter les personnes qualifiées et revenir à son motif saisi. Le portail et la vue de gestion Juste Prix de l’ERP utilisent la disponibilité fournie par le backend. Les opérations de clôture et d’attribution conservent leurs contrôles serveur.
- Les modifications portent sur Localeo Animation, le backend et la documentation commune. Le schéma de stockage ne change pas. Les jeux de recette sont synthétiques. La refonte ne demande ni migration des éditions, ni nouvelle donnée obligatoire du générateur de démonstration.
- Les étapes de mission, de validation et de remise dans Pro conservent leurs écrans et leurs libellés. Le guide Commerçant reste applicable. Le guide Animation révisé comprend les captures de pilotage, de publication, de participants, de clôture et de tirage. Ses 25 pages ont été rendues et relues, la copie embarquée est identique au PDF canonique et le lien du portail a été testé. [Guide Animation](../../../livrables/formation/animation/guide-quotidien-localeo-animation.pdf) · [Guide Commerçant](../../produit/formation/commercant/guide-quotidien-commercant.md)

## Contrôles complémentaires

La suite du portail a passé 437 tests, le contrôle TypeScript, ESLint et la construction applicative. Le banc du pilotage compte 14 scénarios réussis, dont le retour à la ligne d’origine après trois interventions.

Le test de performance des listes spécialisées demande une page de 25 personnes dans des éditions de 1 000 et 10 000 inscrits, avec autant de personnes dans une autre édition. Sur PostgreSQL 18 local, une seule requête a renvoyé les lignes et le total filtré exact de 500 ou 5 000 qualifiés. Les médianes observées sur dix lectures ont été de 6,50 et 6,59 ms avec total, contre 3,78 et 2,97 ms sans total. Ces mesures dépendent de la base locale. [Test de performance reproductible](../../../../localeo-backend/tests/performance/test_e85_populations_postgres.py)

Le lot PostgreSQL de 34 tests a couvert les projections de productivité, les chaînes Juste Prix et Vitrines et des commandes concurrentes. Un lot de 24 tests a vérifié les recommandations de suspension. Deux scénarios PostgreSQL supplémentaires ont enchaîné inscription en Tombola publique, gel, tirage, gain et remise. Les totaux de ces lots ne s’additionnent pas en un décompte de cas distincts.

Les sept contrôles PostgreSQL de démonstration sur les dotations et la fin sont passés après mise à jour de l’attendu du compteur d’unités non justifiées. La revue exige que ce compteur retombe à zéro avant de proposer de terminer.

Les contrôles unitaires transversaux du générateur présentent huit échecs également reproduits sur une copie du commit backend `f90e965f`, avant modifications. Sept viennent d’une fixture de génération dépourvue de session. Le huitième concerne une preuve de passage que le test attend de voir refuser. Les fichiers du générateur concernés ne sont pas modifiés par E85.

Les contrôles ci-dessus sont locaux. Le déploiement et la revue comparative avec des gestionnaires constituent des opérations distinctes. L’epic reste en cours.


## Refonte de la fiche du 26 novembre 2026

La barre de navigation indique l’étape métier pendant les consultations transversales. Une édition active ouvre Participation. La liste des participants, les validations applicables, l’historique des messages, la confirmation d’une clôture et le résultat du tirage se consultent dans la même édition. Les libellés de confirmation et les indicateurs du bilan suivent les données et capacités renvoyées par le serveur.

| Objet vérifié | Contrôle local |
| --- | --- |
| Orientation | Ouverture par statut, liens directs historiques, lecture seule, menu Actions et retour du focus. [Banc des rubriques](../../../../localeo-animation/tests/browser/animation-workspace-ux.mjs) |
| Participation | Populations, filtres, retour du dossier et présentation des premières lignes sur ordinateur. [Parcours des modèles](../../../../localeo-animation/tests/browser/e85-parcours-modeles.mjs) |
| Communication | Quota, brouillon, aperçu, aide, clavier et lecture seule sur trois largeurs. [Recette des communications](../../../../localeo-animation/tests/browser/communication-ux.mjs) |
| Attribution | Lots libres avec zéro éligible, coffrets insuffisants, consultation sans droit d’écriture et commande dont le résultat est incertain. [Banc dotation](../../../../localeo-animation/tests/browser/dotation.mjs) |
| Bilan | Mesures connues, couverture partielle, satisfaction, exports et conservation du dernier résultat lors d’une erreur de lecture. [Contrôles du bilan](../../../../localeo-animation/tests/browser/bilan-visual-checks.mjs) |

Les douze parcours continus réussissent à 1280 × 800 et 390 × 800, de la création à la réouverture de l’archive. Sur les six modèles, la première participation est entièrement visible à 1280 × 800 dans le scénario nominal. Le banc dotation couvre douze combinaisons de scénario et de largeur pour les confirmations, leurs blocages et les commandes incertaines. Le banc du bilan passe sur huit configurations, y compris avec texte agrandi. La suite unitaire Animation compte 437 tests réussis.

La livraison concerne le portail Animation et le guide Animation. Elle réutilise les règles et les contrats existants. Aucune migration ni adaptation du générateur de démonstration, du portail Commerçant ou des procédures d’exploitation n’est requise. Les recettes locales emploient des éditions synthétiques. La comparaison chronométrée avec des gestionnaires reste à réaliser.

## Retour entre rubriques et accès à la liste

| Geste du gestionnaire | Résultat vérifié en navigateur sur des éditions synthétiques |
| --- | --- |
| Reprendre une animation depuis la liste | Deux lignes complètes sont visibles à 1280 × 800 et une ligne avec son action à 390 × 800. Après consultation, la vue enregistrée, les filtres, la page 2 et le focus sur la ligne d’origine sont restitués. [Recette de la liste](../../../../localeo-animation/tests/browser/productivity-workspace.mjs) |
| Changer de vue dans une rubrique | Depuis Fin et archivage, Gains ou Historique, la première vue de la rubrique est directement accessible. La navigation est aussi vérifiée à 320 px et avec le texte à 200 %. [Recette de navigation](../../../../localeo-animation/tests/browser/animation-workspace-ux.mjs) |
| Comprendre un tirage ou une fin bloqués | Avant le gel, les compteurs dépendant des participations indiquent « Après clôture ». Un tirage confirmé peut afficher zéro. Le gestionnaire peut ouvrir la revue de clôture ou le dossier sans gagnant concerné, puis revenir à la liste des dossiers. La consultation ne déclenche aucune commande métier. [Tirage](../../../../localeo-animation/tests/browser/dotation.mjs) · [Fin et archivage](../../../../localeo-animation/tests/browser/fin-animation.mjs) |

Les six modèles ont été parcourus de la création à la consultation de l’archive sur ordinateur et téléphone. La suite unitaire du portail compte 438 tests réussis. Le [guide Animation de 26 pages](../../../livrables/formation/animation/guide-quotidien-localeo-animation.pdf) illustre les vues enregistrées, la navigation de clôture et le tirage avant le gel. Les liens du profil et de l’assistance servent la même version que le PDF canonique. Le complément concerne le portail Animation et sa documentation. Les contrats backend, le schéma de données et les gestes du guide Commerçant restent identiques.

## Pilotage quotidien et repères visuels dans les onglets

| Geste | Observation en recette locale |
| --- | --- |
| Commencer la journée | Les trois premières interventions précèdent le choix de période et les graphiques. La première action tient dans la hauteur initiale de 800 px sur ordinateur et téléphone. Une file vide confirmée a son propre message. [Tableau de bord](../../../../localeo-animation/tests/browser/dashboard-pilotage.mjs) |
| Passer d’une recommandation à son dossier | Pour trois lots définitivement sans gagnant, le tableau de bord et la liste ouvrent le dossier de justification. Revenir restitue le focus au bouton d’origine. Plusieurs dossiers conduisent à la liste « À résoudre ». Les filtres et droits sont appliqués à l’édition consultée. [Liste et retours](../../../../localeo-animation/tests/browser/productivity-workspace.mjs) · [Fin de l’animation](../../../../localeo-animation/tests/browser/fin-animation.mjs) |
| Publier puis suivre les participants | Le reçu indique la date effective quand elle est connue et permet de rejoindre le suivi autorisé. L’identité et l’accès au participant précèdent les actions de gestion. Le même enchaînement passe pour les six modèles à 1280 et 390 px, jusqu’à la consultation de l’archive. [Parcours continus](../../../../localeo-animation/tests/browser/e85-parcours-modeles.mjs) |
| Comprendre le tirage et le bilan | Les lots en attente d’attribution sont distincts des lots à justifier. Le bilan présente le résultat confirmé, y compris zéro gagnant, ou l’état de tirage connu. Les mesures propres à un tirage sont omises quand il ne s’applique pas. [Bilan](../../../../localeo-animation/tests/browser/bilan-visual-checks.mjs) |
| Se repérer à l’intérieur d’un onglet | Les pictogrammes de gestion accompagnent les libellés des indicateurs, des états et des gestes principaux. Le reçu de publication, le quota de communication, la clôture et les chiffres clés du bilan sont illustrés dans le [guide Animation de 26 pages](../../../livrables/formation/animation/guide-quotidien-localeo-animation.pdf). |

Les lectures du backend enrichissent les recommandations et l’état d’attribution. Les nouveaux champs sont facultatifs pour les consommateurs. La projection du bilan et ses indicateurs sont lus dans le même instantané. Aucun changement de schéma, de configuration de déploiement ou de données de démonstration n’est requis. Les gestes des commerçants restent ceux du guide Pro.

Les 438 tests unitaires du portail, TypeScript, ESLint et la construction applicative passent. La recette du portail couvre 4 scénarios de tableau de bord, 20 de navigation depuis les priorités et les listes, 42 de fin et de gestion des dossiers, ainsi que 8 configurations du bilan. Le guide canonique et la copie embarquée sont identiques. Les accès depuis le profil et l’assistance ont été contrôlés sur deux largeurs.

Neuf scénarios PostgreSQL du parcours transversal vérifient notamment la même recommandation en liste et en fiche, le refus d’une justification prématurée, la conservation d’une preuve historique et la cohérence d’une lecture pendant la confirmation du tirage. La lecture de la recommandation de fin utilise trois requêtes pour une édition comme pour 25. La régression PostgreSQL couvre en outre le bilan, la productivité, les limites de commune et d’organisation, et l’archivage sans lot. [Contrôles de fin et de productivité](../../../../localeo-backend/tests/security/test_productivite_fin_public_postgres.py)

Le banc local a parcouru des listes de 1 000 et 10 000 éditions. Avec 10 000 éditions et un cache chaud, la lecture d’une page de 25 a pris au maximum 47 ms sur cinq essais et la file d’actions 179 ms. Ces mesures concernent l’adaptateur PostgreSQL local, hors HTTP. [Banc reproductible](../../../../localeo-backend/tests/security/test_productivite_animation_postgres.py)

Les preuves navigateur utilisent une API synthétique et les preuves transactionnelles une base PostgreSQL locale. Les parcours de ce lot restent à observer avec des gestionnaires sur l’environnement publié.

## E85-EVO-01 — Refonte de la navigation et de la préparation

| Critères | Preuves locales |
| --- | --- |
| CA-13 · Navigation par état | Douze parcours complets couvrent les six modèles à 390 et 1280 px. La frise et les anciens liens passent 39 scénarios à 320, 390 et 1280 px. La recette des retours et des alertes couvre 21 scénarios organisateur, 20 scénarios de productivité et 68 écrans d’alertes. |
| CA-14 · Visuel et QR | La recette PostgreSQL vérifie l’ajout et le retrait de l’illustration, l’Assistant, les visuels de configuration, l’isolation entre éditions et l’accès public au QR après publication. Le banc de personnalisation du flyer passe 184 contrôles sur trois modes de dotation. Le parcours intégré à 320 et 1280 px vérifie le focus sur l’illustration, l’ajout, le retour au contrôle relu et le retrait. |
| CA-15 · Liste et réemploi | Vues enregistrées 9/9, dont zoom à 200 %, et clonage 31/31, dont Archives et restauration du focus. |
| CA-16 · Création et lot libre | Douze parcours de création manuelle, huit scénarios de sauvegarde et reprise avec verrouillage du modèle, et cinq scénarios Chasse. Dotation 12/12, plus quatre scénarios avec texte agrandi à 200 %. |

Le portail passe 441 tests, TypeScript, ESLint et le build. Côté backend, 791 contrôles d’architecture et 36 tests de la sélection PostgreSQL passent. Les suites backend élargies présentent cinq échecs dans des doubles ou des assertions historiques. La comparaison avec `HEAD` confirme que les chemins en cause sont inchangés. Les suites élargies restent à rejouer sur `HEAD` pour confirmer cette attribution.

Le [guide Animation](../../../livrables/formation/animation/guide-quotidien-localeo-animation.pdf) compte 26 pages rendues et relues. Ses 25 liens de sommaire et 25 liens de retour sont vérifiés. La copie embarquée est identique. Le profil et l’assistance servent le PDF contrôlé à 390 et 1 024 px, y compris lorsque la lecture des demandes d’assistance échoue. Le guide Commerçant reste applicable aux gestes de consultation du flyer et d’utilisation des QR.

La livraison réutilise les contrats API, le stockage et la configuration de déploiement. Le test `test_complete_dataset_relations` sur PostgreSQL 18 jetable confirme les dix visuels distincts rattachés aux éditions générées et les deux préparations prévues sans image. La boucle de correction s’appuie sur Backend et Animation. La recette a utilisé des API synthétiques et PostgreSQL local. L’EPIC 85 est en cours.

## E85-EVO-02 — Rubriques selon l’état de l’édition

| Critère | Preuves locales |
| --- | --- |
| CA-17 · Reprendre une préparation | Six configurations de liste passent, dont 320 et 390 px et le zoom à 200 %. Le lien historique ouvre le dossier et les retours restituent la recherche, le filtre, la deuxième page et le focus, aussi depuis **À traiter**. Huit scénarios de sauvegarde et reprise passent. Le banc du guide vérifie le retour à 390 et 1 024 px. [Liste et retours](../../../../localeo-animation/tests/browser/mobile-first-lists.mjs) · [Sauvegarde et reprise](../../../../localeo-animation/tests/browser/wa-b1-preparations.mjs) |
| CA-18 · Navigation suivant l’état | Le banc organisateur passe 29 scénarios Chromium à 1 280 et 390 px, avec un contrôle de repli à 320 × 256 px. L’ancien lien Tirage explique la fermeture attendue sans lecture du tirage, la fermeture effective ouvre Tirage et Bilan, et le résumé d’annulation et les destinations historiques restent accessibles selon les droits. Le banc de navigation passe huit scénarios, dont 320 et 390 px et texte à 200 % à 320 et 1 280 px. La frise passe 39 scénarios à 320, 390 et 1 280 px. [Parcours organisateur](../../../../localeo-animation/tests/browser/po-organisateur.mjs) · [Navigation](../../../../localeo-animation/tests/browser/animation-workspace-ux.mjs) · [Frise](../../../../localeo-animation/tests/browser/workflow-timeline.mjs) |
| CA-19 · Réglages après publication | Le banc organisateur contrôle le focus de l’ancien lien sur Dates et inscriptions, le droit de lecture et la configuration publiée en lecture seule. Le banc dédié passe à 390 et 1 280 px pour la capacité, la prolongation et la réouverture des inscriptions, la lecture seule, la garde de saisie, le conflit et la récupération d’un reçu après perte de réponse. Le banc du guide vérifie les dates et inscriptions, le contact et l’annonce du tirage dans Exploitation. [Parcours organisateur](../../../../localeo-animation/tests/browser/po-organisateur.mjs) · [Réglages d’exploitation](../../../../localeo-animation/tests/browser/parametres-exploitation.mjs) |

Le portail passe 442 tests, TypeScript et ESLint. Les six modèles passent leurs 12 parcours complets à 390 et 1 280 px. Le bilan passe huit configurations de largeur et de zoom. L’entrée depuis Mes archives ouvre le bilan définitif à 320 et 1 280 px et laisse les dossiers de fin accessibles. Le banc du guide produit 37 captures sur deux largeurs sans erreur navigateur, lecture API imprévue ni écriture.

Le [guide Animation](../../../livrables/formation/animation/guide-quotidien-localeo-animation.pdf) compte 27 pages rendues et relues. Il ajoute un geste dédié aux réglages après publication et documente l’accès à Préparations et au bilan provisoire. Les 26 entrées de sommaire, les 26 liens de retour et les 27 signets ont été contrôlés. `npm run guide:check` confirme l’identité de la copie embarquée et le [banc du guide](../../../../localeo-animation/tests/browser/animation-guide.mjs) vérifie les liens au clavier et le PDF servi à 390 et 1 024 px, y compris avec l’assistance indisponible.

La relecture du [guide Commerçant](../../produit/formation/commercant/guide-quotidien-commercant.md) a confirmé que les gestes d’invitation, de préparation du commerce, de consultation du flyer et d’utilisation des QR de lieu s’appliquent toujours. Le portail utilise les statuts, capacités et contrats API existants. Les scénarios de démonstration existants couvrent les états concernés. Cette recette locale utilise des données synthétiques. La qualification avec des gestionnaires en environnement publié reste à faire.

### Ajustements du 26 novembre 2026

Le modèle choisi apparaît à côté de **Nouvelle animation**. Les informations demandées avant de poursuivre sont présentées dans l’encart **Pour continuer**. La revue **Clôture** s’ouvre depuis la fiche dès la publication, y compris avant l’échéance. **Gains et remises** distingue la déclaration d’une remise de lot externe des autres événements de suivi.

Chromium confirme 12 parcours de création, 29 parcours organisateur et huit configurations de navigation, dont texte à 200 %. La déclaration de remise passe dix scénarios à 320 et 1 280 px. Ces scénarios couvrent la confirmation, le refus du lot, le conflit de version, la lecture seule et le reçu après perte de réponse. Le guide Animation et sa copie embarquée ont été actualisés et relus. L’accès au PDF passe à 390 et 1 024 px. [Déclaration de remise](../../../../localeo-animation/tests/browser/dotation.mjs) · [Guide dans l’application](../../../../localeo-animation/tests/browser/animation-guide.mjs)

<a id="e85-evo-03-priorite-remise"></a>

## E85-EVO-03 — Priorité à la remise du lot

La recette E85-CA-20 part d’Animation `a69d11c` et des modifications
locales. Le build avant cette évolution reproduit le formulaire de suivi
affiché d’emblée à 320 px. Après l’évolution, l’ouverture donne la priorité
à la déclaration de remise. La commande secondaire ouvre le suivi sur demande.

- Le [banc Dotation](../../../../localeo-animation/tests/browser/dotation.mjs)
  passe 20 parcours ciblés à 320 et 1 280 px. Les cas remise et refus sont
  rejoués avec l’annulation au clavier et le retour du focus, puis à 320 px
  avec texte à 200 %. Les cas de conflit de version et de réponse perdue
  conservent les saisies et la vérification du reçu.
- Les scénarios ciblés du [banc Bons numériques](../../../../localeo-animation/tests/browser/digital-prizes.mjs)
  et du [banc Productivité](../../../../localeo-animation/tests/browser/productivity-operations.mjs)
  valident le suivi d’un bon, la reprise d’une page de gains, la saisie pendant
  la relecture de l’historique et le reçu après réponse perdue. Les deux bancs
  complets s’arrêtent aussi sur la version de départ, respectivement sur une
  sélection de stock désactivée et sur le filtre de recherche des participants
  masqué. Les scénarios de suivi ont été rejoués séparément.
- Les 442 tests de `pnpm test`, TypeScript, ESLint et le build isolé passent.
  Les formes de commande, droits et reçus viennent du contrat existant.
  La recette s’appuie sur des réponses API synthétiques. Les données de
  démonstration disponibles suffisent à alimenter le détail du gain.
- Le [guide Animation](../../../livrables/formation/animation/guide-quotidien-localeo-animation.pdf)
  présente les deux actions et la confirmation de remise en page 22. Les
  captures du choix initial à 390 et 1 024 px se trouvent dans le rapport de
  recette. Les 28 pages du PDF et ses 54 liens internes ont été vérifiés.
  La copie embarquée correspond au PDF canonique et son accès dans le build
  a été vérifié aux deux largeurs. Le guide Commerçant couvre la remise par
  le Scanner de Pro, qui relève d’un autre parcours.

## E85-EVO-BILAN-DIFFUSION — Bilan et rapport à partager

Recette locale du 27 novembre 2026, sur les bases Backend `204c6466` et
Animation `7e936e4` avec l’évolution. Les contrôles finaux de rendu et
d’architecture ont aussi été rejoués avec Backend `aea3811d`.
Voir les [critères du bilan](bilan-diffusion.md).

| Critère | Vérification exécutée |
| --- | --- |
| E85-CA-21 | Deux volets du [banc Bilan](../../../../localeo-animation/tests/browser/animation-workspace-ux.mjs) réussis, chacun sur huit configurations jusqu’à 320 px avec texte à 200 %. Les scénarios couvrent notamment les états provisoire et définitif, les téléchargements des trois formats, le focus après actualisation et le refus de télécharger les annexes quand la route de diffusion est indisponible. |
| E85-CA-22 | Quatre tests [PostgreSQL 18.3](../../../../localeo-backend/tests/security/test_bilan_pdf_postgres.py) réussis sur une base jetable migrée. Ils couvrent le changement de jour de Paris en été et en hiver, le tenant, les validations exclues, les bornes et la cohérence de l’instantané pendant une inscription concurrente. Les deux plans synthétiques utilisent les index d’édition. La médiane passe de 2,1 à 18,2 ms entre 1 000 et 10 000 lignes cibles par table pour 30 jours rendus. |
| E85-CA-23 | Les [tests de rendu](../../../../localeo-backend/tests/infrastructure/test_bilan_animation_pdf.py) vérifient les états du tirage, les mesures manquantes, le regroupement des dates, les valeurs et les pics, la pagination, la langue et les liens du sommaire. Toutes les pages de rapport complet, provisoire partiel et interne ont été rendues et relues sur données fictives. |
| E85-CA-24 | Les [tests API](../../../../localeo-backend/tests/api/test_bilan_pdf_export.py) et [de l’instantané](../../../../localeo-backend/tests/application/animation_locale/test_bilan_pdf_snapshot.py) vérifient les droits, le refus du débordement et les deux projections. Les deux PDF déclarent le transport de session Animation dans le contrat généré, documentaire et embarqué. La route CSV conserve le contrat déjà consommé. |

Les 44 tests backend ciblés et les 793 contrôles d’architecture passent. Les
443 tests d’Animation, TypeScript, ESLint et le build isolé passent. Le profil
général de défilement s’arrête dans la liste Animations avant le Bilan, avec
le même résultat sur un build antérieur.

Le [guide Animation](../../../livrables/formation/animation/guide-quotidien-localeo-animation.pdf)
présente le téléchargement en page 25 et utilise des captures réelles du
portail sur API synthétique. Les 30 pages rendues et les 58 liens internes ont
été relus. La copie distribuée est vérifiée depuis Aide et support et le menu
du compte à 390 et 1 024 px, y compris lorsque le support est indisponible. Le
guide Commerçant couvre les gestes dans Pro. Les données de démonstration
existantes alimentent les mêmes lectures. Les vérifications publiées ici
portent sur l’environnement local.

## E85-EVO-VISUEL · 28 novembre 2026

Les vérifications locales utilisent les bases Backend `d4e26d90`, Animation `60832f9`, Marketplace `ec7cf5f` et Pro `46a6990`, avec le diff de cette évolution. [Spécification du visuel](visuel-animation.md)

| Critère | Vérification locale |
| --- | --- |
| E85-CA-25 | Les tests navigateur Animation vérifient la navigation par la revue et le lien ancien, le focus, le choix d’un exemple, l’import et le retrait. Recette de navigation à 320, 390 et 1 280 px. [Navigation](../../../../localeo-animation/tests/browser/flyer-navigation.mjs) · [Personnalisation](../../../../localeo-animation/tests/browser/flyer-personnalisation.mjs) |
| E85-CA-26 | Les tests d’infrastructure vérifient la présence, le décodage et la distinction des 18 WebP, à raison de trois par moteur. La planche rendue permet de relire le geste de scan et le thème dans les deux recadrages. [Catalogue des visuels](../../../../localeo-backend/tests/infrastructure/animation_locale/test_exemples_visuels.py) |
| E85-CA-27 | Le passage des 18 couvertures finales par le backend donne des vignettes Live de 9,6 à 14,7 Kio, des cartes Marketplace de 21,9 à 34,0 Kio et des images de fiche de 99,2 à 171,3 Kio. Les tests vérifient aussi la conversion des anciens PNG. Deux scénarios navigateur par lecteur vérifient le chargement et le repli dans Live, Marketplace et Pro sur téléphone et bureau. [Conversions](../../../../localeo-backend/tests/infrastructure/animation_locale/test_illustration_flyer.py) · [Visibilité Pro](../../../../localeo-commercant/tests/e2e/animations.spec.js) |
| E85-CA-28 | Les cas ciblés sur PostgreSQL 18 couvrent la sélection et le refus d’un exemple étranger, le rattachement atomique du PNG et de ses trois WebP, la diffusion, le renouvellement d’URL au remplacement et le retrait. La recette du flyer vérifie conflit et reprise par reçu. [Tests transactionnels](../../../../localeo-backend/tests/security/test_illustration_flyer_publique_postgres.py) |
| E85-CA-29 | Les 31 pages Animation et les 18 pages Pro ont été rendues et relues. Les captures finales illustrent un passage validé par QR. Les liens chargent en navigateur les PDF identiques aux copies canoniques. Les contrats synchronisés présentent 445 opérations Animation et 70 Pro sans écart sémantique. [Guide Animation](../../../livrables/formation/animation/guide-quotidien-localeo-animation.pdf) · [Guide Commerçant](../../../livrables/formation/commercant/guide-quotidien-localeo-commercant.pdf) |

Le flyer A4 du Passeport a été rendu avec le visuel final. Le scan en boutique est lisible dans l’illustration et le QR d’inscription est visible dans son bloc dédié. La suite Node complète d’Animation est passée en relance. Six tests ciblés passent sur le catalogue final et le transfert des documents de démonstration.

La recette complète du jeu de démonstration sur PostgreSQL 18 donne 12 réussites, dont `test_complete_dataset_relations`, et deux échecs hors du parcours de visuel. Le scénario Vitrines Pâques refuse d’attester un passage sur une étape invalide. La recette de sauvegarde et réinstallation s’arrête à l’inventaire des trois tables Passkeys Pro. La relance ciblée réussit avec le visuel final, ses dérivés et les deux éditions publiques, l’une illustrée et l’autre en repli. [Tests du jeu de démonstration](../../../../localeo-backend/tests/integration/test_demo_dataset.py)

### Couvertures de Découvrir

**28 novembre 2026.** L’extension d’E85-CA-27 porte sur les cartes de **Découvrir** et les légendes de l’aperçu organisateur. Les bases locales sont Marketplace `ec7cf5f` et Animation `60832f9` avec leurs modifications de travail. Chromium utilise les builds isolés et les API simulées. [Décision et recette attendue](visuel-animation.md#couverture-des-cartes-découvrir-dans-live)

- **E85-CA-27.** À 320, 390 et 1 280 px, les scénarios vérifient le bandeau de 160 px sur toute la largeur, la miniature d’une réponse historique, une période à carte seule et une liste mixte. Les requêtes contiennent une miniature paysage par carte illustrée et le visuel de fiche à l’ouverture. L’action s’ouvre au clavier et reprend le focus au retour. Les captures avec les dérivés WebP du Passeport et du Jeu des vitrines ont été relues. Ces fichiers de 480 × 270 px pèsent 28 924 et 24 958 octets, sous le plafond de 35 Kio. [Recette des couvertures](../../../../localeo-marketplace/tests/visual/live-iconography-discovery.spec.cjs)
- **E73-LH-07 et E73-LH-08.** Le contrôle du premier écran à 390 px passe pour une édition sans image et une édition au format compact historique. La couverture paysage place l’action plus bas dans le défilement. La réponse 404 différée conserve la hauteur du bandeau et la position du bouton. Les retours depuis la troisième page et la vignette de fiche commerce sont vérifiés sur les tailles prévues. [Stabilité](../../../../localeo-marketplace/tests/visual/live-hierarchy-fluidity.spec.cjs) · [Continuité](../../../../localeo-marketplace/tests/visual/live-discovery-continuity.spec.cjs) · [Liste commerce](../../../../localeo-marketplace/tests/visual/live-card-actions-layout.spec.cjs)
- **Guide Animation.** Le parcours de choix et de retrait confirme les deux légendes à 320, 390 et 1 280 px. La page 15 a été rendue et relue. La comparaison du rendu confirme l’identité des 30 autres pages. Le test d’accès vérifie le lien et les octets du PDF embarqué. Le guide Commerçant décrit la fiche Pro, qui consomme le visuel de fiche indépendamment du catalogue Live. [Guide Animation](../../../livrables/formation/animation/guide-quotidien-localeo-animation.pdf) · [Navigation](../../../../localeo-animation/tests/browser/flyer-navigation.mjs) · [Accès au guide](../../../../localeo-animation/tests/browser/animation-guide.mjs)

La première passe `2026-11-28T11-44-04-158Z-2HyrJF` compte 70 réussites et sept écarts sur la hauteur d’image et les attentes des tests concernés. Après correction, `2026-11-28T11-50-26-506Z-nSlzAy` confirme les trois scénarios de couverture et les retours de navigation. Elle isole un écart de fixture dans le contrôle du premier écran, qui s’exécutait avec le paysage. `2026-11-28T11-52-19-736Z-jD7Xdx` valide les trois scénarios de compatibilité et de stabilité avec les entrées prévues. Les rapports sont conservés sous `localeo-marketplace/test-results/visual-runs/`.

Le choix de variante est local à l’interface et utilise les URL, budgets et contrôles de visibilité du contrat existant. Les deux exemples proviennent du catalogue déjà livré. Les règles et données de génération, les migrations et la configuration de diffusion relèvent du [périmètre du visuel partagé](visuel-animation.md#images-et-contrat).

### Couvertures de Mon carnet

Le complément d’E85-CA-27 a été réalisé et vérifié localement sur les bases
Backend `2ca8fd9e`, Marketplace `05bec98` et Animation `5b324bc`, avec les
modifications de travail. [Rendu, visibilité et contrat](visuel-animation.md#couverture-des-cartes-de-mon-carnet)

- Chromium vérifie le recadrage bord à bord à 320, 390 et 1 280 px, le cycle en
  surimpression, le résultat personnel dans le corps et les cartes mixtes.
  Un visuel absent garde le format compact. Un 404 conserve le bandeau et son
  pictogramme. À 320 px et texte agrandi à 200 %, la pastille et le pictogramme
  restent lisibles ensemble. Les trois tests passent dans `2026-11-28T14-53-06-768Z-8aFh2S`.
  [Recette Mon carnet](../../../../localeo-marketplace/tests/visual/live-audit-carnet.spec.cjs)
- Six contrôles passent dans `2026-11-28T14-54-26-366Z-BdvZyq` pour le carnet vide
  et mixte, le reçu de tombola, le retour clavier à la participation et les
  couvertures de Découvrir aux trois largeurs. Les deux rapports proviennent
  de builds isolés, avec API simulées. Les 27 tests Node ciblés et ESLint hors
  sorties de travail passent. [Retour clavier](../../../../localeo-marketplace/tests/visual/live-return-continuity.spec.cjs)
- Les 66 tests backend ciblés et les 795 contrôles d’architecture et de domaine
  passent. Le champ facultatif `visuel_vignette_url` des deux contrats canoniques
  correspond aux exports hors ligne. [Contrat E41](../epic-41-api/openapi.json) · [Contrat E42](../epic-42-localeo-live/openapi.json)
- Cinq scénarios passent sur PostgreSQL 18 jetable. Le carnet suit la visibilité
  publique, le remplacement et le retrait du visuel. Pour 1, 10 et 50 animations
  distinctes, les 15 lectures du carnet sont complétées par une seule lecture
  groupée des visuels, avec ou sans suivi de préparation. La première passe du
  test comptait toutes les lectures dans le plafond de 15 et échouait sur ces
  deux cas. La relance contrôle séparément les deux budgets. `EXPLAIN ANALYZE`
  retourne 50 références à 55 et à 550 rattachements, en 2,902 et 2,831 ms sur
  cette base locale, avec 709 et 736 blocs en cache.
  [Recette PostgreSQL](../../../../localeo-backend/tests/security/test_rappels_live_postgres_e73.py)
- La légende de l’aperçu Animation a été recapturée avec l’exemple **Passage
  validé en boutique**. Les 31 pages du PDF ont été rendues et relues. Le contrôle
  de synchronisation et la recette d’accès en navigateur à 390 et 1 024 px
  retrouvent les octets du PDF canonique. Le guide Commerçant couvre la version
  de fiche utilisée dans Pro. La recette de démonstration reprend les éditions
  illustrée et sans visuel du jeu existant. [Guide Animation](../../../livrables/formation/animation/guide-quotidien-localeo-animation.pdf) · [Recette de démonstration](../../exploitation/demonstration/realisation-recette.md)

### Miniatures dans les listes de Localeo Animation

Les vérifications locales utilisent les bases Backend `212e7268` et Animation
`6ab648c` avec l’évolution. [Rendu et contrat](visuel-animation.md#miniatures-dans-les-listes-de-localeo-animation)

- **E85-CA-27.** Les six profils Chromium passent à 320, 390, 768, 1 280 et
  1 440 px, et à 390 px avec le texte à 200 %. Ils vérifient la miniature à
  gauche du titre, le titre long, les deux replis et la prochaine action.
  À 390 et 1 280 px, la recette vérifie aussi le retrait, le remplacement, le
  réessai d’une lecture, la conservation de la miniature durant un échec de
  pagination, le retour clavier à la ligne filtrée et le chargement de l’image
  d’une archive seulement à l’approche de l’écran. Le fichier de recette mesure
  216 × 216 px et 10 360 octets. Rapport local `tmp/visuel-liste-qa/listes-m8lXUK`.
  [Recette des listes](../../../../localeo-animation/tests/browser/mobile-first-lists.mjs)
- PostgreSQL 18 vérifie le choix courant en brouillon et dans les archives,
  le dérivé WebP existant, le PNG historique, le remplacement, le retrait et
  les refus d’accès. Le premier passage backend compte 917 réussites, dont
  796 contrôles d’architecture et de domaine. Deux vérifications ont été
  reprises. Le test HTTP, qui attendait un autre en-tête de cache, passe avec
  la valeur `no-store` réellement appliquée aux réponses protégées. La relance
  ciblée sur la version finale du code confirme les quatre scénarios choisis.
  [Recette des images privées](../../../../localeo-backend/tests/security/test_illustration_flyer_postgres.py)
- Le banc AP-08/AP-22, rejoué seul après des dépassements de latence au premier
  passage, passe à 25 et 100 lignes pour 1 000 et 10 000 animations. Les trois
  requêtes SQL du dépôt incluent une seule lecture documentaire. Les maxima
  sur cinq lectures enrichies à cache chaud sont de 88 à 251 ms. Les plans
  utilisent l’index du rattachement à 10 000 animations. Le scénario mixte à
  dix opérateurs mesure 455 ms au maximum sur ce poste. Rapports locaux
  `tmp/visuel-liste-backend-20261128155501-30408`.
  [Banc PostgreSQL](../../../../localeo-backend/tests/security/test_productivite_animation_postgres.py)
- Les deux opérations et leurs schémas concordent avec les exports hors ligne
  dans E41 et dans le contrat embarqué Animation. Les 95 chemins de l’export
  E42 sont identiques au contrat Live. [Contrat E41](../epic-41-api/openapi.json) · [Contrat Animation](../../../../localeo-animation/src/imports/openapi.json)
- TypeScript, ESLint et la construction PWA passent. Le passage complet
  `pnpm test` compte 444 réussites sur 445, avec un délai dépassé de 15 secondes
  sur le diagnostic de démarrage PWA. La relance séquentielle des
  `browser-runner.test.mjs` et `flyer-http-contracts.test.mjs` passe ses six tests,
  diagnostic PWA compris.
- **E85-CA-29.** Le guide Animation montre la liste mixte et précise l’usage
  du cadrage carré. Les 31 pages ont été rendues, les pages 2, 4 et 15
  modifiées ont été relues et les autres rendus correspondent à l’édition
  précédente. Les 60 liens internes et les 31 signets sont présents.
  `pnpm guide:check` confirme la copie embarquée. Le banc navigateur vérifie
  les accès par le compte et par Aide et support, ainsi que le PDF servi, à
  390 et 1 024 px.
  [Guide Animation](../../../livrables/formation/animation/guide-quotidien-localeo-animation.pdf) · [Recette d’accès](../../../../localeo-animation/tests/browser/animation-guide.mjs)
- Le guide Commerçant décrit le visuel de la fiche Pro. Le contrôle du jeu de
  démonstration a porté sur le générateur et les éditions illustrée et sans
  visuel décrites par la recette existante.
  [Guide Commerçant](../../produit/formation/commercant/guide-quotidien-commercant.md) · [Recette du jeu existant](../../exploitation/demonstration/realisation-recette.md)

## E85-EVO-EXPLOITATION · 30 novembre 2026

Recette locale de Localeo Animation sur la base `ac59271` avec les changements
de ce lot, en Chromium sur le build PWA avec API synthétiques.

| Critère | Preuve |
| --- | --- |
| E85-CA-18 · Frise et navigation | 39 cas de frise à 320, 390 et 1 280 px, dont le résumé mobile et le dépliage clavier. 37 cas de navigation, de liens directs et de droits. Les six modèles passent leur parcours de publication, suivi, clôture et tirage à 390 et 1 280 px. [Frise](../../../../localeo-animation/tests/browser/workflow-timeline.mjs) · [Navigation](../../../../localeo-animation/tests/browser/po-organisateur.mjs) · [Parcours par modèle](../../../../localeo-animation/tests/browser/e85-parcours-modeles.mjs) |
| E85-CA-19 · Réglages publiés | Les trois vues chargent le réglage demandé et alignent **Actualiser**. Les liens historiques placent le focus sur le formulaire ciblé. Les essais dates à 390 et 1 280 px couvrent la capacité, le conflit, la réconciliation du reçu, la prolongation, la réouverture et la lecture seule. Les 15 cas contact couvrent notamment les droits, le mobile et le texte agrandi. [Dates](../../../../localeo-animation/tests/browser/parametres-exploitation.mjs) · [Contacts](../../../../localeo-animation/tests/browser/contact-public.mjs) |
| E85-CA-31 · Lectures et gestes quotidiens | Les recettes vérifient le CSV dans **Détail des validations**, la lecture ciblée des événements et la restauration du filtre au retour dans **Participants**. La revue et la confirmation se font dans **Clôture**. Les 17 cas Vitrines et les 8 cas Juste Prix couvrent les gardes et la lecture du gel par lots, dont le maintien du focus et du filtre. [Exploitation](../../../../localeo-animation/tests/browser/exploitation.mjs) · [Vitrines](../../../../localeo-animation/tests/browser/e78-vitrines.mjs) · [Juste Prix](../../../../localeo-animation/tests/browser/section-refresh-juste-prix.mjs) |

Les 445 tests unitaires, le contrôle TypeScript, le lint et la construction PWA
locale ont réussi. Le [guide Animation du 30 novembre](../../../livrables/formation/animation/guide-quotidien-localeo-animation.pdf)
a été capturé sur l’application et relu sur les 31 pages. Le banc du guide
vérifie les gestes à 390 et 1 024 px et le PDF embarqué servi par l’application.
`npm run guide:check` confirme son identité avec le livrable canonique.
[Recette du guide](../../../../localeo-animation/tests/browser/animation-guide.mjs)

L’évolution compose les lectures et commandes existantes dans le frontend.
Le serveur conserve les capacités, le cycle, la qualification et le gel.
Le schéma, les contrats partagés, la configuration de déploiement et le
générateur de démonstration sont hors du périmètre de cette évolution d’interface.
Les gestes du guide Commerçant s’effectuent dans Localeo Pro.

## E85-EVO-MINIMUM-COMMERCANTS · 30 novembre 2026

**E85-CA-32.** Sur Localeo Animation `bb96ec4` avec l’évolution locale,
les douze parcours Chromium à 390 et 1 280 px passent avec API synthétique.
Le Passeport, la Tombola locale, le Juste Prix et les Vitrines bloquent à
zéro, passent avec un seul commerce sélectionné au clavier et transmettent
son identifiant à la création. La Chasse réutilise un parcours dans ces
douze cas. Le banc de préparation exerce aussi le passage avec un seul
commerce à l’adresse complète, parmi ses 98 contrôles réussis. La Tombola
publique crée son brouillon avec une sélection vide. Les douze cas de
création manuelle et de reprise passent également. Les douze cas de réglage
du seuil de qualification confirment les choix de l’organisateur en création
et en configuration du Passeport, du Juste Prix et des Vitrines.
[Parcours par modèle](../../../../localeo-animation/tests/browser/e85-parcours-modeles.mjs) · [Préparation guidée](../../../../localeo-animation/tests/browser/generation-preparation.mjs) · [Création manuelle](../../../../localeo-animation/tests/browser/po-creation-continuite.mjs) · [Seuil de qualification](../../../../localeo-animation/tests/browser/qualification-threshold.mjs)

Le backend `d959056c` applique ses contrôles de publication existants. Les
152 tests ciblés de domaine passent, dont un accord accepté, les accords
manquants, le minimum personnalisé de la Chasse et les jeux classiques.
Une exécution élargie donne 163 réussites et un échec sur le titre du
règlement Passeport. Les tests de démonstration donnent 76 réussites et un
échec sur le contrôle de période d’une preuve. Ces deux échecs sont constatés
sur le backend sans modification. La démonstration et la reprise utilisent
les règles des éditions de leurs scénarios. Les parcours Pro et Live ont
passé leurs sélections de 26 et 34 tests, respectivement.
[Politique de publication](../../../../localeo-backend/tests/domain/animation_locale/test_politique_participation_publication.py) · [Règles par modèle](modeles.md#minimum-de-commerçants-par-modèle)

TypeScript, ESLint, 445 tests Animation et les builds de recette et PWA
passent. Le guide Animation indique le minimum et le cas de la Tombola
publique. Les 31 pages sont rendues, la page 8 est relue et les 30 liens du
sommaire ont les destinations attendues. La copie embarquée est identique
au PDF canonique. Le banc du guide vérifie les accès et le fichier servi à
390 et 1 024 px. Le guide Commerçant décrit les gestes d’invitation et de
mission dans Pro, qui utilisent la même procédure. L’assistant s’appuie
sur les capacités du catalogue existant, avec le même contrat et les mêmes
données. La vérification est locale.
[Guide Animation](../../../livrables/formation/animation/guide-quotidien-localeo-animation.pdf) · [Guide Commerçant](../../produit/formation/commercant/guide-quotidien-commercant.md) · [Recette du guide](../../../../localeo-animation/tests/browser/animation-guide.mjs)

### E85-CA-16 · Saisie des lots libres à la création du 30 novembre 2026

Les douze parcours des six modèles passent à 390 et 1 280 px. Ils vérifient que le premier lot s’ouvre avec une quantité de 1 et que le brouillon reçoit les quatre champs et leur ordre. Le banc Dotation passe douze scénarios, dont six à 320 et 390 px avec le texte agrandi à 200 %. Il vérifie l’aide à la saisie, l’ajout et le retrait au clavier, le repli, le retour du focus, la pagination des positions et la conservation des valeurs et de l’ordre jusqu’à la création. Il exerce aussi le formulaire du brouillon et le refus de modification. [Parcours par modèle](../../../../localeo-animation/tests/browser/e85-parcours-modeles.mjs) · [Dotation](../../../../localeo-animation/tests/browser/dotation.mjs)

Les 104 contrôles de préparation guidée passent à 390 et 1 280 px. Sur téléphone, la demande à Léo transmet le lot externe après un passage par le mode numérique et un retour depuis le récapitulatif. Les huit parcours de sauvegarde et reprise passent aux mêmes largeurs. Une préparation existante en remise externe affiche le premier formulaire vide, puis restitue le lot incomplet après enregistrement et rechargement. [Préparation guidée](../../../../localeo-animation/tests/browser/generation-preparation.mjs) · [Sauvegarde et reprise](../../../../localeo-animation/tests/browser/wa-b1-preparations.mjs)

Les douze parcours de création manuelle et continuité passent à 390 et 1 280 px. Ils fournissent des captures de la saisie et de l’ordre d’attribution sur l’application construite. La recette utilise Chromium et une API synthétique. [Création manuelle et continuité](../../../../localeo-animation/tests/browser/po-creation-continuite.mjs)

La Tombola publique passe aux trois largeurs de recette. Les douze configurations du seuil de qualification passent pour le Passeport, les Vitrines et le Juste Prix. TypeScript, ESLint et le build PWA local passent, ainsi que 22 tests ciblés sur la dotation, les bons numériques, la préparation manuelle et le catalogue des modèles. [Tombola publique](../../../../localeo-animation/tests/browser/public-tombola.mjs) · [Seuil de qualification](../../../../localeo-animation/tests/browser/qualification-threshold.mjs)

Le guide Animation illustre la saisie lors de la création à partir d’une capture du portail. Les 32 pages sont rendues et relues. Les 31 liens du sommaire, les retours et les signets pointent vers les pages attendues. La copie embarquée correspond au PDF du projet. Le menu du compte et **Aide et support** ouvrent au clavier le PDF vérifié à 390 et 1 024 px, y compris quand l’assistance est indisponible. [Guide Animation](../../../livrables/formation/animation/guide-quotidien-localeo-animation.pdf) · [Recette d’accès](../../../../localeo-animation/tests/browser/animation-guide.mjs)

Le portail utilise les contrats, autorisations, données et règles de publication existants. La modification porte sur la saisie du portail Animation. Le guide Commerçant décrit les gestes de remise des bons dans Pro. [Guide Commerçant](../../produit/formation/commercant/guide-quotidien-commercant.md)

## E85-EVO-CHOIX-CHASSE · 30 novembre 2026

**E85-CA-33.** Le rejeu du 1er décembre 2026 sur la base Animation `72b1d0f` avec les changements de cet écart valide les 136 contrôles de `node tests/browser/generation-preparation.mjs` à 390 et 1 280 px avec Chromium et des API simulées. Le banc vérifie les listes, les valeurs initiales, la sélection au clavier, le retour à l’étape, le récapitulatif et les valeurs reçues par la demande à Léo. La révision restitue les textes historiques et les transmet lors de l’enregistrement. TypeScript, ESLint sur le formulaire et les 10 tests Node de la génération passent. [Choix dans le formulaire](../../../../localeo-animation/src/app/components/GenerationPreparationView.tsx) · [Recette navigateur](../../../../localeo-animation/tests/browser/generation-preparation.mjs)

Les listes relèvent de la présentation du brief. Le portail sauvegarde et envoie les libellés dans les champs texte que les contrats E55, les données existantes et le générateur utilisent déjà. La distribution suit le build PWA courant. Le guide Commerçant décrit l’invitation et la mission en magasin, qui interviennent après la préparation du brief. [Spécification des choix](modeles.md#choisir-le-public-et-la-difficulté) · [Guide Commerçant](../../produit/formation/commercant/guide-quotidien-commercant.md)

Le guide Animation illustre le geste au chapitre 7. Les 32 pages ont été rendues. Le sommaire et le chapitre modifié ont été relus et les 30 autres pages présentent le même rendu que l’édition de départ. Les 31 liens du sommaire, les retours et les signets ont été contrôlés. `npm run guide:check` confirme l’égalité des copies et `node tests/browser/animation-guide.mjs --access-only` vérifie le PDF servi par le build PWA à 390 et 1 024 px. [Guide Animation](../../../livrables/formation/animation/guide-quotidien-localeo-animation.pdf) · [Accès au guide](../../../../localeo-animation/tests/browser/animation-guide.mjs)

## E85-EVO-PARCOURS-SIX-ETAPES · 1er décembre 2026

La fiche affiche **Vue d’ensemble**, la rubrique de travail selon l’état confirmé et **Dossier** dans la révision Animation `a1fca4f`. Un lien direct conserve sa destination, son édition et ses paramètres de travail. Le parcours réutilise les versions, permissions, lectures et commandes du moteur. [Parcours et correspondance des accès](README.md#retrouver-les-rubriques-actuelles)

| Critère | Preuve locale |
| --- | --- |
| **E85-CA-09** | Les douze parcours Chromium des six modèles à 390 et 1 280 px passent avec API synthétique. Ils vérifient le reçu de publication, les inscriptions avant démarrage, le participant et ses preuves, le gel applicable, le bilan provisoire après fermeture, puis tirage, résolution, fin et archive. Les requêtes d’écriture et leurs préconditions sont contrôlées. [Parcours par modèle](../../../../localeo-animation/tests/browser/e85-parcours-modeles.mjs) |
| **E85-CA-13 et 18** | 43 cas du banc organisateur et 39 du banc de frise couvrent les destinations selon l’état, l’absence de tirage, les accès historiques, les droits et la navigation clavier mobile. Le bilan reste accessible pendant la clôture. Les vues des archives suivent les droits et l’applicabilité de la dotation. [Parcours organisateur](../../../../localeo-animation/tests/browser/po-organisateur.mjs) · [Frise](../../../../localeo-animation/tests/browser/workflow-timeline.mjs) |
| **E85-CA-19 et 31** | Les lectures de dates, contact, participants, preuves, événements, bilan et supports s’ouvrent par des destinations nommées. Les huit profils de navigation et d’en-tête passent, dont 320 × 740 px avec le texte à 200 %. Le retour navigateur depuis Dates rétablit la configuration publiée. Le retour Dossier depuis Visuel et Flyer rétablit l’entrée d’origine. Une relecture locale de la fin conserve son focus. La revue indépendante a vérifié la distinction entre tirage absent et applicabilité inconnue ainsi que le périmètre des relectures du gel. [Recette de la fiche](../../../../localeo-animation/tests/browser/animation-workspace-ux.mjs) |
| **Guide Animation** | 33 pages rendues et relues. La recette Chromium vérifie la navigation et la lecture du fichier servi à 390 et 1 024 px, y compris au clavier et pendant une indisponibilité de l’assistance. La copie embarquée correspond au PDF canonique. [Guide Animation](../../../livrables/formation/animation/guide-quotidien-localeo-animation.pdf) · [Recette du guide](../../../../localeo-animation/tests/browser/animation-guide.mjs) |

TypeScript, ESLint, 447 tests Node et les builds de recette et PWA passent dans le worktree isolé. Le socle navigateur valide dix profils de navigation principale, 140 cas Lots et remises, la session et la PWA. Les deux profils du tableau de bord passent lors du rejeu après ajout du refus attendu de la lecture du cycle de vie dans l’API synthétique. Le rejeu des douze parcours par modèle après intégration confirme aussi les accès de la fiche. Le contrôle TypeScript du dossier de travail rencontre une incompatibilité des options de `SectionRefreshButton`, reproduite sur la base `6207322` avec la modification locale de ce composant.

Les fixtures adaptent le cycle aux états déjà produits par le backend. Le générateur de démonstration et les lecteurs Pro, Live et ERP utilisent leurs règles et contrats courants. Le guide Commerçant a été relu sur les invitations, préparatifs, validations et remises exécutés dans Pro. [Guide Commerçant](../../produit/formation/commercant/guide-quotidien-commercant.md)

## E85-EVO-PANNEAU-LATERAL · 1er décembre 2026

La recette locale part de la révision Animation `a1fca4f`. Elle utilise l’application construite dans un espace isolé, Chromium et des API synthétiques. Le panneau utilise les droits et destinations de la fiche. Les commandes et transitions restent prises en charge par les vues métier qui les produisent. [Comportement du panneau](README.md#passer-dune-vue-à-lautre-dans-une-rubrique)

| Critère | Preuve locale |
| --- | --- |
| **E85-CA-08 et 19** | Les huit profils de navigation passent. Les essais du Dossier à **Messages habitants** reprennent la vue au retour de l’onglet. La recette vérifie le retour navigateur depuis Visuel, les accès historiques et la protection du formulaire. À 320 × 740 px avec texte à 200 %, l’ouverture du Flyer rend son titre visible après fermeture du panneau et restitue le focus. Le banc de session synthétique vérifie l’abandon d’une navigation avec des objectifs non enregistrés à 1 280 et 320 px. [Recette de la fiche](../../../../localeo-animation/tests/browser/animation-workspace-ux.mjs) · [Session synthétique](../../../../localeo-animation/tests/browser/saas-journey.mjs) |
| **E85-CA-13 et 18** | Les douze parcours des six modèles passent à 390 et 1 280 px. Les 43 scénarios organisateur et les 39 scénarios de frise passent, y compris les revues, l’annulation et les lectures en erreur. Six cas de fin et d’archives et huit cas de navigation Lots et remises passent. [Parcours par modèle](../../../../localeo-animation/tests/browser/e85-parcours-modeles.mjs) · [Organisateur](../../../../localeo-animation/tests/browser/po-organisateur.mjs) · [Frise](../../../../localeo-animation/tests/browser/workflow-timeline.mjs) · [Fin et archives](../../../../localeo-animation/tests/browser/fin-animation.mjs) |
| **Panneau et affichage** | Les profils à 1 024 et 390 px ainsi que 320 px avec texte à 200 % vérifient le repli, Échap, le retour du focus et la garde de saisie depuis un groupe replié. À 320 px, **Gestion des dates**, **Vérifier la clôture** et **Actualiser** restent lisibles. Les tableaux larges conservent leur défilement local. [Panneau](../../../../localeo-animation/src/app/components/AnimationDetailPanel.tsx) |
| **Guide Animation** | 27 captures du portail local, 33 pages rendues, 13 pages modifiées relues et 20 pages de rendu identique. Les 32 liens du sommaire, les 32 liens de retour et les 33 signets sont vérifiés. À 390 et 1 024 px, le menu du compte et Aide ouvrent au clavier le PDF vérifié, y compris pendant une indisponibilité de l’assistance. La copie embarquée correspond au PDF canonique. [Guide Animation](../../../livrables/formation/animation/guide-quotidien-localeo-animation.pdf) · [Recette du guide](../../../../localeo-animation/tests/browser/animation-guide.mjs) |

Le typage, les 449 tests Node, ESLint et les builds de recette et PWA passent dans l’espace isolé. Les dix profils de navigation générale passent. Le banc PWA vérifie notamment les accès au clavier, le chargement hors ligne et l’actualisation explicite. Le build du workspace principal incluant les travaux locaux précédents passe aussi, ainsi que le rejeu de la navigation à 390 px sur ce build.

Le guide Commerçant a été relu sur les invitations, la préparation, le visuel et l’historique dans Pro. Le panneau appartient à la fiche organisateur Animation. Il réutilise les API, données, permissions du serveur et règles de démonstration existantes. [Guide Commerçant](../../produit/formation/commercant/guide-quotidien-commercant.md)

## E85-EVO-CODE-DU-JOUR · 1er décembre 2026

**E85-CA-09 et 13.** Quatre profils Chromium à 320, 390 et 1 280 px vérifient le code du jour dans **Vue d’ensemble** d’une tombola publique avec inscription sur place. À 320 px, la recette vérifie le texte à 200 %, l’absence de l’ancien code pendant la relecture à minuit Paris avec un navigateur réglé sur New York, puis la date et les six nouveaux chiffres. Elle vérifie aussi le refus, la reprise au clavier et la conservation du focus. Les vues hors **En cours**, le mode standard, un autre modèle et l’absence du droit de lecture ne déclenchent pas cette lecture. [Recette de la Tombola publique](../../../../localeo-animation/tests/browser/public-tombola.mjs)

Les 449 tests Node, le typage, ESLint et le build PWA de recette passent dans le worktree isolé construit depuis Animation `e3b5c72` avec les changements de ce lot. Le build PWA et les quatre profils de la Tombola publique passent aussi dans le dossier principal. Le typage de ce dossier signale encore l’incompatibilité des options `retainFocusWhileLoading` et `iconOnly` liée à l’édition locale de `SectionRefreshButton`.

Le bloc appelle la lecture protégée déjà utilisée par le flyer. Le serveur fournit les six chiffres et leur date et garde la décision d’autorisation. La modification de présentation s’inscrit dans les transitions, le contrat et le processus de livraison déjà utilisés par Animation. Le banc de recette fournit ses propres éditions fictives. [Affichage par modèle](modeles.md#tombola-publique)

Le guide Animation illustre le geste avec une capture du portail à 1 024 px et fait le lien depuis les supports. Les 33 pages ont été rendues, les deux pages modifiées relues et les 31 autres comparées à l’édition précédente. Le PDF servi correspond au canonique. Les accès au clavier depuis le compte et l’aide passent à 390 et 1 024 px. Le guide Commerçant a été relu sur les gestes de Pro, tandis que le code est consulté par l’organisateur dans Animation. [Guide Animation](../../../livrables/formation/animation/guide-quotidien-localeo-animation.pdf) · [Recette du guide](../../../../localeo-animation/tests/browser/animation-guide.mjs) · [Guide Commerçant](../../produit/formation/commercant/guide-quotidien-commercant.md)

## E85-EVO-ARBORESCENCE · 1er décembre 2026

| Critère | Vérification locale |
| --- | --- |
| **E85-CA-18 et 31** | Le panneau a été examiné à 1 600, 390 et 320 px, dont un profil de 320 × 740 px à 200 %. Les tests observent les retraits, les traits de liaison, l’entrée active, l’identité du style de titre, l’absence de débordement horizontal et le retour du focus après Échap et repli. [Panneau](../../../../localeo-animation/src/app/components/AnimationDetailPanel.tsx) |
| **E85-CA-19** | Dix profils Chromium de préparation couvrent le Juste Prix Local, le Passeport, les Vitrines et la Tombola publique. La vue choisie affiche son contenu, les autres parties restent masquées et la saisie se retrouve après un passage par Lots ou Mission. Les 247 contrôles du banc Chasse valident les trois lectures publiées, les liens historiques et le retour sur une saisie à cinq tailles et niveaux de zoom. [Configuration](../../../../localeo-animation/tests/browser/preparation-section-navigation.mjs) · [Chasse](../../../../localeo-animation/tests/browser/hunt-guided-workflow.mjs) |

Les huit profils de navigation de la fiche passent. La recette ouvre les trois sous-vues publiées, compare l’entrée active à son titre, vérifie le retrait du raccourci de Résultats et rejoue les liens directs et la protection de saisie. Seize tests Node couvrent les destinations et la garde. Les quatre profils de la Tombola publique rejouent la configuration, les inscriptions, le flyer et le code du jour. Le build PWA synthétique et ESLint passent. Le typage du dossier principal rencontre l’incompatibilité locale préexistante de `SectionRefreshButton`. Le compilateur passe avec la version de référence de ce seul composant chargée en mémoire. [Navigation](../../../../localeo-animation/tests/browser/animation-workspace-ux.mjs) · [Routage organisateur](../../../../localeo-animation/tests/organizer-navigation.test.mjs) · [Tombola publique](../../../../localeo-animation/tests/browser/public-tombola.mjs)

Le banc organisateur passe 43 scénarios, dont l’inscription avant démarrage, les approches de clôture, le passage par le panneau du rapport aux résultats et les anciennes URL de consultation. [Recette organisateur](../../../../localeo-animation/tests/browser/po-organisateur.mjs)

Le banc E55 passe 302 contrôles à 1 280 et 390 px. Il sélectionne un lieu dans Terrain, passe en Présentation puis ouvre la publication avec une saisie en cours. La référence du lieu est retirée du lien au changement d’étape. **Revenir à Organisation et lots** ouvre Calendrier et la saisie est toujours disponible en Présentation. Après une réponse perdue lors de la publication, la relecture retrouve le reçu et la consultation en lecture seule le conserve. Le banc compte une seule commande de publication. Les retours de paiement ouvrent Lots pour relire le financement. [Recette de préparation de la Chasse](../../../../localeo-animation/tests/browser/hunt-preparation.mjs)

La fiche réutilise les lectures, commandes et permissions de l’organisateur. Les six états, la configuration de déploiement et le générateur de démonstration suivent leurs sources courantes. La recette utilise des fixtures propres au portail. Le guide Commerçant décrit les gestes de Pro. [Guide Commerçant](../../produit/formation/commercant/guide-quotidien-commercant.md)

Le guide Animation présente l’arborescence et les vues du panneau à partir du portail construit. Ses 33 pages ont été rendues et relues. Les signets, le sommaire cliquable et l’identité des fichiers canonique, embarqué et servi ont été contrôlés. L’aide et le menu du compte ouvrent le PDF vérifié. [Guide Animation](../../../livrables/formation/animation/guide-quotidien-localeo-animation.pdf) · [Recette du guide](../../../../localeo-animation/tests/browser/animation-guide.mjs)

## Clôture et suppression d’une inscription depuis le dossier · 3 décembre 2026

Sur Animation `5a897f7` et Backend `d0eebb1d`, avant les changements
locaux, le test de navigation retrouvait la revue de clôture hors du
dossier. Un test Chromium de la Tombola publique ne trouvait pas la
suppression dans le détail. Le correctif réunit ces gestes dans les
entrées du dossier et conserve la confirmation propre à chaque modèle.

Le domaine protège l’inscription dès l’engagement du gel, sous le verrou
transactionnel existant. Le détail protégé expose la capacité de
suppression selon les droits et l’état lus. La commande contrôle le droit,
le périmètre et les protections du participant, puis conserve l’audit
et le nettoyage existants. Les commandes de clôture et leurs reçus sont
réutilisés. [Règles et contrat](README.md#supprimer-une-inscription-et-clôturer-depuis-le-dossier) ·
[OpenAPI](../epic-41-api/openapi.json)

| Contrôle local | Résultat |
| --- | --- |
| Types, lint et tests Node Animation | TypeScript et ESLint passent. `pnpm test` réussit ses 454 tests. Les 11 tests ciblés de navigation passent après la reprise du dossier de fin depuis le reçu. |
| Parcours par modèle | Les six modèles passent à 390 px avec `e85-parcours-modeles.mjs`, dont la confirmation dans le dossier avant échéance et la suppression d’une inscription. La Tombola locale passe à 1 280 px sur le build final. |
| Navigation du dossier | `po-organisateur.mjs` passe 43 scénarios sur le build final. Le banc couvre l’entrée directe depuis le volet replié ou sur mobile, la consultation sans droit de modifier ou de lire les dates, les liens historiques, la reprise pendant le gel et le dossier de gain ciblé depuis le reçu. |
| Liste globale et transport de suppression | `node tests/browser/global-read.mjs` passe 267 contrôles dans six scénarios Chromium à 320, 390 et 1 280 px. Il couvre l’annulation, le résultat incertain, les refus et l’actualisation locale confirmée. |
| Règle et API Backend | 34 tests ciblés passent pour le gel, les droits, la lecture et la commande. Les contrôles d’architecture et de contrat passent dans la première exécution. Le test de détail ajusté à l’ajout parallèle d’un champ facultatif passe dans la reprise ciblée. |
| Persistance PostgreSQL | Les cinq contrôles sur base jetable passent. Ils couvrent la suppression par HTTP avec audit et invalidation du jeton, le refus après engagement du gel par lots ou présence dans le gel, et les capacités de clôture selon les droits, la date et la suspension. |
| Contrats embarqués | `py -3.14 scripts/check_consumed_contracts.py` vérifie 448 opérations Animation et 70 opérations Pro sans divergence dans leur périmètre. |
| Guide et PDF | L’édition E85 de 36 pages a été rendue. Le sommaire et les signets mènent aux pages attendues. Le PDF canonique et la copie embarquée sont identiques. La recette du build vérifie aussi le contenu servi et l’accès au clavier à 390 et 1 024 px depuis le compte et l’aide. |

Le contrôle de la première ligne du Passeport à 1 280 × 800 échoue
avec la même position (bas à 824 px) sur le build de départ et le build
corrigé. Ce contrôle relève de la mise en page de la liste de suivi.
[Banc des modèles](../../../../localeo-animation/tests/browser/e85-parcours-modeles.mjs)

Les données, migrations, outils d’exploitation et éditions produites par
le générateur de démonstration suffisent pour ce parcours. Les contrôles
de mutation utilisent des fixtures locales et une base jetable. Le guide
Commerçant conserve ses gestes de validation et de remise dans Pro.
[Guide Commerçant](../../produit/formation/commercant/guide-quotidien-commercant.md)

## E85-EVO-DATES-DOSSIER · 5 décembre 2026

Le formulaire d’Animation sur base `fca5121` transmet les champs modifiés et
un commentaire de justification. Le Backend sur base `cde04643` accepte ce
corps et contrôle les vérifications détaillées des clients qui les fournissent.
Le serveur continue à vérifier la période, le gel, les droits et les conditions
d’exploitation. La commande et son reçu fournissent les valeurs confirmées.
[Spécification E85-CA-19](README.md#modifier-les-dates-les-inscriptions-et-la-capacité)

| Contrôle local | Résultat |
| --- | --- |
| Formulaire Animation | Chromium à 1 280 et 390 px valide la capacité, l’obligation du commentaire, le refus d’une fermeture après la fin et la reprise avec la saisie conservée. Le test vérifie la confirmation distincte de réouverture au clavier, la réconciliation avec la même clé, le conflit de version et la lecture seule. Les valeurs d’un enregistrement confirmé restent visibles lors d’une lecture indisponible. [Recette](../../../../localeo-animation/tests/browser/parametres-exploitation.mjs) |
| Domaine, API et persistance | 49 tests passent avec `test_isolated.py` sur PostgreSQL 18 jetable. Ils couvrent les refus de dates, le financement et les accords avec commentaire seul, la persistance du motif et le rejeu des commandes avec ou sans vérifications. [Domaine](../../../../localeo-backend/tests/domain/animation_locale/test_parametres_exploitation_dedicated.py) · [API](../../../../localeo-backend/tests/api/test_parametres_exploitation_api_t6.py) · [PostgreSQL](../../../../localeo-backend/tests/security/test_parametres_exploitation_postgres.py) |
| Consommateurs | Les trois schémas moteur utilisés pour la lecture, la commande et les refus correspondent octet pour octet aux exports backend. Le contrôle global relève huit écarts dans d’autres schémas et un écart de manifeste. Le banc ERP couvre six scénarios de saisie et de lecture à 1 280 et 390 px. [Recette ERP](../../../../localeo-backend/tests/browser/parametres-exploitation-erp.cjs) |
| Animation | Types, lint et build PWA passent. La suite Node réussit 457 tests. Les cinq tests ciblés du formulaire sont rejoués sur la version finale. La recette organisateur réussit 43 scénarios sur le build final. [Tests ciblés](../../../../localeo-animation/tests/parametres-exploitation.test.mjs) · [Navigation organisateur](../../../../localeo-animation/tests/browser/po-organisateur.mjs) |
| Guide Animation | La page 26 montre la saisie du commentaire et l’enregistrement. Les 38 pages sont rendues et relues. Le sommaire rejoint chaque chapitre. `pnpm guide:check` et la recette à 1 024 et 390 px vérifient la copie et le PDF servi depuis le compte et l’aide. [PDF](../../../livrables/formation/animation/guide-quotidien-localeo-animation.pdf) |

La persistance et la démonstration réutilisent les dates, capacités et tables
existantes. Le guide Commerçant couvre les gestes Pro de consultation et de
participation. Le changement de saisie relève du guide Animation. Pour une
mise en ligne, livrer le Backend avant Animation afin que la commande avec
commentaire seul soit déjà acceptée.
