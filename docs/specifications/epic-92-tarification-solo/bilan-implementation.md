# Bilan d’implémentation M1 — Tarification Solo

**26 décembre 2026 · Recette locale.** Le périmètre couvre la simulation ERP, la comparaison et l’activation des politiques, la lecture et le rejeu des conditions tarifaires. La spécification V0.1 acceptée conserve son empreinte `f6997ea78d0f16b8f9952e53a36bb7763f9a53f4447dbba1b8e6f790cde3dbc7`. Les preuves locales portent sur les arbres de travail de `localeo-backend` sur `2b672dd7` et de `localeo-projet` sur `5a568b0`. [Spécification acceptée](README.md) · [Conception](architecture.md)

## Critères d’acceptation

| Critère | Propriétaire de la règle et entrées | Preuves locales | Verdict |
| --- | --- | --- | --- |
| T-01 · Calcul et simulation | Le domaine Tarification Solo détermine le seuil, les centimes et le motif de secours. L’application consulte le profil E91 persisté et conserve la paire profil–révision. Le panneau ERP présente les références et le budget SMS séparé. | Tests purs par niveau et aux bornes, refus sur profil incohérent, vérifications des droits cumulés, profil E91 antérieur à v366 et recette Chromium. Sur le jeu MEDIUM à 200 événements, le calcul donne 95,00 € TTC avant plafond et 39,00 € TTC après. | Vérifié localement |
| T-02 · Versionnement et rejeu | Le domaine recalcule sur les valeurs de l’instantané. L’application et PostgreSQL fixent la politique capturée, l’unicité des conditions et la décision d’activation avec son reçu. L’ERP relit l’historique et l’issue de la même intention. | En PostgreSQL, P1/Q1 produit 10,00 € sous T1 et 9,00 € sous T2. P2/Q2 pour le même SIRET produit 7,50 € sous T2. Le rejeu de C1 après bascule donne 10,00 € à 30 événements et 10,50 € à 31, y compris après restauration. Les confirmations concurrentes, la reprise après remplacement de candidate et le retour à T1 sont couverts. | Vérifié localement |

[Domaine](../../../../localeo-backend/app/domaine/tarification_solo/modele.py) · [Application](../../../../localeo-backend/app/application/tarification_solo/service.py) · [API](../../../../localeo-backend/app/api/tarification_solo_api.py) · [Parcours ERP](../../../../localeo-backend/app/infrastructure/erp/tarification-solo.js)

## Rapports locaux

- Le passage final couvre 1 097 tests backend réussis. Le JUnit `localeo-backend/.artifacts/e92-recette/final-e92-e91.xml` regroupe le domaine, l’application, les contrôles d’architecture, PostgreSQL, l’API E92 et les témoins E91. Les refus d’origine et CSRF, la revalidation des droits, la précision du montant avant plafond, la candidate et le reçu sont exercés à l’entrée HTTP réelle avec PostgreSQL. [Recette HTTP](../../../../localeo-backend/tests/api/test_tarification_solo_http_postgres.py) · [Contrat généré](../../../../localeo-backend/tests/api/test_tarification_solo_openapi.py)
- PostgreSQL 18.3 sur base jetable, 7 tests réussis dans `localeo-backend/.artifacts/e92-persistance/postgres-final.xml`. Le lanceur `scripts/validation/test_isolated.py --postgres-test-url <base jetable>` exécute `tests/integration/tarification_solo`. Le rapport `verrou-avant.xml` reproduit la lecture incohérente de la politique après attente du singleton. Le passage final vérifie que la décision suivante garde la bonne référence précédente. [Tests PostgreSQL](../../../../localeo-backend/tests/integration/tarification_solo/test_tarification_solo_postgres.py)
- Chromium, 8 scénarios réussis avec fixtures HTTP. `localeo-backend/.artifacts/e92-erp/navigateur-ENWvIJ/recette.json` couvre la tabulation des commandes principales à 320 et 390 px avec texte à 200 %, l’annulation, la reprise par reçu, les réponses arrivant dans le désordre, les refus et la perte d’accès. Il vérifie aussi le retour clavier après relecture de la page courante et le maintien du focus pendant une activation. Le parcours E91 réussit avec le même raccord ERP dans `.artifacts/e92-erp/temoin-e91/navigateur-IwXU6P/resultats.json`. [Recette E92](../../../../localeo-backend/tests/browser/tarification-solo-erp.cjs)
- Chaîne de migrations et registre, 3 tests réussis dans `localeo-backend/.artifacts/e92-recette/migrations-registre.xml`. Le runner part d’une base dédiée vide, applique le plan qui inclut v366 puis vérifie son rejeu et les empreintes inscrites. [Recette de la chaîne de migrations](../../../../localeo-backend/tests/integration/test_data015_migrations.py)
- Compatibilité de l’ancien backend avec v366, vérifiée sur l’archive `2b672dd7`. Un compte nominatif E91 relit les trois profils créés avant migration et exécute les parcours E91 après v366. Les droits attribués au compte sont ceux d’E91. Les huit réponses du contrôle sont conformes et la readiness E91 reste vraie. Rapport `localeo-backend/.artifacts/e92-recette/e59/fumee-v366-reference.json`.

