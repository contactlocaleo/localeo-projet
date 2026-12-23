# EPIC 91 — Bilan de réalisation locale

Le bilan documente la réalisation locale selon le fonctionnel V0.1 et la conception validée. La revue V0.2 précise les preuves et corrections à produire avant la recette du candidat. [Fonctionnel](README.md) · [Conception](architecture.md) · [Revue V0.2](architecture-revue.md) · [Calculette et exploitation](exploitation.md) · [Contrat interne](openapi.json)

## Traçabilité par lot

| Critère | Lot et preuves d’intégration | État de la preuve |
| --- | --- | --- |
| Q-01 | Lot Référencement et fournisseurs. `test_sources_qualification.py` couvre recherche textuelle et SIRET exact, résultat partiel et ambiguïté. `test_referencement_qualification_postgres.py` vérifie la lecture du lien et l’absence d’écriture. Le parcours PostgreSQL ERP confirme le cas synthétique sans fiche et le navigateur vérifie la sélection. | Preuves locales sur jeux synthétiques. Le rapprochement éventuel avec un échantillon de fiches réelles relève du bilan Q-07. |
| Q-02 | Lot moteur. `test_calcul_dedicated.py` couvre notes, bornes, score exact et complétude. `test_parcours_qualification_postgres.py` vérifie 69 et 48, les contributions et la restitution. Le navigateur vérifie 49,995. | Preuves locales. |
| Q-03 | Lots moteur et sources. `test_service.py`, `test_sources_qualification.py` et `test_referencement_qualification_postgres.py` distinguent identité incertaine, donnée partielle, zéro, délai, quota et concurrence des accès. La recette ERP restitue le profil incomplet et le résultat de recherche indéterminé. | Preuves locales sur doubles et PostgreSQL. |
| Q-04 | Lots moteur et ERP. `test_service.py` et `test_parcours_qualification_postgres.py` vérifient activation, version attendue, autorisation et nouveau calcul. Le navigateur couvre confirmation et conflit. | Preuves locales. |
| Q-05 | Lots moteur et ERP. `test_calcul_dedicated.py` et le parcours ERP vérifient les bornes, le total, la précision et la conservation de la version active après refus. | Preuves locales. |
| Q-06 | Lots moteur et ERP. `test_service.py` et `test_parcours_qualification_postgres.py` relient version épinglée, commandes reprises, issue atomique et relecture après restauration. Le navigateur vérifie la reprise avec la même intention. | Preuves locales. La recette TEST dépend du candidat réellement servi. |
| Q-07 | Lot sources. 113 appels publics sur 36 établissements. Les réponses exactes, la couverture géographique et les limites sont mesurées. Les pannes et dépassements sont recettés séparément sur doubles. | Rapprochement à des fiches Localeo réelles et barème du pilote ouverts. [Campagne Q-07](bilan-sources-q07.md) |

Les parcours Commerçant et Animation ont été vérifiés dans leurs guides, au niveau des fiches de commerce et de l’accès Pro. Le nouveau geste de qualification appartient à l’ERP. Les guides embarqués restent hors du périmètre de livraison. [Guide Commerçant](../../produit/formation/commercant/guide-quotidien-commercant.md) · [Guide Animation](../../produit/formation/animation/guide-quotidien-animation.md)

## Contrôles et écarts

