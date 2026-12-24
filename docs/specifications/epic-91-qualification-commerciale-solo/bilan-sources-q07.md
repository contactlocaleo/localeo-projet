# EPIC 91 — Bilan de la campagne Q‑07

**23 décembre 2026 · Lectures publiques à faible débit.** 36 établissements ont été observés. Recherche d’entreprises a résolu les 36 SIRET exacts. La population communale a été obtenue pour chacun des 24 établissements actifs du jeu. La couverture observée laisse ouverte l’acquisition des deux indicateurs de proximité du barème de simulation. [Faisabilité des sources](faisabilite-sources.md) · [Critère et jeu 6](README.md#jeu-6--faisabilité-des-sources-avant-pilote)

## Méthode et périmètre

Les établissements ont été recrutés dans Recherche d’entreprises par sept familles de requêtes métier et huit communes métropolitaines. Les trois strates de taille urbaine comportent chacune 12 SIRET distincts. La sélection tient compte des sièges, succursales et établissements fermés repérés dans le recrutement. Elle a produit 16 sièges, 20 succursales, 24 établissements actifs et 12 fermés. Une lecture séparée par SIRET a vérifié la concordance avec le résultat de recrutement. Le recrutement par le même fournisseur mesure cette concordance et la couverture du jeu. L’appariement aux fiches Localeo réelles reste non mesuré. Les jeux E91 sur données synthétiques apportent leur propre preuve de liaison au Référencement.

Après vérification d’un SIRET actif et diffusible, la campagne a recherché son adresse auprès de l’IGN et la population de sa commune. Une adresse IGN devait concorder sur le numéro, la voie, le code postal et la commune. Le contrôle complémentaire E91 a exigé les champs numéro et voie structurés dans la fiche exacte DINUM. Les coordonnées issues du rapprochement d’audit ont servi au sondage de `near_point` à 250 m. Le contrôle a utilisé au plus deux lectures par centre, 25 unités légales par page et 10 établissements correspondants par unité légale. Il a dédupliqué les SIRET, écarté le SIRET cible et vérifié état, diffusion, APE, coordonnées et distance des établissements observés. [OpenAPI Recherche d’entreprises](https://recherche-entreprises.api.gouv.fr/openapi.json) · [Géocodage IGN](https://cartes.gouv.fr/aide/fr/guides-utilisateur/utiliser-les-services-de-la-geoplateforme/geocodage/) · [API Communes](https://geo.api.gouv.fr/decoupage-administratif/communes)

Les lectures du 23 décembre de 15 h 43 à 15 h 45, heure de Paris, ont été exécutées en série, avec 1,05 s au minimum entre deux départs vers une même origine et 5 s au maximum par appel. Aucun accès à une base ou à une fiche réelle Localeo, opération d’écriture ou import n’a été utilisé. Les rapports conservent des motifs et résultats anonymisés. Aucun SIRET, nom, adresse, coordonnée ou corps de réponse n’y figure.

## Couverture observée

| Strate | SIRET confirmés | Actifs / fermés | APE fournis et de format exploitable | IGN concordant / actifs | Contrôle d’adresse E91 / actifs | Rayon observable / centres IGN concordants | Population communale / actifs |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Grande | 12 | 8 / 4 | 10 | 7 / 8 | 5 / 8 | 0 / 7 | 8 / 8 |
| Moyenne | 12 | 9 / 3 | 11 | 8 / 9 | 4 / 9 | 0 / 8 | 9 / 9 |
| Petite | 12 | 7 / 5 | 11 | 5 / 7 | 3 / 7 | 2 / 5 | 7 / 7 |
| **Total** | **36** | **24 / 12** | **32** | **20 / 24** | **12 / 24** | **2 / 20** | **24 / 24** |

- **Identité et APE.** Sept succursales avaient un APE différent de celui du siège et cinq avaient un état administratif différent. Les 24 établissements actifs avaient un APE de format exploitable. Quatre établissements fermés n’avaient pas cet APE. Le champ transitoire NAF 2025 figurait dans 24 réponses. La correspondance avec le barème métier et la nomenclature après la bascule restent à confirmer pour le pilote. [Calendrier Insee sur la NAF 2025](https://www.insee.fr/fr/information/9053325) · [Schéma des établissements DINUM](https://recherche-entreprises.api.gouv.fr/openapi.json)
- **Adresse.** Quatre géocodages n’ont pas satisfait le rapprochement d’audit. Les douze adresses qui ont satisfait le contrôle E91 étaient toutes des sièges. Pour huit des onze succursales actives, l’adresse affichée a permis un géocodage concordant lors de l’audit. La réponse exacte ne fournissait pas les champs structurés que la projection E91 demande pour ces succursales.
- **Rayon de 250 m.** Dix-huit des vingt centres ont dépassé le budget de deux pages d’unités légales. Trois de ces réponses atteignaient aussi la borne des établissements correspondants. Deux centres de petite strate ont été parcourus dans le budget et ont fourni respectivement 3 et 13 établissements actifs diffusibles avec les champs requis, après exclusion du SIRET cible. Ces décomptes portent sur le périmètre observable de la source. Une sélection par métier commercial reste à définir et la réponse géographique documente la pagination des établissements sans fournir un compteur d’exhaustivité de chaque sous-liste. La BPE de détail géolocalisée reste une source publiée sous forme de fichier. [OpenAPI, recherche géographique](https://recherche-entreprises.api.gouv.fr/openapi.json) · [BPE de détail](https://www.insee.fr/fr/statistiques/8217525)
- **Population.** Huit lectures Communes ont fourni une population municipale exploitable dans les 24 cas actifs. Les mailles publiées par l’Insee ont des millésimes et méthodes propres. La campagne n’a identifié aucun accès API direct confirmant la population d’un disque de 1 km. Le proxy communal a une autre portée. [API Communes](https://geo.api.gouv.fr/decoupage-administratif/communes) · [Recensement au carreau](https://www.insee.fr/fr/statistiques/8272002) · [API Melodi](https://www.data.gouv.fr/dataservices/api-melodi)

## Appels, délais et conditions d’accès

| Opération | Appels HTTP 200 | p50 | p95 |
| --- | ---: | ---: | ---: |
| DINUM, recrutement | 24 | 547 ms | 828 ms |
| DINUM, SIRET exact | 36 | 554 ms | 969 ms |
| IGN, géocodage | 24 | 360 ms | 687 ms |
| DINUM, proximité, première page | 20 | 664 ms | 1 218 ms |
| DINUM, proximité, deuxième page d’unités | 1 | 422 ms | 422 ms |
| Communes, proxy communal | 8 | 758 ms | 1 187 ms |

Les 113 lectures ont réussi au niveau HTTP. Le p95 utilise le rang supérieur et inclut le lancement de la commande et son aller-retour. Ces durées sont celles d’une campagne séquentielle. Les pannes et dépassements de quotas font l’objet des scénarios simulés Q‑03. La campagne E59 mesure la charge du backend.

Les trois points d’accès testés ont répondu sans clé, souscription ou paiement lors de cette campagne. La DINUM publie une limite de 7 requêtes/s par IP et 30 par réseau autonome. L’IGN et le catalogue Communes indiquent 50 requêtes/s par IP. Le corps utile dépend des règles de diffusion et de la source. Le coût d’exploitation d’un pilote avec une autre source ou un autre périmètre reste à mesurer. [OpenAPI DINUM](https://recherche-entreprises.api.gouv.fr/openapi.json) · [Limites IGN](https://cartes.gouv.fr/aide/fr/guides-utilisateur/utiliser-les-services-de-la-geoplateforme/limites-d-usage/) · [Conditions d’utilisation de la Géoplateforme](https://cartes.gouv.fr/cgu/) · [Catalogue Communes](https://www.data.gouv.fr/dataservices/api-decoupage-administratif-api-geo)

## Conséquence pour le pilote

La preuve terrain couvre la résolution exacte et les limites des sources publiques sur le jeu Q‑07. Avec les poids de simulation, une qualification complète exige les deux mesures par rayon. La population à 1 km reste sans valeur comparable et les deux observations complètes du proxy de densité ne couvrent que les établissements diffusibles exposés par la source. Une comparaison de niveaux avec le barème de référence n’a donc pas de jeu de faits appariés. Le choix des méthodes et le calibrage du pilote restent ouverts. [Règles de complétude](README.md#données-complétude-et-refus)

La preuve reproductible est conservée localement sous `.artifacts/codex/epic-91-qualification-commerciale-solo/q07/`. Le script est `campagne_q07.py` et le rapport est `campagne_q07.json`. Le recrutement déterministe s’appuie sur un index public évolutif. L’empreinte du jeu observé est `840f563cfc20cbea07a76657288863b2d803eb61012ce365e5305937dba41b41`. L’empreinte SHA‑256 du rapport est `7f56521ed4b206f8e427474eeeca12dfc093bce4dc5121e7e1cf4bfacd3193fc`.

## Vérification des adaptateurs du 24 décembre 2026

Les sondages ont utilisé les deux méthodes désormais enregistrées dans E91. Leurs mesures et leur qualité sont explicitées dans la [faisabilité des sources](faisabilite-sources.md#adaptateurs-des-sources-directes). La composition de qualification a été exécutée localement avec le véritable ordonnanceur sur PostgreSQL jetable et les réponses DINUM et IGN directes. Les tranches et correspondances employées pour le sondage sont exploratoires.

| Cas | Observation | Résultat |
| --- | --- | --- |
| WFS IGN, requête bornée sur un centre urbain public | 96 carreaux, 37 320 octets, 266 ms au transport. 25 035 habitants estimés, imputation signalée et millésime indéterminé. | Adaptateur population, réussi |
| Recherche d’entreprises, rapprochement à 250 m | Zéro puis un établissement admissible sur deux centres dans le périmètre visible et le budget de deux pages. Troncature sur un centre urbain. | Adaptateur densité, réussi |
| Acquisition et calcul locaux, premier échantillon de composition | Quatre établissements actifs confirmés. Trois estimations de population disponibles. Les quatre décomptes DINUM ont dépassé le budget de pagination. | Profils incomplets motivés, aucun score |
| Acquisition et calcul locaux, établissement rural actif à adresse confirmée | 829 habitants estimés à 1 km, avec imputation. Un établissement admissible visible à 250 m. 2,797 s d’acquisition. | Profil complet, 16/100 et niveau `LOW` avec la politique de contrôle |

Les sondages de composition démontrent le calcul complet sur un cas et la restitution de l’incomplétude en cas de troncature. La campagne de validation du pilote reste partielle pour Q-07. Il reste à mesurer la proportion de scores complets et la précision par strate sur un recrutement indépendant, à inclure les fiches du Référencement et les succursales, et à valider le millésime acceptable, le périmètre APE et les tranches du pilote. [Ouverture sur TEST](exploitation.md#sources-directes-pour-test)