## Contrats, migration et exploitation

- Le backend produit les sept opérations HTTP internes à partir des modèles effectifs. L’export E92 est canonique dans Projet et se génère hors ligne. La réextraction E91 donne la même empreinte que son export canonique. Le lecteur M1 est l’ERP du backend. Le fichier du barème initial approuvé pour simulation est exporté avec le contrat et le mode opératoire. [Contrat E92](openapi.json) · [Politique de simulation](politique-simulation-v1.json) · [Exploitation](exploitation.md)
- La migration v366 ajoute le stockage E92 et étend le catalogue nominatif E69. Le lot lit les profils E91 existants par référence et crée les conditions à la demande. Les essais utilisent les fixtures E91 du backend. Les générateurs et restaurateurs livrés conservent leurs entrées. Le dump et la restauration PostgreSQL locaux vérifient les conditions, politiques et reçus après relecture. [Migration](migration.md) · [SQL v366](../../../../localeo-backend/sql/v366_e92_tarification_solo.sql)
- Les guides Commerçant et Animation ont été examinés. La simulation et l’administration des politiques relèvent de l’ERP interne. Les gestes de publication, de facturation et de gestion collective décrits dans les guides restent hors du parcours M1. [Guide Commerçant](../../produit/formation/commercant/guide-quotidien-commercant.md) · [Guide Animation](../../produit/formation/animation/guide-quotidien-animation.md)

## Volumétrie locale

L’historique PostgreSQL a été mesuré sur 32 combinaisons à 10 000 et 100 000 conditions globales, 100 et 1 000 pour un profil, avec des pages de 25 et 100 lignes. Le p95 maximal du dépôt est de 8,64 ms et son p99 maximal de 66,18 ms. Cinq combinaisons à 1 000 conditions par profil choisissent une lecture bitmap via l’index suivie d’un tri, jusqu’à 1 000 lignes avant la limite. Le coût reste lié à l’historique du profil dans ces plans. Les statistiques multicolonnes testées séparément améliorent l’estimation de certaines premières pages. Elles laissent le tri sur des pages profondes. Rapports `localeo-backend/.artifacts/e92-perf/historique-postgresql.json` et `diagnostic-statistiques-historique.json`.

Le banc HTTP local utilise l’ASGI normal, les gardes ERP et la persistance PostgreSQL. Les quatre paliers à 2 et 10 demandes par seconde, avec une puis quatre sessions, produisent 400 réponses conformes. Les pires p95 et p99 observés sont de 103,51 et 351,76 ms pour l’historique, 88,19 et 109,08 ms pour le rejeu, 158,32 et 195,46 ms pour le réemploi des conditions et 144,21 ms pour la création. Vingt activations à chaud atteignent 193,26 ms au p95 et 250,71 ms au p99. Les budgets de latence sont respectés en régime nominal. Le pic de douze demandes donne douze succès sous l’échéance de 2 s. Les latences du pic dépassent les cibles nominales sur certains parcours et atteignent 664,53 ms. Les requêtes de retour au régime normal réussissent en 118,71 ms au maximum. Deux confirmations concurrentes donnent un succès et un conflit de version. Rapport `localeo-backend/.artifacts/e92-perf/http-asgi-e92.json`.