- **Backend.** La recette intégrée compte 151 tests réussis, avec PostgreSQL 18 et les témoins fournisseurs E71. Elle inclut les refus CSRF, la révocation en cours d’acquisition, les reçus privés, la préparation d’un profil incomplet, la version épinglée et la restauration réelle. Les 857 contrôles d’architecture et 184 témoins ERP, E69 et readiness ont également réussi. Les rapports distincts se trouvent dans `localeo-backend/.artifacts/e91/`.
- **Suite backend globale.** La collecte a été rétablie avec les dépendances verrouillées et `--import-mode=importlib`. La suite a été arrêtée après des échecs signalés. Le premier écart a été reproduit sur l’archive de référence `d304be33` avec le test statique du règlement de la fiche Animation. Les rapports `integration/premier-ecart.xml` et `integration/controle-reference-animation.xml` conservent ce constat. Les autres échecs de cette exécution partielle restent sans diagnostic.
- **Migrations.** Le runner a appliqué 216 fichiers sur base vierge. Il a appliqué uniquement `v362` et `v363` sur une base au registre `v361`. Les deux nouvelles exécutions ont appliqué zéro fichier. Un verrou a provoqué l’échec de `v363`, puis le même lot a repris en appliquant cette seule migration. Les rapports sont `integration/migrations-final.json` et `integration/migrations-reprise.json`. La recette a restauré un dump PostgreSQL avec deux politiques, des profils complets et incomplets et leurs reçus. La prochaine activation a pris le numéro 3.
- **ERP.** Le banc navigateur passe cinq scénarios sur API synthétique, à 320, 390 et 1280 px, avec agrandissement du texte et assertions de focus. Les 35 contrôles du menu et les huit scénarios de reçus historiques passent. Un témoin navigateur E69 échoue à la même étape sur la version de référence `d304be33` et sur le lot. La reproduction est conservée dans `erp/baseline-e69/rapport.txt`.
- **Charge locale.** Deux séries par palier ont exercé la première page et la pagination profonde à 10 000 et 100 000 profils, puis à 1 000 profils pour le même SIRET. Le p95 maximal de ces lectures PostgreSQL est de 6,3 ms. Le p95 du calcul applicatif avec un délai de fournisseur simulé de 80 ms est de 107 ms. Quatre essais à six demandes simultanées ont rendu neuf profils et quinze refus d’admission `429`. Les plans utilisent l’index de l’historique avant de joindre la version. La campagne comparative E59, comprenant les parcours HTTP complets avec le sas commun et les témoins E71 et Référencement, reste à produire sur des candidats identifiés.
- **Sources.** Les mesures Q-07 ne permettent pas de retenir les indicateurs du pilote en l’état. Le rapprochement aux fiches Localeo réelles reste à mesurer. [Campagne Q-07](bilan-sources-q07.md)

## Revue d’implémentation et recette V0.2

