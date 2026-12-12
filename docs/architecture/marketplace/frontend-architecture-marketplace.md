# Architecture frontend de Marketplace et Localeo Live

## Objectif

Le dépôt `localeo-marketplace` porte la découverte des commerces et des
coffrets, les parcours d’achat et de consultation, ainsi que l’expérience
habitant de Localeo Live. Marketplace et Live partagent le même build public
`COFFRETS`. Le portail organisateur appartient à `localeo-animation`.

Le frontend présente les faits reçus et orchestre la navigation. Le backend
décide des droits, de la disponibilité de l’offre, de l’état du paiement et des
règles de participation. [Parcours publics Marketplace](../../specifications/epic-81-parcours-ux-marketplace/README.md)
· [Contrats Localeo Live](../../specifications/epic-42-localeo-live/README.md)

## Stack technique

Le [package de l’application](../../../../localeo-marketplace/package.json)
déclare React 18, React Router DOM 7, TanStack Query 5 et Vite 8.
Le [README applicatif](../../../../localeo-marketplace/README.md) porte les
prérequis Node et les commandes de démarrage, de build et de vérification.

## Architecture applicative

| Emplacement | Responsabilité |
| --- | --- |
| [`src/App.jsx`](../../../../localeo-marketplace/src/App.jsx) | Composer le cadre de la surface, les routes, les redirections de compatibilité et les conditions d’entrée liées aux flags. |
| [`src/pages/`](../../../../localeo-marketplace/src/pages) et [`src/live/`](../../../../localeo-marketplace/src/live) | Orchestrer les écrans Marketplace et Live, le chargement, la navigation et les interactions. |
| [`src/components/`](../../../../localeo-marketplace/src/components) | Fournir les composants de présentation réutilisables, les squelettes et les retours visibles. |
| [`src/services/`](../../../../localeo-marketplace/src/services) | Centraliser les accès API, la configuration et les transformations partagées. |
| [`src/store/`](../../../../localeo-marketplace/src/store) | Conserver le contexte de session nécessaire aux parcours Marketplace. |

## Rendu et bootstrap

[main.jsx](../../../../localeo-marketplace/src/main.jsx) monte React avec
`BrowserRouter`, configure le `QueryClient` et charge les feuilles de style
communes. Les pages sont chargées avec `React.lazy`. Le fallback sous
`Suspense` s’adapte à la surface ouverte.

## Routage

[App.jsx](../../../../localeo-marketplace/src/App.jsx) est la référence pour les
routes et leurs flags. Les liens entrants utilisent le chemin navigateur
normal et l’hébergement sert le shell SPA pour ces chemins.

| Parcours | Entrées |
| --- | --- |
| Découverte Marketplace | `/accueil`, `/recherche`, `/city`, `/commercant`, `/coffrets` et `/coffret`. L’ancienne entrée `/search` redirige vers la recherche courante. |
| Paiement particulier | `/retour-paiement`, `/confirmation` et `/echec-paiement` affichent les étapes et résultats du retour d’achat. |
| Commande et activation professionnelles | `/commande-pro`, `/confirmation-pro`, `/mes-coffrets-pro`, `/achat/:achatId`, `/activer-coffret` et `/activation-confirmee`. |
| Consultation et services liés au coffret | `/consulter-detail-coffret`, `/afficher-resume-coffret`, `/qr-impression` et `/coffret/:instanceId/facturation`. |
| Localeo Live | `/live/*` monte [LiveApp](../../../../localeo-marketplace/src/live/LiveApp.jsx). Les entrées historiques de participation conservent leurs redirections ou leurs lecteurs dédiés. |
| Documents juridiques | `/juridique` et `/live/juridique` disposent de vues par surface, avec lecture des versions et de leur historique. Les alias publics sont définis dans App. [Intégration juridique Marketplace et Live](../../juridique/publication/marketplace.md) |

La racine Marketplace rejoint `/accueil`. Sur l’origine dédiée à Live,
l’entrée redirige vers le carnet selon la configuration publique. Live
dispose de son propre cadre de navigation. Les routes juridiques sous
`/live/juridique` conservent leur lecteur et leur cadre dédiés à la lecture
documentaire. [Entrées par domaine et compatibilité](../../exploitation/environnements/configurer-epic-73.md)

## Découpage par domaines fonctionnels

- **Découverte.** La [recherche](../../../../localeo-marketplace/src/pages/SearchResultsPage.jsx)
  et la [page commune](../../../../localeo-marketplace/src/pages/CityPage.jsx)
  orientent vers les commerces et les coffrets. Les lectures de liste
  respectent leurs contrats de pagination.
- **Achat.** La [fiche coffret](../../../../localeo-marketplace/src/pages/CoffretPage.jsx)
  présente l’offre et initie le paiement. Le
  [retour de paiement](../../../../localeo-marketplace/src/pages/RetourPaiementPage.jsx)
  restitue le résultat d’après l’état confirmé par le backend.
- **Gestion de commande.** La
  [commande pro](../../../../localeo-marketplace/src/pages/CommandeProPage.jsx)
  et la [gestion des coffrets](../../../../localeo-marketplace/src/pages/MesCoffretsProPage.jsx)
  couvrent l’achat multiple, la consultation, l’activation et l’envoi de liens.
- **Consultation et impression.** La
  [consultation d’instance](../../../../localeo-marketplace/src/pages/CoffretInstancePage.jsx)
  charge le coffret et ses prestations au moyen du droit de lecture prévu.
  [QrPrintPage](../../../../localeo-marketplace/src/pages/QrPrintPage.jsx) gère
  le chargement et l’impression du QR pour le parcours prévu.