La comparaison nominale E59 locale mesure la recherche, la qualification, l’historique et le détail E91 à 6 puis 12 cycles par minute. La référence `2b672dd7` et l’arbre candidat utilisent PostgreSQL local, le même pool E91 et la même latence fournisseur simulée de 80 ms. Les huit comparaisons respectent la tolérance p95 de 1,20 × la référence + 20 ms sur 144 réponses au total. À 12 cycles par minute, le p95 de qualification passe de 131,55 à 154,29 ms. Les p95 et p99 représentent le maximum de chaque série de 6 ou 12 réponses par opération. Rapport `localeo-backend/.artifacts/e92-recette/e59/comparaison.json`.

Les deux tirs mixtes maintiennent les quatre témoins E91 sous la tolérance à 2 demandes E92 par seconde. Au palier de 10 demandes E92 par seconde et 12 cycles E91 par minute, l’historique E91 dépasse sa tolérance de 56,78 ms lors des deux tirs, avec un p95 de 64,30 puis 533,70 ms. La qualification et le détail dépassent leur tolérance au premier tir. Ils repassent sous leur limite au second. Chaque tir produit 720 réponses E92 et 72 réponses E91 fonctionnellement conformes. Les budgets E92 sont respectés dans les deux tirs. Les p95 E91 de ce palier représentent le maximum de chaque série de 12 observations. Les rapports enregistrent les durées de bout en bout et les retards de départ. L’attribution du dépassement à une attente SQL, au pool ou à une autre étape reste à mesurer. Rapports `localeo-backend/.artifacts/e92-recette/e59/comparaison-mixte.json` et `comparaison-mixte-repetition.json`.

Lors d’une passe instrumentée, une collecte mémoire Python de génération 2 dure 660,54 ms et recouvre les cinq plus grands retards de départ E92 vers la 27e seconde. Les pics des deux tirs de comparaison, proches de la 40e seconde, restent sans attribution. Le client de charge et l’ASGI partagent le même processus dans ce diagnostic. Rapport `localeo-backend/.artifacts/e92-recette/e59/analyse-diagnostic-gc.json`.

### Reprise E59 en HTTP avec processus séparés