| Revue indépendante | Critères | Corrections intégrées et preuves |
| --- | --- | --- |
| Invariants | Q-01 à Q-06 | Une preuve officielle partielle ne valide pas l’identité. Le moteur écarte un APE explicitement hors périmètre ou imprécis. Le jeu de restauration rejoue un profil incomplet dont la date locale et le jour UTC diffèrent. |
| Contrats | Q-01 à Q-07 | Le producteur des huit routes et l’export canonique E91 partagent l’enveloppe des refus. Le GET ERP de la fiche propose la projection facultative du SIRET univoque sous les droits cumulés E84 et E91. Le parcours ordinaire conserve ses champs. [Contrat interne](openapi.json) · [Option de lecture ERP](exploitation.md#calculette-erp) |
| Sécurité | Q-01 et Q-03 à Q-07 | La diffusion est évaluée pour chaque ligne fournisseur du SIRET. Les faits locaux dont la diffusion n’est pas établie restent hors du profil. Les refus taille, restauration et débit portent aussi l’enveloppe du contrat. Les scénarios PostgreSQL couvrent les refus CSRF et origine, la révocation et l’expiration de l’administrateur, ainsi que l’absence d’effet en schéma partiel. |
| Performance | Q-01 à Q-07 | Le délai inclut le sas HTTP et borne les transactions E91. Le reçu permet de relire une écriture dont le commit aboutit après la réponse `503`. Le consommateur E71 réexamine brièvement un bail E91 occupé et respecte un `Retry-After` plus long. [Budgets et campagne](architecture-revue.md#budgets-et-preuves-de-passage) |
| UX | Q-01 à Q-06 et ERP-UX-12 | Le dernier calcul reste visible pendant la lecture historique. Le réessai clavier reste utilisable après deux erreurs. Une fermeture constatée après recherche reçoit le motif métier. Le retour Référencement et le SIRET d’une fiche E84 autonome sont exercés. |

La recette intégrée `localeo-backend/.artifacts/e91-v02/postgres/recette-finale.xml` compte **1 198 réussites** et dix échecs du témoin historique de migration E69. Les dix ont été reproduits sur `d304be33` dans `postgres/temoin-e69-reference.xml`. La fixture antérieure à E91 omet la colonne `taches_access_version` attendue par le modèle existant. Les témoins E91 passent dans le même rapport, y compris les migrations avec PostgreSQL, les droits et la reprise sur reçu, la génération suivie du dump/restauration et le rejeu à la frontière de minuit UTC. Le dernier commit renomme un test du sas HTTP pour distinguer sa collecte de celle d’un test E71. Ses quatre scénarios réussissent sous le nouveau nom dans `postgres/sas-collecte.xml`.

Le profil qualité global `backend` s’arrête à la collecte sur six homonymies de modules de test. La collecte de l’archive de référence échoue sur les six mêmes fichiers. Le rapport qualité est conservé dans `.artifacts/codex/epic-91-qualification-commerciale-solo/qualite-backend-final-e91.json`.

Le banc Chromium `erp/navigateur-nVcOCh/resultats.json` contient **22 scénarios réussis** à 320, 390 et 1280 px, avec un parcours à 200 % sur les largeurs mobiles. Il utilise un serveur et des réponses synthétiques. Les preuves des producteurs du backend sont apportées séparément par PostgreSQL et les tests de contrat.

Le runner local a rejoué les migrations depuis le registre v361 et sur base vierge. Le contrôle E91 est fermé à v361 et après v362 seule, puis ouvert après v363. Chaque deuxième passage applique zéro migration. Les profils et reçus sont restaurables avec le backend compatible. [Ordre des migrations et retour](exploitation.md#habilitations-et-ouverture)

Les témoins directs de Q-07 restent partiels. Une ouverture à des données réelles demande de confirmer les méthodes, le barème et la conservation, puis de vérifier les traces et sauvegardes dans ce périmètre. [Résultats Q-07](bilan-sources-q07.md)

### Comparaison E59 sur cible locale jetable

| Cadence par minute | Référencement p95 de référence | Référencement p95 des deux séries candidates | Tolérance fixée avant mesure | Résultat |
| --- | ---: | ---: | ---: | --- |
| 6 | 154,1 ms | 100,2 ms et 77,2 ms | 204,9 ms | Dans la tolérance |
| 12 | 38,7 ms | 430,6 ms et 68,7 ms | 66,4 ms | Au-delà de la tolérance dans les deux séries |

Les témoins Référencement et E71 utilisent la même topologie et le même jeu de 40 commerces synthétiques. Le candidat ajoute une recherche, une qualification et une lecture d’historique à chaque cycle. La qualification atteint un p95 maximal de 1,67 s pour 33 profils incomplets et trois indisponibilités reprenables sur 36 demandes. Aucun calcul HTTP du banc n’a dépassé 5 s. Les 12 actualisations E71 terminent après reprise et le plus petit écart observé entre deux départs Entreprises est de 1,08 s. Les deux pics à six demandes produisent deux profils, six refus d’admission et quatre indisponibilités reprenables.

Le rapport `localeo-backend/.artifacts/e91-v02/performance/bilan-e59-v0.2.json` conserve les deux séries et les limites de mesure. Chaque p95 ou p99 calculé sur six ou douze réponses représente le maximum observé du palier. Le banc couvre la composition normale avec réponse fournisseur simulée. La ventilation entre sas, pool et verrous reste à mesurer. Le franchissement de la tolérance relative à 12 demandes par minute maintient le verdict E59 ouvert. La recette intégrée PostgreSQL établit séparément le calcul complet sur faits synthétiques.

Le contrôle de volumétrie `performance/volumes-v0.2.json` relit l’historique à 10 000, 100 000 puis 100 900 profils, avec 100 à 1 000 profils pour le même SIRET. Le p95 maximal de ces lectures SQL est de 3,14 ms. Les plans utilisent l’index de l’historique avant de joindre la politique.

## Verdict de préparation

**BLOQUÉ POUR TEST.** Le contrôle `implementation` est `ready`. Le candidat backend local est `fdcfffa6ba47b7b1af011d4b32984fefabb2b520` sur `localeo_solo`. Il reprend le candidat exécuté `267b466f91b514e986a71974b661c4b9fdc6bbd1` avec un renommage de test dont Git confirme l’identité du contenu. Les preuves locales couvrent Q-01 à Q-06. Le passage `test` attend la comparaison E59 acceptable, le résultat complet de Q-07 et les preuves qualité requises attachées aux candidats.

Le cadrage transverse V1.4 utilisé par le fonctionnel E91 réside dans les changements locaux du dépôt Projet, avec d’autres évolutions. La documentation E91 et ses vérifications sont conservées dans cet arbre de travail. Un candidat documentaire devra inclure la révision du cadrage transverse dont dépendent ses liens. Le périmètre de la livraison reste le backend et l’ERP.