- **Participations et carnet.** [LiveApp](../../../../localeo-marketplace/src/live/LiveApp.jsx)
  oriente les parcours par moteur et par version. Le carnet conserve ses
  entrées et ses accès personnels selon les règles de
  [Localeo Live](../../specifications/epic-42-localeo-live/README.md).

## Gestion des données

### Couche API

[api.js](../../../../localeo-marketplace/src/services/api.js) construit les
requêtes à partir de la base configurée, interprète les réponses et propage
l’identifiant de requête dans les erreurs lorsqu’il est disponible. La couche
HTTP transmet les autorisations, signaux d’annulation et clés d’idempotence
attendus par chaque contrat.

Le catalogue public et les lectures personnelles utilisent leurs contrats
respectifs. La consultation consommateur réunit l’instance, ses prestations et
les informations publiques du coffret source lorsqu’il est disponible. Les
règles de lecture, dont le contrôle territorial et la pagination, sont
détaillées dans les [lectures du catalogue](catalogue-reads-performance.md) et
dans les [spécifications par parcours](../../specifications/INDEX.md).

### React Query

Les réglages par défaut sont définis dans
[main.jsx](../../../../localeo-marketplace/src/main.jsx). La fraîcheur est de
60 secondes, la collecte du cache de 10 minutes et une relance est prévue en
cas d’échec. La reprise au focus de la fenêtre est désactivée par défaut.

La [recherche multiscope](../../../../localeo-marketplace/src/components/MarketplaceMultiScopeSearch.jsx)
attend 400 ms avant la recherche et utilise une fenêtre de fraîcheur de
30 secondes. Son signal d’annulation est transmis de la requête React Query au
client HTTP. L’annulation concerne le transport du navigateur.

### État local de session

[sessionStore.js](../../../../localeo-marketplace/src/store/sessionStore.js)
conserve le contexte Marketplace de l’onglet dans `sessionStorage` sous la
clé `localeo-marketplace`. Les mises à jour fusionnent le contexte dans un
objet JSON. Les pages gardent localement les états de saisie, de chargement
et de retour d’action.

Le [carnet Live](../../../../localeo-marketplace/src/live/liveLibrary.js)
utilise IndexedDB pour ses entrées propres à l’origine courante. Les
autorisations de lecture ou de gestion suivent les contrats de chaque
parcours. Les liens d’accès personnels relèvent des
[conventions de sécurité](../general/conventions-securite.md).

## Configuration et feature flags

### Runtime config

[runtimeConfig.js](../../../../localeo-marketplace/src/services/runtimeConfig.js)
lit la configuration publique de `window.__APP_CONFIG__` avec un repli sur
les valeurs injectées au build. Les clés autorisées sont déclarées dans
[public-config.cjs](../../../../localeo-marketplace/scripts/public-config.cjs).
Les commandes et valeurs d’exemple sont dans la
[configuration du README](../../../../localeo-marketplace/README.md#configuration-et-build).

### Feature flags

[featureFlags.js](../../../../localeo-marketplace/src/services/featureFlags.js)
expose les flags lus par le routage et les parcours. La commande pro exige
à la fois le paiement standard et le flag de commande pro. Les demandes de
facture et le crédit entreprise utilisent leurs propres flags.

## Ressources visuelles et styles

[shared.js](../../../../localeo-marketplace/src/services/shared.js) porte le
formatage des prix, les libellés de coffrets, la résolution d’images et la
sélection des visuels de repli. Les choix de composition, de chargement et de
classes partagées sont décrits dans l’[architecture CSS](css-architecture.md).

## Déploiement

### 1. Mode statique

Le build Vite produit `dist/`. Le script de build y écrit la configuration
publique du mode choisi et les règles de robots. L’hébergement statique
dessert les chemins Marketplace et Live avec un fallback SPA.

### 2. Mode Render Web Service

[server.cjs](../../../../localeo-marketplace/server.cjs) sert le bundle et
produit `/app-config.js` à partir de son environnement serveur. Il sert
`index.html` sur les routes applicatives. Les ressources absentes sous
`/assets/` ou `/legal/` reçoivent un 404.

## Décisions architecturales actuelles

### ADR-001 - Utiliser `BrowserRouter`

Les liens utilisent des chemins directs compatibles avec les accès entrants
et le scope PWA `/live/`. Le service Node et l’hébergement statique doivent
desservir ces chemins avec le fallback SPA prévu.

### ADR-002 - Utiliser TanStack Query comme couche standard de récupération

Les lectures réutilisent TanStack Query pour leur cycle de vie, leurs clés
de cache et leur annulation. Les contrats HTTP restent dans les services API.

### ADR-003 - Utiliser `window.__APP_CONFIG__` pour la configuration runtime

L’URL API et les flags publics passent par la même interface navigateur. Le
mode statique obtient sa configuration au build. Le serveur Node peut la
fournir au démarrage depuis son environnement.

### ADR-004 - Conserver un store session minimal

Le store porte le contexte nécessaire aux transitions entre écrans.
L’état d’interface reste dans les pages et le cache de lecture dans TanStack
Query. Le carnet Live garde son stockage propre.

Les correctifs MARKET du 6 septembre 2026 et leurs preuves historiques
sont retracés dans la [spécification de sécurisation Marketplace](../../specifications/transverses/securisation-production/corrections-marketplace-2026-09-06.md).