Le générateur HTTPX et l’API Uvicorn tournent dans deux processus sur le même poste, avec connexions HTTP/1.1 réutilisées sur la boucle locale. Le schéma PostgreSQL est isolé par série. Le code Python et les migrations du candidat correspondent à l’empreinte de la première comparaison E59. Les seuils de la comparaison locale sont conservés. Le parcours **Référencement**, avec 40 commerces synthétiques et un contrôle de correspondance exacte du SIRET, complète les quatre témoins E91. Les deux smokes exercent les cinq routes et les refus 401 et 403. [Témoin prévu en conception](architecture.md#performance-et-preuves-e59)

Les dix comparaisons nominales sont conformes sur 180 réponses. Les quatre paliers durent de 60,000 à 60,001 s. À 12 cycles par minute, le p95 Référencement passe de 40,80 à 32,08 ms et celui de l’historique E91 de 35,77 à 31,01 ms. Rapports `localeo-backend/.artifacts/e92-e59-isole/reference-nominal-8aba6f4c/client.json` et `candidat-nominal-0d4a582d/client.json`.

Le premier tir mixte séparé présente une interruption de 1 449,94 s entre admissions. Son premier palier dure 1 482,53 s sur les 60 s prévues. La reprise comporte des rafales et des refus après expiration de session. Le tir est conservé comme incident d’exécution, avec ses dépassements et statuts. Rapports `localeo-backend/.artifacts/e92-e59-isole/candidat-mixte-19f06aeb/client.json` et `interruption-candidat-mixte-19f06aeb.json`.

La reprise mixte sur les mêmes sources produit 90 réponses E91 et 720 réponses E92 conformes en 60,000 puis 60,040 s. Les cinq témoins passent à 2 demandes Solo/s. Les budgets absolus E92 passent aux deux paliers. À 10 demandes Solo/s et 12 cycles E91/min, quatre témoins dépassent la tolérance relative au candidat seul. Rapports `localeo-backend/.artifacts/e92-e59-isole/comparaison-candidat-mixte-7429ded6.json` et `analyse-candidat-mixte-7429ded6.json`.

| Témoin à 12 cycles/min | p95 du candidat seul | p95 en charge mixte | Limite mixte |
| --- | ---: | ---: | ---: |
| Référencement | 32,08 ms | 81,27 ms | 58,49 ms |
| Recherche E91 | 106,47 ms | 139,74 ms | 147,76 ms |
| Qualification E91 | 133,28 ms | 187,10 ms | 179,93 ms |
| Historique E91 | 31,01 ms | 68,83 ms | 57,21 ms |
| Détail E91 | 30,07 ms | 56,51 ms | 56,08 ms |

La médiane de l’historique E91 passe de 19,19 à 49,07 ms. Sa réponse la plus lente passe 63,56 ms dans l’API avant les en-têtes HTTP. Les accès au pool représentent 8,26 ms, dont la validation de connexion, et les instructions SQL mesurées 20,78 ms. Une collecte mémoire de l’API au début du second palier dure 501,89 ms et coïncide avec un regroupement d’admissions. Les maxima des témoins E91 arrivent entre 10 et 45 s. Les traces localisent les retards dans le serveur et laissent leur cause précise ouverte.

Un essai distinct a comparé 128 plans d’historique E92 sur données fraîches et après `VACUUM`. La lecture d’une page de clés suivie d’une jointure atteint jusqu’à 448 blocs lus en cache sur données fraîches, contre 44 pour la requête actuelle. Elle conserve cinq écarts de plan sur données fraîches. La requête actuelle est retenue. Rapport `localeo-backend/.artifacts/e92-recette-reprise/test_projection_historique.json`.

## Réemploi des conditions · 27 décembre 2026

La simulation continue de lire le profil E91 et de revalider les droits avant de conserver ses conditions. Le dépôt PostgreSQL lit maintenant la paire profil–révision et, si elle est absente, crée les conditions dans la même instruction. En cas de conflit concurrent, le perdant relit la ligne dans une instruction qui voit le commit gagnant. Le service vérifie toujours la concordance avec les valeurs calculées. L’unicité et l’immuabilité restent garanties par v366. [Adaptateur PostgreSQL](../../../../localeo-backend/app/infrastructure/tarification_solo/postgres.py) · [Test de concurrence et comptage](../../../../localeo-backend/tests/integration/tarification_solo/test_tarification_solo_postgres.py)

Le test de comptage reproduit deux instructions au réemploi sur l’ancien adaptateur. Le candidat utilise une instruction à la création et au réemploi hors conflit. Le test concurrent observe le verrou PostgreSQL, établit la seconde lecture du perdant et vérifie que les deux demandes obtiennent le même instantané avec une seule ligne conservée. Les neuf intégrations PostgreSQL passent. Les 927 autres vérifications ciblées couvrent le domaine, les cas d’usage, l’API E92 avec PostgreSQL, le contrat OpenAPI et l’architecture. Rapports `localeo-backend/.artifacts/e92-reemploi/avant.xml`, `apres.xml` et `localeo-backend/.artifacts/e92-avance-m1/verification-backend.xml`.

L’essai apparié sur PostgreSQL 18.3 alterne les deux versions de l’adaptateur sur la même connexion et relève 300 transactions par version et par cas. Au réemploi, la médiane passe de 2,522 à 1,975 ms et le p95 de 3,610 à 2,942 ms. À la création, la médiane passe de 2,266 à 2,550 ms et le p95 de 3,811 à 4,094 ms. La nouvelle instruction de création vérifie la clé et restitue la ligne insérée. Ces temps concernent la persistance des conditions. L’effet sur les témoins HTTP reste à mesurer sur le nouveau candidat. Rapport `localeo-backend/.artifacts/e92-avance-m1/cout-conditions-postgres.json`.

Le changement porte sur l’adaptateur E92 et ses tests. Les contrats HTTP, le schéma v366 et les générateurs de démonstration conservent leurs interfaces. Les parcours et libellés des guides Commerçant et Animation sont hors du périmètre de cette modification de persistance.

## Passage vers TEST

### Qualification locale du candidat du 27 décembre 2026

La première recette vise des comptes ERP nommés dans une session supervisée à 2 demandes Solo/s au total. Les critères de latence et la méthode de comparaison ont été fixés avant les mesures. Les quatre alertes observées le 26 décembre à 10 demandes Solo/s restent au bilan. Ce palier relève de la qualification de la montée en charge avant élargissement de l’ouverture. [Protocole de recette fermée](architecture.md#qualification-de-la-recette-test-fermée)

Sur le backend `9379cead51e011a69d4e8c5a55cd7713b9562bca`, 1 257 tests ciblés distincts et les huit scénarios Chromium Solo ont réussi. Les deux tests de restauration ont été rejoués avec les clients PostgreSQL 18.3 compatibles. La chaîne de migrations réussit ses trois scénarios et vérifie les empreintes des 263 entrées, dont v366, ainsi que l’état des schémas E91 et E92. Rapports dans `localeo-backend/.artifacts/e92-validation-candidat/` et `localeo-backend/.artifacts/e92-erp/navigateur-oSbJo2/recette.json`.

### Résultat E59 pour la recette fermée

Les trois séries comparables durent 240,001 s, 240,000 s et 240,000 s. Elles produisent 360 réponses E91 conformes, dont 120 sous charge Solo, et 480 réponses E92 conformes. Les gardes répondent 401 sans session et 403 au CSRF invalide. Dans le mixte, les départs Solo sont espacés de 500,000 ms en médiane et de 494,494 à 505,355 ms sur la série. Le débit est piloté par le conducteur de l’essai sur le poste local.

| Témoin E91 | p95 référence | p95 candidat seul | p95 à 2 demandes Solo/s |
| --- | ---: | ---: | ---: |
| Référencement | 55,98 ms | 28,24 ms | 44,23 ms |
| Recherche | 117,00 ms | 105,12 ms | 126,48 ms |
| Qualification | 143,68 ms | 127,28 ms | 146,76 ms |
| Historique | 30,46 ms | 23,36 ms | 31,14 ms |
| Détail | 31,73 ms | 21,86 ms | 30,94 ms |

| Parcours Solo à 2 demandes/s | Réponses | p95 | p99 | Maximum |
| --- | ---: | ---: | ---: | ---: |
| Détail des conditions | 144 | 68,94 ms | 164,97 ms | 203,70 ms |
| Rejeu | 144 | 60,44 ms | 73,22 ms | 469,71 ms |
| Simulation avec conditions constituées | 144 | 96,05 ms | 247,30 ms | 253,05 ms |
| Simulation avec création de conditions | 48 | 107,25 ms | 175,51 ms | 175,51 ms |

Les budgets absolus E91 et E92 sont respectés dans ce périmètre et les quinze écarts relatifs restent sous le seuil d’alerte local. La qualification E91 la plus longue atteint 283,74 ms. Le rejeu Solo le plus long recouvre une collecte mémoire serveur de 420,80 ms. Le comparatif conserve les mesures et les écarts par parcours. Il relie la référence `reference-nominal-f1c5acbf` sur le SHA `2b672dd7ac80a3aa9cca7048eefd6f263b4e7d29` aux séries `candidat-nominal-d29acb77` et `candidat-mixte-08df0110` sur le candidat. Rapport `localeo-backend/.artifacts/e92-test-ferme/comparaison-candidat-mixte-08df0110.json`.

Sur TEST, relever les SHA servis et exécuter T-01 et T-02 sur les profils de la cible. Le barème commercial du pilote reste un arbitrage produit éclairé par Q-07. [Conditions de passage](../transverses/localeo-solo.md#conditions-de-passage) · [Ordre des opérations](exploitation.md#ouvrir-m1-sur-une-cible-de-recette)
