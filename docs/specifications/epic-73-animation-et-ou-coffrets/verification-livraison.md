# E73 — Vérification, migration et livraison

## Chargement des vues habitant — 12 décembre 2026

Le correctif applique [LIVE-UX-08](../../produit/design/marketplace/live/principes-ux.md#live-ux-08--préserver-le-chemin-et-les-repères-pendant-lattente)
aux premières lectures et aux actualisations de Localeo Live.

| Parcours et critères | Vérification |
| --- | --- |
| Mon carnet · E73-LP-12, E73-UXV2-03 | La carte en attente donne accès au lien enregistré. La progression et l’action associée arrivent ensemble. À 390 px, le coffret suivant garde sa position. Le bouton d’actualisation d’un passeport seul apparaît directement en pied de page. |
| Mes participations et Mes lots · E73-LH-03, E73-LP-13, E73-UXV2-04 | Les compteurs de qualification et de gain attendent les états des participations de la page. Les gains confirmés et le badge sont visibles pendant la lecture du suivi. Le bilan et la proposition de synchroniser les accès attendent les réponses dont ils dépendent. |
| Découvrir et fiches publiques · E73-FC-03, E73-UXV2-01, E81-CA-19 | Une commune partagée en attente garde une ossature et une erreur donne une alerte de territoire. Le programme attend les capacités et la lecture du carnet pour annoncer les filtres disponibles et l’action adaptée. Le retour Marketplace suit la confirmation de la commune. La fiche animation reste consultable après un échec de vérification personnelle et permet de retrouver son inscription. L’activité récente arrive sous les commandes de la fiche commerce. |

Le périmètre couvre la présentation des lectures existantes dans
`localeo-marketplace`. Les guides **Commerçant** et **Animation** ont été
relus autour des gestes de scan, de validation, de suivi des participants
et de remise. Ils s’appuient sur les accès et confirmations de ces parcours.
Les cas de latence et d’erreur utilisent des réponses simulées.

Sur la base Marketplace `9e16eb1` avec le correctif local, les 21 scénarios
Chromium ciblés passent dans `2026-12-12T12-00-06-361Z-JRXQof`. Les quatre
scénarios de reprise du carnet passent dans `2026-12-12T12-02-40-123Z-hRUxFv`,
dont le compteur des coffrets utilisés et la position du coffret pendant la
première lecture. Les 418 tests Node et ESLint passent. ESLint a exclu les
répertoires d’artefacts locaux `output` et `tmp`, dont certains dossiers sont
illisibles.

La recette élargie retrouve six échecs sur la révision de référence
`9e16eb1` dans les rapports `2026-12-12T11-59-02-992Z-oQBeQ5` et
`2026-12-12T12-00-58-031Z-tJRgnL`. Ils concernent la position de défilement
après deux clôtures, le ciblage du bouton d’actualisation des notifications,
la couleur du lien de tirage à trois largeurs et le sélecteur de progression
du Passeport à 390 px.

Sur la base Marketplace `9faa6c9`, **Mes lots** attend le premier suivi avant
d’afficher un tirage de la même participation. Un résultat déjà publié prend
directement sa place. Les gains et les tirages indépendants restent disponibles
pendant cette lecture.

Les deux scénarios de `live-lots-first-read.spec.cjs` retardent le suivi avec
et sans résultat publié. La section apparaissait trop tôt dans les deux cas
sur la base `9faa6c9` (`2026-12-12T13-01-26-550Z-u1faPn`). La recette du
correctif passe 19 scénarios Chromium à partir de cette base
(`2026-12-12T13-02-43-245Z-sQbnAj)) et 31 tests Node ciblés. Le correctif
concerne la présentation habitant. Les guides **Animation** et **Commerçant**
décrivent respectivement le suivi des tirages par l’organisateur et la remise
à partir du bon confirmé.

## E73-EVO-LIVE-DIMENSION-LIVE

[Critères DL-01 à DL-05](localeo-live-entree-unique.md#e73-evo-live-dimension-live)
du 9 décembre 2026. La recette de présentation utilise Chromium et des
réponses d’API de test dans `localeo-marketplace`. Les lectures et garde-fous
du Backend sont contrôlés séparément. Les données de la maquette servent
aux scénarios de recette.

| Critère | Preuve |
| --- | --- |
| DL-01 | `live-dimension-live.spec.cjs` couvre les largeurs de 320 et 390 px, les actions d’inscription en ligne, leur fermeture horodatée, le prochain rendez-vous d’une journée calme et le texte à 200 %. |
| DL-02 | `live-dimension-live.spec.cjs` couvre les deux liens datés, la relecture pendant la consultation et la conservation du focus si une nouveauté descend dans la pagination. `live-local-activity.test.cjs` vérifie le tri, la commune et les destinations. `test_activites_locales_filtres_categories.py` couvre la fenêtre de Paris et l’exclusion des coffrets devenus non vendables. |
| DL-03 | `live-dimension-live.spec.cjs` couvre le volet, les destinations, le masquage, la reprise après erreur et l’absence de cumul entre communes. `test_activite_publique_live_api.py` et les suites du lecteur vérifient les sources, les seuils, les ressources publiques et le passage été/hiver. Le banc PostgreSQL jetable vérifie le plan des lectures groupées. |
| DL-04 | Les recettes du carnet et des lots contrôlent les vignettes, la reprise de la visite confirmée, les regroupements et l’accès au lot exact. `test_tableau_de_bord_live.py` couvre la projection dans la lecture privée et son association à la participation. |
| DL-05 | Les suites `live-merchants.spec.cjs`, `live-merchant-detail-unified.spec.cjs`, `live-coffret-discovery.spec.cjs` et `live-coffret-purchase.spec.cjs` couvrent fiches, actions publiques, présentation de l’offre et achat. `test_commercants_live.py` couvre la disponibilité de l’itinéraire selon l’adresse publiée. |

Les suites JavaScript ont réussi 405 tests, dont les cas de bascule d’heure
et de masquage du relevé. Le lot Backend ciblé a réussi 63 tests et sept
scénarios d’intégration conditionnels ont été ignorés par le lanceur isolé.
Le lecteur agrégé a aussi passé 872 contrôles de domaine, d’architecture et
d’API. Son banc PostgreSQL jetable confirme le calcul à 10 000 et 100 000
faits, avec une seule requête groupée pour les relevés de la commune ou du
commerce sur ce banc. Les 52 scénarios distincts des fiches et catalogues
DL-05 sont passés sur deux campagnes Chromium.

La recette Découvrir a réussi 17 scénarios Chromium, dont les neuf du lot
DL-01 à DL-03. Les 25 scénarios distincts de **Mon carnet** et **Mes lots**
sont également passés. Les rapports du lanceur sont dans `test-results/visual-runs`
du dépôt Marketplace, notamment `2026-12-09T12-15-47-976Z-IMu0Qj` pour
Découvrir, `2026-12-09T12-12-12-617Z-AtQHnP` pour le carnet et les lots, et
`2026-12-09T12-10-36-747Z-UzCTJa` pour les dernières fiches commerciales.

Fichiers applicatifs dans `localeo-backend` et `localeo-marketplace`. Le
contrat change par ajouts dans les lectures existantes et par trois nouvelles
lectures publiques. Les agrégats lisent les tables actuelles. Les migrations,
le générateur de démonstration et la configuration de déploiement sont hors
du périmètre de cette évolution. La relecture des guides **Commerçant** et
**Animation** confirme que leurs gestes de validation, de remise, de
publication d’actualité et de mise à jour des coordonnées restent décrits
par les parcours existants.

Le catalogue qualifie le contenu des prestations d’indicatif. La fiche de
commerce utilise le site, les horaires et l’adresse disponibles dans la
projection publique. L’action **Appeler** dépend d’un téléphone déclaré dans
ce contrat public. Le site et l’itinéraire sont les actions disponibles
avec le contrat courant.

## E73-EVO-LIVE-UX-V2

[Planches et critères V2](localeo-live-entree-unique.md#e73-evo-live-ux-v2)
du 8 décembre 2026. La recette s’exécute dans le dépôt
`localeo-marketplace` sur la base `146e79f` avec les changements locaux,
Chromium et des réponses API simulées. Les rapports du lanceur sont conservés
sous `test-results/visual-runs/`.

| Critère | Code et preuves du parcours |
| --- | --- |
| UXV2-01 | `LiveApp`, `LiveHome`, `LiveExploreNav`, `LiveDiscovery` en recette par `live-discovery-shell.spec.cjs`, `live-header-mobile.spec.cjs` et le scénario E73-UXV2 de `live-participation-discovery.spec.cjs`. |
| UXV2-02 | `LivePublicAnimationView`, formulaire Live et `LiveSavedConfirmation` en recette par `live-public-detail-fd.spec.cjs` et `live-participation-confirmation.spec.cjs`. La confirmation de l’inscription provient du reçu. Une lecture du passeport, bornée à cette participation et annulable, ajoute la progression sans différer le reçu. |
| UXV2-03 | `LiveUnifiedCarnet` et `LiveAnimationGame` en recette par `live-passport-direct-validation.spec.cjs`, `live-journey-pages.spec.cjs` et `live-common-participation-tracking.spec.cjs`. La confirmation de visite exige le commerce prouvé par la lecture. |
| UXV2-04 | `LiveLots` et `useLiveRewards` en recette par `live-lots-unified.spec.cjs`. Le tableau de bord autorisé donne les états personnels des participations et le bon fournit les coordonnées de son lieu de retrait. |
| UXV2-05 | `LiveMerchants` et `LiveCoffretDetail` en recette par `live-merchant-detail-unified.spec.cjs`, `live-coffret-discovery.spec.cjs` et `live-coffret-purchase.spec.cjs`. |
| UXV2-06 | `LiveMessages` et `LiveResidentConversations` en recette par `live-inbox-ux.spec.cjs`, `live-message-dismissal.spec.cjs` et `resident-conversations.spec.cjs`. La cloche ouvre une page. Une saisie ou une confirmation déjà ouverte peut consulter les notifications sans quitter son écran. |
| UXV2-07 | `LiveCarnetRecovery` en recette par `live-carnet-recovery.spec.cjs`. Le compte de confirmation porte sur les participations ajoutées. Le lien vers Mes lots donne accès aux lots associés. |

Les 13 scénarios de la campagne `2026-12-08T19-21-28-485Z-jVX54q`
confirment le retour au sélecteur de communes, la navigation de Découvrir au
formulaire, l’action **Participer** au-dessus de la barre basse à 390 px,
le retour exact au carnet et la réconciliation d’un envoi incertain. La
fiche reste exploitable à 320 × 568 px avec le texte à 200 %.
La campagne `2026-12-08T19-29-34-473Z-o1oKeB` passe les contrôles de
pagination des dotations et de refus de lecture. La reprise
`2026-12-08T19-32-58-980Z-GXxe0j` passe ses sept scénarios, dont les
quatre écarts de la campagne précédente et l’ordre du visuel, du lot et
des consignes à 768 et 1280 px.

La campagne `2026-12-08T19-19-44-098Z-SDknhy` passe ses six scénarios du
Passeport. Elle couvre les adresses et les itinéraires à 320, 390 et 1280 px,
le retour à la même visite à 200 %, l’échec temporaire de lecture et les
confirmations de dernière visite et de qualification. Le carnet et son
pictogramme de repli ont également été vérifiés à 320 et 390 px. La campagne
`2026-12-08T19-13-14-982Z-d10s0c` passe cinq scénarios complémentaires,
dont les paginations Vitrines et Juste Prix.

Les recettes de Mes lots, des commerces et des coffrets ont été rejouées
sur plusieurs builds. Les six contrôles finaux de
`2026-12-08T19-31-37-817Z-APIQZJ` passent. Ils couvrent le suivi ciblé, la
pagination, le QR visible au-dessus de la barre basse à 320 × 568 px, la
confirmation du retrait et le reçu PIN, y compris si la réponse initiale
se perd. Le reçu indique l’heure de Paris à la seconde. La recette vérifie
aussi les fiches commerçant à 320, 390 et 1280 px, la préséance des
expériences du coffret et le lien vers la fiche Marketplace vérifiée.

Les huit scénarios de `2026-12-08T19-19-37-906Z-dD3QQs` passent. Le
centre de notifications restaure la position et le focus à l’identique,
y compris avec du texte agrandi. Cette reprise résout les trois écarts de
la campagne `2026-12-08T19-13-38-939Z-wTp8Ir`, qui avait passé les 30 autres
scénarios de contexte des échanges, de conservation du brouillon et de
récupération du carnet.

Les 402 tests de sécurité et de projection, les 22 tests du serveur
Marketplace et ESLint sur les sources, tests et scripts passent.

Les guides quotidiens **Commerçant** et **Animation** ont été relus sur la
validation en boutique, la remise et les messages habitants. Le commerçant
scanne les mêmes QR depuis Pro, et l’organisateur traite les remises et les
messages habitants depuis les entrées déjà illustrées dans son guide.
Les coordonnées et l’itinéraire de retrait figurent sur le bon personnel.
La synthèse Mes lots ajoute une seule lecture du suivi autorisé de 25
participations au plus, pour un carnet avec une participation reconnue.
Les pages suivantes se chargent sur demande.
Le reçu de récupération indique les participations ajoutées et donne accès
aux lots associés. Les lectures QR et les envois d’e-mails de récupération
sont simulés en recette. La livraison concerne la présentation Marketplace,
avec les contrats, les données de démonstration et la configuration actuels.

### Rendu rapproché des planches

La revue compare les planches à des captures de Live à 390 × 844 px sur
la base Marketplace `d12e9b5` complétée par les ajustements visuels.
Les dimensions de la photo, la hiérarchie des titres, l’ordre des actions
et les propriétés des champs sont vérifiés sur les scénarios du book.

Les six scénarios de `2026-12-08T20-26-53-308Z-ttfFV9` passent. La recette
confirme notamment la première carte et son action à 320 et 390 px, le
volet de commune aligné à 320 px avec le texte à 200 %, le blason de Live
et le bouton de la fiche du Passeport. Elle couvre les quatre champs réels
et la visibilité du bouton de validation à 390 px. La campagne
`2026-12-08T20-22-10-605Z-6kJkgZ` vérifie l’ouverture du règlement au
clavier, les deux confirmations d’inscription à 320 et 390 px et le
maintien de la position de la carte pendant l’actualisation. Les trois
écarts de cette campagne sont rejoués dans la reprise réussie.

Les contrôles PA03 à 320 et 390 px de `2026-12-08T20-32-28-534Z-2y9a9C`
confirment l’inscription, l’accès à la participation exacte et le retour
au carnet.

Les quatre scénarios ciblés de `2026-12-08T20-35-16-070Z-4r8bjc` passent.
Le carnet de la planche 05 à 320 et 390 px place la photo au-dessus du titre,
le ruban et l’échéance avant le bouton des commerces, puis le tirage et
la récupération. La recette vérifie les liens vers la participation exacte,
la cible d’actualisation de 44 px au-dessus de la navigation, le focus au
passage à la qualification et l’absence de débordement à 200 %. Le carnet
mixte conserve le filtre de statuts, le raccourci vers les coffrets et les
actions de chaque carte.

Les deux scénarios de la planche 05 de `2026-12-08T20-39-29-944Z-Mo48sc`
confirment que le pictogramme occupe le cadre de la photo après un échec
de chargement. Le bouton des commerces conserve sa position. Le même
contrôle de position dans Découvrir passe dans `2026-12-08T20-43-55-178Z-mMc0K7`.
Les deux contrôles historiques LH-07/08 confirment que le bouton se trouve
au-dessus de la navigation. Leur sélecteur cherche le bloc de dotation à
partir d’un titre déplacé. L’échec est reproduit sur `d12e9b5` dans
`2026-12-08T20-41-54-990Z-EZySwS`.

La campagne Carnet `2026-12-08T20-35-49-421Z-3zIDyJ` passe 39 scénarios
sur 50. Les reprises `2026-12-08T20-43-41-931Z-bgLAt8` et
`2026-12-08T20-44-26-538Z-GmRL9V` confirment le refus d’installation,
l’anonymisation et la progression bornée. Huit échecs sont reproduits sur
`d12e9b5` dans `2026-12-08T20-40-19-093Z-hyj3VH` et
`2026-12-08T20-44-26-647Z-25KcF7`. Ils portent sur les dimensions ou le
contenu des vignettes compactes, le repère de statut et le libellé de refus
du stockage.

Les cinq scénarios de `2026-12-08T20-35-55-264Z-nCHcm3` passent pour la liste
des commerces, la navigation et la reprise du passeport. La campagne
`2026-12-08T20-28-33-484Z-oVhYbK` confirme le suivi des six moteurs,
le QR de visite à 320 et 390 px et le passage vers la qualification après
une erreur de relecture. Les captures montrent la fiche, le QR et les deux
confirmations de visite et de qualification. Dix échecs de cette campagne
sur les autres moteurs sont reproduits sur `d12e9b5` dans
`2026-12-08T20-37-49-549Z-CezB47`. Ils concernent des sélecteurs d’actions,
des libellés attendus et l’ouverture de formulaires après sélection.

Les onze scénarios de `2026-12-08T20-27-44-851Z-q0voNz` passent et documentent
les planches 11 à 17 à 390 × 844 px. Ils vérifient le masquage et le
réaffichage, l’accès au bon à 320 × 568 px, le zoom du QR au clavier,
sa suspension sur refus ou panne de lecture et les liens commerce et
coffret. L’adresse de retrait s’affiche lorsque le bon autorisé la fournit.

Les huit captures de `2026-12-08T20-28-01-114Z-5VQtXD` couvrent les planches
18 à 25. La recette vérifie notamment le contexte de l’échange, le brouillon
et le retour au bon élément, ainsi que l’ajout confirmé d’une participation
au carnet. La campagne plus large `2026-12-08T20-24-16-932Z-8kTa8A` passe
34 scénarios sur 36. La suppression des trois types de notification et
l’invalidation des lectures en cas de refus passent dans la reprise
`2026-12-08T20-31-06-160Z-3SxVjo`.

Les 402 tests de sécurité et de projection, les 22 tests serveur et ESLint
sur les fichiers suivis passent après les ajustements. La présentation repose
sur les contrats et les données de campagne actuels. Les guides Commerçant
et Animation décrivent les gestes vérifiés de validation, de remise et de
réponse au participant. La recette utilise des réponses API simulées et
des visuels de test.

## E73-EVO-LIVE-MES-COFFRETS

[Critères E73-MC-01 à E73-MC-05](localeo-live-entree-unique.md#e73-evo-live-mes-coffrets)
du 6 décembre 2026. La recette utilise la bibliothèque locale et les réponses
simulées du passeport et des gains. Elle relie le passage en commerce simulé à
la relecture du coffret et au retour dans le carnet.

| Critère | Scénarios de vérification |
| --- | --- |
| MC-01 | `live-unified-carnet.spec.cjs` couvre le raccourci direct, le compteur au-delà de la fenêtre chargée et sa disparition après masquage du dernier utilisé. |
| MC-02 | La même recette couvre la sélection, le retour au clavier et les lectures en erreur ou refusées. `live-return-navigation.test.cjs` borne le filtre transmis au retour. |
| MC-03 | `live-lots-unified.spec.cjs` vérifie la provenance conservée après ouverture du gain depuis la participation. `live-unified-carnet.spec.cjs` vérifie le repère avec le seul lien. La projection locale exige la correspondance des deux identifiants dans `live-unified-carnet.test.cjs`. |
| MC-04 | `live-unified-carnet.spec.cjs` simule la fermeture du QR avant et après validation, le retour durant la relecture et la consultation des dates. `library-backup.test.cjs` couvre les réponses désordonnées et le renouvellement d’accès avec IndexedDB. |
| MC-05 | `live-unified-carnet.spec.cjs`, `live-carnet-visibility.spec.cjs` et `pin-validation-coffret-closure.spec.cjs` couvrent les actions autorisées, les états terminaux et la portée du masque. |

Sur la base Marketplace `e84e747`, les 32 contrôles ciblés des projections,
des masques et des retours passent. La preuve IndexedDB en navigateur confirme
qu’une lecture ancienne laisse le passeport récent en place. Une annulation
confirmée plus tard peut rouvrir le coffret. Un accès remplacé rend l’ancienne
réponse sans effet sur la bibliothèque.

La campagne Chromium `2026-12-06T22-25-17-340Z-IjUqDy` passe ses cinq
scénarios. À 320 px, le carnet affiche le coffret utilisé après une réponse
reçue au retour de la fiche. À 390 px, la dernière validation conduit à la
fiche utilisée et les retours replacent le focus. La recette vérifie aussi
le dernier état connu après une réponse 503, l’accès à renouveler après une
réponse 410, le masquage et le compteur au-delà de la pagination. Les captures
des deux tailles montrent Mon carnet, la vue Utilisés et le détail consultatif.

Le scénario PIN CA04 sur Live à 390 px passe dans la campagne
`2026-12-06T22-33-03-193Z-V1Fhe6`. La validation continue de passer par la
confirmation commerçant et la relecture du passeport.
Dans la campagne `2026-12-06T22-39-54-538Z-rkxXcm`, les deux scénarios
d’ajout et de renouvellement depuis Mes lots passent. Après le reçu d’ajout,
le carnet et la fiche présentent le nom de l’animation associé au gain.

À 390 px, la campagne `2026-12-06T22-41-49-750Z-waRjok` vérifie le masquage
et le réaffichage du coffret d’animation avec un coffret acheté homonyme.
Le scénario historique de vérification des trois natures reste en échec sur
un délai de chargement ultérieur, à l’étape de réaffichage du bon numérique.

## E73-EVO-LIVE-FICHE-COMMUNE

[Critères E73-FC-01 à E73-FC-05](localeo-live-entree-unique.md#e73-evo-live-fiche-commune)
du 5 décembre 2026. La recette locale Marketplace utilise des réponses
simulées et des builds isolés sur la base Git `f3d62a7`.

| Critère | Scénarios |
| --- | --- |
| FC-01 | `live-public-detail-fd.spec.cjs` et `live-common-participation-tracking.spec.cjs` vérifient le gabarit public et personnel, les actions au clavier, le texte à 200 % et les largeurs de référence. |
| FC-02 | `live-public-detail-fd.spec.cjs` vérifie le choix explicite entre deux accès, la reprise et la récupération. `live-participations-navigation.spec.cjs` ouvre une ancienne animation suivie dans le détail public et vérifie le retour à sa ligne par les deux commandes de retour. |
| FC-03 | `live-public-detail-fd.spec.cjs` et `live-tombola-simplicity.spec.cjs` retardent les lectures. Ils vérifient l’ossature, le règlement direct et le cadre d’une image lente puis indisponible. |
| FC-04 | Les mêmes scénarios comparent la position et les dimensions du titre, de la carte et de son action à un pixel près pendant une relecture identique. `live-public-detail-fd.spec.cjs` et `live-animation-workflow.spec.cjs` éprouvent aussi le passage de la date de fin pendant la lecture. La recette personnelle couvre la reprise après une panne et le retrait des informations après un refus. |
| FC-05 | `live-common-participation-tracking.spec.cjs`, `live-animation-workflow.spec.cjs` et `e74-tombola-email.spec.cjs` vérifient les lectures des six moteurs, la consultation des étapes, les verdicts et la correction conditionnelle de la Tombola publique. |

Les campagnes Chromium `2026-12-05T15-38-18-403Z-k9p414`,
`2026-12-05T15-50-43-825Z-3D0GZk` et `2026-12-05T15-52-48-779Z-VHKZSr`
couvrent les gabarits et les relectures de la fiche. La campagne
`2026-12-05T15-30-20-954Z-AmkjpV` vérifie également le retour dans la liste
historique, le lien e-mail, la correction et le retour vers Découvrir
après un tirage sans gain. Les captures relues montrent la fiche publique
à 320 px et le résultat personnel à 390 px.

Le [guide Animation](../../produit/formation/animation/guide-quotidien-animation.md)
décrit déjà l’accès à **Mon tirage**, l’attente de qualification et les
consignes de retrait du lot. Le
[guide Commerçant](../../produit/formation/commercant/guide-quotidien-commercant.md)
décrit le parcours de validation en commerce et la remise. Les gestes
et les captures de ces guides restent applicables. Les projections des API
et les données de démonstration existantes alimentent ce gabarit. Le build
Marketplace suffit à la livraison de ce changement de présentation.

## E73-EVO-LIVE-ACTIONS-MOBILE

[Critères E73-MA-01 à E73-MA-05](localeo-live-entree-unique.md#e73-evo-live-actions-mobile)
du 5 décembre 2026. La recette locale Marketplace utilise des réponses
simulées. La base Git est `c74d50d`.

| Critère | Scénarios |
| --- | --- |
| MA-01 | `live-common-participation-tracking.spec.cjs` mesure l’en-tête, les cibles et le premier geste du Passeport à 320 px. Les rendus des six moteurs sont éprouvés à 320, 390 et 1280 px et avec le texte à 200 %. |
| MA-02 | Les recettes du suivi vérifient la frise unique, l’accès aux étapes, les verdicts et le partage public. Les tests de la fiche et des échanges couvrent le retour du règlement, le retour du focus après une fenêtre et la conservation du brouillon. |
| MA-03 | `live-unified-carnet.spec.cjs` et `live-carnet-notifications.spec.cjs` vérifient le libellé et la destination exacts, la priorité visuelle de l’action, les options et le nombre de nouvelles non lues. |
| MA-04 | `live-iconography-discovery.spec.cjs` vérifie la recherche filtrée à 320 px, le focus et la commune après effacement, les résultats partiels et la différence avec une commune sans animation. |
| MA-05 | `live-lots-unified.spec.cjs` vérifie l’ordre à 390 et 601 px, le retrait disponible, le retour à la carte, l’agenda, la pagination, le lot masqué et l’échec de relecture. |

Les 18 combinaisons de moteur et de largeur et les six vérifications
d’état commun ont réussi dans la campagne
`2026-12-05T14-13-05-024Z-mtztTW`, interrompue avant le rapport final.
Les campagnes ciblées `2026-12-05T14-24-29-337Z-fr533k` et
`2026-12-05T14-27-30-819Z-lJDGAg` couvrent les quatre surfaces,
les fenêtres de la fiche, le clavier et les retours des échanges et
des notifications. La reprise des lots vérifie les cibles visibles
après le bouton **Masquer** dans l’ordre du clavier.
La reprise `2026-12-05T14-30-23-846Z-WVyBUP` valide les quatre scénarios
du Passeport à 320 et 390 px, avec les tampons dans les étapes, l’ouverture
volontaire du QR et le refus de présentation.

Les 396 tests de `npm run test:security` et l’ESLint des fichiers
modifiés passent.

Le [guide Animation](../../produit/formation/animation/guide-quotidien-animation.md)
décrit déjà l’accès à **Mon tirage** et les consignes de retrait dans
**Mes lots**. Le [guide Commerçant](../../produit/formation/commercant/guide-quotidien-commercant.md)
décrit les mêmes gestes de validation en commerce et de remise. Les passages
et leurs illustrations restent applicables aux lecteurs des deux guides.

## E73-EVO-LIVE-RESULTATS-TIRAGE

[Critères E73-RT-01 à E73-RT-05](localeo-live-entree-unique.md#e73-evo-live-resultats-tirage)
du 5 décembre 2026. La recette locale Marketplace utilise des réponses
simulées, des builds isolés et la base Git `338ae2e` complétée par le diff
de l’évolution.

| Critère | Preuve |
| --- | --- |
| RT-01 | `live-animation-workflow.spec.cjs` examine les verdicts de la fiche. Les captures à 390 px montrent le titre et le pictogramme avant **Mon suivi**, avec la date connue. |
| RT-02 | `animation-workflow.test.cjs` vérifie les faits transmis par le serveur, y compris l’annulation d’une Tombola publique dont la qualification était en attente. `e74-tombola-email.spec.cjs` vérifie la lecture conditionnelle de la question et de sa correction. |
| RT-03 | `live-animation-workflow.spec.cjs` vérifie le lot ciblé et le repli vers les lots de la participation. `live-result-suggestions.spec.cjs` éprouve le parcours de découverte au clavier et le retour. `live-return-navigation.test.cjs` vérifie la restauration de la liste d’origine. |
| RT-04 | Les recettes du suivi vérifient la lecture incertaine, le nouveau bouton de reprise, la disparition du résultat sur refus et l’absence de requête de programme avant le clic. |
| RT-05 | `live-common-participation-tracking.spec.cjs` couvre les six moteurs à 320, 390 et 1280 px, avec une seule frise et le texte à 200 %. Les quatre parcours à étapes gardent leur accès et leur retour. |

Les 396 tests de `npm run test:security` et l’ESLint ciblé passent. Les
contrôles documentaires `check_guidance.py` et
`sync_documentation.py --check-sources` passent.

La campagne élargie `2026-12-05T12-04-06-058Z-vssrlS` a été arrêtée au
seuil de huit échecs. Les exécutions isolées sur `338ae2e`
`2026-12-05T12-07-27-441Z-mhFIZk` et
`2026-12-05T12-18-29-953Z-kubP3n` ont reproduit ces huit échecs
sur les vignettes et la découverte E74, les réponses du Juste Prix et des
Vitrines et une assertion de frise dans le détail du parcours Vitrines.

La campagne ciblée `2026-12-05T12-07-45-381Z-CSESTp` compte 71 succès
sur 82 scénarios. Les 18 rendus des six moteurs et les six vérifications
des états communs ont réussi. Dix échecs ont atteint le délai pendant
l’ouverture du carnet ou de la fiche. La référence
`2026-12-05T12-19-43-834Z-zQCgnP` a reproduit la dernière divergence
sur **Sans tirage**. La recette vérifie désormais la qualification en cours
pour la tombola encore ouverte et **Non prévu** à l’étape Tirage.

Sur l’arbre final d’empreinte `7a34b622…`, le passage à un worker
`2026-12-05T12-20-47-398Z-Bd6gA2` a validé 14 des 16 scénarios ciblés,
dont le retour au clavier après **Découvrir**, la relecture après panne
et l’onglet séparé de l’accès temporaire. Deux assertions ont été
précisées pour attendre la destination du gain et retrouver le message
du tirage inconnu à son nouvel emplacement. Leur reprise
`2026-12-05T12-23-34-484Z-63gCE2` passe les deux scénarios, dont le contrôle
du trophée en couleurs forcées et l’ouverture du lot au clavier.

Le [guide Animation](../../produit/formation/animation/guide-quotidien-animation.md)
précise la qualification en attente et l’accès au lot depuis la fiche
personnelle. Les captures organisateur restent exactes. Les 38 pages du PDF
régénéré ont été rendues et vérifiées. `npm run guide:check` confirme
l’égalité de la copie embarquée. `animation-guide.mjs --access-only`
a validé le PDF servi à 390 et 1024 px, l’accès clavier et la disponibilité
pendant une panne simulée du support.

Le guide Commerçant continue de décrire la validation du passage, la
présentation du bon et la remise. La fiche du tirage réutilise les
projections, les rôles et les données de démonstration existants.

## E73-EVO-DOTATION-EXTERNE

Vérifications locales du 4 décembre 2026 pour les
[critères DE-01 à DE-07](dotation-lots.md#critères-et-preuves-attendues).

| Parcours | Contrôle exécuté |
| --- | --- |
| Publication et ajouts | Les tests PostgreSQL de dotation couvrent le Passeport commerçant, la Chasse au trésor, la Tombola publique, le Juste Prix et les Vitrines. Ils vérifient les quantités regroupées, l’ordre des unités, la fin de période, les droits, le rejeu, la version périmée et le verrou de clôture. |
| Remise dans Animation | La recette navigateur couvre la création sans modalités, l’ajout de stock et le formulaire après clôture, avec retour du focus après lecture du reçu sur la deuxième page de la Chasse. Les parcours ciblés ont été vérifiés à 320 et 1280 px, avec un essai à 200 % à 320 px. |
| Remise dans Live | Les tests PostgreSQL vérifient les informations courantes de la ligne source pour le bénéficiaire en attente, l’isolation des gains et les dossiers historiques. La recette navigateur de Mes lots à 390 px relit le responsable et les consignes après actualisation. |
| Guide Animation | Les pages concernées du PDF régénéré ont été relues. La copie servie depuis l’aide a la même empreinte que le PDF canonique. |

La [migration v356](../../../../localeo-backend/sql/v356_e73_ajouts_lots_externes.sql)
a été appliquée sur le PostgreSQL 18 jetable de la recette. Le contrat
[OpenAPI](../epic-41-api/openapi.json) et sa copie Animation passent le contrôle
des opérations consommées. Le [guide Animation](../../produit/formation/animation/guide-quotidien-animation.md)
couvre les deux gestes. Les gestes Commerçant portent sur les bons numériques
et leurs validations.

Les trois tests ciblés du générateur passent. Ils vérifient le lot dont les
modalités restent à saisir et l’insertion de la ligne source avant ses
exemplaires lors d’une restauration. La recette complète de démonstration a
été interrompue au délai de 20 minutes du workflow après huit succès. Le test
unitaire de validation d’un passage hors période échoue aussi sur le backend
de référence `945c4c94`. Les suites élargies Live ont été interrompues après
des délais d’amorçage de fixtures et des échecs d’affichage ou de sélection.
Les résultats Live ci-dessus proviennent des scénarios ciblés.

## E73-EVO-LIVE-AJOUT-DEPUIS-EMAIL

| Critère | Preuve du parcours | Impact de livraison |
| --- | --- | --- |
| AM-01 | `test_service_preparation_email.py` vérifie le bouton unique en tête dans le HTML et le texte, l’échappement, le QR et la cible Vitrines. Le catalogue `preview_emails.py` contient les confirmations d’animation et de tombola. | Backend utilise le nouveau modèle lors de la préparation de chaque nouveau mail. |
| AM-02 | `live-carnet-readd.spec.cjs` ouvre la fiche exacte depuis le lien, vérifie les lectures, le retour au clavier et la réouverture sans doublon. `e74-tombola-email.spec.cjs` vérifie le remplacement de la trace d’inscription par le ticket personnel. | Navigation de Marketplace/Live sur la route personnelle existante. Les deux accès d’une même animation restent distincts. |
| AM-03 | `live-participation-recovery.spec.cjs` couvre les refus, la reprise après panne de lecture et d’IndexedDB, l’ouverture temporaire et ses étapes, le nouveau fragment et le départ avant réponse. | Contrôles d’accès Backend et stockage local Live réutilisés. |
| AM-04 | Les mêmes scénarios vérifient le template `{animation_id}`, le chemin historique sans fragment et la confirmation explicite des anciens liens Tombola. | Format de lien et OpenAPI conservés. Livrer le lecteur Live avant le nouveau rendu des e-mails. |

Le [guide Animation](../../produit/formation/animation/guide-quotidien-animation.md#7-bis--ajouter-une-question-à-une-tombola-publique)
indique le bouton du mail pour retrouver le ticket. Le geste se passe côté
habitant, hors des écrans organisateur illustrés et des gestes du guide Commerçant.
Le PDF Animation a été rendu sur 35 pages. Le comparatif avec l’édition précédente
a isolé la page 10, relue à taille réelle. `guide:check` confirme la copie et la
recette `animation-guide.mjs --access-only` confirme le PDF servi depuis le build,
sur mobile et bureau, au clavier et pendant une panne simulée du support.

Le lanceur Backend isolé passe 886 tests sur la base `635ec901` avec les
modifications locales, dont préparation et rendu des e-mails, Vitrines et
contrôles d’architecture. Le bouton apparaît à 288–334 px du haut des deux
aperçus de mail dans Chromium à 320, 390 et 800 px, avec un accès clavier
et une largeur contenue dans le viewport. Les aperçus fictifs se trouvent dans
`localeo-backend/tmp/email-lien-participation/captures`.

Les neuf scénarios ciblés passent dans la recette isolée Marketplace
`2026-12-03T14-49-18-888Z-NOvcky`, sur la base `ae9c2b8` avec les modifications
locales. ESLint passe sur les fichiers suivis et le nouveau lecteur.

La recette élargie `2026-12-03T14-41-45-892Z-XmUD0L` donne 50 succès sur 58.
Le scénario du nouveau lien a été corrigé puis vérifié dans la recette ciblée
ci-dessus. Les sept autres échecs se reproduisent sur la révision de référence
`ae9c2b8` dans les recettes `2026-12-03T14-46-27-621Z-NSNbGf` et
`2026-12-03T14-49-18-908Z-f68iye`. Ils concernent deux hauteurs de vignette
Tombola sur mobile, un bouton QR attendu sur la fiche et quatre scénarios qui
cherchent une ligne du Juste Prix. `test:security` donne 384 succès sur 390.
Les six erreurs de références des bancs `library-backup.test.cjs` et
`live-installation.test.cjs` se reproduisent sur la même révision de référence.

## Icône Masquer dans les vignettes — 3 décembre 2026

[E73-LCN-06](localeo-live-entree-unique.md#e73-lcn-06--icône-masquer-sur-les-vignettes)
complète les critères de visibilité locale LCN-01 à LCN-03.

| Critère | Comportement et propriétaire | Preuves | Impacts |
| --- | --- | --- | --- |
| LCN-06 | Marketplace rend le bouton dans l’identité de la vignette. Le clic masque l’élément dans la liste et la carte conserve son accès à la fiche. | `live-carnet-visibility.spec.cjs` vérifie le type, les dimensions, le clic indépendant, le focus et la reprise à 320, 390 et 1 280 px. `live-participation-mobile-flow.spec.cjs` couvre les participations jouable, qualifiée et clôturée. | Présentation Live et fixtures navigateur existantes. |
| LCN-01 à LCN-03 | La commande applique la préférence IndexedDB à la clé de l’élément. Le cas du coffret relie l’instance gagnée aux deux listes. | Les mêmes scénarios couvrent la bonne instance, le compteur, l’échec d’écriture et le réaffichage depuis **Retrouver mon carnet**. | Le geste réutilise le stockage IndexedDB et les projections déjà chargées. Ce périmètre de présentation dispense de modifications du contrat API, du schéma et du jeu de démonstration. La livraison concerne le bundle Marketplace. |

Les guides Commerçant et Animation décrivent la gestion des animations, des
échanges et de la remise des lots. La position de la commande concerne le
carnet personnel de l’habitant dans Live.

Les neuf scénarios LCN passent dans la reprise séquentielle
`2026-12-03T13-44-39-200Z-aqp10t` de Marketplace, sur la base `954c3da`
avec les modifications locales. Le contrôle du coffret ouvre **Détails du
coffret** pour lire l’avis de masquage dans son emplacement actuel.
La reprise `2026-12-03T13-50-09-451Z-LAsY6R` vérifie le dernier ajustement
d’alignement à 320 px. Les trois scénarios sélectionnés de Mon carnet et
les deux rendus de Mes lots à 390 et 1 280 px passent. Les rapports et
captures se trouvent dans `test-results/visual-runs/` de Marketplace.

Deux scénarios historiques échouent aussi sur la version de départ
`954c3da`. Le refus du stockage échoue sur le même libellé attendu.
Le scénario des deux inscriptions s’arrête avant le masquage, sur le
sélecteur d’e-mail dans la reprise et sur l’accès au QR dans la version de
départ. Les rapports de comparaison figurent dans
`test-results/lcn-comparatif-954c3da/` de Marketplace.

## E73-EVO-LIVE-ACCES-FICHE

| Critère | Parcours et contrôle |
| --- | --- |
| E73-AF-01 | Les fiches publique et personnelle présentent les trois volets, le repère d’achat et les commandes d’en-tête. `live-public-detail.spec.cjs`, `live-card-actions-layout.spec.cjs` et `live-ui-consistency.spec.cjs` contrôlent les accès et l’usage au clavier. |
| E73-AF-02 | Les étapes et la fiche gardent des repères distincts. Les cas de qualification, de clôture, de PIN et de QR utilisent les projections et reçus simulés. `live-animation-workflow.spec.cjs` et `live-passport-direct-validation.spec.cjs` couvrent la frise et la transition en lecture. |
| E73-AF-03 | La recette suit le règlement, son lien entrant historique, le retour, les fenêtres et les notifications contextualisées. `live-public-detail-fd.spec.cjs`, `live-contact-email.spec.cjs` et `organizer-messages.spec.cjs` couvrent les accès et la confidentialité. |
| E73-AF-04 | `resident-conversations.spec.cjs` couvre le filtre qui retrouve un fil au-delà de la première page, le brouillon, le focus, le non-lu et le reçu. Le Backend rejoue les filtres avant pagination et le refus d’un curseur d’un autre périmètre. |

Les 30 contrôles HTTP, domaine et application des échanges et les deux
scénarios PostgreSQL isolés sur la pagination filtrée ont réussi. Les
rapports figurent sous `localeo-mh-filtres-1795962035376` dans le répertoire
temporaire de recette. Les données, la qualification, les reçus, la portée
des accès et les fiches de gestion continuent d’utiliser les mêmes règles.
Les 45 tests Commerçant de contrat et de contrôle de livraison passent.
Les trois copies de l’opération correspondent au schéma généré par FastAPI.

Le premier passage ciblé de la fiche animation a validé 12 scénarios. La
reprise a validé les 7 autres dans le rapport
`2026-11-29T14-52-41-645Z-gcRQvp`. La recette élargie a été interrompue
pour poursuivre ces reprises. Les 19 tests Node ciblés des accès, des échanges
et du coffret ont réussi.

Le rapport navigateur `2026-11-29T15-03-56-545Z-GUPHtl` valide l’envoi et
la réponse à 390 px, les filtres et le focus, le changement de participation
pendant un envoi et la reprise après un départ confirmé. Le scénario voisin
de consultation d’un lot a été repris séparément après un délai de chargement
de la participation dans ce rapport. La reprise à 320 px a confirmé le retour
au lot et à la deuxième page dans `2026-11-29T15-10-06-681Z-xmpHR7`. La
suite Node étendue a signalé des
erreurs du harnais IndexedDB et un dépassement du seuil de durée du test de
tri local.

Marketplace porte la fiche et les écrans résidents. Le Backend ajoute deux
paramètres facultatifs au GET personnel et réutilise le filtrage existant.
Projet tient les deux sources de contrat à jour. Le snapshot Commerçant
suit l’export commun et ses vues de gestion continuent de présenter les
mêmes gestes. Les guides Commerçant et Animation ont été relus sur les
gestes concernés. Les fixtures existantes couvrent les états de réponse.
La recette du filtre utilise des messages synthétiques. Le Backend précède
la Marketplace dans l’ordre de livraison.

## E73-EVO-LIVE-EN-TETES-NOTIFICATIONS-COFFRETS

**29 novembre 2026.** [Critères HNC-01 à HNC-08](localeo-live-entree-unique.md#e73-evo-live-en-tetes-notifications-coffrets).
Les vérifications naviguent dans le build local Marketplace avec projections
simulées, sur la base `dabe9ea` et les modifications de cette évolution.

| Critères | Consommateurs et preuves |
| --- | --- |
| HNC-01 et HNC-02 | `LiveRefreshButton`, `LiveUnifiedCarnet`, `LiveLots` et `LiveAnimationTools`. Géométrie, états, sélection et retour dans `live-audit-carnet.spec.cjs`, `live-context-return.spec.cjs` et `live-public-detail-fd.spec.cjs`. Le passage `2026-11-29T10-40-40-242Z-3eMY1o` confirme les deux tailles mobiles et le clavier à 200 %. Le réessai de **Mes lots** et la conservation du bon sont confirmés dans `2026-11-29T10-44-59-588Z-FeyLhC`. La projection filtrable et les libellés de retour sont vérifiés par `live-carnet-results.test.cjs` et `live-return-navigation.test.cjs`. |
| HNC-03 | `LiveCatalogueSearch`, `LiveDiscovery`, `LiveMerchants` et `LiveCoffretCatalogue`. `live-discovery-continuity.spec.cjs` et `live-coffret-discovery.spec.cjs` couvrent recherche, territoire, pagination et focus de retour. La passe intégrée confirme la recherche Coffrets sur plusieurs pages. `2026-11-29T10-50-32-129Z-7lcuPa` confirme le filtre À venir, le bandeau à 320 px et l’annuaire contextualisé. `2026-11-29T10-51-47-087Z-uExoEQ` confirme le défilement automatique du programme à 390 px. |
| HNC-04 et HNC-05 | `LiveMessages` et `useLiveMessages`. Les scénarios `live-inbox-ux.spec.cjs`, `live-messages-product.spec.cjs` et `live-message-dismissal.spec.cjs` couvrent affichage, états de lecture, accès privé, réglages, pagination et retour vers le message. La reprise `2026-11-29T10-48-54-058Z-938VTV` passe huit scénarios, dont le filet unique, la rangée espacée de 14 px, le texte à 200 %, le retour depuis une participation, les préférences et le fil privé. |
| HNC-06 à HNC-08 | `LivePersonalCoffrets`, `PassportMerchant`, `AddCoffret` et `LiveCoffretDetail`. `live-unified-carnet.spec.cjs`, `passport-merchants.spec.cjs` et `pin-validation-coffret-closure.spec.cjs` contrôlent le QR volontaire, le détail d’une prestation, le reçu et la reprise, les états terminaux et le retour. Le passage `2026-11-29T10-38-41-820Z-ym3PPu` couvre le coffret personnel à 320, 390, 768 et 1 280 px et le texte à 200 %. |

Le passage intégré `2026-11-29T10-40-40-242Z-3eMY1o` a huit réussites et
un arrêt sur le délai de démarrage de la fixture **Mes lots**. La reprise
`2026-11-29T10-44-59-588Z-FeyLhC` confirme ce scénario avec les mêmes
assertions de refus, statut occupé et récupération. ESLint passe sur
`src`, `scripts` et `tests`. Les contrôles documentaires passent.

Les cas de transfert du coffret depuis son lien et de lectures des
coordonnées passent dans `2026-11-29T10-41-08-280Z-la4aDe`. Les scénarios
PIN de la passe intégrée confirment le reçu à 390 px. La reprise
`2026-11-29T10-48-14-278Z-WssnEA` confirme qu’une ancienne réponse QR ne se
réaffiche pas après changement de coffret.

Les préférences depuis une notification passent aussi à 320 et 1 280 px
dans `2026-11-29T10-52-23-609Z-sOgQie`.

La recette élargie de Découvrir rencontre des attentes antérieures sur
l’aperçu mobile et sur les liens de la vignette sans nouvelle non lue. Au
SHA `dabe9ea`, le CSS masque déjà cet aperçu et la cloche à zéro nouvelle
sur mobile. Sur la fixture riche de `live-home-density.spec.cjs` à
1 280 px, le bas du bouton se trouve à 884 px sur la référence et à
987 px dans le premier passage de l’évolution, pour une navigation
commençant à 769 px. Le défilement est nécessaire dans les deux rendus.
La comparaison de référence est consignée dans
`2026-11-29T10-53-24-247Z-QxW3I7` sous `test-results/hnc-reference-dabe9ea`.

Le passage complet de sécurité a 379 réussites et sept échecs, dont les six
fixtures de sauvegarde et d’installation déjà répertoriées dans la recette
précédente. La mesure WL-10 dépasse son budget pendant le passage concurrent
et réussit lors de sa reprise isolée.

### Autorité des données et impacts

Le Backend fournit les états de tirage, les notifications et les projections
coffret. Live applique ses filtres aux lectures autorisées, et prépare une
validation par la commande existante. Le contrat d’accès personnel, les
capacités et l’achat Marketplace sont réutilisés. Cette évolution touche
Marketplace et Projet. Les schémas, configurations, migrations et données
générées relèvent des contrats et jeux existants.

La relecture des guides **Commerçant** et **Animation** couvre les gestes de
validation du commerce, de diffusion et de suivi de l’organisateur. Les
maquettes concernent l’affichage et le chemin d’accès depuis Live habitant.

## E73-EVO-LIVE-LECTURE-ET-REPONSES

**29 novembre 2026.** [Maquette et critères LR-01 à LR-08](localeo-live-entree-unique.md#e73-evo-live-lecture-et-reponses).

| Critères | Vérifications attendues | Preuve Marketplace |
| --- | --- | --- |
| LR-01 et LR-04 | Actualiser les fiches publique et personnelle et contrôler les lectures faites, le retour d’actualisation et le focus. Vérifier le partage de la seule adresse publique à l’état En cours. Passer de la fin prévue à la clôture effective, puis à la confirmation du tirage. Couvrir aussi le tirage absent et le refus de lecture. | Fiche publique et réponse réseau suspendue dans `live-public-detail-fd.spec.cjs`, rapport `2026-11-29T00-45-58-212Z-l0mBBY`. Fiche personnelle dans `live-animation-workflow.spec.cjs`. |
| LR-02 et LR-03 | Vérifier la frise, le QR autorisé et le volet PIN de l’étape. Rejouer la qualification et la clôture, l’arrivée par le lien personnel ou l’étape profonde et la vérification déjà ouverte. Contrôler la conservation des visites et de leurs preuves, du résultat, des fils existants et de leur état de lecture. Les scénarios vérifient les requêtes de validation, de réponse, d’acquittement et d’avis et l’accès au lot via **Mes lots**. | `live-common-participation-tracking.spec.cjs`, `live-animation-workflow.spec.cjs`, `live-passport-direct-validation.spec.cjs`, `live-answer-attempts.spec.cjs` et `animation-saas-public.spec.cjs`. Le périmètre d’avis et d’assistance côté service reste couvert par les tests Backend cités ci-dessous. |
| LR-05 et LR-07 | Croiser une estimation valide avec virgule ou point, un montant invalide et la modification après vérification. Vérifier que seul le bouton de confirmation envoie des centimes entiers. Contrôler les essais restants, le reçu confirmé, le résultat définitif et le passage distinct. | `live-answer-attempts.spec.cjs` et `live-pending-passages.spec.cjs`. Rapports `2026-11-29T00-49-31-315Z-Eq0tCh`, `2026-11-29T00-56-33-715Z-TqhlqK` et `2026-11-29T00-58-01-159Z-UzRfCm`. |
| LR-06 et LR-07 | Vérifier les choix radio, l’absence de commande lors de la vérification et de la correction, et la confirmation explicite. Couvrir la mauvaise réponse avec essais restants, la dernière tentative, la confirmation incertaine et la relecture sans nouvelle commande. Vérifier le refus de révéler les solutions ou prix avant clôture effective. | `e78-vitrines.spec.cjs` et `live-answer-attempts.spec.cjs`. Rapports `2026-11-29T00-49-31-315Z-Eq0tCh` et `2026-11-29T00-58-01-159Z-UzRfCm`. |
| LR-01, LR-02 et LR-08 | Comparer la maquette aux quatre vignettes et aux fiches à 320 et 390 px. Vérifier les angles à 12 px jusqu’à 600 px, la transition au-delà, le texte à 200 %, le clavier et les repères accessibles. Les listes à 1 280 px gardent leur présentation. | Vignettes et seuil 600/601 px dans `2026-11-29T00-40-00-062Z-2eIMFa`, `2026-11-29T00-42-45-948Z-fEopKX` et `2026-11-29T00-45-58-212Z-l0mBBY`. Frise, contraste, texte à 200 % et premier geste dans `live-animation-workflow.spec.cjs` et `live-card-actions-layout.spec.cjs`. |

La passe intégrée `2026-11-29T01-05-52-196Z-VZYsk7` couvre 42 scénarios,
dont 38 réussis dès cette passe. Les trois reprises de chargement et le
contrôle du focus en messagerie sont dans `2026-11-29T01-13-11-862Z-72sXoI`.
La passe `2026-11-29T01-11-26-202Z-AAFe1o` valide 7 scénarios sur le rendu
final, dont le partage personnel, l’actualisation, les raccourcis des jeux à
320 px et le guide de navigation de la chasse à 320 et 390 px.

Les suites du lanceur visuel et du serveur passent (13 et 22 cas). La suite
de sécurité compte 378 cas réussis et six échecs antérieurs dans les
fixtures de sauvegarde du carnet et d’installation. La comparaison à
`5254778` reproduit aussi les anciens écarts visuels sur le style pressé du
Carnet et sur la lecture publique de la dotation à 320 px.

### Autorité des données et impacts

- **Backend et API.** Le détail privé, les lectures profondes et le reçu de
  commande sont servis par le même contrat. La qualification est calculée
  par le moteur. La fermeture du moteur, la clôture effective et la
  publication du résultat sont trois faits distincts. La recette inclut une
  étape facultative encore autorisée par le moteur après qualification pour
  vérifier que la fiche Live la présente en lecture seule. Les contrôles
  d’accès, le droit de validation du professionnel et la gestion organisateur
  restent chez leurs propriétaires. [Contrat Live](../epic-42-localeo-live/openapi.json) ·
  [Commandes et reprise](../epic-55-moteur-animation/conception-technique.md#5-protocole-transactionnel-idempotence-et-reprise)
  Les tests Backend `test_messages_habitants_postgres.py` et
  `test_valorisation_animation_postgres.py` couvrent l’assistance, les reçus
  et les avis existants. Les vérifications de cette évolution portent sur les
  actions disponibles dans la fiche Live.
- **Guides utilisateur.** Le guide Animation couvre déjà le seuil de
  qualification, le budget d’essais et la distinction entre fin prévue et
  clôture effective. Les gestes organisateur de réglage, contrôle et tirage
  restent applicables. Le guide Commerçant commence la validation dans Pro à
  la présentation d’un QR disponible selon la mission. La confirmation, le
  blocage d’une étape devenue invalide et la remise d’un lot gardent leurs
  parcours dans Pro. Les écrans qui changent ici concernent le participant
  dans Live. [Guide Animation](../../produit/formation/animation/guide-quotidien-animation.md) ·
  [Guide Commerçant](../../produit/formation/commercant/guide-quotidien-commercant.md)
- **Exploitation et démonstration.** Le lot utilise les routes, capacités et
  configurations courantes. Le schéma, les secrets, les tâches planifiées
  et le générateur de démonstration ne nécessitent aucune évolution. Les
  données de démonstration couvrent déjà des éditions publiées, en cours et
  clôturées avec leurs projections de qualification. Les recettes ciblées
  peuvent simuler les états et l’incertitude de lecture sur le lanceur
  Marketplace existant. [Configuration E73](../../exploitation/environnements/configurer-epic-73.md) ·
  [Recettes locales](../../exploitation/recette/marketplace/recettes-locales.md#parcours-live-ciblés)

## E73-EVO-LIVE-VIGNETTES-MOBILES

**28 novembre 2026.** [Maquette et critères VM-01 à VM-07](localeo-live-entree-unique.md#e73-evo-live-vignettes-mobiles).

| Critères | Vérifications attendues | État |
| --- | --- | --- |
| VM-01 | Découvrir et Mon carnet montrent le visuel à droite à 320 et 390 px. Le cadrage est vérifié avec une image récente, un ancien format, une image absente et une erreur de chargement. Les tests mesurent aussi la présentation à 1 280 px. | Marketplace `2026-11-28T18-37-11-359Z-SLTIUy` et `2026-11-28T18-42-42-346Z-SIpzJW`. |
| VM-02 et VM-03 | Achat requis publié, conditions avant l’inscription, ouverture du formulaire, inscription et retour au bon accès. Sur la fiche personnelle, le QR du passeport et les raccourcis de la chasse, des vitrines et du juste prix sont visibles au premier écran des cas nominaux testés. | Marketplace `2026-11-28T18-40-22-469Z-ZZx4Vj` et `2026-11-28T18-44-55-306Z-rBv64s` (fiche publique). Reprise, inscriptions et QR dans `2026-11-28T18-42-42-346Z-SIpzJW`. |
| VM-04 | Lots, consignes de remise, présentation du bon exact, actualisation après retour du commerçant et date du retrait dans l’historique. | Quatre scénarios Marketplace à 320 et 390 px dans `2026-11-28T18-20-02-863Z-KMH9h7`. |
| VM-05 et VM-06 | Type d’activité et adresse courte, horaires, itinéraire, prix et durée du coffret. Pagination du catalogue, accès aux expériences et reprise du lien d’origine. QR personnel du coffret, historique et retour à la vignette. | Cinq scénarios Marketplace à 320 et 390 px dans `2026-11-28T18-27-11-524Z-KDK3ZI`. Coffret personnel dans `2026-11-28T18-42-42-346Z-SIpzJW`. |
| VM-07 et E85-CA-27 | Passage clavier, restauration de la commune, de la pagination, de la position et du focus, texte à 200 %, cadrage à 1 280 px et aperçu organisateur. | Marketplace `2026-11-28T18-40-22-469Z-ZZx4Vj`, `2026-11-28T18-40-22-437Z-X90Qa8`, `2026-11-28T18-37-11-359Z-SLTIUy` et recette Animation ci-dessous. |

Le Carnet réutilise les projections de progression déjà lues et ne
demande pas la fiche publique pour chaque vignette. À l’ouverture d’une
participation sur mobile, une lecture publique fournit à la fois le
visuel, les lots et les informations dépliables. Le QR et les commandes
du parcours restent liés à la lecture de l’accès personnel.

La recette de l’historique des lots retrouve le focus, avec le volet
ouvert. Son assertion de comptage agrège la lecture du badge avec
celle de la liste. Elle retrouve trois lectures pour deux attendues
sur les sources de départ et sur l’arbre de travail. Comparaison
Marketplace `2026-11-28T18-23-01-971Z-3L8Sdw`. Dans la recette élargie
`2026-11-28T18-42-42-343Z-0ZHumN`, treize scénarios passent. Deux
assertions concernant le compteur des lots en cas d’échec de lecture
échouent aussi avec les sources de départ de la vue. Rapports de
comparaison `2026-11-28T18-45-22-664Z-twyVFW` et
`2026-11-28T18-45-57-573Z-IxoH7C`. Le rejeu des tests
`library-backup.test.cjs` et `live-installation.test.cjs` retrouve
sur l’arbre de travail et au commit `576011c` les six mêmes erreurs
d’initialisation des fonctions exposées aux tests navigateur.

Le portail Animation basé sur `4c5aa96`, avec les légendes locales, a été
construit dans `tmp/live-vignettes-mobiles-guide-dist`. Le banc
`node tests/browser/flyer-navigation.mjs` passe à 320, 390 et 1 280 px
dans `tmp/flyer-navigation-g9ZS5R`. Il vérifie les cinq images et les deux
légendes, puis la sélection, le retrait du visuel et le retour à la revue.
La capture du guide provient de la passe dédiée `tmp/flyer-navigation-5MhjJV`.

Le générateur a rendu les 31 pages du guide Animation. Le sommaire conserve
ses 30 destinations. La comparaison des pages rendues isole la modification
à la page 15, relue avec sa nouvelle capture. `npm run guide:check`
confirme l’identité de la copie embarquée. Le scénario
`node tests/browser/animation-guide.mjs --access-only` passe sur le build
`tmp/live-vignettes-mobiles-guide-access-dist`. Il vérifie l’accès
clavier, le PDF servi et le lien quand la messagerie d’assistance échoue.

Le guide Commerçant a été relu sur la remise du bon, le QR personnel et le
visuel publié dans Pro. La remise et la validation y commencent à partir
du même bon et du même QR. Le guide Animation reprend les cadrages au geste
**Choisir le visuel de l’animation**. La recette utilise la configuration
et les données de démonstration existantes.

### Typologie publique du commerce

Les huit tests de `tests/integration/test_commercants_live.py` passent
sur PostgreSQL 18 jetable, dont le libellé du commerce exact en annuaire
et en fiche, le champ absent ou nul et les refus de visibilité. L’annuaire
effectue une requête à 25 et 100 commerces par page. La fiche effectue
également une requête. Sur une population de 102 commerces, le plan
renvoie 26 lignes sous `Limit` pour une page de 25. Les 792 contrôles
d’architecture passent. Rapports Backend sous
`.artifacts/e73-vm-merchant-activity/`.

Les générateurs OpenAPI E41 et E42 ont été exécutés hors ligne. La
comparaison du schéma runtime avant/après isole le champ facultatif
`type_commercant_libelle` dans les deux réponses. Les deux documents
canoniques reprennent ces propriétés.

La recette élargie compte 801 réussites et un échec dans le scénario
`test_chasse_invitation_publication_et_etape_jouee_chez_adherent_detache`.
Le double `FlyerTemoin` manque la méthode `photographier_illustration`
appelée à la validation de publication. Le même échec est reproduit sur
le commit de départ `4b83233d` dans le rapport `baseline-adherents.xml`.

## Vignettes de Découvrir et Mon carnet — 28 novembre 2026

[Comportements des cartes et critères E73-IA-06 et E85-CA-27](localeo-live-entree-unique.md#vignettes-de-découvrir-et-mon-carnet--28-novembre-2026).
La recette locale porte sur les arbres basés sur Projet `0f33d41` et
Marketplace `eb1c578`, avec les modifications de ce lot.

| Contrôle | Résultats locaux |
| --- | --- |
| Photographie, absence et erreur de chargement | Les six scénarios E85-CA-27 de `live-iconography-discovery.spec.cjs` et `live-audit-carnet.spec.cjs` passent à 320, 390 et 1 280 px dans `2026-11-28T16-04-49-216Z-bajB08`. Ils comparent la hauteur du bandeau, les repères du titre et de l’action, le contraste du badge et les lectures d’image séparées entre carte et fiche. Le premier lot IA-06 a dépassé 5 s pendant le chargement de Live ou du programme. |
| Inscription, accès et résultat personnel | Les 26 tests Node sur le cycle, la présentation, la navigation et le carnet passent. La première recette Chromium `2026-11-28T15-59-13-098Z-m3eVHt` confirme les trois scénarios de reçu local de `e74-tombola-email.spec.cjs` et les 18 scénarios du suivi commun dans les six moteurs. Le reporter a rencontré un verrou de fichier dans OneDrive en fin de lot. |
| Inscription déjà connue et inscriptions fermées | `live-registered-animations.spec.cjs` confirme les deux repères sous les dates et le lien personnel à 390 et 1 280 px ainsi qu’à 320 px avec texte à 200 %. Les trois scénarios passent dans `2026-11-28T16-23-00-698Z-GrY2Gl` après avoir attendu l’ouverture de la fiche et du catalogue. |
| Commandes et vignette historique | Les trois scénarios de `live-card-actions-layout.spec.cjs` passent dans `2026-11-28T16-13-20-008Z-TEW9oX`. Ils vérifient le partage par UUID public, sa cible tactile de 44 px, le focus avec texte à 200 % et le visuel de **Ses animations**. Le rejeu utilise un UUID valide et attend la première lecture avant les mesures. |
| Retour au programme et Flyer | `2026-11-28T16-19-26-051Z-EJqIn6` confirme le retour avec trois pages et restitution du focus à 320 et 1 280 px, la notification de résultat à 320 px et le Flyer dans les cas renseigné, absent ou en erreur. Les deux tests LH-07/08 de ce lot dépassaient la barre basse à 390 × 844. |
| Compteurs et premier bouton à 390 × 844 | Les trois compteurs à deux chiffres occupent une seule rangée aux deux largeurs testées, 320 et 390 px, dans `2026-11-28T16-25-13-121Z-F0vNsg`. Ce rapport confirme aussi IA-06 à 390 px. Le rejeu LH-07/08 `2026-11-28T16-25-13-184Z-TBCNVA` mesure 21,02 px entre le bouton et la barre basse sans défilement, avec un visuel historique et sans photo. |
| Premier bouton à 320 px | Le premier bouton est entièrement visible sans défilement dans les scénarios IA-06 à 320 × 568 et Accueil allégé à 320 × 844. Le lot `2026-11-28T16-28-26-094Z-vFHP5T` valide les deux après le resserrement de l’en-tête. Le scénario IA-06 vérifie également le focus de recherche et le texte à 200 %. |

Le périmètre de l’évolution est la présentation dans Marketplace des
projections publiques et des accès locaux déjà chargés. Les scénarios
utilisent des données de test locales. Le générateur fournit déjà les
projections consommées par les cartes.
Les guides Commerçant et Animation couvrent les gestes de consultation et de
publication côté gestion. Le changement de gabarit concerne les cartes
visibles par l’habitant.

## Retours d’audit Live — 28 novembre 2026

[Comportements, contrats et critères AL-01 à AL-09](audit-live-20261128.md).
Les vérifications portent sur les arbres locaux basés sur Projet `e0fbbbc`,
Marketplace `8940378` et Backend `04812835`, avec les modifications de ce lot.

| Critères | Vérifications locales |
| --- | --- |
| AL-01 | Cinq scénarios Chromium réussis sur 375 × 812. Activation pendant le chargement, clavier avec filtre Passeport, résultat vide, erreur et déplacement volontaire. Rapport `2026-11-28T12-34-38-473Z-a7fpDg`. |
| AL-02 et AL-03 | Trois scénarios Chromium réussis sur la partition paginée, le retour, les filtres, leur remise à zéro et l’état de clôture attendue avec inscriptions fermées. Rapport `2026-11-28T12-41-55-914Z-8weaKD`. Tests PostgreSQL sur la borne exacte, le démarrage et la fin franchis entre deux pages, le total, l’isolation des curseurs et la recherche sans filtre. |
| AL-04 et AL-05 | Compteur de retraits, états partiels, lot exact, date et heure et fin prévue personnelle vérifiés. Les huit scénarios des maquettes habitant passent sur le parcours révisé, dont confirmation du tampon, relecture incertaine, continuité et QR long avec texte agrandi. Rapport `2026-11-28T12-39-31-213Z-CN6iFG`. |
| AL-06 | Le retour depuis une nouvelle de clôture conserve le filtre et retrouve le focus de la nouvelle au clavier. Le test passe sur le rejeu `2026-11-28T12-48-26-773Z-PDwK2g`, après avoir ciblé la commande d’ouverture parmi les deux boutons de la nouvelle. Le scénario de lecture tardive du filtre passe aussi dans la recette ciblée précédente. |
| AL-07 et AL-08 | Annuaire, coffrets, tombolas en ligne et sur place, lien de récupération depuis l’installation, erreur puis confirmation des préférences et restauration d’un carnet après fichier illisible. Rapports `2026-11-28T12-39-31-213Z-CN6iFG` et `2026-11-28T12-44-01-138Z-R0Pdcp`. |
| AL-09 | La frise est visible dans le bloc principal des six moteurs à 320 px, et le détail du parcours est déplié pour Passeport, Chasse, Vitrines et Juste Prix. Les contrôles incluent le texte à 200 %. Les quatre parcours ont réussi dans `2026-11-28T12-48-26-773Z-PDwK2g`. Les deux tombolas ont réussi après attente du montage dans `2026-11-28T12-52-06-441Z-INiTO0`. |

**Backend et contrats.** 69 tests isolés réussis sur le filtre, le calendrier
personnel, les gardes QR, les notifications et les réponses OpenAPI. Les
opérations et composants modifiés dans E41 et E42 viennent des générateurs
hors ligne. Le contrôle des consommateurs relève zéro différence sur les
70 opérations de Pro et les 445 opérations d’Animation. Les dates du programme
et les événements de notification réutilisent les projections existantes.

**PostgreSQL jetable.** Les trois tests de recherche ciblés passent. À 24 et
240 animations, les deux filtres chargent chacun 12 cartes avec six requêtes
SQL, total compris. Les plans de pages et de décompte sont dans
`localeo-backend/.artifacts/e73-live-audit-20261128/recherche-plans.json`.
Le test historique de parité du catalogue échoue aussi sur le dépôt à
`04812835` avant cette modification. La reproduction est conservée dans
`compatibilite-baseline-04812835.xml`, avec le rapport du lot dans le même dossier.

**Marketplace.** 72 tests Node ciblés réussis sur les lectures, les dates,
les retours entre écrans, le carnet et le stockage. ESLint passe
sur 548 fichiers sources sélectionnés par Git. L’exploration exhaustive des
répertoires du poste échoue sur des sorties locales protégées.

La première recette Chromium à trois workers a été interrompue après des
délais de montage de Live. Le lot ciblé suivant a produit 31 réussites sur 34.
Les relectures navigateur conservent les attentes de comportement. Le formulaire
d’inscription à 320 px et l’état vide de Mes lots passent après stabilisation
de la lecture initiale (`2026-11-28T12-44-01-138Z-R0Pdcp` et
`2026-11-28T12-47-03-940Z-RAIsHT`). Les captures de la fin prévue personnelle
et du tampon à 320 px ainsi que celle de la tombola sur place à 390 px ont été
relues. Les deux cas de limite d’essais à 320 px passent sur le rejeu
`2026-11-28T12-50-11-192Z-jqs44U`, avec l’état invalide visible dans le carnet.

Le générateur fournit déjà les dates publiées et les accès utilisés par ces
parcours. La recette a utilisé des fixtures et un PostgreSQL jetable. La
vérification du déploiement sur TEST, les gestes sur téléphone et les essais
avec outils d’assistance ont leurs propres preuves à produire.

## Carnet et notifications Live — 26 novembre 2026

Pour la disposition des vignettes, voir la
[recette du 3 décembre](#icône-masquer-dans-les-vignettes--3-décembre-2026).

Évolution [E73-EVO-LIVE-CARNET-NOTIFICATIONS](localeo-live-entree-unique.md#e73-evo-live-carnet-notifications).

| Critère | Comportement et propriétaire | Preuves attendues | Impacts |
| --- | --- | --- | --- |
| LCN-01 à LCN-03 | Préférence de visibilité du carnet dans Marketplace. Les états et capacités de participation, de bon et de coffret restent ceux des services existants. | Stockage durable, actions accessibles, reprise sans e-mail et sélection individuelle. Deux inscriptions à la même animation, lots courant et historique, bon local et distant et coffret lié après distribution. Liens directs, erreur de stockage et pagination après masquage. | IndexedDB et sauvegarde v1. Les accès exportés restent présents. Pas de données supplémentaires à générer. |
| LCN-04 à LCN-05 | Visibilité de la boîte par installation dans le backend. La lecture du fil personnel conserve son repère propre. | Contrat HTTP, trois sources et deux installations, répétition, refus, purge, pagination et compteurs. Focus, actualisation avec filtre, réponse tardive et maintien de l’accès au fil. | Migration additive, présence dans le registre démo, contrats E41/E42 et consommateur Marketplace. Déploiement dans l’ordre décrit au [guide E73](../../exploitation/environnements/configurer-epic-73.md#carnet-et-notifications-live). |

Les guides Commerçant et Animation sont relus sur les gestes de remise des
lots, de communication et de réponse aux habitants. Ils ne décrivent pas la
gestion par l’habitant de son carnet ou de la cloche. La réponse reste visible
dans sa participation et les compteurs de diffusion décrivent toujours les
envois. Les sources et PDF applicatifs n’évoluent donc pas pour ce lot.

### Résultats de vérification

- Backend `94867b11` avec les changements de ce lot, Python 3.14 et dépendances
  verrouillées. Le lanceur isolé confirme 153 tests sur les API, le registre
  et la readiness (`.artifacts/lcn-20261126/api.xml`). Le contrôle suivant
  confirme 804 tests sur le passeport, les contrats, la commande et
  l’architecture (`.artifacts/lcn-20261126/api-passeport-architecture.xml`).
- PostgreSQL 18 jetable, migration complète incluant `v338`. Les 53 tests
  des retraits, des lectures du centre, des diffusions, des compteurs et des
  récompenses passent (`.artifacts/lcn-20261126/postgres-final.xml`). Deux pages
  utilisent 10 requêtes SQL à 100 comme à 1 000 notifications par installation,
  moitié retirées. Les six plans de lecture par volume sont conservés dans
  `.artifacts/live-retraits-*.json`. Les mesures concernent le scénario SQL local.
- La restauration PostgreSQL du jeu de conversations conserve le retrait de
  l’avis et les repères du fil. Restaurer le jeu initial rétablit une table
  de retraits vide (`.artifacts/lcn-20261126/demo-messages-final.xml`). Les
  clés étrangères des trois sources sont vérifiées en fin de transaction,
  ce qui permet de conserver les liens pendant le chargement. Le passage
  complet du runner avant cette correction a aussi relevé un refus de
  validation dans le scénario Vitrines Pâques et trois tables de passkeys
  Pro absentes du registre (`tmp/lcn-demo-20261126-a/results.xml`).
- Marketplace `d65f626` avec les changements de ce lot. 33 tests Node
  réussis sur IndexedDB, la sauvegarde, la récupération, les projections
  du carnet et les messages. Le lint passe dans la copie isolée de recette.
- Les 27 scénarios ciblés de Chromium passent sur les trois exécutions
  `2026-11-26T20-18-38-998Z-8wVxvK`,
  `2026-11-26T20-22-18-583Z-5KSkbs` et
  `2026-11-26T20-25-38-308Z-HbEQaX`. Ils couvrent les bons numériques,
  les inscriptions distinctes, le masquage et le réaffichage à 320, 390 et
  1 280 px ainsi que les dix scénarios de suppression des notifications.
  Les reprises à 320 et 390 px vérifient le focus, le compteur, l’instance
  achetée du même catalogue et les liens restés valides. Le délai d’attente
  des assertions a été ajusté dans les copies de recette pour le démarrage
  local du navigateur. Rapports et captures dans
  `test-results/e73-lcn-20261126/` de Marketplace.
- Le test historique « filtrer les non-lus et une animation » échoue aussi
  sur le commit Marketplace `d65f626` seul. L’assertion attend le lien Réglages
  quand le filtre d’animation est sélectionné. Le code de base présente ce
  lien dans la vue globale (rapport `2026-11-26T20-02-33-666Z-DhD8KK`).

## Pilotage unifié des animations — 22 novembre 2026

Évolution **E73-EVO-DASHBOARD-PILOTAGE**, critères
[PIL-01 à PIL-12](ux-productivite-organisateur.md#évolution-du-22-novembre-2026--pilotage-unifié-des-animations).
Bases Backend `b7edf6e4`, Animation `08aef5a`, Projet `b8b6218`.
Intégration finale sur Backend `c68e0100`, Animation `5acced0` et Projet
`89b97ed8` : les commits de préparation mobile et d'iconographie intervenus
pendant les vérifications sont conservés comme ancêtres de cette livraison.
Les bilans et la clôture historiques restent acquis ; ce lot ne les réécrit pas.

Un seul écran associe période commune, quatre indicateurs, comparaison,
évolution quotidienne et rapport paginé avec qualification de cohorte actuelle.
La carte Utilisations sépare bons, coffrets distincts et prestations.
L'export reprend les animations ayant eu une activité sur la période, sous plafond de
10 000, et les mêmes bornes signées. Les trois priorités sont actuelles et
indépendantes de la période ; leur lien ouvre la vraie liste À traiter.
Les préférences personnelles de clôture sont conservées.

### Architecture, confidentialité et capacité

Le domaine résout les périodes civiles Paris et la comparaison, y compris les
heures répétées/inexistantes. L'application autorise le périmètre et orchestre
une transaction de lecture cohérente. Le repository agrège les faits confirmés
existants sans charger de participant individuel. Les projections de qualification
manquantes ou obsolètes produisent une indisponibilité explicite. La cohorte ne
reconstruit pas une qualification historique.

La première mesure à 10 000 animations a révélé une jointure de cohorte coûteuse.
Le calcul est désormais limité aux 26 animations sélectionnées en SQL pour la
page et aux lots de 250 pour le CSV. L'agrégat courant est partagé entre totaux
et page, au lieu de recalculer deux fois les mêmes faits. Les séries ne lisent
que les inscriptions et passages. Les premières mesures ayant échoué restent
des constats de diagnostic, jamais des succès de capacité.

Le CSV est préparé entièrement avant HTTP 200 dans un fichier temporaire
avec déport disque au-delà de 1 Mio ; une erreur ne produit pas un succès
partiel. Périmètre et droits sont revérifiés, jetons expirent à 30 minutes,
formules de tableur neutralisées, aucune réponse ni identité habitant exportée.
Les bornes signées figent la période, pas une version historique de la base.

### Preuves du lot Pilotage

- Backend isolé sur le worktree propre : **796 tests réussis**, architecture,
  classes domaine, couverture use cases, périodes, orchestration, API et CSV,
  via `scripts/validation/test_isolated.py`. Rapport
  `tmp/pilotage-clean-backend.xml`. Les passes de l'agent se recouvrent :
  elles ne s'ajoutent pas à ce nombre.
- PostgreSQL jetable sur `127.0.0.1:55451` : passe finale **7 tests réussis**,
  cinq fonctionnels pilotage, export 10 000 et HTTP. Six moteurs, cohorte exacte,
  confirmations publiques, archives, projections obsolètes, corrections et trois
  dotations, bornes/pagination/export et refus de périmètre couverts. Les anciens
  scénarios quotidiens réutilisés ont aussi été exécutés (**18 réussites** dans
  la sélection croisée antérieure). Aucun skip ni assertion affaiblie.
- Banc HTTP ASGI/TestClient avec vrai Bearer, droits, UoW et PostgreSQL :
  **20 lectures à 1 000 puis 10 000 animations/participants**, 12 requêtes SQL
  constantes dont 3 analytiques ; p95 **420/388 ms**, p99 **737/407 ms**,
  réponse **13,7 Kio**. Rapport final Backend
  `tmp/dashboard-pilotage-backend-http-4445f50086c74de299d35878dfc13aaa.json`.
  Les seuils API 1 s/2 s sont respectés dans ce banc. Il ne mesure ni socket,
  réseau, hébergement, charge mixte ni p95 de rendu de la première page.
- Export complet 10 000 animations : **3,563 s**, 45 requêtes repository
  (5 fixes et 40 lots de 250). Rapport
  `tmp/dashboard-pilotage-backend-capacite-10000-1a74138d32184cad90cd1dc1bf0dbcfd.json`.
  Le premier banc HTTP échoué et le diagnostic SQL/cProfile sont conservés
  sous `tmp/dashboard-pilotage-backend-http-595f34349a5b4cb69d56c66189293ebc.json`
  et `tmp/dashboard-pilotage-backend-http-09224688607c4493a3844fdf88b27cc8.json`.
  Ils ont conduit aux corrections décrites, sans modifier les budgets.
- Animation, tests Node ciblés API pilotage/activité et préférences :
  **13 réussites**, aucune erreur ni skip.
- Après intégration Backend : **797 tests isolés réussis**, même sélection
  architecture/domaine/application/API/CSV, rapport
  `tmp/pilotage-integrated-backend.xml`. Ce rejeu remplace la preuve de la
  sélection précédente pour l'arbre intégré ; les nombres ne s'additionnent pas.
- Avant intégration UI : types, lint et build PWA isolé réussis ; recette
  complète **4 profils** à 1280/390/320 px et texte 200 %, rapport
  `tmp/dashboard-pilotage-ui-report-ImGv4I/report.json`. Profil critical
  Pilotage ciblé **2 réussites**, rapport
  `tmp/pilotage-critical-targeted/dashboard-pilotage-ui-report-V8YMvT/report.json`.
  Session : cookie, actualisation, onglet, panne transitoire, expiration,
  révocation, déconnexion et préflights réussis.
  Ces recettes couvrent les lectures lentes/503 dans les deux sens de
  pagination, conservation des cartes/table/focus et refus d'export tardif après
  changement de page. Un sélecteur SVG ambigu du nouveau banc a été corrigé
  pour viser le graphique, sans affaiblir son assertion.
- Le socle navigateur global a échoué avant les scénarios Pilotage sur une
  assertion de navigation préexistante : 14 destinations attendues pour 16
  présentes. Il constatait aussi des mocks manquants de vues/préparations.
  Rapport `tmp/dashboard-pilotage-critical-final-3/report.json`. L'assertion
  est conservée ; cette passe n'est pas présentée comme verte. Les tests ciblés
  Pilotage et session ci-dessus ont été exécutés séparément.
- Interface intégrée sur `5acced0` : types et lint réussis ; build PWA
  synthétique `tmp/dashboard-pilotage-integrated-build` réussi, sans dotenv.
  Avertissement de taille de chunk principal supérieur à 500 ko conservé.
  La recette Pilotage **4 profils** réussit à nouveau, rapport
  `tmp/pilotage-integrated-browser/dashboard-pilotage-ui-report-aWZNIz/report.json`.
  Les retours vers `/tableau-de-bord` et `/animations?a_traiter=true` sont
  désormais préservés aussi par le helper de changement d'onglet ; tests de
  navigation et API Pilotage **11 réussites**, variantes externes refusées.
- Suite Node Animation complète sur l'arbre intégré : **424 tests réussis**,
  zéro échec ni skip, exécution séquentielle pour borner les ressources.
  Journal `tmp/pilotage-integrated-node.log`.
- Contrats générés hors ligne depuis le Backend intégré : E41 **1 222 chemins**,
  E42 **92 chemins**, copie Animation identique à E41, SHA-256
  `7ac7b3cafaf54141c4d1e374a0055754fbd022c077cdd4fc87f2aa260fde0a92`.
  La vue E42 garde ses routes publiques ; ses composants générés incluent les
  nouveaux schémas privés sans modifier un consommateur Live.
- Guide Animation intégré : six captures de la vraie interface à 1024/390 px,
  API synthétique, aucun appel inconnu, erreur ou écriture ; **16 pages**
  rendues et relues. Préparation mobile et iconographie précédemment commitées
  sont conservées. Accès clavier/nouvel onglet, HTTP 200, contenu PDF et aide
  avec assistance HTTP 503 réussis à 1024/390 px. Rapports Animation
  `tmp/pilotage-integrated-guide-captures-3aGLnh/provenance.json` et
  `tmp/pilotage-integrated-guide-access-QbgulY/provenance.json`.
  PDF canonique, copie publique et copie servie identiques, SHA-256
  `e8a8b59eb7fc435c805b1d043a0f9c73da3f00aa3f139f393d45e3c1273e5413`.

### Impacts et limites

Backend, Animation et Projet sont concernés. Les contrats historiques restent
compatibles. Aucune migration, configuration, notification réelle, tâche planifiée
ou génération sur cible n'est ajoutée. Guide Commerçant sans impact : aucun de
ses écrans ou gestes de préparation/validation ne change dans ce lot. Live et
ses consommateurs publics ne changent pas.

Les arbres partagés contiennent des modifications concurrentes de préparation
mobile, d'iconographie et de suivi commerçant. Les sources livrées sont isolées
dans des worktrees propres sur les bases ci-dessus ; seuls les changements du
pilotage, ses contrats et son guide sont préparés pour les commits. Aucun reset,
stash ou écrasement des modifications concurrentes n'est pratiqué.
La recette synthétique locale ne prouve ni déploiement ni comportement Render,
réseau réel, téléphone physique ou lecteur d'écran matériel.

## Essentielle à trois animations — 22 novembre 2026

Correction sur bases Backend `c7ab12d` et Projet `76b669c`, arbres initialement
propres. La [décision E47](../epic-47-souscription-abonnement-partenaire-animation/README.md#correction-du-22-novembre-2026--essentielle-limitée-à-3-animations)
limite les nouvelles souscriptions et renouvellements à 3 publications standard
par terme, en conservant les anciens engagements illimités. Aucun statut d'epic
n'est modifié.

Cause reproduite : l'exemple officiel Essentielle donnait `quota_animations=null`
et le formulaire ERP n'affichait aucun champ pour une limite illimitée. Le nouveau
test de références a échoué avant correction (`None != 3`). La migration `v329`
publie une version future à 3 sans toucher aux versions/périodes acquises, et le
formulaire permet désormais un plafond fini ou un champ vide pour l'illimité.
Les quantités des modules Chasse et Communication restent obligatoires.

Contrôles locaux, Python 3.14 et PostgreSQL 18 jetable sur `127.0.0.1:55449` :

- Runner isolé : **862 réussites**, architecture, couverture domaine/use cases,
  domaine des conditions acquises, ERP catalogue, runner des migrations et
  régressions de souscription. Les quatre API PostgreSQL initialement ignorées
  faute de cible ont ensuite été exécutées sur la base jetable : **4 réussites**.
- Références : **49 réussites**, dont Essentielle à 3, Découverte à 1 et Premium
  toujours illimité, sans changement de prix, durée ou service.
- PostgreSQL : **11 réussites** dans
  `tests/integration/test_essentielle_trois_animations_migration.py` ; **22** autres
  dans la migration Premium et les droits/modules acquis, plus les **4 API**
  ci-dessus. Nouvelles commandes E47 et devis de renouvellement à 3, ancienne
  souscription illimitée encore utilisable au quatrième débit, refus du quatrième
  nouveau débit, rejeu sans double consommation, chasse indépendante, migration
  rejouée immédiatement, retrait/inactivité et dernière version personnalisée
  malgré une offre mutable encore illimitée. Aucun Stripe, email ou SMS réel.
  Passe finale combinée PostgreSQL/références : **86 réussites, zéro skip**,
  rapport Backend `tmp/essentielle-final.xml`.
- `node tests/browser/epic73-modules-erp.cjs` réussi à **320/1280 px**, API
  synthétique : illimité → 3 → illimité, aperçu/commande identiques, confirmation
  invalidée à la saisie, filtre et focus préservés, quotas des modules requis,
  absence de débordement horizontal. Captures relues dans Backend
  `tmp/epic73-modules-erp-1795367664448/`. `node --check` réussi.
- Documentation : `check_guidance.py --changed --all-markdown` sans erreur ni
  alerte ; `sync_documentation.py --check-sources` : **155 documents vérifiés**.
  `git diff --check` réussi dans Backend et Projet.

Commandes : `py -3.14 scripts/validation/test_isolated.py` avec les fichiers
ci-dessus ; pour PostgreSQL, option
`--postgres-test-url postgresql+psycopg://audit_test@127.0.0.1:55449/localeo_audit_test`.
Les avertissements `datetime.utcnow/utcfromtimestamp` des services historiques
restent présents ; aucun test ni garde-fou n'a été désactivé.

Revue indépendante du SQL, des conditions et des consommateurs effectuée.
Le verrou catalogue est identique à celui de la publication ERP ; sa concurrence
est vérifiée par lecture du chemin et par les tests existants du compteur, sans
nouveau banc concurrent de publication de version. Pas de nouvelle API, copie
OpenAPI ou migration frontend ; guides Animation/Commerçant sans impact justifié
dans E47. Démonstration : sélectionner une offre suffisante, aucun contournement
ni génération sur cible. Recette lecteur d'écran, texte à 200 % et souscription
sur environnement distant non exécutées. Migration distante non appliquée ;
suivre la [procédure de configuration](../../exploitation/environnements/configurer-epic-73.md#catalogue-essentielle-à-trois-animations--22-novembre-2026).

## Alertes organisateur : publication et clôture attendue

Correctif du 21 novembre 2026, bases Backend `bfb4f02f`, Animation `343a6e0`
et Projet `ffeac40`, arbres initialement propres.
Correctifs Backend `40d5161d` et Animation `292f036`, commités et poussés sur `main`.
[Comportement attendu](ux-productivite-organisateur.md#listes-animations-participants-et-validations).
La publication créait une notification `PUBLICATION`, comptée comme alerte
non lue par la liste, le suivi et le tableau de bord. Aucun signal spécifique
ne représentait une date de fin atteinte sans clôture.

Le producteur ne crée plus cette confirmation organisateur. Les lectures
excluent les anciennes confirmations, y compris la cloche et ses compteurs,
sans suppression de données. La politique de domaine ajoute une alerte
`CLOTURE_ATTENDUE` unique et stable aux projections d’une animation encore
ouverte à son échéance effective. Elle prend en compte les surcharges de
dates, disparaît quand sa condition cesse et ne déclenche aucune écriture.
Le filtre **Avec alertes** est appliqué avant pagination avec les mêmes faits.
Une date absente ne devient pas une alerte et reste dans le filtre sans alerte.

La fenêtre affiche l’explication et l’accès à **Publication et clôture**,
sans commande automatique. Le tableau de bord ne permet pas de masquer cette
alerte ; un ancien masquage local n’empêche pas son affichage. Les autres
notifications conservent leur présentation, navigation et acquittement.

Backend : dans un worktree propre `bfb4f02f`, le test de publication enrichi
de l’assertion d’absence de notification organisateur échoue exactement sur
la création de `PUBLICATION` (`tmp/alerts-publication-baseline.xml`). Le
worktree a été retiré après reproduction. Sur le correctif, le lanceur isolé
`py -3.14 scripts/validation/test_isolated.py` exécute les contrôles
`tests/architecture`, l’inventaire des classes de domaine, la couverture des
use cases et 19 fichiers ciblés : **866 tests réussis, aucun échec ni skip**
(`tmp/alerts-final.xml`, `tmp/alerts-final.log`). Domaine pur, suivi, détail,
tableau de bord et supervision vérifient le même signal et l’absence d’écriture.
Les tests SQL SQLite vérifient le filtre avant limite, les compteurs et les
anciennes publications ; les tests des notifications Live et commerçants
restent réussis. L’égalité à l’échéance, les fuseaux, les états terminaux,
l’absence de date et une clôture réelle malgré un statut encore actif sont couverts.

La première sélection comportait 55 réussites et 6 échecs de fixtures : cinq
doubles de tableau de bord ne fournissaient pas le repository de configuration
désormais lu ; des UUID de test purement numériques rencontraient l’affinité
numérique SQLite. Ces fixtures sont corrigées, sans assouplir les assertions.
Le scénario PostgreSQL ajouté couvre le filtre paginé, les compteurs, une
surcharge de fin future et le tableau de bord avec alerte synthétique. Il
reste **non exécuté**, faute de base PostgreSQL jetable configurée pour cette
recette ; les preuves SQLite ne valident pas les particularités PostgreSQL.

Animation : `npm run typecheck`, `npm run lint` et `npm test` réussissent,
**397 tests Node, aucun échec ni skip** (`tmp/alerts-node-tests.log`). La nouvelle
assertion de présentation a d’abord échoué sur le type inconnu, classé
Information, puis réussit avec **À traiter**. Build PWA complet isolé final
via `node scripts/build-check.mjs` réussi (`tmp/alerts-build-final.log`), avec
l’avertissement de taille de bundle supérieur à 500 ko.

`node tests/browser/animation-list-alerts.mjs` réussit à **320/1280 px**, avec
texte 200 %, instructions de clôture, lien workflow, absence d’acquittement
inadapté, maintien des alertes commerçants et types inconnus, focus, erreurs,
reprise et réponse tardive écartée. Capture finale :
`tmp/animation-list-alerts-pqWmvp`. Le profil `WORKSPACE_CASE=dashboard` de
`animation-workspace-ux.mjs` réussit **8 parcours** à 320/390/1600 px et texte
200 %, sans écriture, sur build isolé
`tmp/alerts-quality-dfde407b69c34006a68abfa3036c76f9` ; résultats/captures
`tmp/alerts-dashboard-c85c6a78e2994a08a73e8d66a8764085`.
Captures mobile/bureau inspectées. Les API sont synthétiques.

Impacts : aucune forme de schéma API modifiée (`type` reste une chaîne),
aucune migration ou réparation de données nécessaire, aucune configuration
opérateur ou génération de démonstration modifiée. Les annonces habitantes
Live et les notifications commerçants gardent leurs producteurs distincts.
Aucune modification de leur interface, des droits de clôture, de l’édition des
paramètres d’exploitation ou de l’ouverture des participations.
Pas de déploiement ni de recette connectée sur environnement distant.

## Fin prévue distincte de la clôture effective

Correctif du 21 novembre 2026, bases Backend `9a77a107`, Marketplace `31b5291`,
Animation `577473b`, Commerçant `ce74198` et Projet `3c6034f`, arbres initialement
propres. [Règle retenue](localeo-live-entree-unique.md#correctif-du-21-novembre-2026--date-prévue-et-clôture-effective).
Le backend est commité et poussé sous `bfb4f02f`.
Marketplace : `ee29713` ; synchronisation des contrats Animation : `343a6e0`
et Commerçant : `ea81fc3`, également poussés sur `main`.

La cause comporte deux parties : Live affichait directement le jour de la
borne de fin exclusive ; le backend assimilait la fin prévue à une fermeture
dans les inscriptions, commandes, scans, projections et filtres de preuves.
La correction conserve la clôture comme décision de domaine, et aligne
catalogue, QR, classement du carnet, priorités/rappels et conservation. Les
preuves reçues après la fin prévue sont prises en compte avant le gel ; une
preuve reçue dès la clôture effective est exclue. Les fermetures explicitement
configurées, capacités, débuts, suspensions, versions et accès restent contrôlés.

Reproductions rouges ciblées avant correction : le 20 novembre sélectionné
était affiché au 21 dans Live ; une animation publiée avec début connu restait
seulement « publiée » ; les tests backend refusaient les actions postérieures
à la fin prévue. Le nouveau formateur conserve le dernier jour inclus de
l’animation, sans modifier les instants ni décaler un horaire affiché.

Backend : commande isolée documentée dans
`tmp/closure-validation-commands.txt`, sélection incluant `tests/architecture`,
classes de domaine, couverture des use cases, inscriptions, catalogue, QR,
tombola, jeu, scans, priorités, conservation et adaptateurs : **1 040 réussis,
aucun échec ni skip**, rapport `tmp/closure-final-results.xml`. Après ajout des
dernières assertions de qualification/snapshot JP et Vitrines,
`test_participation_apres_echeance.py` réussit **7/7**
(`tmp/closure-snapshot-final-results.xml`). Les requêtes de classement,
expiration d’accès et conservation sont exécutées sur SQLite en mémoire.
La revue indépendante a signalé puis vérifié les corrections des projections,
du classement, des rappels et de la conservation des animations encore ouvertes.

La sélection élargie initiale comptait 2 198 réussites, 17 échecs et 7 skips
existants. Six échecs attendaient l’ancien refus après fin prévue ; leurs
assertions portent désormais sur la clôture effective. Onze autres échecs sont
reproduits sur un worktree propre `9a77a107` (**11 échecs / 32 réussites**,
`tmp/closure-baseline-results.xml`). Trois fixtures de périmètre commerçant
des tests de scan touchés sont réparées avec l’objet de domaine réel.
Les huit dettes restantes, hors sélection finale, concernent le catalogue
historique, la publication de chasse, trois anciens tests de modification
d’animation, le reçu unique de commande de lots et deux variantes de supports
de commerce chasse. Aucun skip ajouté ni assertion métier affaiblie.

Frontend : sécurité complète **331/331** avec concurrence de test bornée à
deux (`tmp/closure-security.log`), puis ESLint ciblé réussi. La première
exécution parallèle avait échoué sur le budget de performance de tri local ;
le même test réussit sans changement d’assertion en exécution bornée. Les
helpers vérifient notamment les dates d’hiver/été, changements d’heure,
UTC naïf, offsets, dates civiles, début à venir, fin exacte et statuts terminaux.

Recette navigateur finale :
`node scripts/run-visual-tests.cjs --port 8347 tests/visual/e78-vitrines.spec.cjs tests/visual/live-unified-carnet.spec.cjs --grep "fin prévue|état à venir|mobile : brouillons" --workers=1`,
**6/6 réussites**, aucun skip, en 53,1 secondes,
`test-results/visual-runs/2026-11-21T18-42-05-114Z-FzKbBn`. Build complet isolé
par le lanceur, API synthétiques et connexions non simulées bloquées.
À 320/1280 px : fin au 20 novembre dans le carnet et le détail, information
d’échéance atteinte, inscription publique proposée sans accès local existant,
réponse Vitrines confirmée une fois, puis clôture effective affichée et nouvelles
actions retirées. À 390 px : état à venir et contrôles désactivés. Le scénario
adjacent de brouillon/revue/modification/annulation et réponse définitive
incorrecte reste vert. Captures carnet, détail et état futur inspectées.
Les premières tentatives attendaient une inscription malgré un accès personnel
déjà présent, puis souffraient d’attentes de rendu avant la lecture initiale.
Le banc distingue explicitement les contextes personnel/public et attend la
réponse API initiale avant ses assertions de rendu ; délais et assertions métier
conservés. La date du banc est fixée sans simuler les timers de l’application.

Les contrats OpenAPI E41/E42 sont régénérés hors ligne ; le seul changement
fonctionnel de schéma est `ResolutionInscriptionAnimationPayload.expire_at`
nullable et facultatif. Le même composant généré est synchronisé dans les
instantanés Animation et Commerçant ; égalité des quatre schémas vérifiée.
Contrats Commerçant : **31/31** ; contrat de publication Animation : **1/1**.

Aucune migration, réparation historique ni configuration supplémentaire.
Le générateur continue à produire des dates prévues et des états effectifs :
pas d’impact structurel sur ses données. Aucun essai sur base PostgreSQL,
appareil physique, animation distante ou notification réelle, et aucun
déploiement exécuté. Les rapports/captures locaux ne sont pas versionnés.

## Consultation des alertes de la liste Animation

Correctif du 21 novembre 2026, base Animation `d2e3a50` et Projet `a6a978b`,
arbres initialement propres. Le compteur était un paragraphe sans interaction ;
la source est le nombre de notifications non lues, pas un nombre de blocages.
Il ouvre désormais une fenêtre de détail et d’aide, avec accès à la rubrique
concernée. [Comportement attendu](ux-productivite-organisateur.md#listes-animations-participants-et-validations).
Correctif Animation `577473b`, commité et poussé sur `main`.

Reproduction avec le composant de liste de `d2e3a50` chargé par le banc
`node tests/browser/animation-list-alerts.mjs --baseline` : échec attendu à
320 px, liste visible mais bouton de consultation absent, compteur statique
**3 alerte(s)** (`tmp/animation-list-alerts-aGBYFW`). Les premières tentatives
de banc avaient un refus HTTP local sur la racine du serveur : elles ne
constituaient pas une reproduction ; ce défaut de banc a été corrigé.

Sur le correctif final, `node tests/browser/animation-list-alerts.mjs` réussit
à **320 et 1280 px**, avec captures normales et texte agrandi à 200 %
(`tmp/animation-list-alerts-XNb957`). Le banc monte les vrais composants de
liste, fenêtre et transport sur API synthétique : lecture à l’ouverture,
instructions, confirmation sans fausse urgence, type inconnu, accès validations
et invitations commerçants, focus retenu et restitué, recherche conservée sans
relecture de liste, réessai 503, refus 403, réponse d’une autre animation rejetée,
état vide et réponse tardive après changement de contexte écartée. Aucune
écriture envoyée. Captures bureau/mobile et texte doublé inspectées.

`pnpm typecheck`, `pnpm lint`, les deux tests Node `dashboard-notifications`
et `notification-delete` (**2/2**), puis `node scripts/build-check.mjs`
réussissent. Build complet final isolé `tmp/quality-build-Jv6fU8`, avec avertissement
de taille de chunk, sans configuration opérateur.

Sans modification des API, règles de lecture, droits, données, migrations,
générateur ni configuration d’exploitation : l’interface réutilise le détail
autorisé existant. Les autres applications restent inchangées. Pas de recette
sur appareil physique, de données réelles ni de déploiement exécuté.

## Dotation unique dans la participation

Correctif du 21 novembre 2026, base Marketplace `b5304b3`, arbre initialement
propre ; correctif `31b5291` commité et poussé sur `main`.
Le résumé **X lots prévus** et le bloc **Les lots à gagner** étaient
montés dans le même détail. Le résumé est retiré de cette vue ; le bloc de détail
public et le résumé de Mon carnet conservent leurs composants. Le message de
refus public ne promet plus un résumé désormais absent.

Reproduction navigateur à 320 px avant correction : échec attendu, un résumé
encore trouvé au lieu de zéro (`2026-11-21T18-01-39-583Z-SfbPp0`). Après
correction, `live-game.spec.cjs --grep "dotation unique"` réussit **2/2** cas
à 320/1280 px (`2026-11-21T18-02-25-173Z-qnDcx7`) : un seul bloc, aucun appel
public avant ouverture, lecture au clavier, noms/quantités, erreur de pagination
503 sans perte de page puis refus public 403 sans contenu périmé ni promesse de
résumé. Aucune commande de jeu envoyée. L’ancien libellé de test **Voir les lots**
est remplacé par le libellé existant **Voir tous les lots** ; les contrôles de
pagination et de refus sont conservés et complétés.

Préservation du carnet : `live-unified-carnet.spec.cjs --grep dotation`, **2/2**
à 320/1280 px (`2026-11-21T18-03-21-922Z-ZdgJGP`) ; ses noms/quantités restent
visibles sans lecture publique par carte. Tests Node `live-planned-prizes` :
**3/3**, ESLint ciblé et build isolé réussis. Captures du détail à 320/1280 px
examinées : une seule section de lots. Rapports/PNG conservés localement sous
`localeo-marketplace/test-results/visual-runs/`, sans versionnement des sorties.

Sans impact sur les API, droits, données, règles de gain, migrations, générateur
ou configuration : seul le montage d’un bloc et son message de refus changent.
Build isolé avec API simulées ; aucune recette sur appareil physique ni aucun
déploiement exécutés. [Décision fonctionnelle](localeo-live-entree-unique.md#correctif-du-11-novembre-2026--lots-annoncés-dans-le-carnet).

## Parcours commerçants d’un coup d’œil

Correctif demandé le 21 novembre 2026 ; bases Marketplace `8b5043c` et Projet
`8c77dcd`, arbres initialement propres. L’attendu est décrit dans le
[correctif de parcours](localeo-live-entree-unique.md#correctif-du-21-novembre-2026--parcours-commerçants-dun-coup-dœil).
Correctif Marketplace `b5304b3`, commité et poussé sur `main`.

La reproduction passeport à 320 px échoue avant intégration : aucun aperçu
commun du parcours ; la capture montre les grands tampons sur deux lignes,
le panneau intermédiaire puis le premier commerce près du bas d’écran.
Tentative `2026-11-21T17-40-10-591Z-ogULb1`. Le port 8174 étant réservé par
Windows, la recette utilise 8347. Une première composition à tampons inchangés
plaçait encore le parcours à 603 px : elle a été corrigée en compactant le
récapitulatif et en retirant le panneau redondant à l’entrée du passeport.
La reprise passeport à 320/390/1280 px et texte doublé réussit **4/4** scénarios,
avec aperçu au-dessus de 520 px et retours vers la même visite conservés
(`2026-11-21T17-43-43-932Z-WYGOUU`).

La revue indépendante en lecture confirme la séparation des états, la portée
des pages et l’absence de reconstruction du futur chasse. Elle a fait préciser
les libellés de l’étape courante selon `etatVue` : déplacement, défi, validation
attendue ou fermeture. Le domaine exclut les étapes neutralisées de son compteur ;
le nombre futur soustrait l’étape courante autorisée sans inventer de commerce.
La pagination des vitrines et produits est rapprochée de l’aperçu, avant les
formulaires ; leurs contrôles et la confirmation avant commande sont conservés.

Contrôles déjà exécutés : sécurité **324/324**, lanceur isolé **13/13** et ESLint
réussi avec exclusion des seuls anciens dossiers de sorties `output/` et `tmp/`.
La commande brute `npm run lint` rencontre un dossier local protégé sous
`output/bum-politique/pytest-approval-1` ; aucune configuration ESLint modifiée.
Le build est celui du lanceur canonique, sans `.env` opérateur ni API réelle.

Les deux scénarios historiques « lots prévus » (320/1280 px) attendent un ancien
bouton **Voir les lots** absent du détail. Le même échec, à la même ligne 278,
est reproduit sans modification sur `8b5043c` dans un worktree isolé, port 8357,
campagne `2026-11-21T17-49-28-046Z-INgLKL` : **2/2 échecs**, délai de test
inchangé de 90 s. Leurs assertions restent intactes. Rapports et traces de la
comparaison copiés localement dans `localeo-marketplace/test-results/journey-lots-baseline`.

Campagne élargie `2026-11-21T17-45-00-171Z-rrkgnR` : **93/98 réussites**, code 1,
sans skip. Elle couvre `live-game`, `e78-vitrines`, `live-maquettes-habitant`,
`live-merchant-journey`, `live-participation-confirmation` et
`live-participation-mobile-flow`. Outre les deux scénarios lots, deux anciennes
assertions de couleur active du carnet échouent au même endroit sur `8b5043c`
(`2026-11-21T17-55-59-599Z-fwZ7aY`, copies dans
`test-results/journey-colour-baseline`). Elles restent inchangées. Le cinquième
échec attendait un tampon de 54 px : l’attendu est actualisé à 40 px pour le
nouveau parcours compact, avec un contrôle supplémentaire de cible tactile
≥44 px sur le résumé. Aucune assertion métier n’est affaiblie.

Reprise sur les sources finales, après regroupement de la lecture des noms et
remontée de la pagination : `2026-11-21T17-57-19-453Z-t3tcCA`, **24/24 réussites**,
code 0, sans skip, en 1,5 minute. Commande :
`node scripts/run-visual-tests.cjs --port 8347 tests/visual/live-merchant-journey.spec.cjs tests/visual/e78-vitrines.spec.cjs tests/visual/live-game.spec.cjs:574 --workers=1`.
Les 17 nouveaux scénarios vérifient les quatre moteurs, 320/390/1280 px,
texte doublé, états distincts, clavier, conservation des saisies, refus confirmé,
pagination avant les formulaires, nom public absent et réponse tardive ignorée.
Un cas à 25 commerces confirme **une seule requête groupée**, 25 identifiants
filtrés et aucun commerce étranger affiché. La lecture ne soumet aucune commande.
Les cinq parcours Vitrines existants et les deux rendus de registre passent aussi.

Inspection distincte des captures : comparaison passeport avant/après à 320 px,
liste PC, chasse 390 px, vitrines 320 px et juste prix 1280 px, puis passeport
et vitrines à texte doublé sur 320 px. Les contrôles
géométriques et de focus complètent ces captures pleine page, où les éléments
fixes sont reproduits à la position de défilement. Rapports et PNG non versionnés
dans `localeo-marketplace/test-results/visual-runs/`, sous les identifiants ci-dessus.

Les principes LIVE-UX-03/04/05/07/08 sont appliqués : tampons confirmés et
empreintes vides, états écrits, noms lisibles, cibles de 44 px, clavier, texte
agrandi et retours conservés. Aucun scan Axe ni recette avec lecteur d’écran
ou appareil physique revendiqués. Contrats, droits, commandes, qualification,
persistance, migrations et générateur inchangés. Les noms des commerces du juste
prix ajoutent une lecture publique groupée bornée (25 identifiants, budget HTTP
partagé), annulée et ignorée au changement de contexte. Aucun déploiement ni
réparation de donnée exécutés.

## Lisibilité des participations, dates et accès Live — 21 novembre 2026

Correctif demandé sur les interfaces habitant, sans nouvelle epic. Base
Marketplace `1555849`, Projet `ea37a96`, arbres initialement propres.
Les [ajustements UX](../../produit/design/marketplace/live/principes-ux.md#ajustements-de-lecture-21-novembre-2026)
et la [présentation des dates Live](../../architecture/general/affichage-dates.md#présentation-live-sans-heure-21-novembre-2026)
portent l'attendu courant.

Causes : le message de fraîcheur vide du suivi réservait `3.2em`, le feedback
général vide réservait encore `1.6em`, les échanges précédaient les aides et
informations personnelles et restaient entièrement ouverts. Le retour de
l'annuaire embarqué venait après les commandes Découvrir. Les CTA des cartes
avaient une marge automatique sans minimum et les raccourcis de période
pouvaient revenir à la ligne. Les dates utilisaient encore des formateurs avec
heure ou les libellés relatifs du serveur ; l'entrée Live du Marketplace était
accessible depuis le menu et le pied de page, sans accès direct dans le bandeau.

Réalisation : suppression de la hauteur des messages vides, échanges en dernier
et repliés avec résumé non-lu/brouillon/envoi à vérifier, fil profond ouvert et
lecture suspendue à la fermeture. Retour avant le titre, espace minimal de
16 px avant CTA et deux raccourcis côte à côte. Mes lots retire l'explication et
l'état local verbeux ; l'action de repérage disparaît après stockage réussi,
avec focus sur un titre persistant. Un formateur Live affiche le seul jour de
Paris. Les composants partagés reçoivent ce formateur dans Live et conservent
leur comportement hors Live. Le bandeau Marketplace utilise l'origine Live
configurée et le carnet existant, avec repli local.

Preuves : `npm run test:security`, **324/324 réussis**, sans skip. Les recettes
utilisent `node scripts/run-visual-tests.cjs --port 18174`, un build isolé par
campagne et un worker. Les rapports et captures restent non versionnés dans
`localeo-marketplace/test-results/visual-runs/` ; chaque reprise référence sa
précédente avec `--retry-of`.

| Campagne du 21 novembre | Résultat exécuté | Lecture du résultat |
| --- | --- | --- |
| `17-08-24-019Z-NJQLev` | 99/107 réussis | Huit écarts : deux anciennes attentes avec heure, deux libellés de tests déjà divergents du code de base, quatre cibles de marque inférieures à 44 px. Tous repris. |
| `17-16-48-768Z-S0c43C` | 16/19 réussis | Les treize cas Live sélectionnés et le contrôle historique du bandeau passent : dates, espace sous le suivi, lots et quatre moteurs. Deux nouveaux sélecteurs de menu devenaient introuvables après changement de libellé ; le bandeau débordait à 768 px avec texte doublé. Corrigés. |
| `17-18-52-631Z-ckmgzN` | 5/5 réussis | Géométrie du bandeau conforme aux premières assertions, mais inspection PNG : texte Live dépassant sa cible à 200 %. Finition poursuivie. |
| `17-20-06-865Z-Z6niX5` | 6/6 réussis | Bouton Live corrigé ; inspection PNG : largeur de marque encore insuffisante à 200 %. Largeur intrinsèque corrigée. |
| `17-21-11-718Z-kSPOtH` | 3/6 réussis | La nouvelle mesure verticale d'une plage de texte incluait les métriques de la fonte Oswald au-delà de sa boîte de ligne. Mesure ajustée aux bornes horizontales ; tailles et non-chevauchement des cibles restent contrôlés. |
| `17-22-11-664Z-gGYXFi` | **5/5 réussis**, code 0 | Bandeau final à 320/390/768/1280 px, texte 200 %, bornes du texte Live et de la marque, cibles 44 px, menu, recherche, clavier et origine configurée/repli local. |

Les erreurs intermédiaires sont résolues ; aucun skip ni flaky. Les assertions
de libellé antérieures sont remises en accord avec les sources de `1555849`
(« visites à faire valider » et « Voir l’animation »), en conservant les nombres,
destinations exactes et contrôles d'absence de commande. Les tests de lots
vérifient toujours stockage refusé, persistance et synchronisation entre onglets.
Les conversations couvrent repli/brouillon, réponse tardive cachée, lecture du
bon fil, accès refusé, pagination, conflit, envoi incertain et garde de navigation.
Les dates sont vérifiées depuis Los Angeles et Tokyo, avec confirmation
Marketplace conservant ses heures et instants d'agenda inchangés.

Inspection PNG effectuée sur participation et tombola à 390 px, Découvrir avec
texte doublé, bandeau final à 320 px et à 390 px avec texte doublé. Elle confirme
la suppression de la réserve vide sous le suivi et les échanges placés en fin,
repliés ; les actions et textes du bandeau ne se chevauchent plus.
Lint de `src` et des tests modifiés, `git diff --check` et builds isolés réussis.
Le lint global n'est pas revendiqué : les anciens dossiers de sorties protégés
restent exclus du contrôle ciblé. Contrôles documentaires : guides, liens des
trois sources modifiées et empreintes des sources exportées vérifiés.

Revue indépendante en lecture : aucun défaut concret introduit identifié sur
les retours, brouillons, lectures cachées, gardes d'envoi, repères de lots et
consommateurs des dates.

Impacts : seuls Marketplace et Projet sont modifiés. Aucun contrat, champ API,
permission, règle métier, traitement ni donnée persistée supplémentaire : les
instants, exports agenda et bornes d'ouverture/expiration restent identiques.
Aucune migration ni réparation, nouvelle configuration d'exploitation ou
modification du générateur : la correction concerne les lecteurs et réutilise
les fixtures existantes. Les horaires pratiques des commerces restent affichés.
Les tests utilisent des API simulées ; essai habitant, lecteur d'écran, appareil
Android réel et vérification distante ne sont pas exécutés. Le commit
Marketplace `8b5043c` est poussé sur `main` ; la documentation accompagne ce
correctif dans le dépôt Projet. Aucun déploiement lancé par cette intervention.

<a id="workshop-live-20261118"></a>
## Workshop Live — réalisation du 18 novembre 2026

**E73-EVO-WORKSHOP-LIVE-20261118 : spécification et implémentation locales.**
Les six orientations et 18 critères sont suivis dans le
[bilan WL canonique](workshop-live-20261118.md#bilan-dexécution) : code et tests
Marketplace, documentation Projet ; aucun changement d'API ni migration.
Les essais habitants, le lecteur d'écran et le clavier virtuel sur appareil
réel restent à qualifier. La [publication Git ensuite autorisée](workshop-live-20261118.md#publication-git-autorisée-le-18-novembre-2026)
trace le commit Marketplace `29053df` poussé et la documentation associée ;
aucun déploiement effectué pour WL.
La livraison historique E73 et les opérations WA ci-dessous restent distinctes.

<a id="workshop-ux-20261118"></a>
## Workshop UX Animation — réalisation du 18 novembre 2026

**E73-EVO-WORKSHOP-UX-20261118 : spécifié et implémenté localement.**
Autorisation explicite : invocation des skills de spécification et
d'implémentation après le cadrage. Onze orientations retenues (1 P0, 8 P1,
2 P2), dix-huit critères conservés. Les votes restent simulés ; ni cette
demande ni les tests automatisés ne constituent des essais utilisateurs.
L'epic historique reste Terminée. La réalisation initiale n'avait effectué
aucun commit, push ou déploiement ; l'opération ultérieure autorisée est
consignée ci-dessous.

### Opération autorisée du 18 novembre — commits, push et schéma TEST

Demande utilisateur explicite après réalisation : committer, pousser les
modifications et mettre à jour la base TEST. Commits applicatifs : backend
`5342a77f`, Animation `fe23313`, Pro `93794e4`. Le commit documentaire conserve
le workshop Animation et son archive v1 ; les workshops Pro/Live préexistants
restent hors de cette livraison.

Le **18 novembre 2026 à 13 h 44, Europe/Paris**, les migrations additives
`v324_preparations_manuelles.sql`, `v325_demandes_referencement.sql` et
`v326_vues_liste.sql` ont été appliquées avec le runner canonique à la base
configurée TEST, vérifiée distincte de la production et de la démo.
Aucune purge, réinitialisation de jeu ou notification exécutée.

- Sauvegarde PostgreSQL complète préalable : **85 361 865 octets**, archive
  contrôlée par `pg_restore --list` puis décodage complet sans exécution SQL.
  Aucun essai de restauration dans une autre base pour cette opération.
- Preuve et empreinte privées : backend
  `demonstrations/prive/wa-release-20261118T124227Z/migration-result.json` ;
  sauvegarde voisine `database.dump`, toutes deux ignorées par Git.
- Après application : aucune migration restante, trois empreintes conformes,
  présence des tables, colonnes, clés étrangères, index et contraintes vérifiée.
  Service de contrôle du schéma local exécuté sur TEST : **READY**.
  Endpoint TEST `/protected/exploitation/maintenance/schema/readiness` :
  **HTTP 200, READY, 229 contrôles** ; reçu local
  `.artifacts/wa-root/test-http-readiness.json`, sans clé ni donnée sensible.
- Contrôle des fichiers préparés au commit : **49 documents, 1312 liens,
  zéro erreur**, et **151 sources exportées vérifiées**. Les sept nouveaux
  fichiers frontend concernés ont été normalisés en LF avant commit ;
  aucun comportement applicatif modifié après la recette finale.

La mise à jour du schéma ne prouve pas le déploiement des nouveaux binaires.
Les essais métier distants et humains restent distincts des preuves locales.

### Couverture et propriétaires

| Critères | Réalisation et preuve pertinente | Limite |
| --- | --- | --- |
| WA-01 / A1 | Actions avant notifications ; gravité issue du type connu, repli information ; tests `dashboard-notifications` et banc organisateur | Aucune urgence métier recalculée |
| WA-02/03 / B1 | Préparation distincte, minimale modèle/nom/commune, révision et reprise ; conversion atomique via GestionAnimations ; tests domaine/API/application, 3 PostgreSQL et 6 parcours navigateur | Sauvegarde sans animation ni demande ; conversion complète prépare les demandes A_ENVOYER, sans email/notification |
| WA-04/05 / B2 | Brouillon → accords → publication, acteur/raison/action et aperçu existants conservés ; banc organisateur | QR présenté selon la disponibilité réelle ; aucun gain 5–10 min démontré |
| WA-06 / B3 | Seuil automatique compatible ; choix manuel persisté, ajustement explicite après retrait ; tests qualification et parcours passeport 1280/390 px | Règle de qualification serveur inchangée |
| WA-07/08 / C1 | Demande durable et historique, permission canonique, décision ERP via Référencement ; tests API/application et 3 PostgreSQL | Acceptation crée une fiche à préparer ; aucun accès, invitation ou participation implicitement validé |
| WA-09/10 / C2 | Mapping proposé et corrigeable ; valeurs création obligatoires en aperçu/confirmation/exécution ; similitudes interlignes en avertissements ; tests domaine/service/API/transport | Mises à jour vides conservent les valeurs ; aucun rapprochement flou global de tout le référentiel |
| WA-11/12 / D1 | Défaut local reproduit : objet ContexteNotificationAnimation fourni à un champ texte ; conversion au repository, test PostgreSQL du DTO et 37 tests lecture/envoi | Cause compatible avec le 500 observé, identité du défaut distant non prouvée sans version/log distant ; aucun envoi réel |
| WA-13 / D2 | Politique domaine : Consulter le suivi → live ; Bilan distinct ; 14 tests domaine, PostgreSQL productivité, banc organisateur | Primauté de l'atelier appliquée, ancien attendu Bilan remplacé explicitement |
| WA-14 / E1 | Fin de période, clôture manuelle, remise et archive expliquées depuis états serveur ; confirmation conservée | Aucune clôture automatique ajoutée ; rapport/report CAF indépendant à recadrer |
| WA-15 / F1 | Vues privées/partagées bornées par organisation/commune ; auteur seul modifie, version/rejeu, pas de droit supplémentaire ; test PostgreSQL concurrence/fermeture/révocation et banc navigateur | Préférences seules ; aucune donnée de liste sauvegardée ni cache API local |
| WA-16 / G1 | Raccourcis mobiles selon droits/état, sélecteur complet conservé ; bancs mobile et revue de captures | Essais appareil réel/lecteur d'écran restant ouverts |
| WA-17 | Droits transactionnels, réconciliation, saisie et contexte ; revue indépendante contrats et UX, défauts détectés corrigés | Lecture refusée retire les données ; aucun succès déduit d'une réponse perdue |
| WA-18 | Parcours synthétiques et PostgreSQL isolé ci-dessous | **Partie humaine non réalisée** : organisateurs réels, dont deux peu familiers du numérique, temps actif/attentes et autonomie à mesurer |

Sources de conception : [préparations B1](perimetres-parcours-saas.md),
[référencement/import C1/C2](modules-souscriptions-import-communication.md),
[contrats D1/F1](architecture-contrats.md), [compléments UI](ux-productivite-organisateur.md).

### Vérifications exécutées

Les chiffres ci-dessous sont des passages distincts : ne pas les additionner
comme une exécution unique ni reprendre les résultats antérieurs comme preuve
de la version courante. Bases Git avant modifications : backend `23931f0d`,
projet `7164846`, Animation `80c42809`, Pro `333b7607` ; changements locaux
de cette évolution inclus dans les vérifications.

| Passage | Résultat / preuve locale |
| --- | --- |
| Backend consolidé, architecture, tests dédiés domaine, couverture use cases et lots WA | **901 réussis**, zéro échec/skip ; backend `.artifacts/wa-root/final-isolated-02.xml` |
| PostgreSQL : préparations, référencement, vues, contexte campagnes et productivité | **11 réussis**, zéro échec/skip ; `.artifacts/wa-root/final-postgres.xml`. Conversion concurrente unique, rollback/reprise, zéro email/notification vérifiés |
| Migrations complètes jusqu'à 326 sur base jetable | Réussite ; `.artifacts/wa-root/migrations-vues.xml` et manifeste associé |
| Animation tests unitaires et contrats | **391 réussis**, zéro échec/skip ; `pnpm test` |
| Animation typecheck/lint/build synthétique | Réussite après les dernières corrections ; build `tmp/wa-20261118-build-final05`. Avertissement de taille de chunks maintenu |
| Création manuelle et seuil passeport | **8 scénarios** ; `tests/browser/po-creation-continuite.mjs`, API synthétique |
| Préparation durable, reprise, résultat incertain et conflit | **6 scénarios 1280/390** ; `tests/browser/wa-b1-preparations.mjs`, aucun POST de création/envoi durant sauvegarde |
| Parcours organisateur, navigation et fin | **19 scénarios** ; `tmp/po-organisateur-kfqTrn`, API synthétique |
| Référencement et vues partagées | **6 scénarios composites réussis** à 1280/390 sur final05 ; `tmp/wa-reference-vues-1795005035156/report.json` et 12 captures synthétiques. Saisie, partage, sélection et focus conservés après lecture réussie/503 ; purge sur GET/reçu 403 et réponse ancienne ignorée |
| Contrats générés et copies embarquées | E41 : 1207 chemins ; Animation 367 opérations et Pro 63 opérations, **zéro différence sémantique** via `check_consumed_contracts.py` |
| Pro, copie de contrat seulement | **31 tests contrats réussis** ; aucune interface Pro modifiée |
| Démonstration | **35 tests réussis** : registre et snapshot/restauration relationnelle ; [recette](../../exploitation/demonstration/realisation-recette.md). Aucune génération distante |
| Documentation ciblée et sources exportées | **20 guides, 874 liens, zéro erreur** ; `.artifacts/codex/wa-20261118/links-targeted.json`. Contrôle final des guides et du bilan : **108 guides, 1652 liens, zéro erreur**, `links-final.json` dans le même dossier. **151 sources exportées vérifiées**. `git diff --check` réussi dans les quatre dépôts modifiés |

Revue contrats : permission C1 inexistante remplacée par
`animation:gerer_participations_commercants` ; contrôle de fermeture et collision
UUID F1 ajoutés. Revue UX : fermeture C1 incertaine protégée, actualisation F1
conservant saisie/partage/sélection, données C1 retirées après refus de lecture.
Le test PostgreSQL a aussi révélé un autoflush C1 entre lien commerçant et état :
affectation cohérente avant flush final, contrainte SQL conservée, retest réussi.

### Dettes prouvées et limites

- Le contrôle documentaire élargi aux fichiers Markdown non suivis relève
  **20 liens cassés dans le workshop Localeo Live** déjà présent, hors du
  périmètre Animation modifié. Rapport projet
  `.artifacts/codex/wa-20261118/links.json`. Ces fichiers sont préservés ;
  le contrôle ciblé des sources modifiées et des guides réussit.
- Deux contrôles antérieurs échouent aussi sur le commit backend `23931f0d`,
  dans un worktree détaché : index de conservation absents sur deux relations
  des rappels de lots ; fixture de purge campagnes ne créant pas la table
  `animation_conversations_habitants`. Rapport témoin
  `C:/Users/casta/AppData/Local/Temp/localeo-wa-baseline-backend/.artifacts/wa-baseline.xml`.
  Ils restent **en échec**, sans skip ni affaiblissement d'assertion. Le passage
  large initial campagnes/productivité comptait 27 réussites et cet échec.
- Recette humaine, lecteur d'écran/appareil physique, capacité de charge et
  vérification TEST après déploiement non exécutées. Aucun bénéfice chiffré acquis.
- Le transfert de démonstration est vérifié en tests relationnels locaux ; un
  dump/restauration PostgreSQL complet avec génération puis lectures API n'est
  pas exécuté dans ce lot. Aucun prestataire externe contacté.

### Impacts et ordre de livraison ultérieur

Quatre dépôts modifiés : projet (sources canoniques/contrat), backend (domaine,
application, adaptateurs/API/ERP), Animation (interface/contrat/tests), Pro
(copie OpenAPI régénérée et testée seulement). Marketplace sans modification.
La génération OpenAPI distingue certains schémas d'entrée/sortie partagés :
les deux copies consommatrices ont été alignées sur le producteur réel.

1. Sauvegarde opérateur et migrations additives `324`, `325`, `326` avant les
   nouvelles routes. Pas de backfill, suppression ni conversion de données.
2. Backend et ERP : préparations, demandes et vues ; API antérieures conservées,
   champ d'avertissements import additif. Puis frontend Animation compatible.
3. Conservation : nouvelles familles T1 PREPARATION/VERIFICATION/RELATION,
   exports bornés par organisation sans clés de commande ; registre de
   démonstration explicite `replace`. Aucun nouveau secret ou flag requis.
4. Vérifier sur TEST la lecture Communication, droits et parcours de reprise,
   puis organiser les essais humains. Publication, invitations, notifications,
   clôture et déploiement restent des actions distinctes autorisées séparément.

En cas de retour frontend, conserver les tables et préparations : aucun rollback
SQL destructif automatique. Les cinq dépôts restent indépendants.

## Évolution — E73-EVO-MESSAGES-HABITANTS (15 novembre 2026)

Conversations privées sollicitées depuis la participation Live, avec motif,
réponses multiples et indicateur non lu sans email. Localeo Animation propose
une boîte globale par commune et une entrée filtrée depuis l'animation.
La [spécification MH-01 à MH-15 et son bilan](messages-habitants.md#réalisation-livraison-et-preuves)
centralisent les contrats, impacts, preuves et limites de cette évolution.
Réalisation et vérifications locales terminées ; migration additive `v322` avant les
clients, sans activation de module commercial ni transport externe.
La clôture historique E73 demeure inchangée.

## Correctif — vue Tirages recentrée sur les tirages (15 novembre 2026)

La vue globale Tirages et gains conservait une vision Coffrets et du suivi des
gains déjà traités par Lots et remises. La demande du 15 novembre recentre
explicitement cette page sur les tirages, toutes natures de dotation
confondues. Le menu et le titre deviennent **Tirages**, avec conservation de
`/tirages`. Le correctif est rattaché à **E73-EVO-GESTION-LOTS** ; il ne crée
pas d’epic et ne rouvre ni la clôture historique ni la qualification GL-16,
qui reste partielle pour la synthèse Lots et remises.

La [cible et ses critères](gestion-lots-remises.md#correctif-du-15-novembre-2026--tirages-séparés-des-gains)
reposent sur une lecture backend additive paginée
`GET /protected/animation-locale/lectures-globales/tirages` (`limit`,
`cursor`, `recherche`, `groupe`, `animation_id`). La pagination par clé reste
bornée, sans comptage exhaustif ni offset profond. Les groupes `PRET`, `A_VENIR`,
`EFFECTUE` sont décidés par le serveur : action `TIRER` pour Prêts,
confirmation datée pour Effectués. Les attentes, préparations et blocages
restent dans À venir avec leur état réel et sans nouveau lancement.
L’action ouvre l’onglet Tirage existant ; les confirmations, droits et
protections d’idempotence restent applicables. La vue ne présente plus le suivi
des gagnants, envois, remises ou consommations ; Lots et remises les conserve.

### Preuves locales du correctif

Versions testées : bases projet `70e7316`, backend `272a60a`, Animation
`de083ec`, avec les changements locaux de ce correctif. La reproduction de
l’ancienne page échoue sur le titre attendu **Tirages**, car elle présente
encore **Tirages Coffrets** (`localeo-projet/.artifacts/tirages-reproduction.log`).
Le producteur historique ne renvoie que les tirages Coffrets déjà créés ;
il omet les tirages libres et ceux qui n’ont pas encore été lancés.

| Contrôle | Résultat vérifié |
| --- | --- |
| Classification et droits : trois natures × trois groupes, action `TIRER`, confirmation datée, attente/préparation/blocage ou état incohérent | **40 tests pytest réussis**, sans skip : API, application, politique de recommandation et PostgreSQL réel. Régression fin/public incluse. Rapport backend `.artifacts/tirages-results-keyset.xml`. |
| Pagination et recherche serveur, frontières organisation/commune, droits relus, budget de lecture et consultation terminale ciblée | **24 tests réussis après ajout du filtre `animation_id`**, sans skip ; ils recouvrent une partie des 40 précédents. UUID invalide refusé, animation absente ou étrangère non exposée, curseur lié à l’acteur, aux permissions et aux filtres. Trois pages sans doublon ; deux requêtes SQL par page non vide, sans `COUNT` ni `OFFSET`. Rapport backend `.artifacts/tirages-results-animation-id.xml`. |
| Frontières d’architecture | **734 contrôles réussis**, sans skip ; rapport backend `.artifacts/tirages-architecture.xml`. |
| Contrat E41 et copie Animation | Génération hors ligne réussie : un nouveau chemin et trois schémas, aucun chemin ou schéma existant modifié ou retiré. `check_consumed_contracts.py` : Animation **335 opérations**, Commerçant **58**, aucun écart sémantique. Les six tests HTTP Tirages vérifient aussi le contrat embarqué. |
| Menu, accès direct, filtres, pagination, retour et consultation des éditions figées | **7 scénarios navigateur réussis** avec l’application réelle et une API synthétique. Parcours 320/390/1280 px, texte 200 %, clavier et focus, dates Paris dans un navigateur Los Angeles ; page suivante/précédente/suivante, filtres/recherche, archive confirmée et édition terminée à vérifier. Aucun appel historique de gains ni écriture dans la vue. Chargement, vide, réponse tardive, 503, réponse invalide et refus 403 couverts. Rapport Animation `tmp/tirages-global-BOp8w1/report.json` ; captures bureau et mobile inspectées. |
| Vérifications Animation | `pnpm typecheck`, `pnpm lint`, `pnpm test` : **345 tests réussis**, aucun skip ; `node scripts/build-check.mjs` réussi dans `tmp/quality-build-wzIkA9`. Journaux projet `.artifacts/tirages-final-*.log`. Avertissement de taille de chunks conservé. |
| Non-régression de Lots et remises | `ANIMATION_TEST_DIST=tmp/tirages-global-BOp8w1/dist node tests/browser/lots-remises.mjs` : **112 scénarios réussis** sur le même build, dont coffrets, remises, rappels, reçus, permissions, changements de commune, filtres et clavier, à 320/390/1280 px et texte 200 %. Rapport Animation `tmp/gl-lots-ui-captures-Gq1JmS/report.json`. |
| Liens et sources documentaires | `check_guidance.py` avec les cinq `--document` : **102 guides, 1 424 liens**, aucune erreur ni avertissement ; `sync_documentation.py --check-sources` : **150 sources vérifiées**. `git diff --check` réussi dans les trois dépôts modifiés. |

Impacts : backend (lecture), Animation (interface et contrat embarqué), projet
(spécification, guides et OpenAPI documentaire). Les règles de tirage et les
commandes ne changent pas. Aucune migration ni réparation de données n’est
requise ; aucun batch ou générateur de démonstration n’est modifié, car les
états et dotations existent déjà. Les fixtures ciblées couvrent les états
requis. PostgreSQL et les serveurs de recette dédiés sont arrêtés après contrôle.
L’activation nécessite la livraison conjointe du producteur et
du consommateur de la nouvelle lecture. À la demande utilisateur, les commits
backend `4da7d280` et Animation `9e81844` sont poussés sur `origin/main`.
Aucun déploiement n’est attesté par cette entrée de suivi. Aucune animation ni donnée réelle
n’est modifiée par les recettes. La volumétrie de production et la livraison
distante ne sont pas qualifiées par ces preuves locales.

## Correctif — filtres Lots et remises compacts (15 novembre 2026)

Le bloc occupait toute la largeur avec les critères affichés en permanence.
Il est désormais limité à 48 rem, aligné à gauche, avec Animation et Recherche
sur une même ligne lorsque la place le permet. Les cinq critères secondaires
se replient dans « Filtres avancés », avec compteur de critères actifs. La
fermeture conserve les critères ; un indicateur applique son état et ouvre le
volet. Le bouton de recherche conserve son nom accessible et fonctionne au clavier.

Base Animation `b29b64b` et correctifs locaux précédents conservés. Une option
de présentation compacte du sélecteur Animation retire sa largeur minimale
uniquement dans ce bloc. Aucune règle métier, API, migration, donnée ou
configuration d’exploitation modifiée ; le générateur n’est pas affecté.

Recette synthétique Lots et remises : **12/12**, critères avancés, clavier,
recherche, compteurs, remise à zéro et commerce sélectionné après retour à la
liste, en 320/390/1280 px et texte 200 % ; rapport
`localeo-animation/tmp/gl-lots-ui-captures-HFJxUR/report.json`.
Captures du bloc replié/déplié inspectées sur ordinateur et mobile. La première
tentative attendait une réponse après sa réception ; le banc attend désormais
avant de soumettre au clavier (`tmp/gl-lots-ui-captures-FGFe8E/` conservé).
Types, lint ciblé et build isolé réussis ; avertissement de taille de chunk
conservé. Le sélecteur Animation dans Validations conserve son parcours de
sélection : **4/4** avec `FILTER_CASE=selection`,
`tests/browser/animation-read-filter-ux.mjs`, journal
`tmp/gl-compact-filter-selector.log`. Les autres scénarios de ce banc ne sont
pas rejoués. Aucun déploiement ni mutation TEST pour ce correctif.

## Correctif — cases de sélection des lots (15 novembre 2026)

Dans la liste Lots et remises, le composant rendait la case uniquement quand
`actions_disponibles` contenait `ENVOYER_RAPPEL`. Si les rappels étaient
désactivés, les droits insuffisants ou le gain inéligible, toute la colonne
pouvait rester vide malgré le bouton de rappel groupé.

Chaque ligne présente désormais sa case. Elle est active uniquement quand
le serveur autorise le rappel ; sinon, elle est grisée et associée au motif
par `aria-describedby`. Le motif est affiché dans le statut du lot, visible
aussi sur mobile sans ouvrir les détails. Les lots qui deviennent inéligibles
après actualisation sont retirés de la sélection avec une annonce.
Le bouton groupé reste indisponible sans sélection autorisée.

Base Animation `b29b64b` et modifications locales, avec le retrait du menu
Coffrets à gagner déjà présent. La reproduction échoue avant correction
sur l’absence des cases (`tmp/gl-lots-ui-captures-nQgM16/`). La recette finale
donne **20/20** pour rappels désactivés, perte d’éligibilité après actualisation,
lecture seule, filtres et rappel groupé, à 320/390/1280 px et texte 200 % :
`tmp/gl-lots-ui-captures-iEqd8o/report.json`. Les captures 320/1280 px ont été
inspectées. La première reprise mobile avait montré le motif caché dans les
détails ; ce défaut est corrigé et son rapport conservé dans
`tmp/gl-lots-ui-captures-NCuvkl/`.
Types, lint ciblé et build isolé réussis ; l’avertissement de taille de chunk
est conservé. Contrôles documentaires : quatre guides, 155 liens, aucune erreur
ni avertissement ; 150 sources exportées vérifiées.

Impact limité à l’interface et aux guides : les droits, la cadence, les
contrats, le backend, la base et le générateur restent inchangés. Les tests
utilisent une API synthétique ; aucun réglage TEST ni envoi réel n’est modifié.
La disponibilité des rappels demeure décidée par le serveur, y compris lorsque
la fonctionnalité est désactivée.

## Correctif — entrée Coffrets à gagner retirée (15 novembre 2026)

À la demande de simplification après l’ajout de Lots et remises, l’entrée
globale **Organiser → Coffrets à gagner** est retirée de Localeo Animation.
L’ancienne adresse `/coffrets`, avec ou sans barre finale, est remplacée par
`/lots-remises` dans l’historique du navigateur. Les écrans de préparation
d’une animation conservent la sélection des coffrets et les règles existantes.
Cette demande remplace la décision initiale de conserver les deux entrées.

Correction locale sur Animation `b29b64b` et projet `5fcf344` : navigation,
routage, documentation et recette existante. Aucune modification du backend,
des contrats, des données, du générateur ou de l’exploitation : aucun nouveau
comportement métier ni migration. Aucun déploiement effectué pour ce correctif.

Vérifications : `pnpm exec tsc --noEmit`, lint ciblé `src/app/App.tsx`, build
isolé `scripts/build-generation-tests.mjs` réussis ; avertissement de taille
de chunk conservé. `tests/browser/lots-remises.mjs navigation` donne **4/4**
à 320/390/1280 px et texte 200 %, avec absence du menu, redirection de l’ancien
lien, accès aux lots et retour de focus. Rapport et captures dans
`localeo-animation/tmp/gl-lots-ui-captures-tJeBpE/` ; les menus à 320 et 1280 px
ont aussi été inspectés visuellement. API synthétique, aucune mutation TEST.

## Réalisation — E73-EVO-GESTION-LOTS (15 novembre 2026)

[Spécification GL-01 à GL-18](gestion-lots-remises.md), issue de la demande du
14 novembre : gestion globale depuis Suivre l’activité, distribution/remise,
compteurs et rappels e-mail/WebPush, avec Coffrets. Trois lots de réalisation,
contrats producteurs/consommateurs et matrice de preuves prévus ; arbitrages
GL-ARB-01/02/03 confirmés le 15 novembre : coffrets gagnés uniquement, rappels
manuels individuels/groupés, après fin/archivage avec 48 heures minimum.
Implémentation des trois lots en cours de vérification sur les bases backend
`0c0c4028`, Animation `8afc492`, Live `6980e41` et projet `d96bda1`, avec leurs
modifications locales. Pro `bdc9a54` conserve son interface de consommation.

Le backend porte la classification des droits courants, les commandes et leurs
reçus, les rappels manuels et leurs transports. Animation présente le nouveau
guichet ; Live vérifie l’accès personnel avant d’ouvrir les lots, y compris
après archivage. Les deux flags de rappels sont désactivés par défaut.

La revue indépendante a relevé puis fait traiter la visibilité des rappels
après révocation, l’équité entre organisations, les gels de conservation et les
liens des gagnants dont l’inscription est anonymisée. La recette UX complète
les états de date, de filtre et de focus. Les migrations et la capacité des
rappels sont vérifiées ; la dernière qualification de la synthèse échoue au
budget de latence GL-16. Ce critère reste ouvert, sans assouplissement du seuil.
Aucun déploiement ni envoi réel effectué.
La clôture historique de l’epic et les preuves des autres évolutions restent conservées.

### Traçabilité de la réalisation Lots et remises

Les chemins de tests ci-dessous sont relatifs à leur dépôt applicatif. Les
passes se recouvrent : leurs nombres ne doivent pas être additionnés comme
une suite unique. PostgreSQL 18 et Python 3.14 sont utilisés sous Windows,
avec schémas et bases jetables sur boucle locale. Les tests fournisseur sont
simulés ; le navigateur utilise une API synthétique.

| Critères | Preuves et portée |
| --- | --- |
| GL-01 à 04 | Backend : `tests/domain/animation_locale/test_lots_remises.py`, `tests/application/services/test_lots_remises.py`, `tests/api/test_lots_remises_api.py`, `tests/security/test_lots_remises_postgres.py`. Trois natures, archives, états séparés, permissions, couverture inconnue, filtres et curseurs. Animation : `tests/browser/lots-remises.mjs`, entrée directe, filtre et pagination sans préchargement exhaustif. |
| GL-05/06 | Animation : même recette navigateur, remise/attestation/retrait exceptionnel depuis le guichet ; ancien parcours fin : `tests/browser/fin-animation.mjs`. Les commandes de fin et leurs droits restent propriétaires des décisions. |
| GL-07/12 | Backend : `tests/security/test_distribution_coffrets_postgres.py` et `tests/domain/animation_locale/test_tirage_gain_animation.py`, version courante, deux clés, même clé, rollback et course ancien client sans version/nouveau client. Les financements de la fixture de concurrence sont simulés ; le distributeur Coffret existant est vérifié séparément par `test_notification_gain_coffret_sms.py`. |
| GL-08 à 13 | Backend : `tests/domain/animation_locale/test_rappels_lots.py`, `tests/application/services/test_rappels_lots.py`, `tests/api/test_rappels_lots_api.py`, `tests/security/test_rappels_lots_postgres.py`. Sélection bornée, cadence, canaux, capture exacte, reprise paginée, refus, reçu, double worker, résultat incertain sans réémission et équité entre 31 organisations. |
| GL-14 | Backend : liens ciblés et anonymisation dans `test_rappels_lots_postgres.py`, exclusion après perte de preuve dans `tests/security/test_rappels_lots_live_postgres.py` ; Live : six scénarios `tests/visual/live-reward-reminder.spec.cjs` réussis, rapport `test-results/visual-runs/2026-11-15T09-41-45-504Z-4NUB8B`. Clic réel depuis notification, archive, refus étranger et récupération après 503. |
| GL-15 | Animation : recettes 320/390/1280 px et texte 200 %, clavier, réponse perdue, résultats partiels et protection de sélection. La revue UX a demandé la date de prochain rappel, le nom du commerce sélectionné et le retour de focus ; leur reprise est suivie séparément de la première passe de 84 cas. |
| GL-16 | `tests/performance/test_lots_remises_postgres_capacity.py`, `tests/security/test_rappels_lots_capacite_postgres.py`, `tests/security/test_rappels_lots_nominal_postgres.py` et `tests/security/test_rappels_lots_charge_mixte_postgres.py`. **Partiel : les compteurs dépassent le p95 de 500 ms après croissance étrangère**. Les autres lectures respectent leurs budgets dans la passe finale L1 ; capacité des rappels et saturation vérifiées séparément. Voir les mesures et rapports ci-dessous. |
| GL-17 | Migrations additives `v319_lectures_globales_lots.sql`, `v320_rappels_lots.sql` et `v321_historique_rappels_lots.sql`, registre de démonstration avec sept tables `replace`. La suite `run_demo_compatibility_tests.py` a vérifié les migrations jusqu’à v320, la lecture métier et le reçu après restauration, le transfert/dump et la reprise ; v321 est vérifiée séparément après son ajout. Aucun ancien rappel n’est recréé. |
| GL-18 | Tests d’accès L1/L3, lectures Live et `tests/security/test_rappels_lots_conservation_postgres.py` : copie e-mail, usage actif/incertain, gels hérités, concurrence du gel et de la purge. La non-régression QR/PIN et Coffrets demeure une preuve distincte du guichet organisateur. |

Impacts : le backend possède les règles et les transports, Animation consomme
les capacités et contrats E41, Live consomme le résolveur personnel E42. Pro ne
reçoit aucun nouvel écran ni contrat embarqué ; ses règles de consommation et
ses API restent utilisées. La supervision ERP réutilise e-mails, notifications
et batchs existants ; le renvoi générique d’un `RAPPEL_GAIN` est refusé afin de
conserver la cadence et les états de l’intention. Les sources documentaires et
OpenAPI sont modifiées ici ; la copie embarquée reste dans Animation.

Passes achevées sur cet arbre :

- Lectures globales : **38 réussites en 50,96 secondes**, dont 30 tests
  domaine/application/API et huit PostgreSQL,
  `tmp/gl-lecture-fonctionnels-produit-v2.xml`. Les passes antérieures de 37
  puis une réussite restent conservées dans `tmp/gl-lecture-final-fonctionnel.xml`
  et `tmp/gl-lecture-historique-rappel.xml`. L’événement
  « Rappel demandé » appartient au gain et au tenant autorisés, sans coordonnées
  ni contenu du transport.
- Backend obligatoire et ciblé : **782 réussites**, `tmp/gl-root-architecture-final.xml`
  (architecture, recensement domaine, couverture des use cases, erreurs API,
  présentation des notifications, versions de distribution et Coffrets).
- Intégration e-mails, distribution Coffret avec transports simulés, renvoi
  générique et registre : **44 réussites**, `tmp/gl-root-integration-2.xml`.
- PostgreSQL confidentialité/conservation, messages historiques, compteurs
  Live, adhésion et consommation QR/PIN : **61 réussites et un échec de fixture**
  dans `tmp/gl-root-postgres-final.xml`. La nouvelle fixture de concurrence sur
  deux animations omettait une coordination, puis utilisait une référence de
  lecture non valide pour les commandes. Après correction de ces données,
  **une réussite** dans `tmp/gl-root-conservation-ordre-reprise2.xml` ; les deux
  tentatives précédentes sont conservées. Le test confirme une purge et une
  confirmation groupée concurrentes, sans inversion des verrous, avec un gel
  conservé sur l’autre animation. Aucune assertion métier n’a été assouplie.
- Rappels : **32 réussites** domaine/application/API et accès externe dans
  `tmp/gl-rappels-unit-reprise-final.xml`. Les 17 premiers scénarios PostgreSQL
  ont réussi avant un défaut de fixture de gel ; la reprise ciblée donne
  **quatre réussites** pour anonymisation et retrait des droits, puis **deux**
  pour le service initial d’accès aux bons (`tmp/gl-rappels-anonymisation-droits-final.xml`
  et `tmp/gl-rappels-bons-initiaux-final.xml`). Ces passes sont distinctes.
- Capture d’audience sous verrou réel : **une réussite** dans
  `tmp/gl-rappels-capture-delai-final.xml`. Le délai SQL de trois secondes
  produit un 503 avec `Retry-After: 3`, annule toute capture partielle et permet
  de reprendre avec la même clé après libération du verrou.
- Démonstration : **10 réussites en 728,63 secondes**, `tmp/dq-gl1/results.xml`.
  Migrations jusqu’à v320, génération, lecture du guichet, reçu restauré et
  rejoué, dump/transfert, rollback de l’installation et deux reprises après
  interruption. Sept avertissements SQLAlchemy de réflexion `dialect_options`
  sont conservés dans le rapport ; ils n’ont pas empêché les vérifications.
- Migration finale : `py -3.14 tmp/gl-verifier-v321.py`, **réussie**, rapport
  `tmp/gl-v321-migration.json`. Depuis le builder migré en v320, seule v321 est
  appliquée ; un second passage n’applique rien. Le rejeu direct de son DDL
  conserve le même index GIN `jsonb_path_ops` et le journal de migration est
  cohérent. Cette preuve complète la suite de démonstration antérieure.
- Animation finale : **32/32** dans `tmp/gl-lots-ui-captures-jPRTST/report.json`,
  **8/8** compléments de dates dans `tmp/gl-lots-ui-captures-iDBmke/report.json`,
  **5/5** tests HTTP/OpenAPI. Types, lint ciblé et build PWA réussis.
  L’historique avec les valeurs réelles du backend passe ensuite aux **quatre
  formats**, `tmp/gl-lots-ui-captures-J4Uye1/report.json`, avec une capture
  à 320 px inspectée et un nouveau contrôle types/lint/build réussi.
  Les 84 cas initiaux et 38 cas de l’ancien parcours de fin sont conservés dans
  leurs rapports antérieurs, sans être présentés comme cette dernière passe.
- Contrats : E41 **1 154 chemins**, E42 **84 chemins**, produits hors ligne ;
  empreinte SHA-256 E41 canonique et embarquée Animation identique :
  `23b306ca8d1b43890f2122141d07f99783445cb4ee0c305fa0341bb9856828aa`.

Les trois bancs de rappels passent ensemble en **191,60 secondes**,
`tmp/gl-rappels-mesures-finales.xml` :

| Profil | Résultats locaux |
| --- | --- |
| 100 gains, 10 puis 1 000 appareils | Aperçu p95/p99 **128/416 ms** selon le volume ; confirmation **245/549 ms**. 51 requêtes au maximum pour aperçu et confirmation cumulés. Préparation en 1/11 pages, maximum 100 appareils par page ; mémoire supplémentaire maximum **57,52 Mio**. `tmp/gl-rappels-capacite.json`. |
| Nominal initial, 20 sessions sur la même organisation, deux workers, fournisseur à 50 ms | 160 lectures à **5/s**, p50/p95/p99 **36/46/57 ms**, six requêtes par lecture au maximum ; 12 commandes rejouées avec leur reçu. **Aucun refus ni doublon**, 500 transports acceptés en 32,79 s (**15,25/s**), quatre connexions occupées au maximum. File restante 600, âge 32,79 s ; mémoire supplémentaire 12,55 Mio. Rapport conservé dans `tmp/gl-rappels-nominal-avant-l1-final.json`. |
| Rafales 1/4/8/20 lecteurs, deux workers, pool volontairement limité à quatre connexions et 250 ms | Fournisseur lent, panne ambiguë puis reprise : refus 503 explicites dès la contention, sans croissance du pool. Saturation forcée : **503 en 252 ms**, reçu confirmé relisible après libération. 533 appels fournisseur, **zéro doublon**, 177 résultats incertains sans rejeu ; deux acceptations dont la persistance a perdu sa connexion sont conservées comme incertaines après expiration du bail. Aucun bail encore en cours après reprise. `tmp/gl-rappels-charge-mixte.json`. |

Le profil nominal mesure une concentration de 20 sessions sur une organisation,
supérieure aux 10 sur 20 prévues ; la rotation entre 31 organisations est prouvée
séparément par le test de l’ordonnanceur. La préparation des 1 000 appareils a
pris 8,33 s en pages reprenables, distincte de la confirmation interactive.
Le banc de rafales ne revendique pas une absence de 503 à saturation. Une
première tentative avait laissé un bail en cours après perte de connexion ; la
reprise vérifie son expiration et l’état incertain, sans transformer une
acceptation possible en échec réémissible. Les rapports antérieurs sont conservés.

Le nominal est rejoué après les dernières optimisations L1 : **une réussite
en 80,94 secondes**, `tmp/gl-root-nominal-final.xml`, sans modification du code
depuis les 38 contrôles fonctionnels L1. Sur 100 gains et 1 000 installations,
160 lectures à **5/s**, p50/p95/p99 **43/66/125 ms**, six requêtes maximum,
12 commandes rejouées et 12 reçus relus. **Aucun refus ni doublon** ; 450
transports acceptés en 33,40 s (**13,47/s**), quatre connexions occupées au
maximum, file restante 650 et mémoire supplémentaire **10,41 Mio**.
`tmp/gl-rappels-nominal.json` contient cette reprise. Elle vérifie la compatibilité
des lectures avec les workers ; elle ne remplace pas le profil L1 à 100 000 gains.

Les revues indépendantes métier et UX ne relèvent plus de P1/P2 sur les
corrections examinées. Cinq captures finales ont été relues, dont le texte à
200 %. Le lecteur d’écran humain, l’appareil physique, les fournisseurs réels,
la recette hébergée et la résistance à une perte électrique ne sont pas testés.

Machine de mesure : Intel Core i7-10510U, huit processeurs logiques,
15,84 Gio de RAM, Windows 11 Famille 10.0.26200, PostgreSQL 18 ; fiche
`tmp/gl-rappels-environnement-final.json`.
La mesure locale utilise un PostgreSQL jetable avec `fsync` et
`synchronous_commit` désactivés. Elle ne mesure donc pas le coût de durabilité
de l’hébergement cible. Le runner de démonstration utilise deux autres clusters
avec leur durabilité activée. Les séries de lecture sont préchauffées ; les
charges mixtes incluent leurs premières lectures sans purge des caches système.
Les mesures d’aperçu/confirmation retiennent dix observations après deux
premiers passages écartés ; leurs p95 et p99 coïncident avec le maximum observé.
Ces petites séries qualifient le jeu local, sans garantir les latences de queue
sur un hébergement réel.
Les rapports de chaque tentative sont conservés, y compris les dépassements
du budget de synthèse avant optimisation et les reprises de fixtures.

La reprise de qualification des lectures conserve son premier échec dans
`tmp/gl-lecture-capacite-reprise-20261115.json` : les pages de 25/100 lots
atteignaient 1 024/943 ms à 100 000 gains, et la synthèse 653 ms après ajout
de 100 000 gains externes d’une autre organisation. Le plan enrichissait les
coffrets avant de limiter les racines affichées. Les racines candidates sont
désormais matérialisées avant cet enrichissement ; la revue indépendante
confirme la conservation du périmètre autorisé, des filtres et des curseurs.
Le diagnostic de reprise donne 673/742 ms pour les pages bornées. Les essais
suivants ont retenu une pré-agrégation des faits par animation autorisée ; les
variantes sans amélioration mesurée ne sont pas intégrées, et aucun index
supplémentaire inutilisé n’est livré.

La dernière passe complète, sur le même produit que les 38 tests fonctionnels,
se termine par **deux échecs de performance en 266 secondes**, sans erreur de
fixture ni test ignoré : `tmp/gl-lecture-capacite-produit-final-v3.xml`.
Les assertions de totaux, du périmètre et de consommation passent ; les échecs
portent sur le p95 de la synthèse. Les rapports conservent tous les profils,
y compris ceux exécutés après le premier dépassement.

| Profil L1 final | p95 local observé |
| --- | --- |
| 10 000 gains | Pages 25/100 : **55/176 ms** ; filtre Coffrets **250 ms** ; synthèse **77 ms**. |
| 100 000 gains | Pages 25/100 : **400/306 ms** ; page profonde **82 ms** ; filtre **652 ms** ; détail **7 ms** ; recherche préfixe **99 ms** ; synthèse **379 ms**. |
| Ajout de 10 000 puis 100 000 gains externes étrangers | Page 100 : **277/386 ms** ; synthèse **568/614 ms**, au-delà de 500 ms. |
| Historique porté à 10 000 puis 100 000 événements | Page de gains **442/407 ms**, page d’historique **18/193 ms**. |
| Ajout de 10 001 puis 100 001 coffrets étrangers, avec 20 002 puis 200 002 prestations | Page 100 **389/398 ms** ; filtre **742/636 ms** ; synthèse **832/607 ms**, au-delà de 500 ms. Les 100 000 gains autorisés et leurs sous-compteurs restent exacts. |

Valeurs arrondies à la milliseconde supérieure. Douze observations par profil,
après chauffe : p95 et p99 correspondent ici au maximum de la série. Toutes
les lectures restent à une ou deux requêtes, avec moins de 2 Mio de mémoire
supplémentaire du processus et moins de 2 Mio de pic Python. Rapports :
`tmp/gl-lecture-capacite-produit-final-v3.json` et
`tmp/gl-lecture-capacite-coffrets-produit-final-v3.json` ; plans réels inclus.
Le relevé `tmp/gl-lecture-capacite-produit-final-v3-cpu.json` conserve la charge
concurrente de l’éditeur. Elle explique une partie de la variabilité, sans
annuler les échecs ni constituer une preuve de respect du budget.

**Reste à faire GL-16 :** obtenir une synthèse sous 500 ms p95 pour les deux
croissances étrangères, puis rejouer ces deux scénarios complets et le nominal
mixte sur le code retenu. La qualification de l’évolution demeure ouverte ;
les flags de rappels restent désactivés par défaut.

### Publication et migration TEST — 15 novembre 2026

À la demande explicite de commit, push et mise à jour de TEST, la base distante
identifiée par le profil `.env.test`, distincte de la production, est passée
de **v318 à v321**. Le lanceur canonique a appliqué exactement `v319`, `v320`
et `v321`, après sauvegarde complète au format PostgreSQL custom, ACL conservées.
L’archive de **79 333 276 octets** a été relue intégralement par `pg_restore`
sans restauration sur une base ; son empreinte et les reçus restent privés dans
`localeo-backend/demonstrations/prive/operations/gl-v319-v321-test-20261115T133329Z-2d1b99b0/`.

Vérification après migration : aucun script en attente, trois checksums conformes,
**22 index valides**, sept tables nouvelles présentes et vides ; la readiness
du code courant, évaluée en lecture seule sur TEST, est valide. Un premier
contrôle opérateur cherchait un nom d’index de 64 caractères ; il a été corrigé
pour le nom physique limité à 63 octets par PostgreSQL, avec vérification de la
colonne `derniere_preparation_at`. Aucun SQL déjà appliqué n’a été réécrit.

Les migrations n’activent aucun rappel. Les paramètres d’environnement n’ont
pas été modifiés et aucune communication réelle n’a été demandée. La réserve
GL-16 reste ouverte. La santé HTTP observée avant publication renvoie 200 et
la version backend `1.0.0+0c0c402` ; elle ne prouve pas le déploiement du nouveau
code. La publication Git et la disponibilité des interfaces restent distinctes
de la migration de schéma vérifiée ici.

## Correctif — accès au module Chasse au trésor (13 novembre 2026)

**Diagnostic confirmé sur TEST ; correction et vérifications locales réalisées.**
Pour l'organisation Association Test Thibaut, commune de Bouliac, le profil
signalé accède au formulaire de préparation d'une chasse. La lecture seule
des souscriptions confirme un forfait Premium actif du 1er novembre 2026 au
31 octobre 2027, une période E73 validée et aucun droit `CHASSE_TRESOR`.
Aucun droit, abonnement ou brouillon TEST n'a été modifié pour le diagnostic.
Le point public `/sante` de l'API TEST retourne `1.0.0+4deb044`, correspondant
à la base backend examinée.

Cause locale : la création classique et la génération ne contrôlaient que
`CREER_ANIMATION`, tandis que le clonage vérifiait déjà le droit du module.
Le catalogue de modèles projetait la disponibilité technique sans les droits
commerciaux de la commune. Le propriétaire de la décision demeure
`DroitModule.verifier_ouverture`, orchestré par `ServiceDroitsModules` ; aucune
règle commerciale n'est ajoutée au navigateur.

Bases locales : backend `4deb0447`, Animation `9e1234ac`, projet `f1c83e46`,
complétées par les commits du correctif backend `40d3cfd0` et de la recette
Animation `266c1b3`. Le présent bilan accompagne leur publication ; le
déploiement n'est pas vérifié dans cette opération de commit/push.

La création directe, la génération/régénération et la réutilisation vérifient
le droit avant leurs effets. La revue indépendante a aussi identifié puis
vérifié la fermeture du contournement par conversion d'un brouillon standard
en Chasse. L'édition conservant le même type et la lecture des reçus confirmés
après retrait du seul module sont conservées. Aucun P1/P2 restant dans le diff
examiné ; la revue n'a pas exécuté de tests ni consulté TEST.

| Preuve backend | Résultat et portée |
| --- | --- |
| Reproduction avant correction | Un échec attendu : la création ne levait pas `MODULE_NON_ACQUIS`. |
| Application et HTTP | 25 nouveaux cas distincts. Passe ciblée initiale : 43 réussites incluant 20 tests existants ; après stabilisation de l'horloge, 23 réussites puis quatre tests HTTP réussis, dont deux ajoutés pour génération/régénération refusées avec `403 / MODULE_NON_ACQUIS`. Les passes se recouvrent. Rapports : `tmp/correctif-chasse-worker/resultats.xml` et `http.xml`. |
| Architecture obligatoire | 718 réussites, aucune erreur ni test ignoré ; `tmp/correctif-chasse-architecture.xml`. |
| PostgreSQL génération et modules | 44 réussites : refus sans brouillon, opération ni réservation, reçus conservés, workflow et droits persistants. Le port de décision commerciale est explicite dans la fixture de workflow ; les règles réelles `DroitModule` sont couvertes séparément. `tmp/correctif-chasse-postgres.xml`. |
| PostgreSQL projection de réemploi | Première passe : 14 erreurs de préparation, car `pg_trgm` préinstallé dans `public` n'était pas visible du schéma isolé. Extension locale sans index dépendant retirée pour laisser chaque fixture l'installer dans son schéma ; aucune assertion ni migration applicative modifiée. Reprise ciblée : **14 réussites**, aucune erreur ni test ignoré ; `tmp/correctif-chasse-projection-reprise.xml`. |
| Générateur | Deux réussites : préparation accompagnée visible/reprenable et relations complètes avec restauration du jeu, sur base locale jetable migrée ; `tmp/correctif-chasse-demo.xml`. Deux avertissements SQLAlchemy de réflexion `dialect_options` conservés. La suite complète de transfert/dump n'a pas été rejouée. |

Les 25 nouveaux cas couvrent les quatre origines avec quota de publication
nul, les droits expirés/futurs/retirés/suspendus, l'exception historique
prouvée, l'horloge UTC avec fuseau, les lectures groupées, les refus avant
effets et le changement effectif de type. Les conditions anciennes non
reconstituées restent signalées par `CONDITIONS_ACQUISES_A_CONTROLER` ; aucun
droit n'est inféré ni accordé par la correction.

La recette navigateur `tests/browser/leo-assistant.mjs` a réussi sur l'API
synthétique, réseau externe bloqué, à 390 et 1280 px : dix cas supplémentaires
vérifient le catalogue sans module, le choix désactivé, le lien direct, le
retrait du droit entre catalogue et formulaire puis son rétablissement.
Les parcours nominaux Chasse, Passeport et Tombola restent contrôlés. Le
frontend applicatif respectait déjà `disponible` et `raison_indisponibilite` ;
seul le test évolue. Les quatre captures catalogue/lien direct ont été
inspectées. Build isolé et vérification syntaxique réussis ; avertissement de
bundle supérieur à 500 ko conservé. Rapport Animation :
`tmp/leo-module-access.log`. Deux premiers essais du banc ont échoué sur des
attentes anciennes, actualisées : confirmation de sortie après saisie et
titre « Informations publiques ». Ils restent conservés dans
`tmp/leo-module-access-attempt1.log` et `attempt2.log`.

Impacts : backend producteur corrigé ; contrat JSON existant conservé
(`disponible`, `raison_indisponibilite`, erreurs de module), donc aucun nouvel
export OpenAPI ni contrat embarqué. Animation ne change que sa recette ; ERP
et autres frontends sans adaptation, car ils n'implémentent pas cette décision.
Le générateur transmet l'ouverture et le calendrier du service qu'il compose,
en conservant son octroi commercial explicite. Aucune migration SQL ou
réparation de données requise ; aucun compte TEST modifié. Après livraison du
backend, vérifier dans la commune signalée que Chasse est indisponible avec
son motif, puis contrôler le nominal avec un droit actif sur une organisation
de recette prévue à cet effet. Cette recette distante après déploiement reste
non exécutée.

Contrôles documentaires : `check_guidance.py` vérifie 99 guides et 1 366 liens,
sans erreur ni avertissement ; `sync_documentation.py --check-sources` vérifie
150 documents. `git diff --check` réussit dans les trois dépôts modifiés.

## Évolution — E73-EVO-CLONAGE (13 novembre 2026)

**Implémentation réalisée ; vérifications fonctionnelles locales réussies, CL-11 partiel.**
[Parcours, CL-01 à CL-12, contrats et lots](clonage-animation.md).
Lecture des sources backend `95babb7`, Animation `a00bb2a`, projet `492f164` :
le mécanisme Nouvelle édition et son formulaire sont déjà implémentés, mais
l’accès de cette révision initiale se trouvait uniquement dans le Bilan.
Les nouveaux points d’entrée, la projection `reemploi`, les garanties de fidélité
et les refus de provenance sont désormais implémentés sur ces bases avec leurs
modifications locales. Les trois dépôts concernés sont backend, Animation et projet.

Deux explorations indépendantes en lecture ont vérifié le producteur et le
consommateur : droits/quotas, configuration effective, média/provenance,
reçu, parcours, archives, changement de commune et tests existants. Les
écarts de fidélité du scénario personnalisé et de suppression d’une source
référencée sont intégrés dans CL-04/05/06 et le lot L1.

La revue indépendante du contrat a fait préciser `items[].reemploi` et
`animation.reemploi`, ainsi que le rapprochement par code d’erreur : seul
`COMMANDE_NON_ENREGISTREE` autorise un rejeu explicite ; une source inaccessible
ou un reçu minimisé ne prouve pas l’absence de clone. L’écart du hook partagé
est corrigé dans CL-07. Les limites
réelles d’import et de médias sont distinguées des contrôles supplémentaires
à appliquer aux sources historiques au clonage.

L’utilisateur a confirmé le 13 novembre 2026 l’accès direct au clonage existant
avec textes, visuels et scénario ; le préremplissage commerçants/dotation est
exclu de cette évolution. Les décisions acquises de CA-59 restent la base. La matrice
de la spécification décrit les preuves attendues et les impacts de livraison.
La revue indépendante du diff a identifié un cas P2 dans le hook commun : un
callback rejetant un reçu confirmé supprimait l’intention avant de revenir à
l’état incertain. La correction conserve la même intention vérifiable ; deux
scénarios complémentaires et la reproduction indépendante confirment un seul
POST, deux lectures possibles et l’ouverture de l’Assistant après réponse valide.
Aucun autre constat bloquant n’est resté ouvert dans cette revue en lecture.

| Critères | Preuves sur l’arbre modifié |
| --- | --- |
| CL-01/03/09/10 | `localeo-animation/tests/browser/animation-cloning.mjs` : 29 scénarios réussis, liste/archives/fiche/Bilan en panne, trois dotations, dates Paris été/hiver, garde, historique, ancien tenant et erreurs ; 320/390/1280 px et texte 200 %. Captures normales 320/1280 et agrandies inspectées. |
| CL-02/11 | `test_reemploi_projection_postgres.py` : huit statuts, révocations, catalogue/module, réversibilité et même nombre de requêtes pour 25/100 lignes. Après optimisation des lectures, passe finale de **30 tests PostgreSQL** (14 projection et 16 modules) et **12 tests isolés** réussie ; les 27 tests isolés/API précédents constituent une passe distincte. |
| CL-04/05/06 | `test_reemploi_preparation.py`, `test_bornes_reemploi.py`, `test_clonage_animation_postgres.py` et valorisation existante : fidélité, refus des variantes, rollback, médias 200/201, purge, provenance et métadonnées sans binaire. 38 tests domaine/application ; 3 bornes rejouées après ajustement ; 27 PostgreSQL puis 2 nouveaux scénarios de conservation réussis. |
| CL-07 | `test_clonage_reconciliation.py` : 404 absent distinct du 404 source, 403, 409 expiré et 202 ; navigateur : codes du reçu, réponse perdue et cible inaccessible, puis 2 scénarios complémentaires du callback rejeté. Aucun rejeu automatique. |
| CL-08/11/12 | Fonctionnement, contrats et générateur vérifiés localement ; performance **partiellement vérifiée** : deux budgets concurrents dépassés dans la passe finale détaillée ci-dessous. |

La passe `scripts/validation/test_isolated.py tests/architecture
tests/domain/test_domain_dedicated_classes.py
tests/application/use_cases/test_use_case_business_test_coverage.py
tests/api/test_valorisation_animation.py tests/api/test_clonage_reconciliation.py
-q` a réussi sur la version finale : **720 tests**, rapport
`localeo-backend/tmp/clonage-architecture-http-final.xml`.
Les tests PostgreSQL utilisent PostgreSQL 18.3 et des bases locales jetables ;
les navigateurs utilisent une API synthétique. Les suites et rapports séparés
ne sont pas présentés comme un passage unique.

Sur le frontend final, `pnpm check` réussit : types, lint, **326 tests**, build
et service worker. Les parcours partagés Support (**8 scénarios, 104 assertions**)
et Éditions (**4 scénarios, 62 assertions**) ont été rejoués après la correction
du callback. Rapports : `tmp/clonage-pnpm-check-final-p2.log`,
`tmp/clonage-support-final-p2.log`, `tmp/clonage-edition-final-p2.log`,
`tmp/clonage-browser-report-Eso7uu/report.json` et
`tmp/clonage-browser-report-wHUuCQ/report.json` dans Animation. Le build signale
le bundle principal de 512 ko au-dessus du seuil indicatif de 500 ko ; aucun
seuil ni assertion n’a été modifié pour obtenir ces résultats.

La revue indépendante a également confirmé l’équivalence des optimisations :
faits d’accès groupés sans consulter les consommations, abonnement courant du
même appel, absence de cache entre requêtes, mêmes politiques de suspension,
expiration et réversibilité. Le contrôle complet remplace le double contrôle du
type. Le chemin SQL rapide accepte une taille brute déjà sous la borne et garde
le calcul compact exact au-delà ; une configuration effective différente est
toujours contrôlée de nouveau. **6 tests application et 4 tests PostgreSQL**
ciblés réussissent sur ces derniers changements (espaces éditoriaux, refus avant
hydratation, taille compacte, révocation et surcharge effective).

### Mesures de capacité locales

`test_clonage_animation_performance.py` mesure le service réel et PostgreSQL
18.3 sous Windows/Python 3.14. Les volumes sont synthétiques, sur base jetable ;
les appels HTTP, fournisseurs et transports réels sont exclus. Percentiles
inclusifs sur 20 mesures isolées et 30 commandes ou lectures concurrentes dans
10 threads, avec un même contexte autorisé et une même source pour la création.
Ce profil ne représente pas dix identités ni une charge de publication mixte.

| Mesure finale | Résultat | Conclusion locale |
| --- | --- | --- |
| Liste N=1 000 puis 10N=10 000, pages 25/100 | **18 requêtes** dans les quatre cas ; p95 **52 à 88 ms** | Coût SQL groupé et budget isolé de 700 ms respectés |
| Liste, 10 lectures concurrentes | p95 **981 ms**, p99 **1 042 ms** | Budget p95 de 700 ms **dépassé** |
| Préparation d’une source de 500 000 octets de texte | p95 **152 ms**, p99 **363 ms** ; pic Python **1 780 117 octets** | Budget p95 de 900 ms respecté |
| Création, 10 commandes concurrentes sur la même source | p95 **1 742 ms**, p99 **1 893 ms** | Budget p95 de 1 500 ms **dépassé** |
| Lecture du reçu | p95 **26 ms**, p99 **54 ms** | Budget p95 de 500 ms respecté |
| Graphe dense, 160 positions et 12 720 références | p95 **24 ms**, pic Python **356 572 octets** | Fidélité et remappage vérifiés |
| Mémoire de liste, page de 100 à N puis 10N | pics Python **522 231 / 512 049 octets** | Pas de croissance observée avec le volume global |

La passe finale est donc **1 test réussi et 2 tests en échec sur les seuils de
temps**, pas une validation globale de capacité. Les assertions fonctionnelles
qui précèdent ces seuils réussissent : 30 cibles distinctes pour 30 intentions,
une cible pour deux commandes concurrentes de même clé, conflit d’intention
refusé, aucun compte ni débit de quota créé, texte conservé et commerçants vides.
Rapports backend : `tmp/clonage-performance-final.xml`,
`tmp/clonage-performance-listes-final.json`,
`tmp/clonage-performance-commandes-final.json` et
`tmp/clonage-performance-graphe-dense.json` ; plans SQL conservés avec les listes.

Les tentatives antérieures sont conservées : 22 requêtes et 1 686 ms sur les
listes avant optimisation ; 20 requêtes et 702 ms après la première optimisation.
Une passe isolée de création après optimisation atteignait 1 426 ms, mais la
mesure finale à 1 742 ms prime. Deux erreurs de montage du nouveau banc ont
également été corrigées (format de référence et coordination source manquante).
Aucun seuil, invariant ou garde n’a été assoupli.

À 10N/page 100, le plan de la requête principale indique 5,46 ms de planification
et 3,73 ms d’exécution. Ces mesures n’isolent pas le coût des 17 autres requêtes,
du pool, de la construction SQL ni du mapping Python. La variation entre passes
ne permet pas d’attribuer la cause à l’hôte ou au GIL ; aucune telle cause n’est
considérée comme démontrée.

**CL-11 reste partiel et la capacité à dix appels concurrents n’est pas acceptée
pour activation.** Compléter la qualification sur un environnement représentatif
avec mesures CPU/IO/pool/verrous, cache froid, identités distinctes et publication
mixte, puis corriger les coûts observés et rejouer les mêmes budgets. Les tests
de médias 200/201 et de refus hors enveloppe sont des preuves fonctionnelles,
pas une mesure de toutes les combinaisons maximales de contenu.

### Générateur et contrôles documentaires

Le générateur utilise désormais le même contrôle complet de réemploi que l’API,
sans envoi réel. La première recette complète a donné **9 réussites et 1 échec** :
le garde d’empreinte a détecté l’édition de `animation_locale_api.py` par nos
travaux parallèles pendant le test. Le garde n’a pas été modifié. Après gel du
code, reprise ciblée du clonage/satisfaction/Support et des relations complètes :
**2 tests réussis**, aucun ignoré, en 159,10 s. Le scénario des relations vérifie
également la restauration et l’intégrité des sources applicatives.
Rapports : `tmp/clonage-demo-attempt1.xml` et
`tmp/clonage-demo-reprise-final.xml`. La reprise ciblée ne constitue pas une
nouvelle passe complète des dix tests ; les deux avertissements de réflexion
SQLAlchemy `dialect_options` restent visibles.

Contrôles du projet : `check_guidance.py` vérifie **97 guides et 1 238 liens**, sans
erreur ni avertissement ; `sync_documentation.py --check-sources` vérifie **150
documents**. Les modifications préexistantes sont conservées.

Contrats : E41/E42 régénérés hors ligne, contrat embarqué Animation synchronisé.
Les quatre schémas de réemploi/résumé/détail sont identiques entre ces sources ;
les **81 routes de la vue Live E42 restent identiques** à la base Git. La génération
E42 actualise également des schémas déjà présents dans le backend de base.
Marketplace/Live et Commerçant n’ont aucun changement de code ou de contrat public.

Livraison : backend compatible avant portail Animation ; aucun nouveau paramètre
ni migration, aucun backfill, achat ou notification à déclencher. Les tables,
unicités, reçus et FK de provenance existants sont conservés. En cas de retour
arrière, retirer d’abord les nouveaux points d’entrée du portail ; ne pas effacer
les brouillons ni leurs provenances. Diagnostic par IDs source/cible/opération
et codes `SOURCE_NON_REUTILISABLE`, `SCENARIO_NON_REUTILISABLE`,
`MEDIA_INDISPONIBLE`, `ANIMATION_SOURCE_EDITION` ou du reçu, sans corps privé.

Les travaux E73-EVO-CLOTURE-AUTO préexistants et la clôture historique E73 sont
préservés hors de ces commits. Commit et push demandés par l’utilisateur le
13 novembre 2026 ; commits applicatifs : Backend `d4ca278`, Animation `7104f9b`.
Le versionnement ne lève pas la réserve CL-11. Aucun déploiement ni accès à une
base partagée effectué pour cette évolution.

## Évolution — E73-EVO-ANIMATION-PRODUCTIVITE (12 novembre 2026)

**Sept lots implémentés ; AP-22 partiellement vérifié.**
[Spécification et matrice AP-01 à AP-22](ux-productivite-organisateur.md).
Bases : Animation `89579eb`, Backend `fab8850`, Projet `1476885`.
Les modifications documentaires E73-EVO-CLOTURE-AUTO préexistantes sont conservées
hors des commits de cette évolution. La clôture historique E73 ne change pas.

La prochaine action provient d’une politique déclarative du domaine, compilée
en SQL avant pagination. L’accueil distingue tâches et suivi ; listes/archives
sont bornées. Les retours restaurent filtres, page et focus ; les saisies et
commandes incertaines sont protégées. Création, invitations, corrections,
recherche publique, gains/dossiers de fin et comparaison sont adaptés.

### Preuves locales

Les rapports ci-dessous sont des sorties locales `tmp/`, non versionnées ; les
scripts et tests reproductibles sont dans les dépôts applicatifs. Ces passes se
recouvrent : leurs nombres ne constituent pas un total unique de tests distincts.

| Contrôle | Résultat / rapport |
| --- | --- |
| Backend — domaine, orchestration, API, architecture et recensements obligatoires | **790 réussites**, aucun skip ; `productivite-backend-final-isole.xml` |
| Backend — PostgreSQL réel jetable, pagination/recherche, décisions/fin, concurrence et droits | **18 réussites**, aucun skip ; `productivite-backend-final-sql.xml` |
| Backend — transport HTTP, droits, période et corrections de revue | **24 réussites**, aucun skip ; `productivite-backend-revue-http.xml` |
| Backend — dernières corrections et microbanc N/10N | **3 réussites**, aucun skip, 44,94 s ; `productivite-backend-revue-final-03.xml`. Nouvelle base locale jetable hors dossier synchronisé, PostgreSQL18.3, port55450 ; la tentative précédente a échoué car l’ancien cluster était arrêté. |
| Animation — suite Node complète | **321 réussites**, aucun skip ; `productivity-node-final-02.xml`. Le passage précédent avait une erreur de processus de module, puis son ciblé et cette suite complète ont réussi. |
| Animation — garde dynamique de commande, réconciliation, communication et pagination après revue | **18 réussites**, `productivity-node-review-final-02.log` ; protection avant rerendu et sortie immédiate après confirmation du reçu |
| Animation — opérations quotidiennes, composants réels/API synthétique | **20 scénarios réussis**, dix à 320 et dix à 1280 px ; `productivity-operations-report-jvJA0r/results.json`. Recherche, invitations, correction focalisée, gain rang 63, reçu perdu, filtre fin, curseur invalide 409 distinct du conflit de mutation, comparaison |
| Animation — application complète/API synthétique | **10 scénarios réussis**, cinq à 320 et cinq à 1280 px ; `productivity-workspace-report-hbp1GA/results.json`. Contexte/abonnement, file et suivi, liste/retour/curseur, suppression explicite, création/modèle/dates/saisie, reprise catalogue |
| Animation — primitives et parcours Léo | **11 groupes réussis** dans `productivity-primitives.mjs`, plus Léo à 1280/390 dans `productivity-primitives-generation.mjs` avant le dernier bridge de commandes. Clavier, focus, historique natif, LRU 20 vues/20 pages, texte 200 %, contraste texte≥4,5 et focus≥3 ; bridge couvert ensuite par le vrai gain incertain et le test Node |
| TypeScript / lint / build | `tsc --noEmit` et `eslint src vite.config.ts` réussis. Builds Vite des opérations et de l’application complète réussis ; avertissement de chunk principal supérieur à 500 kB conservé. PowerShell classe la sortie stderr de cet avertissement en NativeCommandError, sans échec des assertions navigateur. |

La revue indépendante a fait corriger la négociation du moteur tombola publique,
le filtre de statut invalide, les alertes de dashboard (50 non lues), le tirage
initial bloqué à reprendre, la priorité des bornes explicites et les erreurs de
curseur. Les commandes hors préparation Chasse utilisent désormais la garde
globale ; un reçu perdu reste vérifiable avec la même clé, sans deuxième POST.
Le getter de l’intention protège aussi l’intervalle avant rerendu React et
autorise le callback de succès dès la confirmation effective.

Dette préexistante étayée : `test_direct_vision360_masque_identite_absente`
attend des nom/prénom absents alors que la projection produit une identité
masquée. L’échec a été reproduit sur la base Backend `fab8850` dans un worktree
séparé (`productivite-backend-baseline.xml`). L’assertion n’est ni affaiblie ni
ignorée pour rendre cette livraison verte.

### Contrats, migration et exploitation

Export officiel hors ligne `generate_epic41_openapi.py` : **1116 chemins**.
Le JSON canonique Projet et celui embarqué par Animation sont identiques,
SHA-256 `babeb5968ef74d68ee50cac4c8f3ecb694832a66fb21dc61637c567c6698bb5f`.
Nouvelles lectures animations/dossiers, recherche publique, références gain/fin
et mode dashboard borné ; négociation `moteurs_supportes` documentée. Les mutations
et lecteurs historiques sont conservés pour leurs consommateurs.

**TEST : v313 appliquée**, version après migration 313, quatre index contrôlés
le 12 novembre 2026 à 11:41 UTC. Sauvegarde complète préalable de 73 411 375 octets :
`backend/tmp/productivite-test-avant-v313-20261112T114011Z.dump` ; rapport local
`backend/tmp/productivite-migration-test-result.json`. Extension `pg_trgm` et
index seulement, aucun changement de statut ni notification métier.
Déployer le Backend compatible avant Animation. Un retour au frontend précédent
peut conserver les index. Aucun nouveau flag, secret, batch ou réglage fournisseur.
Les guides de parcours sont mis à jour ; démonstration sans nouveau schéma,
jeux volumineux et rôles ajoutés aux fixtures isolées. Aucun envoi réel utilisé
pour les tests, aucune génération de données sur TEST.

### AP-22 et recette restante

Référence avant changement : audit qualitatif et code aux SHA ci-dessus, sans
chronométrage utilisateur initial. Application complète en Chromium local,
API simulée, Windows/Node 24.14, Intel i7-10510U, environ 17 Go RAM : première page
utilisable **729 ms à 320 px /571 ms à 1280 px**, retours restaurés **2/2**.
Deux mesures ne constituent pas un p95 ; aucun gain de productivité humain
chiffré n’est revendiqué.

Le microbanc adaptateur PostgreSQL N=1 000/10 000 n’inclut pas HTTP/authentification.
Le premier passage (`productivite-backend-performance-attempt1.json/.xml`) a
dépassé le budget de 1 s sur la file 10N et de 2 s lors d’une lecture initiale.
Il est conservé comme échec ; les seuils ne sont pas relevés. Le budget service
SQL testé ne comprend pas toute la chaîne session HTTP. Les mesures complètes
p95/p99 API, cache froid, charge mixte métier, mémoire navigateur à 10N et test
utilisateur médiane/p90 restent **non validés**. AP-22 reste ouvert sur ces preuves.

Recette après livraison : relever le SHA réellement servi sur TEST, vérifier
les mêmes recommandations sur accueil/liste/fiche, les retours filtrés, une
saisie protégée, la recherche publique et le dossier de fin. Utiliser des
données synthétiques pour les commandes. Téléphone physique, lecteur d’écran
et test de cinq organisateurs (retrouver puis traiter un dossier et reprendre
la liste, sans aide) restent à conduire ; mesurer réussite, temps et reprises.
Le push ne constitue pas à lui seul une vérification du déploiement Render.

Dernière passe du microbanc après corrections, sur PostgreSQL18.3 local hors
dossier synchronisé : maxima des cinq lectures de liste entre **43 et139 ms**,
file à traiter entre **55 et334 ms**, deux requêtes de page, 26/101 racines
maximum selon la taille25/100. Dix lectures avec mises à jour techniques
synthétiques : maximum **301 ms**, zéro erreur. Quatre plans EXPLAIN conservés
dans `productivite-backend-performance.json`. Les seuils du microbanc passent.
La mémoire Python tracée culmine à2,96 Mo pour N puis5,19 Mo pour10N ; la
profondeur effectivement parcourue diffère (10 puis20 pages), et cette mesure
n’est pas celle du navigateur à page identique. Les réserves AP-22 ci-dessus
restent donc ouvertes.

Contrôles documentaires finaux : **97 guides /1234 liens**, **15 documents
modifiés /591 liens**, zéro erreur ni avertissement ; **150 sources exportées**
vérifiées. Diff sans erreur d’espacement. Commits applicatifs de cette livraison :
Backend `9b2b41a`, Animation `24ff5fe`.

## Évolution — E73-EVO-CLOTURE-AUTO (12 novembre 2026)

**Mise à jour du 18 novembre :** volet de clôture automatique retiré des travaux futurs selon E73-WA-DEC-03 ; report/rapport indépendants à recadrer. Les mentions de réalisation à faire ci-dessous décrivent le plan antérieur, conservé pour traçabilité.



**Spécification seule**, [CAF-01 à CAF-12](fin-animation-archives.md#évolution-du-12-novembre-2026--clôture-automatique-et-report-de-fin).
Choix confirmés : option active pour les nouvelles animations, report avant
clôture sans réouverture, rapport aux responsables actifs. Base de lecture :
Backend `25224e0`, Animation `89579eb`, Marketplace `f77f4a2`, Projet `f8923a7`
puis modifications documentaires locales. Les quatre fichiers E71 déjà modifiés
pour l’application TEST de v311/v312 sont préservés et distincts de cette évolution.

Deux explorations en lecture seule ont établi les chemins de clôture/report et
les producteurs/consommateurs des notifications. Le batch de démarrage actuel
ne clôture pas ; le helper de clôture échue n’a aucun appelant et ne protège pas
une prolongation concurrente. Aucun rapport e-mail automatique n’existe.
Les preuves futures couvrent gel atomique, courses, reprise, destinataires,
préférences, contrats UI, volumes N/10N et démonstration isolée.

Revue indépendante `localeo-contract-reviewer` : réserves intégrées puis levées.
La capture d’audience et la photographie sont atomiques avec l’événement ; les
budgets distinguent fraîcheur et rattrapage ; le CAS de l’option est celui de
l’Animation, avec nullabilité de définition réservée au nouveau contrat ; la
garde de transport e-mail et l’interdiction du renvoi générique sont explicites ;
la lecture expose le rapport figé borné. **Aucune réserve contractuelle restante**
dans le périmètre relu ; la conception est prête pour les trois lots décrits.

Contrôles documentaires exécutés avec Python 3.14 :

- `scripts/check_guidance.py` : 97 guides, 1 222 liens locaux, zéro erreur et avertissement.
- `scripts/check_guidance.py --changed --all-markdown` : 14 documents modifiés (y compris les quatre E71 préexistants), 546 liens locaux, zéro erreur et avertissement.
- `scripts/sync_documentation.py --check-sources` : 149 sources vérifiées.
- `git diff --check` : aucune erreur de whitespace ; les avis Git CRLF/LF ne modifient pas les fichiers utilisateur.

Ces vérifications contrôlent les documents, pas le fonctionnement futur.
Les tests métier/API/PostgreSQL/UI ne sont pas exécutés, aucun parcours distant
ni envoi réel n’est revendiqué. Aucune
migration, modification applicative, génération de démonstration, commit, push
ou activation de batch au titre de cette demande. Le statut historique de E73
et les preuves FA restent inchangés.

## Évolution — E73-EVO-GAINS-SMS (11 novembre 2026)

Les [critères GS-01 à GS-06](dotation-lots.md#évolution-du-11-novembre-2026--notifications-de-gains-par-sms)
sont spécifiés et implémentés localement. Bases : Backend `d90a0af`, Projet
`1c69016`, puis modifications locales ; les travaux antérieurs sur les
inscriptions homogènes, le carnet et son diagnostic sont conservés.

| Critère / contrôle | Résultat et preuve Backend |
| --- | --- |
| GS-01 — canal transactionnel | Politique pure `destinataire_sms_gain`, absence/blanc/présence ; tests domaine et appels sans outbox lorsque le téléphone manque |
| GS-02 — trois natures et renvois | Préparateurs externe, bon numérique et distribution coffret exécutés ; même lien e-mail/SMS, sources identiques, numéro présent/absent et notification Live conservée ; tous types de bon, dont remplacement et rotation du QR |
| GS-03 — reprises et atomicité | Identifiant SMS stable par e-mail ; rejet d’une collision de source ; relance coffret par l’adaptateur API et le vrai service, même clé → même opération et un couple de messages, nouvelle clé → nouveau couple ; PostgreSQL : échec injecté après `flush` SMS, zéro e-mail/zéro SMS acquis puis reprise unique |
| GS-04 — conservation | Archives disponibles, absentes et sans téléphone testées ; aucun repli vers le téléphone technique ; lecture réelle de l’archive PostgreSQL pour lots externes et numériques, pseudonyme opérationnel conservé ; identité coffret testée via le préparateur réel |
| GS-05 — transport | Batch SMS avec fournisseur simulé : échec temporaire puis reprise du même message ; e-mail non modifié ; adaptateur Brevo et régressions Exploitation vérifiés ; premier succès e-mail immuable après renvoi numérique sous PostgreSQL |
| Suite isolée courante | **147 réussites**, aucun skip, `tmp/gains-sms-unit-final-02.xml` ; fichiers `test_notification_gain_sms.py` domaine/application, `test_notification_gain_coffret_sms.py`, `test_email_lot_externe.py`, `test_envoi_gain_non_gagnant.py`, `test_tirage_tous_lots_animation.py`, `test_service_envoi_sms.py`, `test_exploitation_use_cases.py`, `test_gel_gestion_animation.py` |
| GS-03/04 — nouveaux cas PostgreSQL | **4 réussites**, aucun skip, `tmp/gains-sms-pg/sms-final.xml`, `tests/security/test_notification_gain_sms_postgres.py` ; deux natures × rollback après insertion, puis deux natures × identité archivée |
| GS-03/05 — renvoi numérique | **1 réussite**, `tmp/gains-sms-pg/renvoi-final.xml` ; deux e-mails et deux SMS distincts du même bon, sans changer le premier succès initial |
| Régressions PostgreSQL | Passage large `tmp/gains-sms-pg/second.xml` : **58 réussites et 2 échecs** dus à une fixture archive invalide (`nom/prénom=NULL` pour une identité COMPLETE) ; fixture alignée sur le pseudonyme réel de conservation, ses deux cas ensuite réussis dans le passage des 4 nouveaux tests. Deux tests de performance préexistants exclus de ce passage fonctionnel. Ces exécutions se recouvrent et ne constituent pas un passage unique entièrement vert |
| Architecture et recensements | **698 réussites**, `tmp/gains-sms-architecture-final.xml`, groupe obligatoire du guide backend |
| GS-06 — démonstration | **15 réussites**, `tmp/gains-sms-demo-unit.xml`, tests des animations, tombola publique locale et fin d’animation ; registre `sms_sortants=replace` et refus des historiques de livraison conservés, aucune adaptation du générateur nécessaire pour ce changement |

Les premiers contrôles ont également révélé un double de tenant renvoyant
`None` avant la garde de fin d’animation : corrigé pour représenter une animation
clôturée, assertions de refus des non-gagnants conservées. Les doubles de
distribution Coffrets ont été complétés avec la session UoW et le nom réel
`operation_id` de la réponse. La revue indépendante a relevé la clé HTTP de
relance inutilisée ; elle est maintenant consommée par une opération stable
sous verrou. Relecture sans autre défaut produit, adaptation des tests de gel
et vérification du rejeu acquis après fin, sans autoriser un nouveau renvoi.

Commandes : lanceur `py -3.14 scripts/validation/test_isolated.py` avec les
fichiers ci-dessus, sorties JUnit et répertoires temporaires distincts. Les
tests PostgreSQL utilisent exclusivement le cluster local jetable 18 sur
`127.0.0.1:31620`, maintenant **arrêté**. Tous les transports sont simulés ;
aucun chargement de configuration privée, appel Brevo ou SMS réel. La fixture
publique Coffrets simule son financement/distributeur : la preuve du nouveau
SMS Coffrets est applicative, pas une recette PostgreSQL du financement complet.

GS-06 : guides de prise en main, configuration et reprise actualisés. Contrat
HTTP inchangé (clé déjà obligatoire), aucun export OpenAPI ni consommateur
frontend à modifier pour ce changement. Les autres contrats et changements
locaux préexistants restent distincts. Aucune migration, table, permission,
quota de campagne, règle de remise, nouveau flag ou rattrapage d’anciens gains.
Les références de coût SMS utilisent les sources déjà prises en charge.
Contrôles documentaires et `git diff --check` réussis.

Déployer le backend puis contrôler `sms.envoyer`, `sms.synchroniser_statuts`,
les clés/expéditeur/crédit Brevo et `SMS_DEV_MODE` selon le guide. Aucune
configuration TEST, livraison sur téléphone, mesure de capacité fournisseur,
génération complète/dump/restauration de démonstration, commit, push ou
déploiement exécuté. La livraison externe exactement une fois reste la limite
du transport existant en cas de réponse perdue après acceptation fournisseur.
La clôture historique de l’epic demeure inchangée.

## Correctif — inscriptions reconnaissables dans Découvrir (11 novembre 2026)

Arbre Marketplace issu de `3a38530`, avec les modifications locales préexistantes
des formulaires homogènes et du diagnostic de récupération conservées. La recette
utilise des bundles isolés et des données synthétiques ; aucune action sur TEST.

La reproduction initiale échoue sur l’absence du badge et sur l’accès direct au
formulaire d’une animation déjà inscrite. Un second scénario a révélé la perte
d’une saisie lors d’une actualisation des accès : le formulaire reste maintenant
monté et temporairement désactivé pendant cette vérification.

| Contrôle | Résultat et preuve Marketplace |
| --- | --- |
| Badge, catalogue, fiche, formulaire en lien direct ; favori distinct ; plusieurs accès ; réessai et réponse étrangère ; saisie conservée | **9 scénarios réussis**, `tests/visual/live-registered-animations.spec.cjs`, rapport `test-results/visual-runs/2026-11-11T20-21-32-760Z-jLKN4S` ; mobile 390 px, ordinateur 1280 px et 320 px avec texte à 200 %, captures examinées |
| Installation expirée et réponse tardive après changement d’installation | **2 scénarios réussis**, même fichier, rapport `2026-11-11T20-24-57-839Z-xyn25h` ; récupération explicite, aucun renouvellement ni inscription automatique |
| Découvrir → participation indisponible → retour | **1 scénario réussi**, même fichier, rapport `2026-11-11T20-27-06-702Z-0miHcP` ; URL/recherche et focus du lien restaurés |
| Régressions FD-03, mutation d’accès et UUID majuscule | **7 scénarios réussis**, `live-public-detail-fd.spec.cjs`, rapport `2026-11-11T20-25-16-608Z-CBHHxk` |
| Favori → fiche publique → participation → doubles retours | **1 scénario réussi**, `live-return-continuity.spec.cjs`, rapport `2026-11-11T20-27-53-157Z-Jty1v8` ; le premier passage a révélé un détour supprimant la fiche, corrigé dans le lien du favori sans modifier l’assertion |
| Formulaires homogènes et tombola publique | **36 scénarios réussis**, `animation-registration-identity.spec.cjs` et `e74-tombola-email.spec.cjs`, rapport `2026-11-11T20-24-57-874Z-7Ald0n` ; le mock commun déclare explicitement l’absence d’inscription, les scénarios spécialisés gardent leurs réponses propres |
| Index d’inscription, récupération et accès enregistrés | **7 tests Node réussis**, `live-registration-status.test.cjs`, `live-carnet-recovery.test.cjs`, `live-saved-access.test.cjs` ; favoris/coffrets exclus, UUID normalisés, ressources distinctes conservées |
| Analyse statique | ESLint ciblé `src` et fichiers de tests modifiés **réussi** ; lint global limité par l’EPERM préexistant du répertoire de sortie ignoré, détaillé dans la vérification E74 des formulaires |

Le catalogue croise un index local, sans appel réseau par vignette. La fiche et
le formulaire réutilisent le GET privé d’installation existant ; un indice
d’inscription ne transmet ni token ni droit personnel et ne crée pas d’installation.
La page personnelle revalide son accès. Sur un autre appareil sans accès connu,
la récupération reste nécessaire ; l’unicité du participant par animation et
e-mail reste portée par le backend. Aucun contrat, migration, permission, batch,
générateur ou réglage opérateur modifié pour ce correctif. Aucun déploiement,
test de PWA physique ni recette utilisateur distante effectué.

## Évolution — E73-EVO-DYNAMISME-COMMUNE (11 novembre 2026)

Choix utilisateur confirmés : **profil visuel avec indicateurs et tendances,
sans note globale**, limité à **son organisation dans la commune active**.
Bases : Backend `c68995b`, Animation `57a2e66`, Projet `971aabc`, Pro `c709fd8`,
puis modifications locales. La clôture historique E73 n'est pas modifiée.

| Critère / contrôle exécuté | Résultat et preuve |
| --- | --- |
| DY-01 — service et HTTP, autorisation avant SQL | **7 tests application et 5 HTTP réussis**, rapports `localeo-backend/tmp/profil-activite-backend-unit-final.xml` ; refus de contexte/session/habilitation, commune active unique, DTO fermé, aucune identité et cache privé sans stockage |
| DY-02/03 — fenêtres et tendances pures | **16 tests domaine réussis**, `tmp/profil-activite-backend-domain-review.xml` ; UTC, 29 février, périodes adjacentes, hausse/baisse/stable, référence zéro, historique partiel, variation entière malgré taux arrondi à zéro et demi-dixième positif/négatif |
| DY-02/05 — SQL réel et croissance | **5 tests PostgreSQL réussis**, `tmp/profil-activite-backend-pg-optimise.xml` ; bornes incluses/exclues, autres organisation/commune, archives/annulations, anonymisation, corrections, heure de session Auckland, même commerce dans les deux fenêtres et perf N/10N |
| DY-04 — parcours profil, deux entrées | **4 parcours navigateur réussis**, 1280/390/320 px et texte à 200 % ; `tests/browser/activity-profile.mjs`, journal `localeo-animation/tmp/profil-activite-browser-tests-7.txt` ; tendances, historique partiel, zéro, très petite variation, méthode clavier, panne/réessai/403, réponse étrangère refusée, réponse tardive après changement d'organisation, filtres d'édition indépendants et aucun POST |
| DY-04 — bilan existant | **8 parcours réussis**, `WORKSPACE_CASE=bilan-visual` ; `tmp/profil-activite-bilan-regression.txt` ; indicateurs, données absentes, objectifs, avis, Coffrets, erreurs et formats mobile/ordinateur préservés |
| DY-04 — liste des bilans | **2 parcours / 19 contrôles réussis**, `JOURNEY_CASE=global` ; pagination et synthèse du filtre conservées, mobile/texte à 200 % |
| DY-06 — contrats Animation | **16 tests Node réussis**, `activity-profile.test.mjs`, `saas-journey-contracts.test.mjs`, `saas-journey-http-contracts.test.mjs` ; projection réellement produite, quatre axes bornés, dates, annulation, refus scope/version/valeur incohérents et absence d'identité |
| DY-06 — contrats Pro | **31 tests Vitest réussis**, `src/lib/api/contracts.test.js` ; OpenAPI embarqué régénéré depuis le backend isolé, 1105 chemins |
| Architecture backend et recensements | **697 réussites**, `tmp/profil-activite-backend-architecture.xml`, groupe obligatoire du guide backend |
| Animation TypeScript, ESLint et build final isolé | **Réussis**, `tmp/profil-activite-build-final.txt` ; avertissement Vite de taille du bundle principal déjà présent |

Backend : **28 tests distincts domaine/application/HTTP**, puis **5 PostgreSQL**,
sans additionner les recouvrements du premier passage de 24 tests et de la
reprise domaine. Les scripts utilisent les lanceurs isolés, aucune configuration
opérateur ni base partagée. Cluster PostgreSQL 18 **31612 arrêté** à la fin.

La première mesure avec `COUNT(DISTINCT commerce)` dépassait le budget annoncé
à 100 000 événements : p95 **2724 ms**, maximum **2750 ms**, tri débordant sur
disque. Le regroupement SQL préalable par commerce conserve les sommes de
passages et compte les commerces présents séparément dans chaque fenêtre.
La revue indépendante a relu cette optimisation, sans constat bloquant.

Mesure finale, un lecteur, **30 observations par niveau**, avec autant de
participations et validations d'un autre tenant :

La distribution comprend une édition ciblée et une édition d'une autre
organisation, cent commerces distincts, événements de volume dans la fenêtre
courante. Les fenêtres précédentes et états corrigés sont couverts séparément
par les tests fonctionnels. La croissance du nombre d'éditions ou de commerces
distincts n'est pas une dimension mesurée par ce banc.

| Volume ciblé | p95 lecture | Maximum observé | EXPLAIN exécution | Sortie / mémoire applicative |
| --- | --- | --- | --- | --- |
| 10 000 participations et 10 000 passages | 30,21 ms | 30,83 ms | 19,02 ms | Une requête, dix colonnes, aucune population ORM ; pic Python 53 439 octets |
| 100 000 participations et 100 000 passages | 271,07 ms | 279,71 ms | 192,98 ms | Même borne de sortie ; pic Python 25 341 octets |

Plans et buffers : `localeo-backend/tmp/profil-activite-backend-performance-optimisee.json`,
aucun bloc temporaire écrit. Le maximum sur trente lectures est le proxy
empirique de p99 de ce petit échantillon, pas une validation de capacité à
trafic soutenu. Mesures de repository local, non de HTTP complet ; objectifs
initiaux p95 900 ms / p99 1500 ms. Charge mixte, cache froid et p99 représentatif
en environnement hébergé restent à qualifier. Le chargement volumétrique est
isolé avec triggers USER suspendus puis réactivés avant les lectures ; les
scénarios fonctionnels utilisent les triggers actifs. Le coût d'insertion
massive n'est pas attesté par ce banc de lecture. Les index d'événements et
de tenant existants suffisent pour cette recette : **aucune migration v311**.

La revue indépendante confirme les frontières domaine/application/SQL, les
contrôles de périmètre et le traitement des anciennes publications. Les quatre
cas d'arrondi demandés ont été ajoutés et vérifiés. Côté navigateur, les essais
intermédiaires ont relevé un nom accessible de filtre imprécis et le débordement
à 200 % des boutons à icône : nom explicite du filtre, conteneurs contraints
et texte repliable corrigés à la source, assertions de largeur conservées.
Les captures finales du profil et du détail sont examinées dans
`localeo-animation/tmp/profil-activite-browser/`, sans données personnelles.

Contrats OpenAPI E41/E42 et imports Animation/Pro synchronisés ; aucun schéma
moteur JSON modifié, Marketplace/Live sans consommateur de ce GET privé.
Guide utilisateur et consignes de livraison actualisés. Le générateur et les
captures de démonstration conservent leur schéma : mêmes événements et dates
utilisés, aucun nouvel objet persisté ni besoin de fabriquer de l'ancienneté ;
un historique sans référence positive reste explicitement affiché comme tel.
Génération complète sur environnement partagé non exécutée.

Les critères DY-01 à DY-06 sont couverts localement pour le périmètre retenu.
Déployer le backend avant l'interface ; aucun nouveau flag, droit, secret,
batch, migration ou prolongation de conservation. Aucune recette TEST ni
opération de déploiement manuel effectuée par cette intervention.

## Correctif du 11 novembre 2026 — Bilan plus visuel

Bases : Animation `0114244`, Projet `f9293aa`, puis modifications locales.
La présentation fait ressortir chiffres, pictogrammes, objectifs et notes ;
définitions et populations passent dans un volet commun. Les projections,
les règles de calcul, les exports et les commandes restent inchangés.

| Preuve exécutée | Résultat |
| --- | --- |
| `WORKSPACE_CASE=bilan-visual node tests/browser/animation-workspace-ux.mjs` | **8 parcours réussis** : 320/390/768/1024/1280/1600 px, dont texte à 200 %, pictogrammes, objectif mesuré, zéro/null/sans objet, volet au clavier, étoiles fractionnaires, commentaires échappés, origines, Coffrets et montant, classement, panne/réessai ; aucune écriture API |
| Même scénario sur le build précédent | **Rouge attendu** : absence du groupe visuel « Chiffres clés » ; cause et présentation initiale examinées dans les sources |
| `WORKSPACE_CASE=bilan-diffusion node tests/browser/animation-workspace-ux.mjs` | **8 parcours réussis**, navigation après Flyer, performances, copie, QR, pagination, panne/réessai et lecture seule conservés |
| `JOURNEY_CASE=objectives node tests/browser/saas-journey.mjs` | **2 parcours / 23 contrôles réussis** : saisie, version, conservation des valeurs vides et garde de sortie |
| `JOURNEY_CASE=comments node tests/browser/saas-journey.mjs` | **2 parcours / 13 contrôles réussis** : texte non interprété et mobile |
| `JOURNEY_CASE=comparison node tests/browser/saas-journey.mjs` | **2 parcours / 15 contrôles réussis** : éditions non comparables, absence d’écart inventé |
| `node --test tests/saas-journey-contracts.test.mjs tests/saas-journey-http-contracts.test.mjs tests/management-ergonomics.test.mjs` | **11 tests réussis**, contrats et commandes existants préservés |
| `npx tsc --noEmit`, `npx eslint src vite.config.ts` | **Réussis** |
| Build isolé `ANIMATION_TEST_DIST=tmp/bilan-visual-dist node scripts/build-generation-tests.mjs` | **Réussi**, 1905 modules ; avertissement de taille Vite préexistant, bundle principal 504,58 kB |

Les deux bancs navigateur utilisent API et données synthétiques, sans
configuration opérateur. Captures desktop, mobile et zoom examinées dans
`localeo-animation/tmp/bilan-visual-ux/` et captures des parcours adjacents
dans `tmp/saas-journey-browser/`, non versionnées. La définition masquée
réutilise désormais le libellé de l’indicateur : le contrôle adjacent a été
précisé au groupe « Chiffres clés » pour distinguer les deux occurrences,
sans supprimer son assertion de visibilité.

Périmètre limité à l’interface et à sa documentation canonique. Aucun contrat,
backend, PDF, droit, migration, flag, batch ou jeu de démonstration modifié ;
pas de régénération nécessaire. La barre d’objectif n’invente aucune valeur
absente ; les étoiles restent accompagnées de la note et du nombre de réponses.
Les vérifications ne constituent pas une recette de la version TEST déployée.

## Correctif du 11 novembre 2026 — Bilan PDF et supports de diffusion

Bases : Backend `ba16e91`, Animation `1cd4015`, Pro `00b8b9d`, Projet
`a9c4b96`, puis modifications locales. Le Bilan masque l’unité technique
`NOMBRE`. La gestion des supports passe dans Communiquer, après Flyer.
Le PDF expose résultats, objectifs définis, liens/QR, satisfaction/commentaires
et audit, avec instantané cohérent et refus explicite au-delà de la borne.

| Preuve exécutée | Résultat |
| --- | --- |
| Backend isolé : `test_bilan_pdf_export.py`, `test_bilan_pdf_snapshot.py`, `test_bilan_animation_pdf.py`, `test_valorisation_animation.py`, `test_diffusion_publique.py`, `test_schema_readiness.py` | **93 réussites**, aucun skip ; rapport `localeo-backend/tmp/bilan-final-isolated.xml` |
| Diffusion : règles pures, routes, anciens reçus et PostgreSQL jetable | **35 + 6 passages verts**, avec recouvrement ; rapports `tmp/diffusion-clics-final.xml` et `tmp/diffusion-clics-recus.xml` ; atomique, refus visibilité, canaux distincts, attribution et migration |
| Tombola publique : composition réelle catalogue et capacités | **20 réussites**, `tmp/diffusion-capacites-green.xml` ; refus reproduit avant correction sur `ClientAnimationIncompatible`, puis capacités serveur déclarées sans modifier les exigences client |
| PDF PostgreSQL jetable : audit SQL/pagination/dédoublonnage, satisfaction et instantané | **3 réussites**, `tmp/bilan-pdf-pg-tests.xml` ; aucun skip ni population ORM globale ; satisfaction 75 % vérifiée |
| Architecture et recensements domaine/use cases | **695 réussites**, sortie outil, sans rapport XML ; répertoire isolé `tmp/diffusion-clics-arch-unique` |
| Animation : suite Node puis reprise ciblée | Suite de **314 tests : 313 verts, un échec du nouveau test sur un import CSS dans son chargeur** ; double UI isolé dans le test, puis **11 tests ciblés verts**, couvrant cet échec et les contrats de diffusion ; registre moteur vérifié à nouveau, **3 verts** |
| Animation navigateur : `WORKSPACE_CASE=bilan-diffusion` | **8 parcours réussis** sur 320, 390, 768, 1024, 1280 et 1600 px, dont texte à 200 % ; placement, compteurs zéro/null, copie, QR, pagination, panne/réessai, lecture seule après fin et absence d’écriture |
| Animation navigateur adjacent : `JOURNEY_CASE=sources` | **2 parcours / 19 contrôles réussis**, création/réconciliation et téléchargement QR, PC/mobile et texte à 200 % |
| Pro : contrats API, contrats animations et registre | **62 tests réussis**, trois fichiers Vitest ; OpenAPI régénéré hors ligne, 1104 chemins |
| Animation TypeScript, ESLint et build isolé final | **Réussis**, 1902 modules ; avertissement Vite préexistant de bundle supérieur à 500 kB (principal 504,34 kB) |

Les rapports backend ciblés représentent **127 tests distincts réussis**, sans
additionner leurs recouvrements. Commande principale :

```console
py -3.14 scripts/validation/test_isolated.py tests/api/test_bilan_pdf_export.py tests/application/animation_locale/test_bilan_pdf_snapshot.py tests/infrastructure/test_bilan_animation_pdf.py tests/api/test_valorisation_animation.py tests/domain/animation_locale/test_diffusion_publique.py tests/application/exploitation/test_schema_readiness.py --basetemp=tmp/bilan-final-isolated --junitxml=tmp/bilan-final-isolated.xml -q
py -3.14 scripts/validation/test_isolated.py tests/architecture tests/domain/test_domain_dedicated_classes.py tests/application/use_cases/test_use_case_business_test_coverage.py -q --basetemp tmp/diffusion-clics-arch-unique
```

Le rendu PDF a été extrait et examiné visuellement sur quatre pages ; un cas
long produit 14 pages sans perte de texte. Objectifs absents, zéros, mesures
non collectées, caractères de balisage, confidentialité, numérotation et
libellés d’audit sont couverts. PDF/PNG synthétiques non versionnés dans
`localeo-backend/tmp/bilan-pdf-unique/`. Captures de l’interface examinées
dans `localeo-animation/tmp/bilan-diffusion-ux/`. Le test initial des schémas
HTTP a également signalé les nouveaux champs manquants de la fixture de bilan
de sources ; fixture alignée sur le producteur, assertion conservée.

Les deux clusters PostgreSQL 18 dédiés, ports **31610 et 31611**, sont arrêtés.
Tests sans `.env`, fournisseur réel ni données TEST. La revue indépendante
confirme les gardes tenant, absence de redirection libre et compteurs atomiques.
Les mesures de charge représentatives et la recette hébergée restent à faire.

OpenAPI E41/E42 régénérés (1104/81 chemins), consommés par Animation et Pro :
seuls `SourceDiffusionDTO`, `SourceBilanDTO` et la nouvelle route changent.
Les schémas moteur JSON ne portent pas ces DTO : leur régénération globale,
inutile au correctif, a été retirée. Elle avait révélé un écart historique entre
le manifeste Pro à trois moteurs et le producteur actuel à quatre ; aucune
extension implicite du support Pro n’est introduite. Les artefacts inchangés
ont été rétablis aux octets Git afin de préserver leurs empreintes, puis le
registre Pro contrôlé avec succès. Marketplace/Live ne reçoit pas de changement.

**Migration v310 requise, non appliquée sur TEST ici**, backend avant interface.
Pas de nouveau droit, batch, flag ou secret ; origine API publique existante
requise pour les liens. Données de démonstration inchangées et colonnes
nullables compatibles ; génération complète non exécutée. Les clics antérieurs
ne sont pas reconstitués ; les anciens liens/QR directs doivent être remplacés
pour mesurer les ouvertures. Voir les
[consignes d’exploitation](../../exploitation/deploiement/animation/deploiement-render.md#bilan-pdf-et-performance-de-diffusion--11-novembre-2026).

**Complément du 12 novembre 2026** : la migration v310 est désormais appliquée
sur TEST après sauvegarde. La lecture précédemment en erreur réussit et la
readiness HTTP est `READY` ; 24 tests isolés ciblés réussissent. Le constat du
11 novembre ci-dessus reste historique. Preuves et limite de recette navigateur
dans la [trace de réparation TEST](../../roadmap/anomalies/animation.md#correction-du-12-novembre-2026--erreur-interne-des-liens-et-qr-sur-test).

## Correctif du 11 novembre 2026 — identité et détail de participation

Bases : Backend `3a55fae`, Animation `f1dad12`, Pro `c0dc46a`, Projet `8ee74a6`
et modifications locales. L’e-mail autorisé devient cliquable dans les
participants/gagnants et ouvre un détail en lecture seule. Le nouveau GET est
borné au tenant, à la commune et à l’animation ; aucune donnée personnelle
supplémentaire dans Live. Les adresses hors tombola publique restent masquées.

| Preuve exécutée | Résultat |
| --- | --- |
| Backend : détail HTTP/service, participants en brouillon, repositories, projections complètes/masquées et personnelles | **78 réussites** ; absence d’écriture, refus hors tenant/commune/animation et anonymisé, export CSV conservé, provenance gelée ciblée |
| Architecture, recensements domaine/use cases | **693 réussites** |
| PostgreSQL jetable : `test_tombola_publique_gains.py` | **27 réussites, zéro skip**, rapport `localeo-backend/tmp/participant-detail-pg-b964c36699a24a1caef198d44ad899fa/results.xml` ; cluster port 31609 arrêté |
| Animation : `participant-detail`, `gains`, `dotation`, `dotation-http-contracts` | **13 tests Node réussis** |
| Animation navigateur : gains, permissions, erreurs et détail | **22 parcours / 189 contrôles réussis**, 320/1280 px ; rapport/captures `tmp/tirage-existing-kI9xpD/` |
| Animation navigateur : même détail, texte à 200 % | **2 parcours / 17 contrôles réussis**, dont mobile 320×568, `tmp/tirage-existing-CBRD6k/` |
| Lectures globales participants/validations | **4 parcours / 62 contrôles réussis**, filtre, pagination et ouverture du détail |
| Gains Coffrets : `fin-animation.mjs coffret-fin` | **2 parcours PC/mobile réussis**, e-mail cliquable, détail, fermeture/focus et prochaine action de fin conservée ; `tmp/fin-animation-captures-duTiRe/` |
| Contrats Pro : `contracts.test.js` | **31 réussites** ; schémas identiques au canonique et chemin GET/DELETE synchronisé |
| Animation TypeScript, ESLint et build isolé final | **Réussis** ; 1902 modules, avertissement Vite de taille existant (bundle principal 503,74 kB) |

Le scénario de détail échoue sur l’ancien build, car le bouton d’e-mail
n’existe pas. Captures normales et zoom inspectées. La première passe backend
avait 17 échecs sur l’ancienne fixture brouillon sans ID de session : son
ajout permet de tester les contrôles actuels, sans affaiblir les assertions.
Le manque d’ID est vérifié dans la fixture HEAD et son usage dans le service
HEAD. Les attentes de date navigateur incluent le suffixe heure de Paris ;
le scénario de réponse tardive est isolé des fixtures de suivi de tirage.

OpenAPI E41/E42 régénérés hors ligne, contrats embarqués Animation/Pro
synchronisés par leurs générateurs. Interface Marketplace et contrats moteur
sans changement : ni parcours habitant ni schéma moteur modifié. Aucune
migration, configuration, activation ou réparation de données nécessaire.
Déployer le backend avant Animation ; aucune recette distante, envoi réel
ou déploiement TEST effectué pour ce correctif.

## Exécution sur TEST du 11 novembre 2026 — migrations jusqu’à v309

Sur demande explicite, les migrations **v307, v308 et v309** ont été
appliquées sur TEST avec le lanceur officiel, après contrôle de cible,
dry-run et sauvegarde. Les empreintes concordent et aucune migration ne
reste en attente. Readiness Python sur la base distante : **185 contrôles,
READY**, avec le code backend `3a55fae` et les flags par défaut ; ce résultat
n’est pas celui de l’endpoint HTTP déployé. Les nouveaux objets ont aussi
été contrôlés directement. Sauvegarde, empreintes et limites dans le
[compte rendu d’exploitation](../../exploitation/deploiement/animation/deploiement-render.md#application-sur-test-confirmée-le-11-novembre-2026).
Aucune transition d’animation ni recette fonctionnelle distante réalisée.

## Correctif du 11 novembre 2026 — en-tête et navigation Animation

Prochaine action à côté du statut, navigation alignée dans les quatre
espaces. Base Animation `6c96310` et modifications locales ; reproduction
rouge sur le build antérieur, puis huit recettes `WORKSPACE_CASE=header`
et huit recettes `WORKSPACE_CASE=scroll` réussies, de 320 à 1600 px et texte
200 %. Huit recettes `WORKSPACE_CASE=navigation` réussies (droits, liens,
chargement différé, garde de saisie). TypeScript, ESLint et build isolé
réussis ; avertissement Vite de
taille (500,15 kB). Preuves, cause et impacts sans changement métier dans
le [registre Animation](../../roadmap/anomalies/animation.md).

## Correctifs du 11 novembre 2026 — retours d'action visibles et notifications

Base Animation `e197d86`, arbre local incluant Fin/Archives. Le clic d'envoi
émet son POST, mais la confirmation du cas minimal reste hors viewport
(`y=-1180 px` à 320 px, rapport rouge `tmp/communication-send-feedback-fOR6jD/`).
Confirmation, refus et résultat incertain reçoivent désormais le focus et sont
amenés dans la zone visible de `#app-main`. L'aperçu conserve le focus de
travail ; aucun renvoi automatique, retrait de confirmation ni changement des
règles serveur. Les retours restent fondés sur l'état réel de la campagne.

Le message temporaire global était masqué par `ManagementDialog` (100 contre
101). Le portail body et la couche commune 110 le placent au-dessus des
fenêtres, sans voler leur focus. Le clic de fermeture, les annonces
accessibles et l'expiration restent fonctionnels. Rouge
`tmp/notification-overlay-AYTuag/`, vert `tmp/notification-overlay-4PphqG/`.

Preuves locales : **6 recettes d'envoi à 320/1280 px**, succès/refus/réponse
perdue et reçu sans renvoi (`tmp/communication-send-feedback-H50t6G/report.json`) ;
**11 recettes du workflow** (`tmp/communication-workflow-9NiHJY/`) ;
**15 tests Node campagnes/contrats/suivi** et **26 tests accessibilité,
confidentialité et feedback**. Recette notifications PC/mobile avec hit-test
réel, fermeture, erreur détaillée, clavier, réouverture et expiration.
Captures succès 320 px inspectées. ESLint et build isolé de production
réussis ; le bundle principal 500,83 kB produit un avertissement Vite de taille,
sans échec. TypeScript final réussi.

Impacts : interface Animation et documentation uniquement pour ces deux
correctifs. Contrats, permissions, données, migrations, batchs, configuration
et générateur sans changement car les commandes et règles restent identiques.
L'environnement et la campagne distants du dernier signalement ne sont pas
confirmés ; aucun envoi réel ni déploiement TEST effectué.


## Évolution du 11 novembre 2026 — fin explicite et archives

**E73-EVO-FIN-ARCHIVES** est implémentée localement dans les cinq dépôts.
Bases : Projet `cedc243`, Backend `aae9202`, Animation `e197d86`,
Marketplace `c8ef0e9`, Pro `ce9e187`. Arbres locaux modifiés ; aucun commit,
push, déploiement ni changement des données TEST dans cette intervention.

Le parcours devient **Clôturée → Terminée → Archivée**. Dans Animation,
**Résultats → Fin et archivage** présente les dossiers et blocages avant une
confirmation explicite. La fin exige les lots remis ou les dossiers clôturés
avec motif, et la justification exacte des unités sans gagnant. Elle fige la
gestion tout en conservant le bilan. L'archivage retire l'animation de Live,
la conserve dans **Animations → Mes archives**, et préserve les gains et
les droits autonomes Coffrets déjà acquis.

La [matrice FA-01 à FA-09](fin-animation-archives.md#suivi-de-réalisation)
consigne les preuves : **839 tests backend réussis**, **13 cas PostgreSQL
réussis**, 94 tests ciblés des lecteurs et 2 tests PostgreSQL supplémentaires,
5 projections privées, 22 recettes navigateur Fin/Archives et 26 recettes
timeline, types/lint/build Animation et 18 tests Node. Pro : **50 tests Vitest**
du modèle et des contrats API. Les suites se recouvrent ; ces nombres ne sont
pas un total de tests distincts. Les recettes navigateur utilisent une API
simulée ; les courses réelles entre fin et correction de remise externe sont
vérifiées en PostgreSQL dans les deux ordres. Pas de course worker PostgreSQL
séparée revendiquée : ses refus après verrou ont des preuves unitaires.

Démonstration : **85 tests unitaires réussis**, puis cinq nouveaux cas
PostgreSQL de recette et un cas historique rejoué, tous réussis. La suite
complète avec migrations, génération, installation, échec injecté et
restauration donne **8 réussites / 2 échecs d'écriture d'archive** sous un
chemin Windows de 264 caractères. Les deux variantes finales passent en reprise
ciblée dans un chemin court, sans changer d'assertion. Rapports
`backend/tmp/fin-demo-detached-a44862b6e6434003af97d25bf3b5e825-proof/results.xml`
et `backend/tmp/dq4d2007ed/results.xml` ; aucun skip. Ce sont huit succès du
passage principal et deux reprises, pas un nouveau passage global vert.
Les fixtures corrigent le périmètre géographique CRM et la vérification des
contraintes différées ; la comparaison complète de restauration tient compte
de la neutralisation explicite des quatre jetons de baux CRM. Les premières
sorties en échec sont conservées. Les clusters jetables sont arrêtés.

La migration additive **`v309_fin_animation_archives.sql`** précède le backend,
puis les interfaces Animation/Live/Pro. Elle n'a été appliquée qu'aux bases
jetables de vérification. Aucun flag ni reclassement automatique d'animations
historiques. E41/E42 sont régénérés ; Animation embarque le même E41.
Pro exporte les mêmes chemins/schémas (huit différences éditoriales de
titres/descriptions). Les empreintes du schéma Live sont synchronisées.
Voir l'[ordre de livraison et repli](../../exploitation/deploiement/animation/deploiement-render.md)
et la [recette de démonstration](../../exploitation/demonstration/realisation-recette.md).
La recette humaine mobile, la migration TEST et le déploiement restent à réaliser.

## Correctif du 11 novembre 2026 — résumé des lots annoncés

Bases : Projet `cedc243`, Backend `aae9202`, Marketplace `c8ef0e9` ; arbres
locaux modifiés, sans commit, push ou déploiement pour cette intervention.
Le bloc personnel Mon bilan de parcours est remplacé par **Les lots à gagner**.
Le résumé statique apparaît dans la vignette du carnet, la carte principale de
la participation et le détail public. Les descriptions/pages sont ouvertes
volontairement ; Mes lots reste réservé aux gains acquis. Critères
[LDOT-01 à LDOT-04](localeo-live-entree-unique.md#correctif-du-11-novembre-2026--lots-annoncés-dans-le-carnet).

Le backend produit `apercu_dotation` (trois lignes publiques maximum) et
`nombre_lots_a_gagner` (unités prévues, jamais stock restant). Un résumé absent
reste inconnu, distinct d'une dotation nulle. La lecture groupée enrichit les
seules animations déjà autorisées, sans appel détail par carte. Les sources
canoniques OpenAPI E41/E42 et le contrat moteur embarqué Live sont régénérés.

Preuves backend du lot dotations : **74 tests ciblés**, **689 contrôles
d'architecture** puis **4 tests PostgreSQL et 1 test sans base réussis / 12 désélectionnés**,
sur PostgreSQL 18 jetable local. Les suites se recouvrent et ne s'additionnent
pas. Journal de la dernière passe PG : `backend/tmp/live-dotation-pg-preuves.txt`.
Les lectures 1/10/50 participations gardent le même nombre de requêtes (15,
puis 17 avec dotations privées sur cinquante animations). Seuls 3/30/150 noms
au maximum sont hydratés. Totaux Coffrets/Libre/Numérique, refus, confidentialité
et détail public/pagination d'une `CLOTUREE` sont vérifiés. Ce budget constant
n'est pas une campagne de charge ni une mesure de capacité hébergée.

Preuves Marketplace : **23 tests Node réussis** dans
`tests/security/live-planned-prizes.test.cjs`, `live-unified-carnet.test.cjs` et
`live-public-detail-presentation.test.cjs` ; lint ciblé des sources touchées.
Les parcours synthétiques couvrent résumé avant clic, aucune lecture publique
par carte, ouverture clavier, chargement, descriptions, pagination en panne,
reprise, confidentialité et conservation de l'accès personnel. Le détail
public retiré (403/404/410) reste indisponible : aucune dotation vide inventée.

Recette navigateur avec build de production isolé :
`node scripts/run-visual-tests.cjs --port 8197 tests/visual/live-game.spec.cjs tests/visual/live-unified-carnet.spec.cjs tests/visual/live-animation-challenge.spec.cjs tests/visual/external-animation-gain.spec.cjs --workers=3`.
Rapport `test-results/visual-runs/2026-11-11T15-25-29-555Z-g8L0AL` :
**63 réussites et deux échecs** sur des assertions historiques du parcours
gagnant. Les fixtures antérieures omettaient les paramètres moteurs ; le test
exigeait aussi l'ancien ordre visuel et le libellé d'actualisation d'une chasse
sur une tombola. Après adaptation explicite au parcours existant, les deux cas
320/1280 passent dans `2026-11-11T15-33-40-819Z-OIeyuX` ; aucune assertion de
confidentialité, d'état de remise ou de pagination supprimée. Ces deux reprises
ne constituent pas un second passage complet des 65 scénarios. Le premier
passage `15-20-21` a révélé le repli manquant d'un aperçu normalisé vide :
correction vérifiée dans le passage suivant, rapports d'échec conservés.
Après retouche CSS de l'alignement du lien de détail, les trois fiches publiques
320/390/1280 passent dans `2026-11-11T15-36-18-221Z-RsUujN`.

Le catalogue public utilise des informations publiées ; si l'animation sort de
ce périmètre (publication/abonnement/commune), le détail des lots peut être
indisponible tandis que le résumé de la participation demeure consultable.
Pas de nouvelle permission, notification, configuration ou migration propre à
LDOT. Les fixtures publiques existantes alimentent déjà la dotation du
générateur. L'évolution de fin/archives ci-dessous possède sa propre migration.
La PWA installée, la recette humaine et TEST n'ont pas été vérifiés ici.

## Correctif du 11 novembre 2026 — envoi instantané et différé des messages

Bases : Backend **`9aee34a`**, Animation **`2fbeea4`**, Projet **`db6feaa`**.
Commits applicatifs : Backend **`d34f33b`**, Animation **`3716485`**.
Demande : remplacer « Dès confirmation » par deux modes explicites et corriger
l'envoi, avec « Tombola 2 » sur TEST comme exemple. L'hôte d'accès navigateur
était indisponible : aucun accès authentifié, état de cette campagne, journal
ou envoi réel sur TEST n'a été vérifié. La recette utilise des API synthétiques
et une base PostgreSQL jetable, sans configuration opérateur.

Deux défauts locaux sont démontrés : `ENVOYER` ne faisait que confirmer `PRETE`
et attendait entièrement le batch ; le suivi d'une programmation future pouvait
expirer deux minutes après l'ouverture, avant son échéance. La commande lance
désormais, après commit durable, un lot du worker existant sur la seule campagne.
Reconfirmation immédiate et reprise utilisent la même amorce. La programmation
reste strictement différée ; les lots suivants passent par le traitement central.
L'interface distingue **Envoi instantané → Envoyer le message** et **Envoi différé
→ Programmer le message**, conserve aperçu et confirmation, et affiche les
faits confirmés, sans déduire une publication d'une simple acceptation.

Invariants : `CampagneOrganisateur` conserve version, confirmation, fenêtre,
audience figée et transitions ; les services existants conservent habilitations,
droits, fréquence, dépôt/message et débit unique. L'amorce est une orchestration
applicative, jamais un second moteur dans la route. Elle ne transporte aucun
Push. Limites : un lot de 100 préparations et 100 candidats, budget de boucles
5 s, requête SQL 5 s, attente de verrou 3 s. Les transactions engagées et la
relecture ont leurs propres limites ; aucun engagement de réponse HTTP en 5 s.
Le suivi futur démarre son budget de huit lectures à 15 s d'intervalle sur
deux minutes après l'échéance, à la première lecture visible et non bloquée.

### Preuves backend

- Rouge contre la classe du service de HEAD chargée en mémoire : **3 échecs
  attendus / 3 succès** (état `PRETE`, aucun message au clic et aucune reprise
  observable), sans écraser les sources. Harness ignoré :
  `tmp/baseline_envoi_instantane.py` dans Backend.
- Groupe architecture, recensements et régressions initiales : **735 succès**.
  Exécuté avant l'ajustement de projection concurrente décrit ci-dessous ; cet
  ajustement ne change ni imports, ni classes, ni frontières.
- PostgreSQL complet initial : **23 succès**, avant cet ajustement.
- Après revue : **51 tests ciblés réussis**, dont les **11 nouveaux cas** de
  clic/rejeu, voisin intact, refus, reconfirmation des deux modes, reprise et
  audience de 101 bornée. Ne pas additionner ces résultats aux groupes précédents.
- PostgreSQL final : **6 succès / 18 désélectionnés**. Clic/rejeu/crédit unique,
  double clic concurrent, date différée, panne après insertion avec rollback et
  reprise, HTTP 202 contenant une projection terminée, restauration des limites
  SQL. Aucun scénario ignoré.

La revue indépendante a identifié puis fait corriger une relecture opportuniste
du reçu pouvant retourner `EN_COURS` dans un DTO de mutation et produire HTTP 500
après une commande déjà acquise. Rouge dédié : le DTO refuse cette enveloppe.
La version finale relit seulement la campagne, sans reprendre le verrou du reçu,
et conserve `operation_id` et `rejoue`. Les preuves finales unitaires et PostgreSQL
couvrent ce cas. La revue finale ne relève plus de défaut concret ; elle n'a
exécuté aucun test.

```console
py -3.14 scripts/validation/test_isolated.py tests/architecture tests/domain/test_domain_dedicated_classes.py tests/application/use_cases/test_use_case_business_test_coverage.py tests/application/services/test_envoi_instantane_campagnes_organisateur.py tests/application/services/test_execution_campagnes_organisateur.py tests/domain/animation_locale/test_campagnes_organisateur_dedicated.py tests/infrastructure/scheduler/test_communication_animation_schedules.py -q --tb=short
py -3.14 scripts/validation/test_isolated.py tests/application/services/test_envoi_instantane_campagnes_organisateur.py tests/application/services/test_execution_campagnes_organisateur.py tests/domain/animation_locale/test_campagnes_organisateur_dedicated.py tests/infrastructure/scheduler/test_communication_animation_schedules.py -q --tb=short
py -3.14 scripts/validation/test_isolated.py --postgres-test-url postgresql+psycopg://audit_test@127.0.0.1:31473/localeo_audit_test tests/security/test_campagnes_organisateur_postgres.py -k 'clic_instantane or double_clic_concurrent or programmation_avec_amorce or panne_amorce or http_202 or budget_restitue' -q -x --tb=short
```

PostgreSQL 11 local jetable dans Backend
`tmp/communication-instantane-pg-a5ea8a4f6e804c46803679f2e0048b80/` ; premier
essai arrêté par l'absence de `gen_random_uuid`, puis `pgcrypto` ajouté uniquement
dans cette base de test. Le cluster est arrêté et le port 31473 libéré. Commandes
et chronologie détaillées dans `tmp/communication-instantanee-preuves-20261111.txt`.

### Preuves Animation et livraison

**15 tests Node ciblés réussis**, types TypeScript et lint global réussis.
Rouge du suivi : deux attentes échouaient avant correction (cycle futur déjà
terminé, aucune lecture à l'échéance). Rouge UX : radio « Envoi instantané »
absente dans `tmp/communication-workflow-mThRL3/`.
**62 scénarios navigateur distincts réussis** : workflow 11, transport/contrats
36 (684 assertions) et états UX 15. Un cas mobile complémentaire reprend un
scénario pour vérifier exactement deux radios et inspecter la zone avant clic.
Couverture 320/390/1 280/1 920 px et texte agrandi : aperçu obligatoire,
double clic, résultat terminal instantané, attente honnête, programmation Paris,
suivi après trois minutes d'attente, erreur/réconciliation sans nouvel envoi,
droits/403/contexte périmé et absence de stockage personnel.

Artefacts Animation : `tmp/communication-workflow-yPnria/report.json`,
`tmp/campaigns-browser-1452Uk/`, `tmp/communication-ux-0mFAST/` et capture avant
clic `tmp/communication-workflow-UFcLTL/ready-to-send-390.png`, inspectée.
Les essais intermédiaires de banc (horloge figée trop tard, fermeture encore
en cours sur 8186) sont conservés et ne sont pas comptés comme succès.
Build application complet réussi, **1 893 modules**, vrais plugins et PWA,
dans `tmp/communication-app-build-231b4261321b4e688bab540939c22232/dist/`.
Copie temporaire de la configuration Vite avec chargement dotenv remplacé par
un profil TEST synthétique, chemins adaptés et `envDir: false` ; aucun `.env`
opérateur. Tous les serveurs/browser de recette sont arrêtés, port 8186 libre.

```console
node --test tests/campaign-follow-up.test.mjs tests/campaigns.test.mjs tests/campaigns-http-contracts.test.mjs
node node_modules/typescript/bin/tsc --noEmit
node node_modules/eslint/bin/eslint.js src vite.config.ts
node tests/browser/communication-workflow.mjs
node tests/browser/campaigns.mjs
node tests/browser/communication-ux.mjs
```

Impacts : Backend, Animation et documentation canonique ; forme des contrats API
et imports embarqués inchangée, aucune génération OpenAPI requise. Aucune
migration, nouveau flag ou nouvelle planification. Le générateur de démonstration
réutilise déjà le service puis le worker et vise le même résultat terminal à un
message sans Push ; pas de changement de format ou de jeu, génération réelle
non exécutée. Marketplace PWA est livré séparément. Déployer Backend avant
Animation ; les campagnes programmées ou déjà en attente et les audiences
restantes nécessitent toujours le batch existant opérationnel. Aucune réparation
de « Tombola 2 », exécution de batch, notification réelle ou modification de
configuration distante attestée par ces preuves locales.

## Correctif du 11 novembre 2026 — détection des mises à jour PWA

Commit Marketplace : **`c8ef0e9`**. Commit et push demandés séparément après
les vérifications locales.

Bases : Marketplace **`762b4c8`**, Projet **`e46a3bc`**. Signalement : PWA
Android installée sur `test-live.localeo.city`, aucune proposition malgré une
version plus récente. Lecture HTTP publique : HTML et worker de TEST portent
tous deux la révision `2b2b8f7372416ce4be3a`, sans désynchronisation démontrée.
Ni le stockage du mobile, ni sa version installée, ni son état de worker n'ont
été consultés : la cause exacte de cet appareil reste à vérifier après livraison.

Défaut local reproduit : le watcher ne relançait pas `registration.update()`
pendant une fenêtre laissée ouverte après ses contrôles initiaux/de reprise.
Les trois nouvelles attentes unitaires échouaient avant correction : absence de
proposition après un intervalle, aucun nouveau contrôle et focus ignoré. Le
watcher programme désormais un contrôle toutes les 60 secondes quand la page
est visible et connectée, ainsi qu'au focus, avec limitation des doublons.
L'intervalle et les écouteurs sont supprimés à la sortie. Une erreur transitoire
de contrôle est retentée au cycle suivant ; ni chargement ni activation ne sont
imposés à l'utilisateur.

**24 tests Node réussis**, aucun ignoré : détection, nouvelle tentative après
échec, états caché/hors ligne, nettoyage, contrôle initial, activation ailleurs,
confirmation explicite, versions identiques, délai/réessai et activation Push.
Politique de cache publique et conservation N-1 vérifiées sans modification.

**7 scénarios navigateur réussis** dans Marketplace
`test-results/visual-runs/2026-11-11T12-12-34-522Z-X1MV6B/` : cycle réel de
deux workers sur plusieurs onglets, contrôle périodique observé, champs des
autres onglets conservés et rechargement seulement après demande ; interface
320/1 440 px, différer, nouvelle version, réponse tardive, réessai après échec
et confirmation annulée. Les horloges de contrôle du scénario de cycle sont
avancées explicitement ; l'installation, le réseau local, les messages de version
et l'activation du service worker restent réels. Le scénario ne déclenche pas
directement `registration.update()` après publication ; il observe l'appel
natif produit par le watcher. Build isolé réussi, empreinte
`44560e918ed373f8cdda8f6244ed5bf3835adba83eefadadb210ca96456cd78d`.

La preuve rouge navigateur pertinente est
`test-results/visual-runs/2026-11-11T12-11-08-265Z-3uMcHc/` : deux appels natifs
au lieu des trois attendus après l'intervalle. Les premiers essais du cycle
laissaient les vérifications natives de démarrage masquer ce défaut ; ils ne
constituent pas une preuve rouge. La première recette élargie donne 5 succès et
2 échecs dans `2026-11-11T12-11-28-056Z-kXIpC6/` : les deux cas de rendu ouvraient
`/live/` (Découvrir) tout en exigeant Mon carnet. Leurs entrées sont désormais
explicitement `/live/carnet`, assertions conservées. Captures finales inspectées
sur mobile ; contrôles ESLint et `git diff --check` réussis.

```console
node --test tests/security/live-update.test.cjs tests/security/service-worker.test.cjs tests/security/live-push-activation.test.cjs
node node_modules/eslint/bin/eslint.js src/live/liveServiceWorker.js tests/security/live-update.test.cjs tests/visual/live-update-lifecycle.spec.cjs tests/visual/live-update.spec.cjs
node scripts/run-visual-tests.cjs --port 8198 tests/visual/live-update-lifecycle.spec.cjs tests/visual/live-update.spec.cjs --timeout 60000 --retry-of test-results/visual-runs/2026-11-11T12-11-28-056Z-kXIpC6
```

Portée : Marketplace et documentation canonique. Pas de changement backend,
Pro, contrat API, droit, schéma, migration, générateur, carnet, abonnement Push,
manifeste, scope ni politique de cache. La revue indépendante en lecture seule
du générateur et du cache n'identifie aucun défaut démontré sur ce déploiement ;
elle ne remplace pas les tests du watcher. Principes LIVE-UX-07/08 appliqués.
Aucune donnée métier réelle ou configuration opérateur pendant les tests.
Les délais CDN, réseau et installation restent distincts de la cadence du
watcher. Aucun déploiement effectué ; recette sur le mobile
concerné encore non exécutée.

## Correctif du 11 novembre 2026 — entrée Live sur Render Static Site

Bases : Marketplace **`7172ac9`**, Projet **`c7ce17e`**. Après confirmation de
l'hébergement Static Site par l'utilisateur, l'entrée Live doit fonctionner
sans migration vers Node. La lecture publique de TEST a montré HTTP 200 sur
`/`, puis `/accueil` côté React, avec surface `COFFRETS` et origine Live dans
le template. La clé serveur seule ne pouvait pas agir sur cet hébergement.

Commit Marketplace regroupant l'entrée statique et les liens Live : **`762b4c8`**.
Commit et push demandés après les vérifications locales.

Les critères **LD-06/07** complètent E73-EVO-LIVE-DOMAINE : React compare
l'origine exacte du template public à l'origine courante et remplace `/` par
`/live/carnet` avant tout montage de mise en page ou tracker. La destination
est locale et fixe, sans query/fragment repris de la racine. Une configuration
absente, invalide, avec credentials ou une autre origine conserve l'entrée
Marketplace. Les liens complets, dont les capacités personnelles, conservent
leurs parcours. Le Static Site continue de servir HTTP 200 et requiert JavaScript.
La redirection HTTP Node reste facultative et séparée ; aucune clé publique ajoutée.

Reproduction avant correction sur la vraie App et un serveur de fixture
statique, sans `server.cjs` : `/accueil` reçu au lieu de `/live/carnet`,
**1 échec attendu** dans Marketplace
`test-results/visual-runs/2026-11-11T11-50-44-964Z-Iz45Bn/`.
Après correction, **2 scénarios navigateur réussis**, à 390 et 1 280 px, dans
`test-results/visual-runs/2026-11-11T11-51-32-686Z-PA5j4E/`.
Même build et même configuration publique sur les deux origines ; HTTP 200
sans redirection serveur, absence de montage du chrome Coffrets à l'entrée
Live, rechargement, Découvrir, inscription avec query/fragment, récupération,
capacité de lot résolue via POST synthétique et retour arrière à la page
précédente vérifiés. L'autre origine conserve l'accueil Marketplace. Captures
mobile et ordinateur inspectées ; serveurs arrêtés et port 8197 libéré.
Empreinte du build isolé :
`2d0933f186c321651c4f59dd71f0a328d419e710cb39689d1cf2e2ec6a1e934f`.

Les **11 tests Node ciblés réussissent**, couvrant nouvelle entrée, refus
d'origines/protocoles/configurations et parcours préexistants concernés. ESLint
des sources et tests touchés ainsi que `git diff --check` réussissent. Commandes :

```console
node --test tests/security/live-entry-routing.test.cjs tests/security/animation-surface-satisfaction.test.cjs tests/security/public-config.test.cjs
node node_modules/eslint/bin/eslint.js src/App.jsx src/services/publicSurface.mjs tests/security/live-entry-routing.test.cjs tests/visual/live-static-entry-hosts.spec.cjs
node scripts/run-visual-tests.cjs --port 8197 tests/visual/live-static-entry-hosts.spec.cjs --timeout 60000 --retry-of test-results/visual-runs/2026-11-11T11-50-44-964Z-Iz45Bn
```

Impacts : Marketplace et documentation canonique uniquement. Aucun changement
backend/Pro, contrat API, permission, schéma, migration, donnée de démonstration,
stockage ou PWA ; les validations précédentes backend/Pro ne sont pas réannoncées
comme nouvellement exécutées. API simulées et aucun dotenv opérateur lu pendant
la recette locale. Les profils communs et le guide décrivent le build Static
Site, `dist`, le fallback Rewrite `/*` vers `/index.html` et le template public
`https://test-live.localeo.city/live/animations/{animation_id}/inscription`.
Le déploiement, la reconstruction distante avec ce template et la recette sur
TEST restent à effectuer ; aucun réglage distant effectué dans ce correctif.
La clôture historique E73 reste conservée.

### Complément du 11 novembre — liens Marketplace vers le domaine Live

**LD-08** : le bouton de l'accueil avait encore un href relatif `/live`. Le
bouton « Ouvrir mon espace » du pied de page ouvrait Découvrir. Les deux commandes
d'ouverture utilisent désormais le même helper de navigation publique et ciblent
directement `/live/carnet` sur l'origine du template Live ; les liens « Les
animations dans Localeo Live » conservent `/live/decouvrir` sur cette origine.
Sans configuration, le repli local reste disponible. Aucun lien de capacité
personnelle n'est déplacé par cette correction.

Rouge navigateur : href `/live` reçu au lieu de l'URL Live absolue, **1 échec
attendu** dans `test-results/visual-runs/2026-11-11T11-54-01-546Z-TR9UTu/`.
Après correction : **2 scénarios réussis**, mobile 390 px et ordinateur 1 280 px,
dans `test-results/visual-runs/2026-11-11T11-54-32-424Z-eKSH7Z/`. Ces scénarios
reprennent toute la recette statique précédente et ajoutent les href des deux
boutons, le lien Découvrir du pied de page et le clic réel du domaine Marketplace
vers Mon carnet sur l'origine Live. Build isolé et API synthétiques ; lint de
l'accueil, App, helpers et tests touchés réussi. Commande :

```console
node scripts/run-visual-tests.cjs --port 8197 tests/visual/live-static-entry-hosts.spec.cjs --timeout 60000 --retry-of test-results/visual-runs/2026-11-11T11-54-01-546Z-TR9UTu
```

Portée toujours limitée à Marketplace et documentation ; aucun nouveau réglage
ni contrat API, migration, stockage ou PWA. Aucun déploiement effectué ; les
versions distantes restent à livrer et vérifier.

## Évolution — E73-EVO-LIVE-DOMAINE (11 novembre 2026)

Bases : Marketplace `6c64ff1`, Backend `03ab603`, Pro `186c73e`, Projet
`cdee5db`. La demande remplace la topologie à deux services publics par un
service/build Marketplace commun et une entrée racine Live configurable.
La précision utilisateur exclut la rétrocompatibilité et les migrations de
domaines, rien n'étant en production. La clôture historique E73 est conservée.

Commits applicatifs : Marketplace **`7172ac9`**, Backend **`9aee34a`**,
Pro **`ce9e187`**. Commit et push demandés séparément après les vérifications locales.

Le serveur construit une liste DNS bornée depuis `LOCALEO_LIVE_ENTRY_HOSTS`
à son démarrage. Une requête GET/HEAD sur `/` du domaine déclaré reçoit 302,
`Cache-Control: no-store` et `Location: /live/carnet`. Query et hôte ne sont
pas reflétés dans la destination. Les autres routes et l'accueil Marketplace
restent servis par le même processus. Aucun accès backend, SQL ou carnet pour
décider de la redirection ; aucune modification du manifeste ou du stockage.
La configuration invalide est refusée et la clé serveur n'est pas publiée dans
`app-config.js`. Les modèles communs prod/TEST sont livrés auprès du serveur.

Les quatre templates Animation et les CORS des exemples backend sont alignés
sur `live.localeo.city` / `test-live.localeo.city`. Le droit de transport cookie
reste limité au portail organisateur. Pro autorise la nouvelle origine exacte
au build ; ses profils runtime ciblent uniquement l'origine de leur environnement.
Aucun contrat API, schéma, jeton, commande, droit métier, migration ou format du
générateur modifié. Les modèles ne changent aucune configuration réellement
déployée. Le [guide E73](../../exploitation/environnements/configurer-epic-73.md#entrée-par-domaine-sur-le-service-commun--11-novembre-2026)
décrit activation et désactivation sur le service existant.

| Critères | Preuve locale |
| --- | --- |
| LD-01/02 | 7 nouveaux tests HTTP + 13 existants réussis, serveur réel : configuration, limites DNS, Host exact/voisin, ports, GET/HEAD, query, méthode, sécurité et clé non publique. Nouvelle attente rouge avant implémentation (200 au lieu de 302, configuration invalide non rejetée). |
| LD-03 | **2 scénarios navigateur réussis**, mobile 390 px et ordinateur 1 280 px : même processus/build, deux domaines simulés, entrée Live, Découvrir et rechargement, inscription ciblée, récupération et véritable accueil Marketplace. Les chemins complets de lots et les assets sont couverts par HTTP. Captures inspectées ; rapport final Marketplace `test-results/visual-runs/2026-11-11T11-29-41-135Z-wO2NpE/`, build `9a8b90cd22c3b845db1a5bff1ed7f08eb69e69445703527e650d77f7cce5f2f6`. |
| LD-04 | **126 tests backend réussis** : liens publics, profils CORS et isolation de session navigateur ; **28 tests Pro réussis**, dont refus TEST/HTTP/port/suffixe/portail et origine runtime explicite. Nouveau domaine refusé au validateur Pro avant correction. |
| LD-04 — build | Build production Pro isolé réussi, 156 modules, vrais plugins/validateur/PWA. Profil synthétique Live seul, quatre flags Finance false et aucun dotenv opérateur ; bundle Live présent et TEST absent, manifeste/worker générés. Artefacts `tmp/live-domaine-pro-build-9f1c3e0e-ac81-4a52-b0fd-b818d81a10fe/`. Avertissement d'import statique/dynamique `ValidationHistory`, sans échec. |
| LD-05 | Périmètre de stockage, permissions et PWA inchangé, confirmé en revue. Aucun transfert ou migration historique implémenté. |

Commandes exécutées dans leurs dépôts respectifs :

```console
node --test tests/server.test.cjs tests/live-entry-server.test.cjs
node scripts/run-visual-tests.cjs --port 8196 tests/visual/live-entry-hosts.spec.cjs --timeout 60000
py -3.14 scripts/validation/test_isolated.py tests/application/services/test_liens_publics_animation.py tests/api/test_marketplace_cors.py tests/security/test_animation_browser_session.py -q --tb=short
node node_modules/vitest/vitest.mjs run --config tmp/live-domaine-pro.vitest.config.mjs --maxWorkers=2
```

Les tentatives navigateur antérieures restent conservées : sélecteurs de fixture
corrigés, puis allocation Windows d'un port refusé par Chromium. L'allocation
de recette utilise désormais un port libre entre 20 000 et 59 999. Ces échecs
du banc ne sont pas comptés comme réussites. Les serveurs de recette sont arrêtés.

La revue indépendante des producteurs, profils, consommateur QR et adaptateur
serveur ne relève aucun défaut concret : origine exacte, refus ciblés, chemin
relatif fixe, bornes, absence de réflexion de paramètres et séparation CORS/cookie.
Cette revue n'a exécuté aucun test et ne remplace pas les résultats ci-dessus.
DNS/TLS, Host effectivement transmis par Render et recette déployée restent
non vérifiés. Aucun rattachement de domaine, configuration d'exploitation,
génération réelle, notification ou déploiement effectué par cette évolution.

## Correctif du 11 novembre 2026 — prochaine action après lancement du tirage

Bases : Backend `ade4b09`, Animation `6555b05`, Projet `93b5430`.
Commits applicatifs : Backend **`03ab603`**, Animation **`2fbeea4`**.
L'animation déjà engagée continuait à proposer « Lancer le tirage » dans son
bandeau. Les lecteurs de pilotage et de résumé utilisaient uniquement les
tirages historiques Coffrets ; ils ne voyaient pas l'opération initiale des
tirages libres. Le détail organisateur ne relisait pas non plus son résumé
après une demande de tirage ou les transitions de son suivi.

La projection backend distingue attente/préparation, blocage et confirmation
du tirage libre, dans le détail, le workflow et les lecteurs de listes
concernés. Une opération existante renvoie vers son suivi ou ses gains, jamais
vers un nouveau lancement. Les phases sont des faits de lecture ; aucun
nouveau statut d'animation ni résultat officiel avant le scellement. Le
parcours Coffrets et ses gains à envoyer restent distincts. Le bandeau relit
la décision backend sur changement réel du tirage et neutralise les actions
périmées pendant une relecture ou son échec.

Reproduction rouge avec la vraie App avant correction frontend : le POST 202
est enregistré, mais l'action suivante « Suivre le tirage » reste absente ;
preuve dans Animation `tmp/draw-next-action-lF8ONY/`. La relecture consécutive
à l'engagement ne doit pas se rattacher à un GET antérieur au lancement ; les
réponses obsolètes et les refus restent séparés d'une réponse fraîche.

Portée : Backend, Animation et documentation canonique. Contrats conservés
en forme, avec valeurs de phase/action explicitées dans le
[protocole](tirage-libre-protocole.md). Aucune nouvelle commande, migration,
configuration, opération batch ni donnée à reprendre. Les règles de tirage,
idempotence et droits restent autoritaires dans leurs services et domaine.
Générateur sans changement de données, formats ou modèles ; les projections
sont recalculées à la lecture. Vérification isolée et API synthétiques, sans
action sur TEST ni interaction avec la session Chrome utilisée en parallèle.

Preuves finales backend : **84 tests réussis, aucun ignoré**, couvrant les
phases/actions de tous les lecteurs concernés, le marqueur `confirmed_at`,
le cas sans gagnant et le parcours Coffrets conservé. Les tests SQL isolés
vérifient la lecture des seuls faits INITIAL, une requête pour 10/25/100
animations et le découpage par tranches de 100 au-delà. Commande :

```console
py -3.14 scripts/validation/test_isolated.py tests/application/services/test_pilotage_tirage_libre_projection.py tests/application/services/test_pilotage_animation.py tests/application/animation_locale/test_workflow_animation.py tests/infrastructure/persistence/test_animation_locale_repositories.py tests/api/test_animation_publication_version.py tests/application/services/test_vision_360_animation.py tests/application/animation_locale/test_supervision_animation.py tests/api/test_epic45_vision_360_animation_api.py -q --tb=short
```

Le groupe d'architecture obligatoire donne **689 réussites** :

```console
py -3.14 scripts/validation/test_isolated.py tests/architecture tests/domain/test_domain_dedicated_classes.py tests/application/use_cases/test_use_case_business_test_coverage.py -q --tb=short
```

La revue indépendante confirme que `CONFIRMEE` sans `confirmed_at` reste
« Tirage à vérifier / Consulter le tirage » ; seule une confirmation officielle
permet « Consulter les gains ». Aucun candidat ni attribution privée n'est
chargé pour établir ces résumés, et aucun changement de schéma OpenAPI public
n'est nécessaire.

Preuves Animation : **308 tests Node**, typage, lint et build complet PWA
isolé réussis. La recette de la vraie App donne **14 scénarios / 194 contrôles
réussis**, à 320 et 1 280 px, dans `tmp/draw-next-action-RhPb1f/` : transitions,
reçu perdu, reprise, erreurs 503/403, réponse/refus tardif et absence de second
POST. Le second rouge `tmp/draw-next-action-cJdVTL/` reproduit spécifiquement
la relecture rattachée au GET antérieur au lancement. Les captures sans erreur
de fixture, `tmp/draw-next-action-2JdI0D/` (**6 scénarios / 80 contrôles**),
confirment le bandeau et le badge « Clôturée » sur mobile et ordinateur.
La phrase d'annonce devient « L’annonce de la date ne déclenche pas le
tirage. », pour rester exacte après lancement. Un dernier build PWA isolé
et **2 scénarios / 28 contrôles** passent dans `tmp/draw-next-action-OATYHv/` ;
les captures à 320 et 1 280 px montrent « Suivre le tirage » avec ce texte.
La recette reste synthétique : le traitement de l'opération sur TEST et les
mesures PostgreSQL en charge ne sont pas vérifiés par ces contrôles locaux.

## Correctif du 11 novembre 2026 — tirage confirmé en attente de traitement

Bases : Backend `3117e50`, Animation `1df45ca`, Projet `93f9e88`.
Commits applicatifs : Backend **`ade4b09`**, Animation **`6555b05`**.
Signalement sur TEST : clôture et demande de tirage, puis « Tirage en cours »
immobile. Le libellé exact provient d'`ExternalPrizesWorkspace` dans le portail
Animation ; le code Live ne contient pas ce libellé. L'animation et les
paramètres hébergés n'ont pas été inspectés ; cette limite empêche d'attribuer
avec certitude le message TEST à un réglage particulier.

Cause démontrée dans le dépôt : le POST organisateur retourne une préparation
durable `EN_ATTENTE / INDEXATION`, mais le worker existant n'est raccordé ni
au catalogue des batchs ni à l'ordonnanceur central. Seuls le CLI ou l'appel
interne explicite pouvaient le faire progresser. Le flag seul ne programme
aucune exécution ; la route interne simule par défaut. L'écran assimilait
l'attente au traitement en cours et ne relisait pas automatiquement son état.

Le raccordement `animations.tirages_libres.traiter` réutilise le service,
les contrôles et les curseurs existants, via `BatchRunner`, chaque minute,
avec JSON `simulation:false, limit:25`. L'API conserve simulation par défaut,
portée `internal:batch`, refus d'une exécution effective avec flag désactivé,
et lancement manuel Admin protégé par CSRF. Seule la confirmation atomique
avec `confirmed_at` rend les résultats et gains visibles dans Live. Aucun
nouveau tirage, changement de population, secret, classement, attribution,
scellement ou droit ; les emails restent distincts du résultat.

L'interface distingue demande confirmée en file, préparation et résultat
confirmé. Son suivi borné (8 cycles maximum en deux minutes, espacés de
15 secondes, jusqu'à 16 GET état/gains en plus de la lecture initiale)
ne fait que lire la même opération et s'arrête sur
échec ou état terminal, avec actualisation explicite ; aucune répétition
automatique de commande, y compris après une réponse incertaine.
L'état est lu avant les gains pour éviter un instantané de gains vide antérieur
au scellement suivi d'un état confirmé : ce mélange pouvait rester affiché
après l'arrêt du suivi. La course est reproduite en rouge dans
`tmp/tirage-workflow-cgY8Lr/` puis vérifiée verte dans
`tmp/tirage-workflow-4PUNdT/`, sans POST supplémentaire.

Reproduction rouge navigateur avant correction : le POST 202 `EN_ATTENTE`
ne donne pas le repère attendu de mise en file ; preuves Animation
`tmp/tirage-workflow-iaaRd2/`. Les preuves finales sont consignées ci-dessous.
Le groupe d'architecture backend obligatoire passe : **689 tests réussis**,
frontières, classes domaine et couverture des cas d'usage comprises.
La recette backend ciblée donne **101 réussites, aucun skip** : pile HTTP
réelle avec SQLite, simulation et refus du flag, clé/scope, Admin manuel/CSRF,
bilan et verrou, ordonnanceur HTTP vers ASGI, cycle borné, domaine du lot libre
et console à 320/1 280 px. Commande :

```console
py -3.14 scripts/validation/test_isolated.py tests/security/test_tirages_libres_batch_http.py tests/infrastructure/scheduler tests/infrastructure/admin/test_batchs_manuels.py tests/security/test_manual_batches.py tests/security/test_animation_batch_http.py tests/application/services/test_traitement_tirages_libres.py tests/domain/animation_locale/test_attribution_lot_libre_dedicated.py --junitxml=.artifacts/tirages-libres-workflow-backend-20261111/junit.xml -q --tb=short
```

Deux échecs attendus avant correction prouvent l'absence du catalogue et de
l'action manuelle. La supervision expose 34 actions, dont 22 techniques, et
35 planifications. La fixture HTTP PostgreSQL existante est adaptée aux tables
et sessions de supervision ; sa suite n'est pas exécutée dans cette recette,
ni les mesures volumétriques PostgreSQL. Le protocole de persistance et de
tirage est inchangé. Les exports OpenAPI sont générés hors ligne, 1 098/80
chemins : seul changement fonctionnel de contrat, l'alternative manuelle
Admin/mode manuel/CSRF sur le batch existant. Aucun DTO organisateur modifié.

Recette Animation finale : **11 nouveaux scénarios réussis** dans
`tmp/tirage-workflow-P9Yovv/report.json`, commande
`node tests/browser/tirage-workflow.mjs`. Parcours demande → indexation →
classement → scellement → confirmation, à 320/390/1 280 px et texte doublé,
borne du suivi et reprise manuelle, onglet masqué, 503, reçu incertain sans
POST automatique, refus/contexte tardif, code/référence de blocage, lecture
des gains après scellement et confirmation désactivée pendant actualisation.
Les **8 scénarios existants / 96 contrôles** tirage, perte de réponse, reçu
absent et zéro candidat réussissent dans `tmp/tirage-existing-GMWfn7/`.
Captures file à 390 px, résultat à 1 280 px et blocage à 390 px inspectées.
Types, lint et build de production PWA isolé réussis
(`tmp/tirage-workflow-production-final/dist`), sans `.env` opérateur.
La suite `pnpm test` est rejouée après la dernière garde : **308 réussites,
aucun skip**. Serveurs arrêtés, port 8186 libéré. Documentation : **97 guides /
1 203 liens**, zéro défaut ; **148 sources exportées** vérifiées.

Portée : Backend, Animation et documentation canonique/OpenAPI technique.
Contrats organisateur et Live inchangés ; aucune modification Marketplace/Pro,
migration ni nouveau flag. Générateur sans impact : aucun modèle, état,
format d'export/restauration ou donnée de démonstration modifié. Tests isolés
et API synthétiques ; aucune exécution hébergée de batch, modification de configuration,
notification réelle ni réparation d'opération sur TEST. Les opérations déjà
engagées peuvent avancer après déploiement si le flag et la planification sont
actifs ; suivre le
[guide de diagnostic](../../exploitation/operations-metier/animation/gerer-tirages-libres-animation.md).

## Correctif du 11 novembre 2026 — carnet conservé jusqu’à archivage

Base Marketplace `3d6d063`, Projet `c68d9af`. Commit applicatif **`35414d5`**.
La demande précise LS-08 : une
inscription reste dans Mon carnet jusqu’à l’archivage de l’animation par
l’organisateur. Le filtre de présentation assimilait `CLOTUREE`, `ANNULEE`
et `ARCHIVEE` et cachait donc trop tôt la vignette. Le producteur privé expose
déjà ces statuts distincts ; sa pagination conserve les participations clôturées.

Le filtre commun du carnet ne retire désormais que `ARCHIVEE`, dans les
projections locales comme actualisées. Les états de clôture, annulation et
résultat restent affichés ; aucun droit de rejouer, valider ou consulter une
ressource refusée n’est accordé. L’archivage modifie seulement la visibilité :
accès personnels stockés et gains restent conservés. Sans statut confirmé,
aucun archivage n’est inventé. Principes LIVE-UX-01/02/04/07 conservés.

Reproduction avant correction : **2 échecs attendus** dans
`tests/security/live-unified-carnet.test.cjs`, pour une inscription clôturée
masquée dans la projection serveur et dans le cache local. Après correction,
les tests de projection et dates de tirage donnent **16 réussites**.
La recette `live-carnet-notifications.spec.cjs` donne **13 réussites**, dont
maintien des inscriptions clôturées/annulées, retrait au passage à `ARCHIVEE`
par actualisation, conservation IndexedDB et gains, à 320/390/1 280 px.
Preuves : Marketplace
`test-results/visual-runs/2026-11-11T09-46-29-378Z-HvCCb8/` ; capture à 390 px
inspectée, statut et lien personnel visibles, aucun débordement horizontal.
Dates annoncées, lectures des nouvelles et acquittements des lots restent
couverts par la même recette. ESLint ciblé et `git diff --check` réussis.
La recette complémentaire `live-unified-carnet.spec.cjs` donne également
**13 réussites** : pagination de 51 accès, identités distinctes, refus,
anonymisation, panne partielle et départ pendant chargement. Preuves dans
`test-results/visual-runs/2026-11-11T09-48-00-882Z-p9jrCK/` ; les builds de
ces deux recettes sont isolés sans configuration opérateur. Bilan : **26
scénarios navigateur réussis**, **97 guides / 1 203 liens** sans défaut et
**148 sources exportées** vérifiées.

Portée : Marketplace et documentation fonctionnelle ; aucun changement
backend, contrat/API, migration, flag ou batch. Générateur sans impact : les
statuts, données, formats et droits restent identiques. Recettes avec API et
données synthétiques ; aucun déploiement ni état de l’environnement hébergé
vérifié. Commit et push demandés, distincts du déploiement.

## Correctif du 11 novembre 2026 — création, envoi et suivi des messages

Bases : Backend `77bfa40`, Animation `fa89df2`, Projet `e8c79d0`.
Commits applicatifs : Backend **`3117e50`**, Animation **`1df45ca`**.
Le signalement concerne un message restant « En attente de démarrage ».
Le diagnostic de code montre que la confirmation place la campagne en état
`PRETE`, mais que les deux services de dépôt Live et de transport Push
n'étaient appelés que par les scripts CLI : aucune route de batch ni
planification centrale ne les raccordait. Un éventuel cron externe et le
message signalé sur l'environnement hébergé n'ont pas été vérifiés.

Les deux services existants sont désormais raccordés à `BatchRunner`, à
l'ordonnanceur et à la console technique. Les routes exigent `internal:batch`
ou le parcours manuel Admin avec CSRF et confirmation. Les flags techniques
restent bloquants avant toute composition du service ; simulation, limites
et historique d'exécution sont conservés. Le domaine reste propriétaire de
l'audience figée, de l'idempotence, des droits, de la fréquence et du débit
unique du quota au premier message Live. Aucun démarrage forcé ni nouvel
envoi automatique depuis l'IHM organisateur.

Le parcours Animation distingue rédaction, aperçu des destinataires,
confirmation et suivi. `PRETE` confirme la mise en file ; `EN_COURS` indique
le dépôt dans Live. La fin du traitement Live ne signifie ni réception Push
ni lecture. Le suivi automatique est borné et ne fait que lire les faits
serveur ; l'action principale et le prochain geste restent explicites.

Reproductions rouges : absence des deux batchs dans le catalogue avant
correction (2 échecs attendus), puis absence de confirmation claire pour
`PRETE/CAPTURE` dans le navigateur à 390 px, preuves Animation
`tmp/communication-workflow-rkpPDR/`. Contrôle d'architecture backend :
**689 tests réussis**, dont frontières, classes domaine et couverture des
cas d'usage. Les **30 tests domaine** de
`tests/domain/animation_locale/test_campagnes_organisateur_dedicated.py`
réussissent également. La recette backend ciblée donne **121 réussites** :
routes et authentification réelles, ordonnanceur HTTP vers ASGI, console
mobile/ordinateur, flags, limites, simulation, verrou commun automatique/manuel,
historisation sans données personnelles, répétition et services de dépôt/transport.
Commande :

```console
py -3.14 scripts/validation/test_isolated.py tests/security/test_communication_animation_batch_http.py tests/infrastructure/scheduler tests/infrastructure/admin/test_batchs_manuels.py tests/security/test_manual_batches.py tests/security/test_animation_batch_http.py tests/application/services/test_execution_campagnes_organisateur.py tests/application/services/test_diffusion_messages_organisateur.py --junitxml=.artifacts/communication-workflow-backend-20261111-batches/junit.xml -q --tb=short
```

La supervision expose désormais 33 actions, dont 21 techniques, et 34
planifications. Les deux vues OpenAPI sont générées hors ligne : 1 098 chemins
backend et 80 chemins Live ; les ajouts sont les deux routes internes et leurs
bilans techniques, sans modification du contrat organisateur.

Recette Animation : **36 scénarios / 684 vérifications** du banc
`tests/browser/campaigns.mjs` réussis (`tmp/campaigns-browser-BZaqYD/`),
**15 scénarios** de `tests/browser/communication-ux.mjs` réussis
(`tmp/communication-ux-kv0AM7/`) et **8 scénarios** du nouveau banc
`tests/browser/communication-workflow.mjs` réussis
(`tmp/communication-workflow-jWn6yF/report.json`). Ces derniers couvrent
création → aperçu → confirmation → `PRETE` → `CAPTURE` → fin Live avec
Push en attente, à 320/390/1 280 px ; programmation en heure de Paris et
invalidation de l'aperçu, zéro destinataire autorisé, résultat incertain sans
réémission automatique, pauses et arrêt sur échec. Le scénario de borne
constate une lecture initiale plus **8 GET automatiques du détail**, aucun
POST ; un rapport est relu uniquement si sa projection change ou sur demande.
Le suivi conserve la hauteur du contenu pendant les lectures. Captures
programmation à 390 px, fin Live à 1 280 px et à 320 px avec texte doublé
inspectées ; aucun débordement horizontal constaté. Typecheck et lint réussis,
ainsi que les **12 tests Node ciblés** campagnes/contrats.
La suite complète `pnpm test` donne ensuite **308 réussites, aucun échec ni
skip**. `pnpm typecheck` et `pnpm lint` réussissent. Le build de production
complet, PWA comprise, est réalisé avec configuration isolée
`configFile:false`, `envDir:false`, sans `loadEnv`, contre l'origine synthétique
`api.test.invalid` ; sortie `tmp/communication-workflow-production-final/dist`.
Les serveurs de recette sont arrêtés. `git diff --check`, les **97 guides /
1 203 liens** (zéro défaut) et les **148 sources exportées** sont vérifiés.

Portée : Backend, Animation et documentation canonique, y compris OpenAPI
technique. Le contrat organisateur et les autres consommateurs restent
identiques. Aucune migration ni nouveau flag ; générateur sans impact :
ni modèle, ni format d'export/restauration, ni données de démonstration ne
changent. Les données de recette et fournisseurs sont synthétiques.
Aucun batch réel, changement de configuration TEST, envoi distant ou
déploiement déclenché. Après livraison, vérifier les flags existants, les deux
planifications et leurs dernières exécutions selon le
[guide d'exploitation](../../exploitation/operations-metier/animation/communiquer-participants-animation.md).
Les campagnes déjà confirmées et dues peuvent alors être traitées sans
recréation ni seconde confirmation ; les anciennes suspensions conservent
leur propre règle de reprise.

## Correctif du 11 novembre 2026 — messages de l'organisation depuis le détail

Base Marketplace `0dd0f70`, Projet `aa10c50`. Commit applicatif `3d6d063`.
La rubrique secondaire pointait
encore vers Réglages, tandis qu’une autre entrée ouvrait les nouvelles de
l’animation. L’utilisateur attend la liste de messages depuis cette rubrique.
Reproduction rouge à 390 px : l’entrée attendue vers les messages est absente,
build Marketplace `test-results/visual-runs/2026-11-11T09-19-48-781Z-mVzaDo`.

L’entrée unique **Messages de l’organisation** réutilise la messagerie filtrée
existante et son indicateur de non-lu. La preuve personnelle est conservée,
avec renouvellement borné et choix silencieux sur une identité de remplacement.
L’ouverture attend cette liaison pour éviter un faux vide. Un échec ne modifie
aucune catégorie et propose un réessai. La messagerie filtrée retire les liens
d’activation, conserve pagination de 25, échappement HTML, lectures explicites
et retour exact ; vide et panne restent dans le périmètre de l’animation.

Portée : Marketplace et documentation. Aucune modification backend, contrat
API, migration, flag ou exploitation batch ; aucune génération/restauration
affectée, les ressources et droits restent identiques. Recettes avec données
synthétiques et API simulées ; réception Push et déploiement hébergé non testés.
Commit et push demandés, sans déclenchement manuel de déploiement.

Recette finale : **8 scénarios navigateur réussis** dans
`test-results/visual-runs/2026-11-11T09-22-28-036Z-I3CYA2/` : parcours complet
à 320/390/1280 px, pagination de 25, messages étrangers exclus, lectures sur
action explicite seulement, retour exact, échec de liaison et renouvellement
401 borné, XSS échappé, texte doublé et vide après panne sans repli global.
Deux compléments donnent **3 réussites chacun** :
`2026-11-11T09-22-37-958Z-cwP3Af` (tombola/chasse, fraîcheur et portée initiale)
et `2026-11-11T09-24-09-738Z-rWqZ7R` (passeport gagnant puis nouvelles/retour,
clavier et thème sombre). Le premier réessai à 390 px réussissait déjà dans
`2026-11-11T09-20-53-618Z-KVfyiQ`, recouvert par la recette finale.

**14 tests Node réussis** (messages et installation), ESLint ciblé et
`git diff --check` réussis. **97 guides, 1 200 liens, zéro défaut ; 148 sources
exportées vérifiées**. Captures finales détail et liste de messages à 390 px
inspectées : contenu attendu, une entrée unique, aucune commande de réglage
dans la vue de cette animation. Aucun test métier backend n’est nécessaire,
puisque ses règles et contrats restent inchangés.

## Correctif du 11 novembre 2026 — avancement homogène des animations

Base Marketplace `006f3e8` et Projet `22b6bfe`, après enregistrement distinct du
correctif des messages organisateur. Commit applicatif **`0dd0f70`**.
Extension de LS-02 selon la demande
utilisateur : même frise pour les quatre moteurs Live, à la place du bloc
« Qualification à compléter ». Le test initial passeport NON_QUALIFIE échoue
avant correction pour absence de la frise attendue ; build et preuves dans
Marketplace `test-results/visual-runs/2026-11-11T09-05-24-439Z-Thewet/`.

Cause : `LiveDrawResult` choisissait un rendu différent selon le type, et le
parent ne transmettait ni projection de jeu ni fraîcheur aux résultats hors
tombola. Le composant, le helper de présentation et les styles sont communs.
Le suivi apparaît une seule fois dans le bloc principal, avant les visites et
activités. Le passeport gagnant garde son accès aux lots visible tôt. Les
suggestions publiques et les liens aux nouvelles/résultats sont conservés.
Les pictogrammes de qualification restent distincts des tampons de visites.

La frise lit les faits existants : 100 % ne qualifie pas, clôture ne signifie
pas tirage réalisé, absence de lot ne signifie pas perte. Hors tirage,
annulation, attribution remplacée, absence de tirage et état inconnu restent
distincts. L'inscription publique en attente de vérification n'est pas
présentée comme confirmée. Aucune frise n'est affichée sans projection ni
résultat personnel. Le contrôle de fraîcheur protège le calendrier et les
liens de gain lors des revalidations/pannes ; le refus retire les données.

Impacts : Marketplace et documentation canonique uniquement. Aucun invariant
métier, contrat/API backend ou consommateur Animation/Pro modifié. Aucun flag,
migration ou nouveau traitement. Générateur sans impact : format, états,
export/restauration et preuves restent les mêmes ; les recettes UI utilisent
des projections synthétiques des contrats existants, sans émission distante.
Principes LIVE-UX-02 à 07 appliqués et référence durable homogénéisée.

Preuves locales : **14 scénarios navigateur réussis** sur les quatre moteurs,
les résultats, les visites et les liens/actions, build
`test-results/visual-runs/2026-11-11T09-08-20-886Z-lyr6vB/`. Le contrôle
adjacent tombola/chasse donne **13 réussites**, build
`2026-11-11T09-08-37-792Z-s9ddyL`. Une première recette du garde de projection
donne **1 réussite** (`2026-11-11T09-10-26-628Z-WG1VI4`). Après la revue, **5 cas
ciblés réussis** (`2026-11-11T09-13-04-907Z-GN4AxL`) vérifient la projection
absente, les thèmes sombres passeport/chasse avec contraste des textes ≥ 4,5,
la clôture sans qualification et le texte à 200 %. Ces rejeux recouvrent les
cas initiaux ; ne pas les additionner comme des scénarios distincts.

L'inspection visuelle du texte doublé a motivé le retour à la ligne intrinsèque
des étapes, puis le bornage des connecteurs à leur cellule. La frise conserve
quatre étapes et se replie quand la largeur des mots l'exige. Le dernier microfix
est vérifié par **1 scénario réussi**, build
`2026-11-11T09-15-22-334Z-nhM2Jx` : mots non coupés, connecteurs bornés et QR
au clavier. Les captures finales passeport 390 px et 320 px/texte 200 % ont été
inspectées par l'intégrateur et l'agent de recette ; rendu conforme.
Les 5 tests Node
de traduction des faits et ESLint ciblé sont réussis ; `git diff --check` aussi.
Revue indépendante : deux réserves sur le contraste et la qualification après
clôture identifiées, corrigées et levées. Aucun test du backend n'est requis
par ce changement de présentation ; sa logique et ses contrats sont inchangés.
Documentation : **97 guides, 1 200 liens, zéro erreur ; 148 sources exportées
vérifiées**. Recettes avec API simulées et données synthétiques ; aucun contrôle
sur téléphone physique ni déploiement hébergé attesté. Les serveurs de recette
8176/8178 sont arrêtés. Commit et push demandés, sans déclenchement manuel de
déploiement. La publication inclut le correctif précédent des messages, dont
la migration v308 doit précéder la livraison Backend/Marketplace.

## Correctif du 11 novembre 2026 — messages organisateur par catégorie Animations

**E73-COR-MESSAGES-ANIMATION**, critères MA-01 à MA-06 dans la
[spécification](modules-souscriptions-import-communication.md). Base locale :
Backend `14d31aa`, Marketplace `ab77213`, Projet `d9c7c12`, plus ce correctif.
Commits enregistrés à la demande de publication du correctif suivant : Backend
`77bfa40`, Marketplace `006f3e8`, Projet `22b6bfe`. Le déploiement et l'envoi
réel restent distincts de cette publication Git.

La projection d'audience, le dépôt et chaque transport utilisent désormais
la catégorie ANIMATION d'une installation active personnellement liée par un
accès valide. L'ancien accord individuel ne peut ni autoriser un message quand
tous les appareils refusent cette catégorie, ni bloquer un utilisateur qui l'a
activée. Le dépôt Live n'exige aucun abonnement Push. Chaque appareil doit en
plus disposer de son abonnement actif pour recevoir un Push. Le retrait est
revérifié sous verrou avant transport. Une campagne passée n'est pas rejouée et
une nouvelle liaison postérieure au message n'ouvre pas son ancien Push. Une
intention encore en attente sur une liaison préexistante utilise en revanche le
choix courant de l'appareil ; aucune date d'activation de catégorie n'est créée.

Le domaine conserve la décision de dépôt ; les adaptateurs SQL projettent les
faits, et l'interface renvoie vers **Réglages → Animations**. Le raccord personnel
de la participation subsiste sans accord ni demande de permission navigateur.
Les reçus et messages historiques restent consultables ; l'ancienne commande
de préférence répond 409 après vérification de l'accès, avec le lien des réglages.
Les anciens suivis dont le pointeur token est NULL gardent la preuve personnelle
explicite ; un pointeur non NULL incohérent est refusé. Les lectures verrouillées
sélectionnent au plus un témoin autorisant par participant plutôt que tout son
historique d'appareils ; l'agrégat Push reste indépendant de ce témoin.

Migration additive **`v308_messages_organisateur_categorie_animation.sql`** :
origine d'autorisation distinguée entre ancien accord et politique catégorie,
sans modifier les préférences existantes. Appliquer la migration avant le
Backend, puis publier Marketplace. Contrats OpenAPI E41/E42 régénérés hors ligne.
Aucun contrat embarqué Marketplace de ce périmètre, nouveau flag, rotation de
clé ou reprise des campagnes passées. Animation et Pro sans impact applicatif.
Les quotas, fréquences, audiences, unicités et politique de conservation restent
ceux des services existants.

Reproduction initiale : quatre tests ciblés échouaient, dont l'ancien accord
autorisant un message avec ANIMATION désactivée et l'ancienne commande permettant
encore une préférence par participation. Les tests de contrat OpenAPI et de
réponses Animation sont réussis : **15 tests**. Les preuves mobiles, SQL et de
démonstration sont détaillées ci-dessous à la fin de la recette locale.

Limite identifiée dans la suite complète de démonstration PostgreSQL jetable :
**3 réussites, 7 échecs**, sans skip. Les sept échecs surviennent dans le scénario
CRM ordinaire, avant l'étape Communication : les anciennes fixtures Annecy
(`74010`) enfreignent la restriction Nouvelle-Aquitaine du domaine CRM.
Les fichiers CRM concernés ne sont pas modifiés par ce correctif. Rapport :
Backend `tmp/organisateur-categorie-demo-20261111-final/results.xml`.
La recette Communication utilise désormais une commune synthétique de Bordeaux
pour traverser le générateur complet avec la règle CRM effective, sans la
contourner. La suite globale n'est pas déclarée verte.

Recette Communication corrigée : **1 test PostgreSQL réussi, zéro skip**,
rapport `tmp/organisateur-categorie-demo-20261111-final/communication-final.xml`.
Le générateur complet dépose un message sans ancienne préférence, avec une
installation synthétique liée, catégorie ANIMATION active et zéro abonnement
Push. Instantané et restauration gardent installations, preuves, messages et
reçus ; une nouvelle installation relit et marque le message sans Push. Les
contraintes différées sont vérifiées explicitement avant le TRUNCATE dans la
transaction de la fixture. Un avertissement SQLAlchemy de réflexion reste
présent. Les deux PostgreSQL jetables de cette recette ont été arrêtés.

Contrôles Backend : **701 tests réussis** pour architecture, classes dédiées,
couverture des cas d'utilisation et unités du scénario Communication.
**107 tests réussis** pour SQL messages/campagnes, catégorie, services, domaine,
contrats API/Live et performance ; après la dernière garde de transport,
**rejeu de 4 tests réussi** sur les liaisons postérieures au message et le
bornage, recouvrant partiellement ce lot. La revue indépendante a levé les deux réserves
initiales sur le bornage et les anciens suivis ; aucun défaut concret restant
identifié dans son périmètre. Les mesures locales N/10N conservent une page de
100, une requête de lecture et trois avec verrous ; budget p95 500 ms respecté.
Rapports Backend `.artifacts/messages-organisateur-categorie-performance-100.json`
et `-1000.json`. Cela ne constitue pas une qualification du trafic réel.

Limite de charge complémentaire : la recette mixte à 10 000 participants
(campagne, import commerçants, export et tirage) échoue sur le worker Import,
statut `ECHEC_TECHNIQUE_REPRENABLE` au lieu de `TERMINE`. La préparation de la
première page de messages et le tirage réussissent. La cause du refus d'import
n'est pas déterminée ; les tentatives de diagnostic réduites rencontrent les
prérequis de la fixture avant d'atteindre cet import. Les services et le dépôt
d'import restent identiques à HEAD. Cette recette élargie n'est pas verte et
aucune dette antérieure n'est affirmée sans preuve de reproduction de référence.

Documentation : **97 guides, 1 198 liens, zéro erreur ; 148 sources exportées
vérifiées**. Recette limitée aux données synthétiques et API locales ; aucune
réception Android réelle ou configuration hébergée n'est attestée.

Marketplace final : **7 scénarios navigateur réussis**, build isolé
`test-results/visual-runs/2026-11-11T09-00-27-540Z-0KQdE8/`, à 320/390/1280 px
et texte à 200 %. Réglage unique Animations, liaison personnelle, absence de
requête d'accord historique ou de permission Push, refus 503 avec réessai
explicite, renouvellement 401 borné et catégories désactivées sur la nouvelle
identité, pagination/échappement des messages et lecture explicite vérifiés.
Captures détail/réglages 390 inspectées par l'intégrateur ; captures desktop et
texte agrandi inspectées par l'agent frontend. **18 tests Node réussis** ; ESLint
sur `src` et les tests modifiés réussi. Le lint global échoue sur un accès
`EPERM` à `output/bum-politique/pytest-approval-1` ; il n'est pas déclaré réussi.

Le complément navigateur antérieur au durcissement du renouvellement 401 donne
**69 réussites et 2 échecs sur 71** : l'un attendait les nouvelles catégories sur
l'ancien build, l'autre concerne l'ordre clavier d'une chasse à 390 px. Ce
dernier passe inchangé au réessai ciblé du build final
`2026-11-11T08-57-18-983Z-WtY65k` ; son origine intermittente reste à qualifier,
sans preuve de baseline antérieure. Deux compteurs de liaison échouaient aussi
dans ce premier run ciblé : la fixture semait le carnet avant la fin de création
du shell ; l'attente de la première lecture stabilise les 7 scénarios finaux en
gardant leurs assertions exactes. Les serveurs locaux 8176/8177 sont arrêtés.

## Correctif du 11 novembre 2026 — responsable identifié sur la liste des souscriptions

Commit applicatif : Backend `14d31aa`. Commit et push demandés le 11 novembre
avec le raccord modules/utilisateurs et le correctif de préférences Push Live
Marketplace `ab77213`. Déploiement et recette sur comptes TEST restent distincts.

Base Backend `f449594` avec changements locaux antérieurs conservés. La liste
ne signalait pas les organisations encore sans responsable ; la recherche du
droit Communication obligeait à ouvrir les fiches une à une. Reproduction
navigateur avant correction : colonne de responsabilité absente (zéro au lieu
d’une). La nouvelle colonne distingue Oui, Non à identifier et information
indisponible ; le lien ouvre la vérification existante avec organisation
préselectionnée et section de responsabilité dépliée, sans écriture.

`node tests/browser/souscriptions-responsable-erp.cjs` : **réussi à 320 et
1280 px**. Absence mise en évidence, responsable présent, ancien contrat,
recherche/statut conservés en pagination, organisation secondaire ciblée,
section ouverte et absence d’action sans capacité Accès partenaires. Aucune
commande de désignation émise. Captures inspectées dans le backend :
`.artifacts/souscriptions-responsable/2026-11-11T08-24-00-973Z/`.
Recette avec composants réels et API synthétiques, sans compte distant.

Backend : runner isolé Python 3.14,
`tests/application/test_souscriptions_regressions.py -k test_erp -q --tb=short` :
**10 réussis**, dont 7 nouveaux cas. Responsable absent, gestionnaire seul,
responsable suspendu/révoqué ou d’une autre organisation, rôle actif sur une
autre commune, pagination, filtres, périmètre et commandes inchangées couverts.
Reproduction initiale : six cas échouaient sur le champ `responsableIdentifie`
absent. `tests/security/test_souscriptions_responsable_postgres.py` sur PostgreSQL
18 jetable, option `--postgres-test-url` explicite : **1 réussi, aucun skip**.
À 100 puis 1 000 souscriptions, **2 requêtes / 25 résultats**, p95 local
**37,03 / 39,61 ms** sur 10 lectures ; plan borné à 25, aucun membre hydraté.
Rapport : `.artifacts/souscriptions-responsable/backend/performance.json`.
PostgreSQL arrêté après recette ; ces mesures ne qualifient pas le trafic réel.

Non-régression : tests API commercial et délégation ERP, **3 réussis** ;
architecture et recensements, **689 réussis** ; navigation ERP, **26 scénarios
réussis**, et habilitations à 320/390/1280 px réussies. Revue indépendante sans
blocage. Documentation : **97 guides, 1 196 liens, aucun défaut ; 148 sources
exportées vérifiées**.

Limite de suite élargie : le fichier complet de régressions souscriptions donne
**34 réussites et 13 échecs**. Les mêmes 13 échecs sont reproduits avec le module
`gestion_erp.py` de `HEAD` chargé en mémoire, sans réécrire l’arbre de travail :
la fixture SQLite ne fournit pas `pg_advisory_xact_lock_shared`, puis les parcours
d’activation et invitations échouent en cascade. Preuve locale conservée dans
`.artifacts/souscriptions-responsable/backend/test_baseline_erp.py`, runner isolé
avec `-k "not test_erp_liste_souscriptions"` : **27 réussites et 13 échecs**.
Aucune assertion affaiblie, aucun skip ajouté ; la suite complète n’est pas verte.

Impacts : projection de lecture ERP, interface, spécification et guide. Le sens
de responsable identifié réutilise la désignation active de l’équipe, sans changer
le domaine. API interne enrichie de deux champs, sans nouvelle route ni schéma
OpenAPI déclaré ; aucun contrat Animation/Pro/Live modifié. Générateur et
restauration inchangés : aucun modèle ou format de données nouveau. Aucune
migration, attribution réelle, réparation de TEST ou publication effectuée.

## Correctif du 11 novembre 2026 — gérer les utilisateurs après un ajout de module

Commit applicatif : Backend `14d31aa`, publié avec le signalement des responsables
manquants à la demande de commit et push du 11 novembre.

Base testée : Backend `f449594`, Projet `97d48cb`, plus modifications locales.
La fiche des modules présentait les droits commerciaux sans accès aux utilisateurs
concernés. Reproduction navigateur sur l’asset `modules-commerce.js` de la base,
après octroi d’un module : absence du point d’entrée « Utilisateurs et autorisations ».

Chaque module propose désormais la lecture paginée de l’équipe de l’organisation
issue de la souscription, puis la fiche individuelle préselectionnée dans cette
organisation. La modification réutilise les commandes existantes ; rechargement
de la fiche et retour aux modules conservent le contexte. La revue indépendante
a aussi vérifié la publication de l’asset et la séparation des capacités Finance
et Accès partenaires. Les autorisations personnelles restent distinctes des droits
commerciaux ; aucun droit n’est distribué automatiquement par un octroi.

Preuves locales : `tests/api/test_erp_animation_equipe_shell.py` et
`tests/api/test_erp_perimetres_asset.py` via runner isolé Python 3.14 : **13 réussis**,
dont parcours récursif des imports JavaScript par la route réelle d’assets.
`node tests/browser/epic73-modules-ux.cjs` et
`node tests/browser/habilitations-animation-erp.cjs` : **réussis** à 320/390/1280 px,
avec API synthétiques et sans compte distant.

`node tests/browser/modules-utilisateurs-erp.cjs` : **réussi à 320 et 1280 px**.
Parcours octroi → utilisateurs → organisation secondaire hors première page →
ajout Import → retour → retrait Communication conservant Import ; les écritures
ciblent le seul membre choisi. Rechargement et retour conservent le contexte.
Pagination remplaçant la page, état vide, erreur/reprise, refus de capacité sans
lecture d’équipe, expiration avec réponse tardive et paramètres UUID sont vérifiés.
Rapport et captures examinées :
`.artifacts/modules-utilisateurs-erp/test-2026-11-11T03-04-53-778Z/` dans le backend.
Recette avec API simulées ; ni téléphone physique ni compte TEST hébergé utilisés.

Architecture : runner isolé, `tests/architecture`,
`tests/domain/test_domain_dedicated_classes.py` et
`tests/application/use_cases/test_use_case_business_test_coverage.py` :
**689 réussis**. Documentation : `check_guidance.py`, **97 guides, 1 196 liens,
aucun défaut** ; `sync_documentation.py --check-sources`, **148 sources vérifiées**.

Impacts : ERP/backend, spécification, guide et recette d’exploitation. Aucun
contrat API métier, règle de domaine, schéma ou consommateur Animation/Pro/Live
modifié ; aucune migration, donnée générée ou procédure de restauration affectée.
Les tests utilisent des fixtures synthétiques existantes et nouvelles. Aucun
déploiement, attribution réelle ni réparation de données effectués.

## Évolution — E73-EVO-HABILITATIONS-ERP, 11 novembre 2026

Périmètre : [HA-01 à HA-07](perimetres-parcours-saas.md#évolution-du-11-novembre-2026--e73-evo-habilitations-erp).
Bases : Backend `c6a4c2b`, Projet `d2a70ba`. Spécification, implémentation,
commit et push demandés. Les changements locaux préexistants de l’outillage
Codex ne font pas partie de cette livraison.
Commit applicatif correspondant aux preuves : Backend `f449594`.

La fiche ERP Accès partenaires présente les habilitations avant les informations
de connexion. Le choix d’organisation inclut les appartenances inactives ; la
lecture distingue rôle, permissions effectives par commune, dates et trois
autorisations complémentaires. Les modifications sont motivées et confirmées,
avec reprise de la même commande après réponse réseau perdue.

La nouvelle commande interne appelle une transition explicite de
`EquipeOrganisation`, sans emprunter l’identité d’un responsable du portail.
Les protections du dernier responsable, des communes validées, des versions et
du périmètre ERP sont conservées. La revue indépendante a fait préciser la
conservation des permissions et échéances historiques lors d’une modification
des seules autorisations, ainsi que l’affichage des organisations inactives.

Le contrat OpenAPI a été régénéré hors ligne par
`py -3.14 scripts/documentation/generate_epic41_openapi.py` : **1 096 routes**.
L’export intègre aussi les routes de supervision Web Push déjà présentes dans
le backend depuis la livraison précédente, qui manquaient dans l’instantané
documentaire ; aucune fonction Web Push n’est modifiée par cette évolution.
`py -3.14 scripts/validation/test_isolated.py tests/scripts/test_generate_openapi_documentation.py tests/security/test_internal_openapi_protection.py -q --tb=short`
: **10 tests réussis**.

Contrôles d’architecture :
`py -3.14 scripts/validation/test_isolated.py tests/architecture tests/domain/test_domain_dedicated_classes.py tests/application/use_cases/test_use_case_business_test_coverage.py -q --tb=short`
: **689 tests réussis**. Le domaine conserve les règles de modification ; la
nouvelle projection et la coordination transactionnelle restent dans l’application.
Non-régression du shell : `node tests/browser/erp-menu-ux.cjs`, **35 scénarios**,
et `node tests/browser/erp-page-template.cjs`, **24 scénarios**, réussis.

| Critères | Preuves de comportement |
| --- | --- |
| HA-02/03/04/05 | Runner isolé Python 3.14 : `tests/domain/identite_acces/test_equipe_organisation_dedicated.py`, `tests/application/services/test_equipes_animation.py`, `tests/api/test_equipes_animation_api.py`, `tests/security/test_habilitations_animation_erp_access.py`, `tests/security/test_habilitations_animation_erp_postgres.py`, `tests/security/test_equipes_animation_postgres.py` avec `--postgres-test-url postgresql+psycopg://audit_test@127.0.0.1:55488/localeo_audit_test -q --tb=short` : **75 réussis**, aucun skip. Gardes réelles ERP/CSRF, dernier responsable, cible étrangère, audit et rollback, rejeu, version, dates/permissions conservées, autre organisation et ses sessions préservées. |
| HA-01/04/07, dernière révision | Même runner, fichiers domaine équipe et PostgreSQL habilitations ERP : **36 réussis** après compactage de l’empreinte du périmètre dans le curseur. Cible au-delà de 25 membres incluse au succès et au rejeu ; absence d’habilitation non convertie en nouvel accès ; curseur lié au périmètre même avec plus de 100 communes. Ce passage recouvre une partie des 75 tests, il ne s’y additionne pas. |
| HA-06, accès historiques | Runner isolé : `tests/api/test_acces_animation_erp.py`, `tests/domaine/test_gestion_acces_animation.py`, `tests/application/identite_acces/test_gestion_acces_animation_reset.py` : **5 réussis**. |
| Générateur | Runner isolé : `tests/security/test_demo_equipes_animation_postgres.py` avec `--postgres-test-url postgresql+psycopg://audit_test@127.0.0.1:55488/localeo_audit_migrations_test -q --tb=short` : **1 réussi** sur base dédiée créée pour le contrôle, migrations et restauration incluses. Le premier passage sur la base de tests ordinaire ignorait ce scénario faute de base de migrations vide ; ce prérequis a ensuite été satisfait. Avertissement SQLAlchemy de réflexion de `dialect_options` dans `scripts/demonstration/database.py:79`, sans échec. |

Recette navigateur finale :

| Critères | Preuves de parcours |
| --- | --- |
| HA-01 à HA-07 | `node tests/browser/habilitations-animation-erp.cjs` : réussi à **320, 390 et 1280 px**. Synthèse, dates Paris, périmètre, pagination bornée et erreur préservant la saisie, rôle/autorisations, confirmation et rejeu exact, conflit et erreur 422 sans perte de saisie, dernier responsable, suspension, expiration de session. Aucun repli vers une édition historique après échec de lecture ; filtrage historique, abandon explicite des saisies et relecture de version fraîche. |
| Non-régression équipes | `node tests/browser/equipes-animation-erp.cjs` : réussi à **2 largeurs**, validation et reprise des responsabilités conservées. |
| Navigation et dossier | `node tests/browser/animation-navigation-erp.cjs` : **26 scénarios réussis** ; `node tests/browser/gestionnaire-souscription-ux.cjs` : **63 scénarios réussis**. |

Rapport final et captures hors Git :
`.artifacts/habilitations-erp/ui/2026-11-11T02-56-29-075Z/report.json`.
Les captures mobile et ordinateur ont été inspectées : cases alignées, actions
tactiles, formulaire lisible et focus visible sous l’en-tête fixe. La recette
vérifie aussi le texte agrandi à 200 % par script et le clavier. Les API sont
simulées avec les vrais composants ERP ; le shell est vérifié séparément.
Ce contrôle ne remplace pas une recette sur téléphone physique, avec lecteur
d’écran humain ou sur l’environnement TEST déployé.

Contrôles documentaires : `py -3.14 scripts/check_guidance.py` et
`py -3.14 scripts/sync_documentation.py --check-sources` réussis : **97 guides,
1 196 liens, aucun défaut ; 148 sources vérifiées**.

La mesure finale se trouve hors Git dans
`.artifacts/habilitations-erp/backend/7ad7f4e2d0e4467383b2ce8268cfb7c1/performance.json`.
Avec 100 puis 1 000 appartenances, une page exige **1 requête**, le scénario
mixte lecture/écriture **42 requêtes constantes**. p95 lecture **26,67 / 41,59 ms**,
p95 mixte **310,55 / 240,40 ms**, sous le budget local de 500 ms. Ces mesures
sur poste Windows/PostgreSQL 18, pendant des recettes locales concurrentes,
ne constituent pas un SLA de production.

Impacts : backend, ERP, contrat documentaire, guide utilisateur et procédure
d’exploitation. Aucun contrat du portail Animation/Pro/Live n’est modifié.
Aucune migration, nouvelle table, variable, tâche ou attribution de capacité :
les appartenances, reçus et audits existants sont réutilisés. Les données du
générateur utilisent les mêmes circuits ; les nouvelles situations sont
couvertes par les fixtures synthétiques. Recette navigateur avec API simulées,
tests de persistance sur PostgreSQL jetable ; aucune modification d’un compte
réel ni envoi externe. Déploiement et recette TEST restent distincts de ces
preuves locales ; la clôture historique E73 est conservée.

## Évolution — E73-EVO-MODULES-ERP-UX, 11 novembre 2026

Périmètre : [MU-01 à MU-06](modules-souscriptions-import-communication.md#évolution-du-11-novembre-2026--e73-evo-modules-erp-ux).
Bases : Backend `63abb86`, Projet `01bf8ab`. La demande autorise l’implémentation,
le commit et le push. Les modifications préexistantes de l’outillage Codex dans
le projet restent hors de cette livraison.
Commit applicatif correspondant aux preuves : Backend `c6a4c2b`.

La gestion ERP présente désormais une synthèse de souscription puis trois
sections de modules. Chaque section distingue état global, compteur d’usage
et droits individuels. Les dates et quotas personnalisés sont dépliables ;
modifier et retirer un droit restent des décisions distinctes et motivées.
Le raccourci Supervision rejoint le choix de souscription existant. Le retour
vers le dossier conserve son identifiant commercial, distinct de l’identifiant
de période utilisé pour gérer les modules.

| Critères | Preuves locales |
| --- | --- |
| MU-03/04/05, contrats conservés | `py -3.14 scripts/validation/test_isolated.py tests/api/test_modules_plateforme_api.py tests/api/test_modules_dates_contract.py tests/domain/abonnements_plateforme/test_modules_acquis_dedicated.py -q --tb=short` : **26 réussis**, 3 tests API nécessitant PostgreSQL rejoués ensuite. |
| MU-03/04/05, API | `py -3.14 scripts/validation/test_isolated.py tests/api/test_modules_plateforme_api.py --postgres-test-url postgresql+psycopg://audit_test@127.0.0.1:55488/localeo_audit_test -q --tb=short` : **3/3 réussis** sur PostgreSQL 18 local jetable, arrêté après exécution. Aucun des 29 tests distincts ne reste ignoré. |
| MU-03/05/06, non-régression | `node tests/browser/epic73-modules-erp.cjs` : **réussi à 320 et 1280 px**, dates Paris depuis New York, horaires ambigus refusés, conflit conservant la saisie, réponse perdue et reprise avec même corps/clé, conditions historiques, compteur indisponible, catalogue et remboursement. |
| MU-01 à MU-06, parcours | `node tests/browser/epic73-modules-ux.cjs` : **réussi à 320, 390 et 1280 px**. Lien commercial et retour avec identifiants distincts, octroi par défaut, modification conservant les deux limites d’essai Communication, Import inchangé, retrait ciblé et droits du forfait conservés. Pagination indépendante de l’état global, lecture seule, expiration avec lecture/mutation tardive, historique à la demande, clavier et cibles principales d’au moins 44 px. |
| MU-01/06, shell ERP | `node tests/browser/erp-menu-ux.cjs` : **35 scénarios réussis** ; `node tests/browser/erp-page-template.cjs` : **24 scénarios réussis**. Navigation, droits, clavier, titre, retour, actions, largeurs et texte agrandi. |

La revue indépendante du diff et des captures ne relève plus de blocage.
Elle a fait préserver les droits `ANIMATION` dans la section du forfait et
préciser le retrait lorsqu’un autre droit demeure actif. L’action d’octroi
est accessible en tête, avec focus sur le choix de module ; l’historique se
déplie en un clic. Les captures à 320/390/1280 px ont été inspectées, ainsi
que le texte agrandi par JavaScript à 320 px et le zoom CSS à 1280 px. Ces
simulations ne constituent pas une recette sur appareil physique ou avec un
lecteur d’écran humain ; les pseudoéléments des tableaux mobiles ne sont pas
agrandis par le script de taille de texte.
Le rapport final et ses huit captures sont conservés hors Git dans le backend,
`.artifacts/modules-erp-ux/2026-11-11T02-40-26-845Z/`. La recette finale vérifie
aussi la reprise après une réponse 503 de l’historique et l’absence de nouvelle
lecture lors de sa réouverture après succès.

Contrôles documentaires : `py -3.14 scripts/check_guidance.py` et
`py -3.14 scripts/sync_documentation.py --check-sources` réussis ; **97 guides,
1 194 liens, aucun défaut ; 148 sources vérifiées**.

Les recettes navigateur utilisent les vrais assets ERP et des API synthétiques,
sans compte ni donnée distants. Les tests API et domaine vérifient les contrats
et règles conservés ; le navigateur vérifie leur présentation et les commandes
émises, sans prétendre remplacer une recette hébergée.

Impacts : ERP servi par le backend, documentation E73 et guide de prise en main.
Aucune règle métier, API ou structure de données modifiée ; aucun changement
dans Animation, Pro ou Live. Sans migration, flag ni adaptation du générateur,
qui utilise les mêmes données et interfaces. Les lectures de droits et de
décisions restent paginées à 25, l’historique est chargé à la demande. Pas de
nouvelle requête SQL ni de recalcul côté navigateur. Les contrôles architecture
Python ne sont pas relancés pour cette évolution exclusivement JavaScript/CSS.
Le backend reste à déployer selon la procédure habituelle ; aucune opération
sur TEST ou production n’est attestée ici. La clôture historique E73 est conservée.

## Évolution — E73-EVO-PRORATA-MODULES, 11 novembre 2026

Périmètre : [PM-01 à PM-04](modules-souscriptions-import-communication.md#clarification-du-11-novembre-2026--e73-evo-prorata-modules),
précisant CA-38 et préservant CA-54. Bases : Backend `4631596`, Animation
`683b5f2`, Projet `0044254`. Commit et push explicitement demandés. Les
modifications locales préexistantes de l'outillage Codex restent séparées.
Commits applicatifs correspondant aux preuves ci-dessous : Backend `b8871e8`,
Animation `fa89df2`.

Le calcul de prorata existait : douze segments mensuels civils, arrondi HT au
centime et quota chasse au supérieur. Le catalogue annonce maintenant le tarif
de référence annuel et la fin commune ; devis/commande distinguent référence
annuelle acquise, HT de la période, TTC et dates. L'affichage ne recalcule aucun
montant. Les anciennes lignes sans référence annuelle complète restent lisibles.
Le renouvellement présente une nouvelle période complète.

La revue indépendante a identifié une incohérence supplémentaire : publication
possible d'un module pour une durée autre que 12 mois, alors que le calcul est
annuel. PM-04 ferme ce cas dans le domaine à la publication et au nouveau devis.
Les onze tests de refus échouaient avant correction (absence d'exception), puis
réussissent. Une seconde revue a validé cette correction et la préservation des
conditions déjà acceptées. Aucun prix, droit ou paiement historique modifié.

| Critères | Preuves locales sur l'arbre livré |
| --- | --- |
| PM-01/02 | `node --test tests/commercial-summary.test.mjs tests/modules-http-contracts.test.mjs tests/animation-cancellation-contract.test.mjs` : **6/6** réussis ; montants serveur, instantané annuel, fallback historique et contrats stricts. |
| PM-01/02 | `MODULES_CASE=purchase` puis `MODULES_CASE=renewal`, avec `node tests/browser/modules.mjs` : **8 scénarios** réussis (1280, 390, 320 px et texte 200 %), **212 assertions comptées**, plus attentes d'affichage ; achat/devis/commande/paiement simulé et renouvellement distincts. Capture commande mobile 390 px inspectée. |
| PM-03/04 | Runner isolé Python 3.14 : `tests/domain/abonnements_plateforme/test_prorata_commercial.py`, `test_devis_commercial.py`, `test_modules_acquis_dedicated.py`, puis `tests/infrastructure/paiement/test_commerce_abonnements_gateway.py` : **58/58** réussis. Trois modules, demi/quart/année et mois incomplet, fins de mois/bissextile, arrondis, quotas, expiration, durée de référence, TTC Checkout. |
| PM-03/04 et générateur | `py -3.14 scripts/validation/test_isolated.py tests/security/test_commerce_droits_integration_postgres.py tests/security/test_commerce_abonnements_postgres.py tests/integration/test_demo_modules_abonnements.py -q --tb=short --postgres-test-url postgresql+psycopg://audit_test@127.0.0.1:55488/localeo_audit_test` : **22/22** réussis, aucun skip ; cluster PostgreSQL 18 local jetable. Factures, droits/quotas et échéances, refus sans nouvelle version, répétition/concurrence/reprise financières et raccord du générateur. |
| Architecture | Runner isolé : `tests/architecture tests/domain/test_domain_dedicated_classes.py tests/application/use_cases/test_use_case_business_test_coverage.py` : **687/687** réussis après la correction PM-04. |

Animation : `pnpm typecheck`, `pnpm lint` et build applicatif isolé
`node scripts/build-generation-tests.mjs` réussis. Aucune configuration opérateur
chargée ; ces preuves ne sont pas un build de déploiement avec configuration cible.
Le navigateur utilise des API fictives, les tests de paiement un fournisseur
factice. Aucune commande réelle ni communication externe envoyée.
La vérification du générateur est ciblée sur les modules ; le cycle complet de
génération/dump/restauration n'est pas relancé pour ce contrôle sans changement
de schéma ni du générateur.

Impacts : Backend et Animation, documentation canonique/guide et fixtures.
Formats des API et contrats embarqués inchangés : validation métier supplémentaire
avec codes d'erreur existants. Pas de migration, flag, requête supplémentaire,
nouveau batch ni recalcul des commandes. Les autres applications ne consomment
pas ce parcours d'achat. Le générateur ne publie pas de tarif de module non annuel
et conserve ses interfaces ordinaires. Livrer backend et frontend selon la
[procédure](../../exploitation/environnements/configurer-epic-73.md), puis vérifier le
parcours sur TEST. Aucun déploiement ou contrôle sur un compte distant n'est
attesté par ces tests locaux. Clôture historique E73 inchangée.

## Correctif — chargement Communication, 11 novembre 2026

Signalement sur TEST : l'ouverture de Communication pour « TEST2-Tombola
Delphine-05/11/2026 » affiche « Chargement impossible », puis demande de vérifier
le message et sa programmation. Bases locales : Animation `5308a92`, Backend
`4631596`, Projet `93a1ce0`. Le compte et les données distantes n'ont pas été
consultés ; la version réellement déployée reste à vérifier.

Cause reproduite : `httpClient.get` ajoutait `moteurs_supportes` à toutes les
sous-ressources d'animation, dont `campagnes-organisateur`. Le producteur
`campagnes_organisateur_api.lister` refuse les paramètres hors de sa liste
fermée, avec une réponse 422. Le test traversant le client HTTP réel échouait
avec cette réponse avant correction et réussit après correction.

La négociation des moteurs est limitée aux routes qui la prévoient. Les
catalogues, fiches, recherche/synthèse, participants paginés/compteurs et
lots/contact publics la conservent. Les erreurs de lecture Communication
proposent désormais d'actualiser les campagnes ; les erreurs de saisie lors
d'une écriture gardent leur message. Les refus métier et de permission restent
prioritaires. Une revue indépendante en lecture seule n'a relevé aucun défaut
bloquant.

Preuves locales dans Animation, sur données fictives :

- `node --test tests/campaigns.test.mjs tests/campaigns-http-contracts.test.mjs tests/public-tombola.test.mjs tests/http-client-credentials.test.mjs tests/http-context.test.mjs tests/http-cancellation.test.mjs` : **26/26 réussis**.
- `pnpm test` : **306/306 réussis**, aucun test ignoré.
- `pnpm typecheck` et `pnpm lint` : réussis.
- `node tests/browser/communication-ux.mjs` : **15/15 scénarios réussis** à
  320, 390 et 1920 px : historique, droits, module désactivé, période fermée,
  échec 422 puis reprise explicite. Aucune écriture ni sollicitation de
  prestataire ; capture mobile 390 px inspectée.
- `node scripts/build-generation-tests.mjs` : build applicatif isolé réussi,
  sans configuration opérateur ; ce contrôle ne remplace pas un build de
  déploiement avec sa configuration cible.

Impacts : correction du consommateur Animation uniquement ; contrat API,
règles de domaine, autorisations, schéma, migrations, configuration des modules
et générateur de démonstration inchangés. Les données fictives de la recette
vérifient désormais le filtrage strict des paramètres. Aucun changement requis
dans les autres applications. La documentation fonctionnelle reste valable :
le comportement attendu est rétabli. Pour l'exploitation, publier le frontend
corrigé puis rouvrir Communication sur TEST ; aucune réparation de données
n'est nécessaire à ce correctif. Commit et push demandés explicitement ; le
déploiement et la vérification du compte signalé ne sont pas attestés ici.

## Évolution — E73-EVO-LIVE-SIMPLICITE, 11 novembre 2026

Périmètre : [LS-01 à LS-13](localeo-live-entree-unique.md#évolution-du-11-novembre-2026--simplicité-e73-evo-live-simplicite),
conception §16, retours directs de l'habitant en conversation. Base Git :
Projet `758faee`, Marketplace `e3d1f9e`, Backend `4b668e0`, avec modifications
locales. Les changements d'outillage Codex/runner préexistants sont conservés.
Aucun commit, push, déploiement ou changement des données de TEST demandé pour
cette intervention. La clôture historique E73 reste distincte de cette évolution.

Après cette validation locale, demande explicite de commit et push reçue le
11 novembre. Publication par dépôt de l'évolution Live, avec commit distinct
de son lanceur de recette Marketplace ; modifications Codex préexistantes du
projet conservées localement. Vérification complémentaire avant publication :
`node --test tests/visual-runner.test.cjs tests/server.test.cjs` — **26/26 réussis**.
Cette publication Git ne constitue pas une preuve de déploiement.

| Critères | Réalisation et preuves propres |
| --- | --- |
| LS-01/06 | Icônes ticket/passeport/participation/confirmation distinctes, trophée réservé au gain ; suppression du bandeau autonome, action conservée dans chaque carte. Projections Node et recette navigateur carnet/lots réussies. |
| LS-02/03/07 | Workflow tombola unique, PIN et préférence volontaire compacts, réglages d'appareil retirés du détail ; une collection de tampons commerçants pour le passeport et annuaire intégré. Recette participation/QR/PIN/préférences réussie ; captures 320/390/1280 inspectées. |
| LS-04/10 | Messagerie limitée à l'animation dès le rendu, pagination et retour ; cloche par vignette, reçu serveur avant décrément. Agrégation backend autorisée et bornée. Recette ciblage/échec/lecture/retour et signal unique de lecture collective réussie, y compris changement de filtre paginé, ancien reçu après refus et succès partiel suivi d'un refus. |
| LS-05 | Même shell, commune et onglets entre animations et commerces ; contexte direct/recherche/retour conservé, multi-communes explicite. Reprises mobiles et texte 200 % réussies ; détail des tentatives ci-dessous. |
| LS-08/09 | Inscriptions personnelles non clôturées, statut d'animation distinct, gains conservés ; lot relié à sa participation exacte. Passeport ELIGIBLE avec `disponible:false` garde tampons et accès au détail, sans droit de nouvelle validation. Tests Node et recette navigateur réussis ; droits 503/403 et retour exact couverts. |
| LS-11/12 | Badge des gains non vus, acquittement explicite durable, transaction IndexedDB atomique entre onglets, fusion des bons locaux, refus/erreurs/lectures partielles explicites ; récupération dans le menu secondaire. Neuf scénarios ciblés repris avec succès sur la source finale, dont concurrence entre onglets sans Web Locks et échec de stockage. |
| LS-13 | Date annoncée directement dans la vignette en heure de Paris, avant ou après qualification ; changement/retrait/résultat recalculés depuis le tableau existant. Trois tests Node et deux scénarios navigateur 320/390 px réussis ; date et action visibles au-dessus du menu à 320×568. |

### Contrats, invariants et backend

Le domaine conserve participation, qualification, tirage, droits et remise.
Le tableau de bord ajoute deux champs facultatifs : `statut_animation` et
`nouvelles_non_lues`. `null`/absence signifie inconnu ; le compteur combine
messages et notifications accessibles à l'installation pour les animations de
la page. Aucun N+1 : deux agrégats et un contrôle groupé des capacités ; le
préchargement existant est réduit de neuf à six lectures sans multiplier les
lignes, pour conserver le budget de quinze requêtes. La date de tirage utilise
le champ existant `resultat_tirage.date_prevue`, sans lecture détail par carte.

Backend, Python 3.14 et PostgreSQL local jetable, sans `.env` opérateur :

- **43/43** tests ciblés API/application/compteurs PostgreSQL réussis : droits
  de deux installations et animations, révocation/expiration/anonymisation,
  suivi retiré, dédoublonnage, capacité manquante, erreur SQL au second agrégat
  avec connexion réutilisable, mesure N/10N de 100 à 1 000 objets.
- **11/11** rappels/préchargement réussis, dont budget conservé pour pages
  de 1/10/50, parité des résultats et contrôles d'accès.
- **687/687** contrôles d'architecture requis réussis.
- **10/10** tests OpenAPI et générateur réussis via
  `scripts/validation/test_isolated.py`, contrat canonique E42 régénéré hors
  ligne. Deux champs additifs ; aucun schéma de table modifié.

Commandes exécutées depuis Backend avec `py -3.14
scripts/validation/test_isolated.py <sélection> -q --tb=short` :

| Groupe | Sélection exacte | Contexte et sortie |
| --- | --- | --- |
| Compteurs | `tests/application/animation_locale/test_tableau_de_bord_live.py tests/api/test_localeo_live_tableau_rappels.py tests/infrastructure/persistence/test_live_unread_animation_counts.py tests/security/test_live_unread_animation_counts_postgres.py` | Option `--postgres-test-url` vers la base locale jetable sur 55443 ; 43 réussis, 32,78 s. |
| Rappels | `tests/security/test_rappels_live_postgres_e73.py` | Même base jetable ; 11 réussis, 221,43 s. |
| Architecture | `tests/architecture tests/domain/test_domain_dedicated_classes.py tests/application/use_cases/test_use_case_business_test_coverage.py` | Environnement isolé ; 687 réussis, 32,76 s. |
| OpenAPI | `tests/api/test_epic42_openapi.py tests/scripts/test_generate_openapi_documentation.py` | Environnement isolé, sans lancement métier ; 10 réussis, 193,47 s. |

Sorties de commandes conservées dans la conversation, aucun rapport pytest
fichier demandé. Ces résultats ne sont pas attribués à une CI ou à TEST.

PostgreSQL temporaire sur 55443 arrêté après la recette ; aucun appel métier
distant, envoi d'e-mail ou génération de démonstration réelle. Le générateur
reste inchangé : aucun nouvel état de domaine et les projections réutilisent
les faits existants. Tests de panne/droits fournis par des fixtures synthétiques.

### Preuves frontend et tentatives

Marketplace : Chromium local, API entièrement simulée, services workers bloqués
et accès externes interdits par les fixtures. Runner
`node scripts/run-visual-tests.cjs --port <port> <specs> --workers=1` ; chaque
tentative a un build, des captures et un rapport distincts sous
`test-results/visual-runs/`. Un seul navigateur de recette actif à la fois.
Les premières tentatives concurrentes interrompues ne sont pas des succès.

| Tentative | Résultat et portée |
| --- | --- |
| `2026-11-10T23-59-07-467Z-VG3OfT` | Découverte : 36/38 ; correctifs de petit viewport et assertion ancienne identifiés. |
| `2026-11-11T00-07-41-804Z-XEWedf` | Découverte : 12/13 ; dernier échec = attente ancienne interdisant la lecture du badge de lots depuis une installation connue. Assertion ajustée au contrat LS-11, interdiction des lectures de tableau/tirages conservée. |
| `2026-11-11T00-12-15-972Z-dJVRCT` | 10/12, dont trois reprises CB06 réussies qui ferment le reste découverte. Deux écarts carnet corrigés : premier CTA 16 px sous la navigation à 320 px ; assertion concurrente lancée avant fin du chargement. Aucune durée de test augmentée. |
| `2026-11-11T00-18-25-195Z-OkzvL7` | Interruption du processus avant rapport final : 23 succès explicitement reçus, dont 20 E74, deux reprises carnet et le premier live-game. Un échec à l'ouverture du shell, attente de disponibilité corrigée sans augmenter le délai ; un autre résultat reste inconnu. Manifeste marqué interrompu, aucun rapport inventé. |
| `2026-11-11T00-41-33-648Z-g63H7b` | 191/206 réussis, 15 échecs, aucun ignoré/instable, 28,7 min, sortie 1. Les onze cas LS-08 à LS-13 passent ; tous les live-game restants passent. Les échecs et reprises ci-dessous restent distincts. |
| `2026-11-11T01-11-04-408Z-5lLKAH` | Reproduction déterministe en échec : un reçu de lecture de A reçu pendant le chargement de B laissait B en attente. Correction du rafraîchissement du contexte courant avant la reprise suivante. |
| `2026-11-11T01-15-04-899Z-zkTlln` | **77/77 réussis**, aucun ignoré/instable, 9,2 min, sortie 0. Les quinze échecs de `g63H7b` sont repris et clos ; tests supplémentaires de refus 403 après lecture valide, filtre/retour/reçu tardif et visibilité date/action. Port 8343 arrêté après la campagne. |
| `2026-11-11T01-26-08-832Z-Op2Wsu` | **28/28 réussis**, aucun échec/ignoré/instable, sortie 0. Source finale du provider : trois variantes de concurrence, maintien de pagination dans un même filtre, reçus anciens, Push, nouvelles ciblées et LS-10. Manifeste et `results.json` vérifiés ; session et port 8343 fermés. |

Node : **29/29** tests réussis dans `tests/security/` :
`live-unified-carnet`, `live-rewards`, `live-saved-access`,
`live-challenge-presentation`, `tombola-workflow`, `live-carnet-draw-date`
(fichiers `.test.cjs`). ESLint sur toutes les sources JS/JSX/MJS modifiées ou
ajoutées : sortie 0. Ces preuves ne remplacent pas la recette navigateur.
Après le dernier correctif de messagerie : ESLint ciblé, syntaxe des tests et
`git diff --check` réussis. Contrôles documentaires :
`py -3.14 scripts/check_guidance.py` — 97 guides, 1 191 liens, aucune erreur ou
alerte ; `py -3.14 scripts/sync_documentation.py --check-sources` — 148 sources
vérifiées. Les trois dépôts modifiés passent `git diff --check` ; Animation et
Commerçant sont inchangés. Les avis Git sur les fins de ligne ne sont pas des
échecs de validation.

Revues indépendantes intégrées : atomicité des reçus entre onglets sans
Web Locks, inclusion/dédoublonnage des bons locaux, droits et null/zéro du
compteur backend, projection réelle ELIGIBLE non disponible, exception SQL au
second agrégat et provenance de la date annoncée. Captures inspectées : shell
Découvrir/Commerçants 390, carnet/date 320/390 après correction, lots vus/non vus
390, passeport et gain avant les visites, tombola/PIN à 320/390/1280.
La dernière revue a également confronté le drapeau `incomplet` au producteur :
il indique la continuation paginée et peut redevenir faux après lecture de
toutes les pages. Erreur, borne atteinte et page terminale incomplète gardent
l'état à vérifier ; aucune somme d'avertissements intermédiaires n'est figée.

Écarts du passage `g63H7b` et corrections ciblées :

- `digital-lot` : deux attentes historiques exigeaient un écran vide en 503,
  alors que le composant, identique à HEAD, maintient volontairement le dernier
  état sans QR/PIN ni action. Attente précisée ; preuve supplémentaire d'un
  vrai refus 403 après lecture valide, avec purge mémoire et session.
- `live-lots-unified` : une espace manquait dans le nom accessible attendu ;
  l'assertion du lien exact est conservée. `live-product-discovery` : deux
  sélecteurs globaux ambigus sont ciblés sur le formulaire effectivement ouvert.
- `organizer-messages` : trois préparations d'appareil vide attendaient Carnet
  depuis `/live`, dont l'arrivée est Découvrir. Entrée de préparation explicite
  dans le carnet, sans modification des attentes de consentement.
- `pin-validation` : quatre fixtures ignoraient le paramètre de négociation
  `moteurs_supportes`. Leur réponse vide était correctement refusée ; le mock
  est corrigé, les contrôles d'accès et délais restent inchangés.
- `live-messages-product` : défaut réel de contrôle de case lors de la
  synchronisation URL/filtre. L'attente `.check()` est conservée. Une course
  supplémentaire entre reçu de A et lecture de B est reproduite séparément.
- `live-participation-mobile-flow` : défaut réel de hiérarchie du gain après
  fusion du passeport ; résultat GAGNANT remonté avant les visites, assertion
  de position conservée. `live-tombola-simplicity` : suspension du lien testée
  par son comportement, React Router normalisant `#` vers la route courante.
- Revue visuelle : contraste du bouton PIN compact insuffisant, et action de
  la vignette du carnet recouverte à 320×568 après ajout de date. Correction
  du style compact et ordre DOM état/date → action → tampons ; nouvelles
  assertions de contraste et de géométrie réussies dans `zkTlln`.

Les captures tombola initiales sont à 320/390×844 et 1280×844, en pleine page
après interaction. Elles ne prouvent pas la visibilité du QR au premier écran
à 320×568 ; sur cette hauteur, le QR nécessite un défilement. `zkTlln` ajoute
une capture réelle de viewport à cette hauteur, au scroll initial. Le titre et
les quatre étapes y sont visibles ; le QR commence plus bas, autour de y=580.
Captures finales sous `captures/` du run :

- `live-carnet-notifications--b297f-ification-implicite-à-320px/carnet-draw-date-320.png` : date et action de la vignette.
- `live-participation-mobile--7ff02-participation-et-son-retour/passeport-gagnant-viewport-390.png` : accès au gain avant la collection de visites.
- `live-tombola-simplicity-to-5e218-ompact-et-accord-volontaire/tombola-viewport-320.png` et `tombola-workflow-320.png` : premier écran réel et détail complet, PIN contrasté.

Dernière revue de la messagerie : deux variantes supplémentaires identifiées
après le build `zkTlln`, corrigées puis vérifiées séparément. Un reçu tardif après passage
d'un historique A paginé vers B ne doit conserver aucun curseur A ; un refus
GET 403 doit rester prioritaire sur un ancien reçu POST 200 et son signal de
lecture collective. Les succès de `zkTlln` ne sont pas attribués à ces variantes.
Correctifs revus indépendamment : conservation de l'historique seulement pour
le même contexte, vérifiée avant réaffectation ; révision dédiée des droits
gardant caducs les anciens reçus après refus ou changement d'accès, y compris
le signal final du lot. Trois tests déterministes couvrent ces cas. Le dialogue
expose son état occupé accessible pendant la lecture ; les tests attendent la
fin réelle des opérations, sans délai arbitraire. La revue en lecture et la
reprise navigateur `Op2Wsu` sont closes avec succès.

Sélection de cette dernière reprise :

```text
node scripts/run-visual-tests.cjs --port 8343 --retry-of test-results/visual-runs/2026-11-11T01-15-04-899Z-zkTlln tests/visual/live-message-read-batching.spec.cjs tests/visual/live-messages-product.spec.cjs tests/visual/live-tombola-simplicity.spec.cjs:148 tests/visual/live-carnet-notifications.spec.cjs:119 --workers=1
```

Les résultats en échec restent conservés avec leur diagnostic et leur reprise ;
ils ne sont pas réécrits en réussite. Les critères LS-01 à LS-13 sont couverts
localement ; aucun défaut connu de cette intervention ne reste à corriger.

### Livraison et limites

Ordre : backend puis Marketplace. Pas de migration, nouveau flag ni secret.
Les anciens clients ignorent les champs additifs ; l'ancien backend laisse
états/compteurs à vérifier sans faux zéro. L'acquittement des lots est **local
à cet appareil** : ce n'est ni un reçu serveur de remise ni une synchronisation
de compte habitant. Le retour à un artefact précédent ne requiert pas de purge
de données et conserve les accès personnels enregistrés.

Après déploiement autorisé, vérifier le SHA servi et rejouer Carnet → nouvelles
→ lecture/retour, gain → « J’ai vu ce lot », récupération depuis le menu,
tirage annoncé/modifié, passeport et changement d'onglet Découvrir. Cette recette
hébergée, les essais humains/lecteur d'écran et la latence de TEST restent
distincts des preuves locales ; ils n'ont pas été exécutés ici.

## Évolution — E73-EVO-LIVE-PARTICIPATION, 10 novembre 2026

Autorisation : spécifier puis implémenter et committer chacun des huit lots du
plan accepté en conversation. Pas de push ni de déploiement demandé.
Base propre : Marketplace `0a327a2`, Projet `293a711` ; les preuves d'audit
antérieures ne valent pas validation des changements ci-dessous.

| Lot | Critères | Spécification | Réalisation / preuves propres |
| --- | --- | --- | --- |
| 0 — cadrage et traçabilité | PA-00 | Présente dans les sources Live canoniques, conception §15 | `py -3.14 scripts/check_guidance.py` : 97 guides, 1 186 liens, zéro erreur/avertissement ; `py -3.14 scripts/sync_documentation.py --check-sources` : 148 documents vérifiés (sorties 0). L'alias `python` absent a été remplacé par le lanceur installé |
| 1 — langage visuel | PA-01/02 | Définie | Palette/navigation verte, sections/champs communs, glyphes et tampons simplifiés. Node : 7/7 ; ESLint ciblé : sortie 0 ; Playwright `live-iconography-discovery.spec.cjs --grep PA-02` : 3/3 en 40 s, build isolé. Cloche intégrée avec le lot 2 ; revue multi-écrans au lot 7 |
| 2 — confirmation/retour | PA-03/04/05 | Définie | Confirmation de l'objet exact, action selon moteur, retour contextualisé et tombola e-mail sans étape fictive. Node `live-saved-access` : 3/3, lint ciblé : 0. Playwright : 20 E74 + 5 readd + 7 confirmation réussis ; dernière reprise des 7 confirmations réussie après stabilisation du reçu. Captures 320/390/1280, CTA 320 et rayon du formulaire inspectés. Le passage global initial a été interrompu pour des fixtures de reprise du lot 3 devenues obsolètes ; il n'est pas annoncé entièrement vert |
| 3 — reprise/récupération | PA-06/07 | Définie, échange coffret à usage unique précisé | Marketplace `4fc1008` : huit scénarios navigateur réussis (7 dans la reprise générale, dernier coffret rejoué 1/1 après correction du préfixe de session de la fixture), lint ciblé : 0. Panne participant/contact, refus, stockage échoué, guide sans ID, GET coffret après échange, échange incertain sans rejeu, réponse tardive. Rapport `tmp/pa-lot3-coffret-final-results.json` et reprise PA06/07 ; aucune commande métier automatique |
| 4 — découverte/dotation | PA-08/09/10 | Définie, contrat réel confronté | Aperçu public borné et contrats synchronisés (backend `4b668e0`, Animation `5308a92`, Pro `186c73e`). Frontend : 38/38 navigateur (découverte 9, iconographie 16, dynamique 4, audit 9), puis 4/4 première arrivée après correction du wrapper. Node présentation 4/4, groupe normalisation/prévisualisation 10/10, lint 0. Capture CTA 320 et conditions longues inspectée ; dernière correction du texte 200 % vérifiée dans les 9 scénarios découverte du lot 7. Bornes/consommateurs détaillés ci-dessous |
| 5 — carnet/lots | PA-11/12/13 | Définie | Prochaine action par moteur, carnet vide incitatif, tampons dépliables 54 px et retrait des données/capacités après refus. Première recette 74/79 ; cinq libellés anciens corrigés puis reprise 6/7. Dernier échec réel (tampon réduit à 22 px par une règle SVG trop large) corrigé puis scénario passeport 1/1. Tous les 79 scénarios sont ainsi couverts, sans skip. QR 403/409, résultat/reçu 403, reçu 404, revalidation 503/200, PIN/gains, lots et retours vérifiés. Lint et diff : 0 ; revue indépendante intégrée |
| 6 — mesure | PA-14/15/16 | Définie, population initiale et consentement précisés | Deux événements et sept étapes fermées ; succès serveur, acquisition et ouverture distingués, déduplication en mémoire, aucune donnée personnelle ni activation. Node ciblé 8/8, suite sécurité finale 254/254, navigateur mesure 9/9 sur le dernier build. Cas consentement/refus/suspension, formulaire invalide, panne/reprise, accès déjà présent, reçu puis progression, lots, commune partagée lente/échouée. Revue indépendante de la politique commune navigateur/collecteur et des annulations intégrée |
| 7 — recette/livraison | PA-17/18 | Définie | Recette intégrée : 106/109 au premier passage, trois sélecteurs obsolètes corrigés ; reprise finale 15/15 incluant ces trois cas et trois cas supplémentaires. Soit 112 scénarios distincts couverts avec succès, sans skip. Lint source/tests modifiés : 0 ; build isolé réussi ; contrôles documentaires réussis. Versions, commande de reproduction, retour et recette humaine ci-dessous ; hébergement et humain non exécutés |

Les nouvelles preuves sont ajoutées par lot avant son commit. Invariants : aucune
réinscription lors d'une reprise, aucun accès personnel dans les projections
publiques/Analytics, identité exacte de chaque entrée, refus prioritaires sur la
conservation visuelle. Aucun nouveau compte ou mécanisme de récupération coffret.
PM-R06 est corrigé et vérifié localement par le lot 5, y compris les refus des
lectures secondaires. Les preuves historiques ci-dessous gardent leur date ;
elles ne décrivent pas l'état de ce correctif. Recette hébergée et réserves
LA-16/LP restent distinctes ; aucune clôture d'epic globale n'est demandée.

**Réalisation locale des huit lots achevée les 10–11 novembre 2026**, avec
spécification puis implémentation et commits par lot. Les revues indépendantes
de couverture PA-00 à PA-18, des projections/contrats et de la mesure ont été
intégrées. Aucun critère de code n'est reporté ; les validations humaine et
hébergée sont les actions externes préparées par PA-18, pas des succès annoncés.

### Recette intégrée finale — lot 7

Marketplace sur Chromium, données synthétiques, services workers bloqués et
appels externes interdits par les fixtures. Build de production isolé avec
`LOCALEO_ISOLATED_TESTS=1`, proxy backend `http://127.0.0.1:1`, port local 8190 ;
aucun `.env` opérateur ni accès réel. Le dernier build inclut les corrections
de mesure et valide les 15 reprises ; les autres scénarios ne dépendent pas de
ces deux corrections de classement Analytics.

| Suite dans `tests/visual/` | Premier passage | Reprise finale |
| --- | --- | --- |
| `live-focus-visibility.spec.cjs` | 8/8 | — |
| `live-loading-pages.spec.cjs` | 10/10 | — |
| `live-loading-stability.spec.cjs` | 13/14 | 4/4, dont invalidation et trois refus |
| `live-participation-discovery.spec.cjs` | 9/9 | — |
| `live-participation-measure.spec.cjs` | 6/7 | 9/9, dont deux communes partagées ajoutées |
| `live-participation-mobile-flow.spec.cjs` | 9/9 | — |
| `live-public-detail-fd.spec.cjs` | 43/44 | 1/1 notifications |
| `live-return-continuity.spec.cjs` | 8/8 | — |
| `live-messages-product.spec.cjs` | Hors passage | 1/1 ouverture/lecture/fermeture |

Premier passage : 9,8 minutes, sortie 1 ; reprise : 1,2 minute, sortie 0.
Les échecs venaient du libellé de cloche « non lues » remplacé par « non lus »
dans deux suites et du nom accessible du champ de réponse incluant son aide.
Sélecteurs actualisés, assertions de purge/réception/progression conservées ;
une vérification explicite du compteur retiré a été ajoutée. La recherche de
ces libellés a aussi corrigé le cas messagerie rejoué. Aucun skip ni relâchement
du comportement attendu. Rapports locaux ignorés :
`tmp/tmp/pa-final-results.json`, `tmp/tmp/pa-final-recheck-results.json` ; captures
dans `tmp/pa-final-results/`. Les erreurs de configuration initiales du runner
ne sont pas comptées comme tests exécutés.

Captures inspectées : découverte 320/1280 et 390 à texte 200 %, cloche 320 à
texte 200 %, carnet vide et chasse 390, passeport avec tampon déplié 54 px.
Les assertions complètent cette inspection : cibles tactiles, ordre et focus
clavier, contraste, aucun chevauchement de texte, mouvement réduit, conservation
du contexte, refus et réponse tardive. Cela ne vaut pas essai avec lecteur
d'écran humain ni clavier virtuel physique.

Reproduction depuis Marketplace : `npx playwright test --config=playwright.desktop.config.cjs`
suivi des huit noms de fichiers du premier passage. Ajouter
`live-messages-product.spec.cjs` pour la messagerie. Les configs locales utilisées
ne changent que le répertoire de résultats et le reporter JSON. Reprise exacte :
les quatre suites mesure/chargement/fiche/messagerie avec
`--grep 'PA-|retained shell invalidates|messages refusal during|notifications publiques, ancienne|ouvrir et fermer conserve'`.

Sur l'arbre applicatif final : `npm run test:security` **254/254**, zéro skip,
sortie 0 (17 s), dont huit tests de mesure ; ESLint sur `src` et les six fichiers
de test modifiés des lots 6/7, `--max-warnings 0`, sortie 0. Les contrôles
documentaires finaux ajoutent les cinq sources PA aux guides : **101 documents,
1 411 liens, zéro erreur/avertissement** ; exports **148 documents**, sortie 0.
La validation documentaire ne remplace aucun des tests applicatifs ci-dessus.

### Versions et commits locaux

| Dépôt | Version applicative validée / rôle |
| --- | --- |
| Marketplace | `e3d1f9e0ff43142b6460a210fa40ff27a105f40c` ; Live, collecte et recette |
| Backend | `4b668e0974a0002faceb8a4399837db56f39b6e5` ; projection publique bornée |
| Animation | `5308a92ccb01b9094244448470fe29529311c46d` ; contrat embarqué |
| Pro | `186c73e1d4fdf4f3a6a32b50a89d7313bb80de71` ; contrat embarqué |
| Projet | Historique par lot ci-dessous ; le présent commit porte le bilan final |

| Lot | Commit Marketplace | Commit documentaire |
| --- | --- | --- |
| 0 | Sans code applicatif | `74dae66` |
| 1 | `2b6d78d` | `6e1a93c` |
| 2 | `32d235d` | `3cf0710` |
| 3 | `4fc1008` | `5cbf86f` |
| 4 | `a7c1f9a` et versions backend/consommateurs ci-dessus | `67f2d02`, `5abb550` |
| 5 | `99f65f2` | `1193d0c` |
| 6 | `fbb7b28` | `3353f53` |
| 7 | `e3d1f9e` | Présent commit de bilan |

Aucun push ni déploiement effectué pour cette réalisation.

### Preuves du producteur et des contrats — lot 4

Projection additive `apercu_dotation` : trois objets maximum, nature publique,
nom de 160 caractères maximum, quantité prévue ; ni gagnant, accès, consigne
privée ou stock restant. Index déjà présents en migrations v269/v272 ; aucun
SQL de migration ni changement du générateur de démonstration. Revue indépendante
du contrat intégrée : bornes, confidentialité, compatibilité ancienne API et
consommateurs vérifiés ; les instantanés embarqués signalés anciens ont été régénérés.

- Runner isolé backend : architecture/domaine/recensement des cas d'usage **687/687**.
  Suite élargie initiale **40 réussis, 2 échecs**, reproduits sur HEAD : doubles de
  publication anciens sans port de réversibilité. Fixtures actualisées, horloge
  Halloween rendue déterministe, assertions conservées ; publication classique/moteur
  **11/11** finale, contrat E42 **2/2**, PostgreSQL jetable dédié **3/3** sans skip.
- Animation : **31/31** tests HTTP. Pro : **42/42** tests contrats et déploiement,
  configuration isolée, sans `.env` opérateur. Exports identiques après normalisation
  LF : SHA-256 `7054b45902cdac78e01560aa43aa9669ff0ac2fdc10ee27e6bb0c668bfff0d49`,
  1 089 chemins et 1 181 schémas. E42 ajoute seulement le champ/schéma public ;
  E41 rattrape également les routes de récupération du carnet et la sécurité batch.
- Le snapshot Pro était ancien (830 chemins/829 schémas) : la régénération complète
  inclut 259 chemins ajoutés, 363 schémas ajoutés et 11 anciens schémas renommés
  retirés. Ce volume historique n'est pas attribué au seul aperçu de dotation.
  Animation récupère deux routes de récupération et six schémas. Aucun générateur
  ni interface de gestion n'a été modifié.

PostgreSQL local jetable, 100 puis 1 000 animations avec 20 lots externes chacune :
pages 1/10/50, extension **une requête**, **3/30/150 lignes** et
**1 094/10 940/54 700 octets** aux deux populations. Plan indexé avec trois lignes
par boucle. Cas mixte : trois noms Coffrets et six lots libres, deux requêtes.
Recherche complète : six requêtes constantes ; ancien catalogue : 9/18/58, son
N+1 de configuration préexistant n'est pas déclaré corrigé.

Dix lecteurs, dix lectures d'échauffement puis trente mesurées sans tests UI
concurrents : avec aperçu p95 **591 ms**, p99 **600 ms**, zéro erreur ; aperçu
neutralisé p95 **847 ms**, p99 **1 137 ms**, zéro erreur. Delta négatif = variabilité
locale, aucun gain revendiqué. Premiers essais p95 1 559 puis 1 060 ms conservés.
Artefact ignoré `.artifacts/e73-pa10-apercus-performance.json` dans le backend.
Mesure de service local : **HTTP, charge mixte et capacité hébergée non qualifiés**.

### Procédure de livraison et de retour — lots 6 et 7

Cette réalisation autorise les commits locaux. Push, déploiement, activation
Analytics et génération sur un environnement réel sont des opérations séparées.
Les cinq dépôts restent indépendants. Aucun secret ou jeu importé n'est ajouté
à la documentation ; les rapports temporaires de tests restent ignorés.

Ordre de livraison préparé : backend et contrats publics additifs du lot 4,
puis Marketplace/Live avec son collecteur issu du même arbre. Animation et Pro
embarquent les contrats synchronisés ; aucune modification de leur interface
de gestion. Le nouvel aperçu s'appuie sur les index v269/v272 existants ; **aucune
migration supplémentaire, variable requise ou modification du générateur** pour
ces huit lots. Les anciens backends restent lisibles par le nouveau frontend,
qui conserve le repli nombre/nature quand l'aperçu est absent.

Après un déploiement distinct, vérifier sur TEST avec données de démonstration :
commune choisie → catalogue → inscription → confirmation de l'objet exact →
carnet ; QR et étape confirmée ; lot et retour ; lien personnel et récupération ;
503 retentable puis refus sans projection privée. Refaire clavier/texte 200 %
et au moins un navigateur mobile physique. Vérifier que la collecte suspendue
reste silencieuse. Ces opérations ne sont pas déclarées exécutées ici.

Retour préparé : remettre la version Marketplace précédente avec son collecteur,
conserver la projection backend additive et les données personnelles existantes.
Une ancienne version ignore `apercu_dotation` ; aucun rollback SQL ni purge de
carnet n'est nécessaire. Restaurer l'ancien frontend retire aussi les correctifs
de revalidation PM-R06 : garder cet effet explicite dans le choix de reprise.
Cette procédure n'a pas fait l'objet d'un exercice de restauration hébergé.

### Recette humaine préparée — six habitants

Quatre personnes découvrent le produit, deux reviennent avec un carnet de
démonstration. Sur leur téléphone, sans guidage initial : choisir une commune,
expliquer le bénéfice et la condition d'une animation, s'inscrire, retrouver
leur participation et annoncer la prochaine action. Les deux personnes qui
reviennent ouvrent un lot, trouvent où/comment le retirer, puis reviennent au
carnet. Introduire ensuite une interruption réseau et un lien expiré ; sur un
autre appareil, retrouver les participations par e-mail et identifier la voie
distincte des coffrets. N'utiliser que des accès et adresses de démonstration.

Relever réussite autonome de chaque tâche, première action choisie, temps avant
action, retours inutiles, demandes d'aide et compréhension de la confirmation.
Seuils de recette proposés : au moins cinq sur six retrouvent l'action demandée
sans aide ; tous comprennent ce qui a été confirmé et aucun ne croit un lot
acquis avant confirmation serveur. Tout échec est observé et qualifié, sans
guidage ajouté rétroactivement au résultat. Aucun résultat humain n'est disponible.
Le protocole de baseline et le dénominateur sont définis dans la
[conception du lot 6](localeo-live-adhesion-conception.md#lot-6--mesure-sans-réactivation).


## Évolution — E73-EVO-LIVE-ICONOGRAPHIE, 10 novembre 2026

Demande : faire évoluer, spécifier puis implémenter les dix recommandations
du [rapport iconographie/respiration](../../comptes-rendus/audits/marketplace/localeo-live-iconographie-aeration-mobile-2026-11-10.md).
[Critères IA et décisions](localeo-live-entree-unique.md#évolution-du-10-novembre-2026--iconographie-et-respiration-e73-evo-live-iconographie),
[conception §14](localeo-live-adhesion-conception.md#14-iconographie-et-respiration--e73-evo-live-iconographie)
et [LIVE-UX-10](../../produit/design/marketplace/live/principes-ux.md#live-ux-10--des-pictogrammes-utiles-et-de-lespace-pour-agir).
Base Marketplace `b9fb30d`, projet `89db142` avec les travaux PM et l'audit non
commités déjà présents. Ils sont conservés ; preuves des évolutions précédentes
et clôture historique ne sont pas requalifiées.

**Livraison Git du 10 novembre 2026, demandée après la recette :** Marketplace
`0a327a2fbf08ece33d9424679cc3457fe388be75` est commité et poussé sur `origin/main`.
La documentation IA, l'audit et la consolidation PM conservée sont réunis dans
un commit séparé du présent dépôt. Les preuves ci-dessous portent sur les
sources applicatives ainsi livrées ; aucun test applicatif n'a été relancé pour
le seul commit. Le déploiement effectif et la recette de TEST ne sont pas attestés.

### Matrice de réalisation et de preuve IA

Les chemins courts désignent les tests Marketplace dans `tests/visual/` ; les
tests Node sont dans `tests/security/`. Les résultats doivent être rattachés à
l'arbre final ; la liste de scénarios seule ne vaut pas réussite.

| Critère | Réalisation / propriétaire | Scénarios de preuve (résultats ci-dessous) |
| --- | --- | --- |
| IA-01 | `liveRewards` et `LiveActivityIcon` : icônes de nature/état, backend toujours autoritaire. | `live-iconography-lots` : lots disponibles, retirés/utilisés, expirés/annulés/remplacés/refusés et inconnus ; libellé exact et symbole sans coche indue. |
| IA-02 | `LiveUnifiedCarnet` : identité sur une ligne, progression et action pleine largeur. | `live-audit-carnet` et `live-unified-carnet` : carnet mixte et collections à 320/390, prochaine action visible, titre long et texte agrandi ; helper Node `live-unified-carnet`. |
| IA-03 | `ParticipantQrAction` : bouton illustré, libellé court ; protocole existant. | `live-participation-mobile-flow`, `live-qr-opening` : ouverture, indisponibilité/refus, absence de commande implicite. |
| IA-04 | `LiveAnimationGame` : progression sans compteur/texte redondant et ticket tombola regroupé. | `animation-progress`, `live-game`, `e74-tombola-email`, `live-unified-carnet` : passeport/chasse/tombola, objectif inconnu/grand parcours, qualification et conditions. |
| IA-05 | `LivePublicAnimationView` : objectif visuel unique, conditions et gain préservés. | `live-iconography-discovery`, `live-audit-discovery`, `live-public-detail-fd` : fiche avec/sans visuel, promesse générique/inconnue, conditions avant inscription et première action. |
| IA-06 | `LiveDiscovery` et styles : espacements des groupes et typographie commune. | `live-iconography-discovery`, `live-audit-discovery`, `live-mobile-ux`, `live-hierarchy-fluidity` : programme nominal 320/390, recherche/favoris, texte agrandi et navigation. |
| IA-07 | `LiveLots` : informations de retrait regroupées, état ancien et contraintes explicites. | `live-iconography-lots`, `live-lots-mobile`, `live-lots-unified`, `live-lots-continuity`, `live-mobile-ux` : natures, échéance inconnue, consignes, liens exacts/retours, revalidation et refus. |
| IA-08 | `LiveActivityIcon` réutilisé par navigation, titres, filtres et cartes ; tampons expressifs conservés. | `live-unified-carnet`, `live-iconography-lots`, `live-iconography-discovery`, `live-audit-navigation` : correspondance, nom accessible, cible tactile, clavier et zoom ; revue indépendante du diff. |
| IA-09 | `LiveCommunes` et `LiveDiscovery` : invitation sans commune et vide programme confirmé unique. | `live-iconography-discovery`, `live-communes-graphics`, `live-habitant-communes`, `live-hierarchy-fluidity` : stockage/localisation, deux périodes vides, partiel, filtre, panne, recherche différée et reprise du focus. |
| IA-10 | `LiveLots`, `LiveCarnetRecovery`, `LiveAccessRecoveryGuide` et carnet vide : récupération courte et périmètre explicite. | `live-iconography-lots`, `live-loading-pages`, `live-home`, `live-game`, `live-habitant-access` : vrai vide vs tirages/historique/erreur/local, récupération sans envoi automatique, contraste du bouton et coffret par voie existante. |

### Résultats et limites de cette réalisation

Recettes locales Chromium sur build de production isolé, données synthétiques,
API simulées et services workers bloqués. Tests exécutés avant commit sur les
arbres au-dessus des deux SHA de base indiqués ; aucune consultation d'accès
personnel réel. La version applicative livrée est identifiée en tête de section.

| Passage du 10 novembre | Résultat observé et traitement |
| --- | --- |
| Intégration initiale, port 8288, `tmp/live-ia-integration` | **50/57 réussis, 7 échecs** : deux preuves du CTA 320 partiellement sous la navigation et cinq fixtures de fiche publique ne reconnaissant pas la query de négociation. Composition corrigée sans réduire les cibles ni la police ; matcher de fixture corrigé par pathname exact. |
| Recette élargie, port 8289, `tmp/live-ia-validation` | **255/279 réussis, 24 échecs**, en 16,3 minutes, sur 23 fichiers. Les dix critères IA passent leurs scénarios dédiés ; les échecs annexes déclenchent la reprise ci-dessous. Ce passage n'est pas une suite entièrement verte. |
| Reprise finale, port 8290, `tmp/live-ia-final` | **81/81 réussis**, sortie 0, aucun skip, en 4,4 minutes. Tous les 24 échecs du passage élargi sont couverts et réussissent ; scénarios IA et surfaces des derniers ajustements également rejoués. |
| `npm run test:security` sur les sources finales | **239/239 réussis**, zéro échec/skip, 22,25 secondes. |
| ESLint sur `src` et tous les tests modifiés/ajoutés | **Sortie 0** ; le lint global des autres chemins n'est pas assimilé à ce contrôle ciblé. |

Les reprises conservent les preuves de droits, commandes, cibles tactiles et
contrastes. Les attentes remplacées par IA-D02/IA-04/IA-05 sont actualisées :
objectif unique, ticket unique, libellés courts et consignes volontairement
dépliées. Les anciens sélecteurs de navigation/aide sont raccordés aux vues
actuelles ; les attentes de style suivent PM-D02/LIVE-UX-09 (14 px et rayon 9 px).
Le test des pictogrammes vérifie chaque objet, au lieu de compter indistinctement
le teaser et la liste. La couleur au repos est testée hors survol accidentel.

Corrections de réalisation issues de cette recette : action des lots à 52 px
minimum ; aide « Aller au défi » conservée tant que le bouton de réponse est
masqué ; contraste du bouton actif de récupération rétabli et contrôlé ≥4,5.
La revue indépendante a aussi fait corriger le faux vide pendant les 300 ms
de recherche différée et les deux reprises de focus vers un titre invisible.
Ses dernières relectures n'ont relevé aucun écart restant sur IA ; elles ne
remplacent pas la recette navigateur.

Commande de reprise (depuis Marketplace, `LOCALEO_VISUAL_TEST_PORT=8290`) :

```text
node node_modules/@playwright/test/cli.js test --config=playwright.desktop.config.cjs
  tests/visual/live-iconography-discovery.spec.cjs
  tests/visual/live-iconography-lots.spec.cjs
  tests/visual/live-mobile-ux.spec.cjs
  tests/visual/live-game.spec.cjs
  tests/visual/live-habitant-access.spec.cjs
  tests/visual/live-lots-mobile.spec.cjs
  tests/visual/live-lots-unified.spec.cjs:142
  tests/visual/live-audit-navigation.spec.cjs
  tests/visual/live-animation-challenge.spec.cjs:18
  tests/visual/live-public-detail-fd.spec.cjs:128
  tests/visual/live-public-detail-fd.spec.cjs:550
  tests/visual/e74-tombola-email.spec.cjs:244
  --workers=2 --timeout=30000 --output=tmp/live-ia-final
```

Les 279 scénarios du passage élargi réunissent les tests visuels modifiés à son
départ et les suites `live-iconography-discovery`, `live-iconography-lots`,
`live-lots-continuity`, `live-audit-discovery`, `live-public-detail-fd` et
`live-hierarchy-fluidity`. Les reprises ciblent les échecs et les surfaces
touchées par les derniers ajustements ; elles ne prétendent pas répéter toute
la suite sur le dernier arbre. Les six tests du rapport initial restent des
preuves de l'interface précédant IA.

Captures inspectées : carnet mixte/collections, participation, lots et récupération
à 320/390 ; programme nominal 320/390 et fiche publique avec objectif unique.
Les sorties restent dans `tmp/live-ia-*` de Marketplace, hors du dépôt documentaire.
Captures finales également inspectées : programme vide 390, lots vides 320 et
récupération 320 avec bouton contrasté. Ces contrôles visuels ne constituent
pas un essai de compréhension par un habitant ni une recette sur téléphone réel.

**Bilan IA : dix recommandations spécifiées et implémentées, vérification locale
réussie dans le périmètre de la matrice.** Les limites de recette hébergée,
accessibilité avec technologie d'assistance et essai habitant restent explicites.
Contrôles documentaires : `py -3.14 -X utf8 scripts/check_guidance.py` avec les
documents modifiés/ajoutés via `--document` : **106 guides, 1 558 liens locaux,
zéro erreur ni avertissement** ; `py -3.14 -X utf8 scripts/sync_documentation.py
--check-sources` : **148 documents vérifiés**. `git diff --check` réussit dans
les deux dépôts. Builds isolés et ESLint ciblé réussis.

Impacts : Marketplace/Live et documentation commune. Aucune API, migration,
permission, activation ou donnée métier nouvelle. Les icônes et états vides
utilisent les réponses existantes, sans ajouter de lecture. Fixtures synthétiques
adaptées ; générateur backend inchangé car aucune entité ni transition ajoutée.
Le guide Live, README Marketplace, principes et suivi canonique sont actualisés.
Livraison frontend seule, rollback sans reprise de données ; commit et push
applicatifs tracés en tête de section. Aucun déploiement ni essai habitant
physique attesté par cette réalisation.
Les réserves PM-R06 et LA-16/LP restent suivies séparément.

## Évolution — E73-EVO-LIVE-PARCOURS-MOBILE, 10 novembre 2026

Intégration du [rapport participation/lots/découverte](../../comptes-rendus/audits/marketplace/localeo-live-mobile-participation-lots-decouverte-2026-11-10.md)
aux [neuf critères PM](localeo-live-entree-unique.md#évolution-du-10-novembre-2026--parcours-mobiles-e73-evo-live-parcours-mobile)
et à la [conception §13](localeo-live-adhesion-conception.md#13-parcours-mobiles--e73-evo-live-parcours-mobile).
Ce suivi est distinct de la clôture historique et des preuves CB/CN/LH/FD/TP.

**Versions attestées :** Marketplace `b9fb30deb0a07e17b350b55f027cfe3a038695ad`
et projet `89db142d3872a0882d5685c942c8d55f159a921c`, commits et push sur `main`
effectués le 10 novembre. Les tests du rapport ont été exécutés sur l'arbre
ensuite commité ; cette consolidation documentaire ne les relance pas.
Le SHA servi sur TEST et la recette hébergée ne sont pas attestés.

### Matrice de traçabilité PM

Les noms de tests ci-dessous désignent `tests/visual/*.spec.cjs` dans
`localeo-marketplace`, sauf indication Node. Résultats historiques réutilisés
avec leur portée exacte ; la présence d'un test seule n'en prouve pas la réussite.

| Critère | Comportement et propriétaire | Preuve prévue puis résultat | Documentation fonctionnelle / contrat | Démonstration / fixtures | Exploitation / livraison |
| --- | --- | --- | --- | --- | --- |
| PM-01 | Présentation/retour de participation : frontend Live ; progression et droits : backend existant. | `live-participation-mobile-flow` : 9 scénarios réussis dans le passage principal du rapport. Retours, ordre, moteurs, clavier et QR ; ne prouve pas le refus HTTP du détail, voir PM-R06. | Spécification PM-D01, CN/TP conservés ; aucune API ajoutée. | Participations synthétiques distinctes, passeport/chasse/tombola. | Rejouer carnet → participation → lots/messages → retour sur TEST, PM-R01. |
| PM-02 | Langage de chargement commun, frontend. | `live-loading-pages` (10), `live-loading-stability` (14) et `live-qr-opening` (12) réussis dans le passage principal ; FD-12 rejoué dans les 16 derniers succès. Couverture ciblée, pas toutes les combinaisons page/erreur. | §13.1 et LIVE-UX-08 ; commandes existantes conservées. | Lectures lentes, erreurs, stockage indisponible ; aucun service réel. | Contrôler première lecture et relecture hébergées ; performances réseau non mesurées. |
| PM-03 | Composition et fraîcheur des lots, frontend sur projections existantes. | `live-lots-continuity` : 9 scénarios réussis, rejoués après réorganisation ; refus/503 et retour multipage. | CN-05/06/16 conservés, pas de nouveau total serveur. | 26 lots distants, deux pages et historique. | Mesure grand carnet ouverte PM-R03. |
| PM-04 | Suspension des capacités bon/coffret : frontend ; décision d'accès : backend. | `live-mobile-ux` bon lent/503/403, QR/PIN retirés ; `live-loading-pages` coffret revalidé. Suites réussies selon le rapport, dernier lot de 16 pour le bon. | Aucune extension de droits ; portée limitée au bon/coffret et non à toutes les actions du jeu. | Accès synthétiques ; pas de validation réelle. | Rejouer ces refus sur environnement de recette ; écart participation séparé PM-R06. |
| PM-05 | Retour borné et métadonnées, frontend. | Node `tests/security/live-lots-navigation.test.cjs` : borne cinq, filtrage et éviction ; inclus dans 239/239. `live-lots-continuity` prouve deux pages rewards, interaction et disparition. Cinq pages et sources combinées non vérifiées en navigateur. | §13.2, CN-02/15/16 conservés ; état local distinct du droit confirmé. | Bons IndexedDB et lots/tirages API ; pas de nouvelle fixture backend. | PM-R03 ouvert ; aucun chargement exhaustif prétendu. |
| PM-06 | Composition Découvrir et annulation du contexte périmé, frontend. | `live-mobile-ux`, `live-audit-discovery` : réponses asymétriques ; `live-hierarchy-fluidity` : relecture, ancien territoire et pagination réussis dans les passages du rapport. | LH/FD conservés ; pas de changement de filtre serveur. | API publique simulée avec réponses décalées. | TEST avec réseau ralenti à vérifier ; ne ferme pas LA-16/LP. |
| PM-07 | Recherche, favoris, partage et focus, frontend. | Dernier passage 16/16 : découverte mobile et LH-12 clavier, après correction du retour au déclencheur menu. | LIVE-UX-05/09 ; garder n'inscrit pas. | Favoris vides/remplis, menu et raccourci. | Observer compréhension habitant PM-R02. |
| PM-08 | Gain et première action visibles, frontend ; consignes fournies par l'organisateur. | `live-mobile-ux` : lot/public à 320 × 568 et 390 × 844, captures inspectées ; derniers tests réussis. Garantie limitée aux contenus nominaux des fixtures. | CB05/06 précisés, aucune consigne inventée. | Cartes nominales et texte agrandi. | Qualité des consignes PM-R04 et essai physique PM-R02 ouverts. |
| PM-09 | Référence visuelle Pro, frontend Live. | `live-mobile-ux` : styles calculés/cibles ; participation mobile et suites annexes. Captures de participation/lots/découverte/fiche inspectées. Pas de validation visuelle exhaustive de chaque état de chaque page. | PM-D02 et LIVE-UX-09 ; Pro inchangé. | Tailles mobiles, clavier et texte agrandi ; générateur métier sans impact. | Contrôler rendu réel et confort PM-R01/02. |

Le [rapport source](../../comptes-rendus/audits/marketplace/localeo-live-mobile-participation-lots-decouverte-2026-11-10.md#preuves-et-limites)
détaille commandes, reprises et captures. **Dernière recette ciblée : 16/16 ;
Node sécurité : 239/239 sans skip ; ESLint ciblé et builds isolés réussis.**
Les passages précédents et leurs reprises ne constituent pas une unique suite
globale verte. Le succès de tests API simulés ne qualifie ni SQL ni charge hébergée.

### Reste à traiter et limites de fin

| Référence | Priorité et action | Preuve de fin attendue / état actuel |
| --- | --- | --- |
| **PM-R01** | Vérifier la version livrée sur TEST et les parcours PM. | SHA/artefact servi identifié, carnet mixte/vide, retours, chargements, lots et découverte testés ; aucune confirmation de déploiement disponible. |
| **PM-R02** | Axe 1 du rapport : recette habitant sur téléphone physique. | Observer sans explication retrouver une participation, ouvrir un lot, chercher/garder une animation ; noter appareil, hésitations, erreurs et actions correctives. Aucun essai habitant/physique effectué. |
| **PM-R03** | Axe 2 : carnet rempli et frontière des cinq pages. | Tester cinq puis plus de cinq pages par source, sources combinées, suite manuelle, cible hors fenêtre, refus/échec et geste utilisateur ; vérifier la compréhension de la limite. Helper borné et deux pages navigateur prouvés, extension de recette encore à faire. Qualification N/10N et charge mixte reste suivie par LA-16/LP. |
| **PM-R04** | Axe 3 : qualité des consignes de remise. | Examiner un échantillon de lots et faire compléter par l'organisateur adresse, échéance et contact lorsque nécessaires. Conserver les données absentes comme telles. Aucune modification de contenus réels ni nouvelle obligation de saisie décidée. |
| **PM-R05** | Axe 4 : cadrer les pistes produit seulement si retenues. | Filtres métier des lots, recommandations personnalisées, rappels automatiques et nouvelles récompenses : bénéfice, données/droits, règles, critères et preuves à spécifier avant réalisation. Ces options ne sont ni engagées ni des critères déjà satisfaits de PM. |
| **PM-R06** | P1 — corriger et tester la revalidation du détail participation, écart au comportement existant attendu. | `LiveAnimationGame.jsx` à `b9fb30d` : les `PinValidation` utilisent encore les anciennes métadonnées pendant revalidation (ligne 303) ; le catch de refresh (ligne 178) conserve `game/metadata` même lors d'un refus HTTP. Suspendre le PIN et distinguer panne/refus, puis tester 403 du détail, erreur réseau, accès changé et réponse tardive. Le 409 du QR déjà testé ne prouve pas le retrait sur 403 du détail. **Ouvert, aucun correctif réalisé dans ce complément documentaire.** |

PM-R06 est issu de la revue indépendante du code au SHA indiqué, sans tests
relancés. Il relève des attentes de fraîcheur/refus déjà présentes, notamment
CN-15 et LIVE-UX-08 ; il ne nécessite ni nouvelle règle métier ni réouverture
de l'epic. La suspension vérifiée du QR participation et des capacités bon/coffret
ne suffit pas à le fermer. **L'évolution PM n'est pas déclarée terminée.**

### Impacts et contrôle de cette consolidation

Seul `localeo-projet` est modifié dans ce complément : spécification, conception,
bilan, backlog et points d'entrée. Marketplace reste à `b9fb30d`. Aucun changement
de contrat, permission, migration, flag, batch ou générateur ; les raisons sont
détaillées au §13.3. Aucun nouveau déploiement ni opération de données.
Contrôles documentaires exécutés le 10 novembre sur projet `89db142` avec ce
complément local : `py -3.14 -X utf8 scripts/check_guidance.py` avec les six
documents non guides ajoutés via `--document` : **103 guides, 1 464 liens, zéro
erreur ni avertissement** ; `py -3.14 -X utf8 scripts/sync_documentation.py
--check-sources` : **148 documents vérifiés** ; `git diff --check` : **sortie 0**.
Revue indépendante finale : aucun écart documentaire restant sur PM, §13 et ce
bilan ; PM-R06 demeure ouvert. Les résultats fonctionnels ci-dessus restent
ceux du rapport, non une nouvelle recette. Ce complément rejoint la livraison
documentaire IA du 10 novembre, sans modifier les réserves PM.

## Évolution — E73-EVO-LIVE-CARNET-BORD, 9 novembre 2026

**Livraison demandée le 10 novembre 2026 : commit et push.** Le commit
Marketplace `2a90fb0` réunit le carnet de bord, les tampons et les parcours associés ;
il est poussé sur `origin/main`. La documentation, l’audit et les principes UX
sont livrés séparément dans le présent dépôt. Aucune migration ni activation
de flag requise. Les preuves locales ci-dessous sont conservées ; le push ne
constitue pas une vérification du déploiement ni une recette de TEST.

Demande : implémenter les **neuf retours CB01 à CB09** de l’
[audit mobile du carnet de bord](../../comptes-rendus/audits/marketplace/localeo-live-carnet-bord-audit-mobile-2026-11-09.md).
[Critères et décision CB-D01](localeo-live-entree-unique.md#évolution-du-9-novembre-2026--carnet-de-bord-e73-evo-live-carnet-bord),
[conception §12](localeo-live-adhesion-conception.md#12-carnet-de-bord--e73-evo-live-carnet-bord)
et [principes UX durables](../../produit/design/marketplace/live/principes-ux.md).
Bases locales : projet `56c5eaa`, Marketplace `4cdf8bf`. Les travaux précédents
sur les tampons et les principes UX sont conservés. La nouvelle décision remplace
explicitement la navigation CN-D01 ; les bilans historiques ci-dessous ne sont
pas réécrits ni utilisés comme preuve des nouveaux comportements.

| Retour | Réalisation locale et preuve ciblée |
| --- | --- |
| CB01 — retrouver les lots | Navigation permanente Mon carnet / Mes lots / Découvrir, icônes et libellés ; Mes lots reste présent pendant une erreur ou sans gain. Compteurs inconnus distincts de zéro. `live-audit-navigation`, `live-lots-unified`. |
| CB02 — carnet vide | Aperçu Parcours / Coffrets / Lots, récupération explicite et découverte, aide appareil dépliable ; retrait du filtre Tout solitaire après lecture complète. `live-audit-carnet`, `live-unified-carnet`. |
| CB03 — continuité | Lecture d’une installation existante même sans accès local ; reprise des rattachements manquants avant les deux lectures agrégées. Maximum 50 accès par action, deux en vol, suite volontaire ; renouvellement borné et refus privés immédiatement purgés. Tests Node N10/N100, 51e accès après 50 révoqués, renouvellement réussi/refusé, erreurs et retrait entre onglets. |
| CB04 — prochaine action | Une action en tête, priorisant un lot confirmé puis une participation disponible parmi les objets chargés. Coffret seulement mémorisé : « Vérifier mon coffret », sans promesse de présentation. Historique dépliable et favoris secondaires ; action stable pendant revalidation. `live-audit-carnet`, `live-personal-refresh`, suites accueil migrées vers le carnet. |
| CB05 — objets et gain précis | Passeports à tampons, coffrets avec prestations connues, lots avec cadeau, origine et échéance. Destination par nature/identifiant/participation ; gain hors première page ou historique sélectionné sans substitution. Capacité coffret chargée seulement pour le gain choisi et après correspondance exacte ; état périmé/annulé masque cette capacité. `live-audit-carnet`, `live-lots-unified`, tests Node récompenses/tampons. |
| CB06 — découverte et fiche | Découverte compacte et publique, premier CTA visible à 320 × 568 ; aucun faux vide avant fin de lecture. Fiche défi / objectif attendu / récompense, conditions standard fidèlement abrégées et règlement avant engagement. CTA dans le flux pour éviter deux barres fixes ; conditions particulières conservées. `live-audit-discovery`, suites fiche publique et découverte. |
| CB07 — cohérence | Marque stable, Messages et Menu nommés, outils secondaires regroupés, actualisation près du titre, boutons principaux cohérents. « Valider mon inscription » décrit l’action ; téléphone classique obligatoire et consentements conservés. `live-audit-navigation`, `live-registration-clarity`, suites en-tête et accessibilité. |
| CB08 — récupération | « Retrouver mes participations et lots » par e-mail en premier, puis trois alternatives dépliables : lien, coffret, sauvegarde. Aucune demande/confirmation automatique ; restitution et ajout volontaire inchangés. `live-audit-navigation`, `live-carnet-recovery`. |
| CB09 — proximité | Commune courante reprise dans les commerces, recherche compacte, filtres avancés dépliables et élargissement explicite. Plusieurs communes annoncées sans choix silencieux. `live-audit-discovery`, `live-merchants`. |

Revue indépendante de la continuité et des droits : correction des projections
conservées après disparition ou changement d’état d’un gain, purge immédiate sur
refus, invalidation de capacité coffret, reprise après pagination échouée puis
réussie et mise à jour d’un gain répété sans déplacement dans la liste.
Aucun constat ouvert dans ce périmètre focalisé après reprise de la revue.

### Preuves locales propres à CB

- **55 tests Node réussis**, sans skip : `live-audit-carnet`,
  `live-unified-carnet`, `live-rewards`, `live-journey-stamps`,
  `live-public-detail-presentation`, `live-challenge-presentation`,
  `live-personal-refresh` et `live-installation` dans `tests/security/`.
  Le dernier couvre aussi l’identité partagée et le renouvellement entre deux
  onglets Chromium. La progression complétée, le tirage en attente et le résultat
  terminal sont distingués pour le classement dans l’historique.
- **ESLint `src tests` : sortie 0.** Builds de production isolés par le runner
  navigateur ; aucune configuration publique versionnée modifiée.
- **210 scénarios navigateur distincts dans 23 fichiers réussis au moins une
  fois**, après corrections et reprises ciblées sur les sources concernées.
  Ce n’est pas une exécution unique verte de 210 scénarios. Les principales
  exécutions sont détaillées ci-dessous ; aucun skip utilisé comme réussite.
- Contrôles documentaires : **105 guides, 1 383 liens locaux, zéro erreur ni
  avertissement** avec les huit documents fonctionnels/ops ajoutés au contrôle ;
  **148 sources exportées vérifiées**. `git diff --check` sans erreur dans les
  deux dépôts modifiés.

Traçabilité des reprises navigateur :

- Lot carnet/lots/navigation/récupération/inscription : **68/69**. Une assertion
  gardait l’ancien libellé du carnet vide ; actualisée selon CB02 et réussie
  dans le lot suivant. Les premières vérifications de découverte avaient aussi
  révélé deux sélecteurs ambigus de commune, ensuite bornés à leur région.
- Élargissement arrêté après **38 cas exécutés (37 réussis)** pour reconstruire
  avec les derniers changements. Un chargement initial du carnet 390 px a dépassé
  cinq secondes avant le scénario ; reprise inchangée réussie. Les suites
  adhésion, accessibilité, bornes et les treize premiers cas de fluidité ont
  réussi ; les deux derniers cas de contexte ont été exécutés séparément, **2/2**.
- Lot suivant : **134/145**, puis **22/22** à la reprise. Deux défauts applicatifs
  corrigés : actualisation refusée pendant la pagination de Mes participations
  (deux scénarios de réponse tardive), et action focalisée sous la navigation
  pour une fiche longue (un scénario). Les autres écarts concernaient les filtres
  désormais repliés (cinq), l’attente de confirmation asynchrone d’un abonnement
  (un), une ancienne attente d’habillage Live depuis l’origine Coffrets (un)
  et un mock de fiche qui ignorait les paramètres de négociation existants (un).
  Les assertions de droits, données exactes, absence d’écriture implicite,
  géométrie et réponses tardives ont été conservées ou renforcées.
- Les **14 tests Node de revalidation** ont été rejoués avec succès après le
  correctif de pagination ; ils font partie des 55 annoncés, sans double compte.

Captures synthétiques inspectées : carnet vide 320 px, carnet mixte 390 px,
récupération 320 px, découverte 320/390 px et fiche 390 px. Les captures et traces
sont conservées hors des sources versionnées. Les jeux navigateur simulent les
réponses API : aucun e-mail, inscription ou consommation réelle n’est déclenché.
Cette recette ne prouve pas le déploiement sur TEST, la capacité SQL en charge,
une mesure de compréhension avec des habitants ou un essai sur téléphone physique.
La réserve LA-16 et les autres évolutions restent séparées.

**Les neuf retours CB sont implémentés et vérifiés localement.** Les contrôles
incluent 320 × 568, 360 × 800, 390 × 844, tablette/desktop, texte agrandi à 200 %,
clavier, contrastes ciblés et absence de chevauchement. La recette avec des
habitants et la vérification de la version déployée restent distinctes.

Impacts : **Marketplace et documentation commune uniquement**. Les contrats
existants, règles backend, droits, QR/PIN, téléphone et consentements sont
conservés. Aucun changement des autres frontends, de schéma, de migration,
de flag ou de batch. Les fixtures couvrent les nouveaux parcours ; le générateur
backend ne change pas car aucun état métier n’est ajouté. Guides Live, exploitation,
README et principes UX actualisés. Livraison frontend seule, retour à la version
précédente sans reprise de données. À l’issue de l’implémentation du 9 novembre,
aucun commit, push ou déploiement n’avait été demandé ; la demande de commit et
push du 10 novembre est tracée en tête de cette section.

## Évolution — E73-EVO-LIVE-TAMPONS, 9 novembre 2026

Demande : ajouter une dimension de collection au suivi des animations, avec des
icônes de tampons et une expérience de carnet qui donne envie de continuer.
[Spécification TP-01 à TP-07](localeo-live-entree-unique.md#évolution-du-9-novembre-2026--carnet-de-tampons-e73-evo-live-tampons)
et [conception §11](localeo-live-adhesion-conception.md#11-carnet-de-tampons--e73-evo-live-tampons).
Bases : Marketplace `4cdf8bf`, projet `56c5eaa`. L’audit mobile déjà présent dans
l’arbre est conservé ; sa navigation cible reste une proposition distincte.

Réalisation locale Marketplace : `LiveJourneyStamps`, projection par moteur du
carnet et détail `LiveAnimationGame`. Tampons SVG avec compteur exact et aperçu
borné, boutiques validées avec dates, chasse sans lieux futurs dévoilés et ticket
pour tombolas. QR personnel placé avant les visites, sans modifier sa capacité.
Le statut serveur reste distinct du nombre de tampons et la gratification garde
la causalité du reçu confirmé existant.

| Critères | Preuves ciblées sur l’arbre courant |
| --- | --- |
| TP-01/02 | Tests Node `live-journey-stamps` et `live-unified-carnet` : zéro/partiel/plein, dépassement, compte invalide, limite huit, moteur tombola/générique et ressources distinctes. |
| TP-03/04/05 | Suites navigateur `animation-progress`, `live-game` et `e74-tombola-email` : visites/dates, accès personnel, régularisation à 100 %, qualification, commande incertaine, ancien reçu et actualisation neutre. |
| TP-06/07 | `live-unified-carnet`, `live-game-harmony`, `live-qr-opening` : carnet mixte, refus/anonymisation, pagination, dimensions mobiles, agrandissement, clavier, mouvement réduit et thèmes sombres. |

Revue indépendante du diff : absence de nouvelle règle ou fuite de lieux ;
deux constats corrigés avant la recette finale : statuts reprenant les couleurs
du thème pour conserver leur contraste et suppression de la rotation animée sur
simple actualisation des empreintes. La revue des captures a aussi conduit à
compacter les longues chasses pour dégager leur CTA et à aligner l’aide du QR
sur le contraste du thème.

**Périmètre local TP-01 à TP-07 vérifié.** Contrôles exécutés :

- **15 tests Node réussis**, sans skip : `live-journey-stamps`,
  `live-unified-carnet`, `live-adhesion-journey`.
- **77 scénarios navigateur distincts validés**, en plusieurs passages :
  20 scénarios `e74-tombola-email` puis 57 des cinq autres suites citées.
  La série de 57 a terminé à **52 réussites et cinq échecs** ; les échecs ont
  fait l’objet de reprises ciblées. Attente de la lecture privée après reload
  explicitée, sans changer les assertions métier ; en cas de refus, le lien
  exact est désormais vérifié sous « Voir ma participation », puisque le moteur
  n’est pas conservé dans la projection locale minimale. La reprise a terminé
  à **7/8** : un prérequis de chargement initial a encore dépassé cinq secondes,
  avant le scénario. Son exécution isolée a ensuite réussi, **1/1**. Aucun skip ;
  il ne s’agit pas d’une exécution unique verte des 77 scénarios.
- Anciennes fixtures corrigées pour les paramètres existants de négociation des
  moteurs et l’entrée explicite `/live/carnet`. L’accès générique `/live` continue
  d’ouvrir Découvrir sur un appareil vide, conformément à CN-02.
- **ESLint `src tests` : sortie 0** ; build de production isolé par le runner
  navigateur réussi, sans modification de configuration publique.
- Captures synthétiques inspectées : carnet mixte 390 × 844, passeport partiel
  et complet, thème sombre, chasse 320 px. Assertions 320/390/1280 px, texte
  agrandi, zoom 200 %, clavier et mouvement réduit ; CTA de démarrage au-dessus
  de la navigation à 320/390 × 844, première action du carnet entière à 390 × 844.
- Contrôles documentaires : **97 guides, 1 158 liens, zéro erreur/avertissement**
  via `check_guidance.py` ; **148 sources exportées vérifiées** via
  `sync_documentation.py --check-sources`. `git diff --check` sans erreur.

Impacts examinés : contrats/API, backend, ERP, droits et autres frontends inchangés
car les projections existantes suffisent. Aucune migration, configuration, batch,
nouvelle donnée persistée ou dépendance. Fixtures frontend enrichies ; générateur
backend inchangé, sans nouvel état à produire. Guide Live, README Marketplace et
guide d’exploitation actualisés. Livraison frontend seule et retour à la version
précédente sans reprise de données. Aucun commit, push, déploiement ou essai sur
téléphone physique n’est déduit des vérifications locales.

## Évolution — E73-EVO-LIVE-CARNET, 9 novembre 2026

**Livraison demandée ensuite le 9 novembre : migration TEST, commit et push.**
Le runner officiel `scripts/database/apply_migrations.py`, avec la configuration
TEST explicitement sélectionnée et sans affichage des secrets, a d’abord vérifié
qu’une seule migration restait en attente : `v306_live_recuperations_carnet.sql`.
La migration a ensuite réussi : version **306** enregistrée, empreinte conforme,
table `live_recuperations_carnet` présente et **quatre index `indisvalid=true`**.
Limites d’attente SQL/verrou appliquées ; aucun import ni e-mail déclenché.
Les commits applicatifs **backend `59b300b`** et **Marketplace `4cdf8bf`** ont
été créés et poussés sur leurs `origin/main` respectifs. Les cinq dépôts restent
indépendants. Aucune recette applicative déployée n’est déduite de ces pushes
ni de la migration seule ; le déploiement hébergé n’a pas été vérifié ici.

[Spécification CN-01 à 17](localeo-live-entree-unique.md#évolution-du-9-novembre-2026--carnet-personnel-unifié-e73-evo-live-carnet),
[conception §10](localeo-live-adhesion-conception.md#10-carnet-personnel-unifié--e73-evo-live-carnet)
et [audit PDF](../../comptes-rendus/audits/marketplace/20261109-Audit%20Localeo%20Live.pdf).
Spécification puis implémentation demandées ; **réalisation locale** dans
Marketplace/Live et backend, avec modifications documentaires communes. Bases lues :
projet `13565af`, Marketplace `6d9e783`, backend `8851cbd`. Le PDF utilisateur,
initialement non suivi, est conservé intact. Les preuves FD/LA/LH historiques
ne valident pas les nouveaux critères CN.

Les cinq sections et la recette finale du rapport sont reliées aux 17 critères.
Lecture des quatre pages et contrôle visuel du PDF réalisés ; aucune recette
applicative ou essai physique n’en est déduit. Décisions utilisateur résolues :
**téléphone classique obligatoire**, tombola publique sans téléphone ;
**récupération des participations et lots associés uniquement**, coffrets par
leur récupération existante. Aucun nouveau compte habitant.

| Périmètre | Réalisation et preuves propres à CN |
| --- | --- |
| CN-01/02/03/06/09 | `LiveUnifiedCarnet`, `LiveRoot`, navigation à trois entrées, filtres/position conservés, retour générique vers carnet connu et liens précis préservés ; vraies références favorites distinctes des anciens suivis Animation. 51 objets : page initiale 12 puis 24 sur action ; stockage refusé, vide, erreur et couverture partielle testés. |
| CN-04/05/15/16 | Résumés autorisés via deux lectures agrégées bornées à 12, pas d’appel par carte ; snapshot coffret explicitement ancien et droit vérifié dans le détail. Coffret 2/2 utilisé reconnu historique. Deux participations d’une animation, refus installation, anonymisation, token distinct et annulation des GET sur sortie vérifiés ; mutations de carnet signalées entre onglets sans credential. |
| CN-07/08/11/12 | Raccourcis seulement si deux périodes et plus de trois cartes, territoire conservé si ambigu/multiple ; condition essentielle et règlement accessibles, formulaire compact/autocomplete. Téléphone classique toujours requis et e-mail seul tombola. Confirmation fondée sur l’objet réel ; ouverture personnelle après ajout effectif, pas de faux accès après simple demande e-mail. |
| CN-10 | Routes publiques de demande et confirmation, challenge 15 minutes usage unique, quotas et renvoi cinq minutes ; confirmation volontaire puis ajout de chaque participation. Coffrets exclus, accès révoqués/expirés/anonymisés non réactivés. 503 sans migration/capacité, 410 invalidité/rejeu, ancien backend conserve guides, sauvegarde et récupération par animation. |
| CN-13/14/17 | Cloche visible et au même emplacement, engrenage, verbes et noms accessibles. Carnet mixte passeport commencé/coffret partiel/lot à retirer, première action entière et suite perceptible à 390 × 844 ; 320 × 568 et 1280 × 800 sans débordement. Clavier et texte 200 % couverts par les parcours ; essais tactiles/physiques et étude habitant non exécutés. |

### Contrôles exécutés sur les arbres locaux du 9 novembre

- **Backend : 686 réussis**, commande isolée architecture + classes du domaine
  + couverture des use cases selon AGENT.md. Aucun skip utilisé comme réussite.
- **47 tests ciblés réussis**, via `scripts/validation/test_isolated.py` avec
  `tests/domain/animation_locale/test_recuperation_carnet.py`,
  `test_recuperation_carnet_dedicated.py`, `tests/api/test_recuperation_carnet.py`,
  `tests/unit/test_demo_comptes_internes.py` et
  `tests/security/test_conservation_saas_structure.py` : nominal/refus, réponse
  neutre, quotas, pas de renvoi automatique, anonymisation/expiration/révocation,
  limite 50, readiness table/colonne/index et restauration du générateur.
- **86 tests supplémentaires réussis** :
  `tests/application/exploitation/test_schema_readiness.py`,
  `tests/unit/test_demonstration_registry.py`,
  `tests/security/test_conservation_saas_structure.py`, via le même runner.
  Cette série recoupe une partie des 47 ; les nombres ne sont pas additionnés
  comme un nombre de critères distincts.
- **Persistance réelle : 5 tests réussis** dans
  `tests/integration/test_recuperation_carnet_persistence.py`, dont deux SQLite
  et trois PostgreSQL 18 sur base locale jetable explicitement autorisée par
  `--postgres-test-url`. Concurrence de deux confirmations : un succès/un refus ;
  rollback de consommation et jeton ; projection ORM réelle avec 31 anciens
  tokens mais un seul chargé ; v306 exécutée deux fois ; fermeture des preuves
  après restauration. Le passage combiné avec les dix tests API d’alors comptait
  **15 réussites** ; les six probes de readiness ont été vérifiées ensuite dans
  les 47. Aucun PostgreSQL TEST/exploitation utilisé pour ces tests.
- **Frontend : 24 tests Node** modèle/ordre/navigation/invalidations et
  **2 tests Node récupération** réussis ; `npx eslint src tests` réussi.
  `npm run lint` global reste **non achevé**, refus Windows EPERM sur
  `output/bum-politique/pytest-approval-1` ; aucun dossier ni configuration lint
  modifié pour contourner ce contrôle.
- **Navigateur : première série 73/74**, un véritable chevauchement du refresh
  et de la recherche à 390 px avec texte 200 % ; CSS corrigé sans affaiblir
  l’assertion. **Reprise de 31 parcours réussie**, comprenant cette régression,
  carnet mixte, inscription historique unifiée, requêtes annulées, anonymisé,
  récupération volontaire/410/503 et repli ancien backend.
  **Six contrôles finaux de navigation réussis** après le retour du logo vers
  l’entrée générique : racine du service Animation, objet exact et paramètres
  publics conservés sans token. Suites `live-carnet-shell`, `live-unified-carnet`,
  `live-carnet-recovery`, `live-home-community`, `live-participations-unified`.
  La série initiale incluait aussi `live-carnet-compact`,
  `live-registration-clarity`, `e74-tombola-email`, `live-discovery-continuity`
  et `live-hierarchy-fluidity`. Builds de production isolés, `.env` neutralisés,
  API simulées et aucun trafic fournisseur. Les deux premiers échecs d’un
  essai parallèle de formulaires provenaient de reconstructions concurrentes
  de `dist` ; exécutions suivantes coordonnées sur un bundle unique.
- **Passe visuelle finale** : 12 parcours carnet/récupération relancés avec
  succès après harmonisation des boutons et tailles de texte (utile 16 px,
  métadonnées 14 px). Captures du carnet mixte et de la réponse neutre e-mail
  inspectées à 390 × 844. Tampons visuels bornés à huit emplacements à partir
  de la progression autorisée ; le cas mixte relancé vérifie un tampon acquis
  sur deux et l’action entière dans le premier écran. Couleurs des nouveaux
  composants contrôlées : six couples texte/fond, ratios **5,29 à 13,35:1** ;
  cette mesure ciblée ne vaut pas audit d’accessibilité exhaustif.
- **Contrat** : export E42 régénéré hors ligne (**80 chemins**), y compris
  réponses 429/503/410 et tags public/animation_locale ; champs des lecteurs
  alignés. Revue indépendante : annulation des lectures, coffret entièrement
  utilisé, borne d’un token par participant, index global e-mail, disponibilité
  et réponses documentaires corrigés ; aucun constat de code ouvert à la fin.
- **Documentation et diff** : `py -3.14 scripts/check_guidance.py` réussi,
  **97 guides / 1 156 liens, zéro erreur et avertissement** ;
  `py -3.14 scripts/sync_documentation.py --check-sources` : **148 documents
  vérifiés**. Les 17 IDs CN sont uniques et couvrent les pages 1 à 4/sections
  1 à 5 du PDF. Contrôles d’espaces du diff réussis dans les trois dépôts.

### Impacts et limites de livraison

Migration **v306**, table SECRET et index, capacité annoncée après readiness,
outbox email et fermeture des preuves après restauration intégrés. Registre et
adaptateurs de démonstration ajustés et testés ; aucune génération sur une cible
réelle. Pro, Animation et Commerçant n’ont pas de consommateur à modifier :
inscriptions classiques, téléphone, jeu, gain et validation QR/PIN conservent
leurs contrats. Pas de migration de bibliothèque v1 ni de transfert silencieux
inter-origines. Guide Live E42, README Marketplace et
[procédure de configuration E73](../../exploitation/environnements/configurer-epic-73.md#complément-du-9-novembre--carnet-unifié-et-récupération)
actualisés. Livrer backend + migration/readiness avant frontend ; URL Live
et worker d’outbox existants, aucun nouveau flag ou secret spécifique.

Les bornes sont testées ; **ni charge mixte représentative ni EXPLAIN de
qualification N/10N ne sont attestés pour ce complément**. Les réserves LP/LA-16
restent ouvertes ; ne pas en déduire une capacité d’hébergement ou une clôture
de ces réserves. Pas de mail réel, recette sur appareil physique ou activation
TEST démontrés. Les seuls contrôles documentaires ne prouvent pas la recette.

PostgreSQL jetable arrêté. La suppression du dossier temporaire
`C:/Users/casta/AppData/Local/Temp/localeo-live-recovery-575510c0a1ac4aa099410919e9019000`
a été refusée par le contrôle automatique (« blocked by policy ») ; pas de
contournement, le dossier arrêté reste sur disque. Le serveur navigateur
manuel 8191 est également arrêté.

Clôture historique E73 et réserves LA-16/LP conservées. La réalisation locale
initiale ne déclenchait pas de commit, push ou migration TEST ; les opérations
ultérieures explicitement demandées sont consignées en tête de cette section.
Aucun envoi réel ni recette applicative hébergée exécutés pour cette évolution.

Version de conception du **17 octobre 2026**, réalisation locale commencée le **18 octobre 2026**. [Dossier](README.md), [architecture](architecture-contrats.md), [critères canoniques](../../roadmap/terminees/epic-73-animation-et-ou-coffrets-backlog.md). La matrice décrit les preuves attendues ; leur exécution effective et leurs limites sont enregistrées par lot dans le [suivi de réalisation](suivi-implementation.md). Un scénario sans preuve enregistrée reste non exécuté. Un lien vérifié ou une revue documentaire ne valide pas un comportement applicatif.

## Correctif local — authentification des batchs techniques, 9 novembre 2026

Incident TEST fourni à **12:18:08 UTC** : `saas.exports.traiter` reçoit
**HTTP 401 — Admin session required**. Le middleware global excluait à tort
de ses routes authentifiées par clé les deux tâches SaaS (`exports/traiter`,
`couts/traiter`) et les trois tâches CRM (`actualisations`, `referentiels`,
`qualification`). Le refus intervenait avant `require_scope('internal:batch')`.
Les tests précédents de route SaaS montaient un routeur isolé, sans ce middleware.

Reproduction avant correction sur l'application complète, clé synthétique
valide et aucune session ERP : même 401 et même message. Correctif sur la base
backend `1b3e27c` avec changements locaux : ajout des cinq couples **POST et
chemin exact**, sans exception par préfixe ni modification des dépendances de
clé. Le batch d'import CSV figurait déjà dans cette liste ; cette trace ne
démontre pas la cause d'un compteur CRM resté à zéro.

Preuves sous le runner isolé Python 3.14 : **102 tests réussis** sur batchs,
ordonnanceur, client HTTP et middleware réel ; **682 tests réussis** sur
architecture et recensements domaine/use cases. Clé valide sans cookie acceptée,
clés absentes/inconnues/inactives/mauvais scope refusées, GET et chemins voisins
toujours protégés, alias historique soumis à la clé. Couverture de toutes les
routes internes du catalogue planifié, client réel de l'ordonnanceur et sécurité
OpenAPI vérifiés. Aucun worker métier réel, envoi fournisseur ni donnée
d'exploitation utilisés dans cette reproduction.

Impacts : backend et documentation canonique (guide d'exploitation SaaS et
contrat E71 pour les trois routes CRM). Ni migration, changement d'activation,
générateur de démonstration ni modification des trois frontends nécessaires.
La vérification sur TEST reste à effectuer après déploiement ; **aucun
déploiement ni modification de clé ou de configuration distante exécuté**.

## 1. Traçabilité des 63 critères

### Évolution — E73-EVO-LIVE-FICHE, 9 novembre 2026

**Spécification initiale** des [12 axes FD du rapport visuel](../../comptes-rendus/audits/marketplace/localeo-live-fiche-animation-ux-ui-2026-11-08.md), suivie de la réalisation locale ci-dessous.
Les [12 critères canoniques](localeo-live-entree-unique.md#évolution-du-9-novembre-2026--fiche-animation-immersive-e73-evo-live-fiche)
et la [conception §9](localeo-live-adhesion-conception.md#9-fiche-animation-immersive--e73-evo-live-fiche)
fixent composition, guide et conditions publiques, action contextuelle,
indicateurs/aperçus bornés, flyer, ancres et gestion des lectures.

| État de preuve lors de la spécification | Résultat / reste à produire à cette étape |
| --- | --- |
| Baseline visuelle du 8 novembre | Fiche Delphine sans flyer, fiche TCA avec flyer et accueil observés dans Chrome, bureau et preset iPhone 16 393 × 852. Raccourci Conditions restant fermé et condition d’achat cachée constatés ; CTA fixe mobile accessible. Pas de nouvelle recette de correction déduite de ces observations. |
| Risques issus du code | Choix de participation unique/multiple/manquante, copie annulée/résultat et mélange A→B restent à reproduire avec fixtures et réponses pilotées. Ils ne sont pas présentés comme défauts privés recettés sur TEST. |
| Cible E73-FD-01 à 12 | Suites unitaires et navigateur, états/moteurs, conditions longues, clavier/zoom/contraste, image en erreur, annulation/revalidation et non-régression des composants partagés : **prévus, non exécutés**. Recette et impacts au §9.7. |
| Livraison | Marketplace/Live, contrats actuels ; pas de migration, configuration ni règle backend nouvelle identifiée. Aucun script SQL, test applicatif, commit, push ou déploiement effectué par cette phase. |

La clôture historique E73 et les preuves LA/LH/LP sont préservées. La réserve
de capacité LA-16 n’est pas fermée par une spécification ni par une recette
visuelle future. Les travaux locaux antérieurs du header et de performance
restent distincts. Les contrôles documentaires et la revue ciblée de cette
phase sont consignés après leur exécution, sans valoir réussite applicative.

**Contrôles de spécification du 9 novembre 2026** — base projet `e04248e` et
travaux locaux conservés : **12 critères uniques, 12/12 axes FD reliés**,
matrice des impacts vérifiée ; guidance ciblée **103 guides, 1 384 liens locaux,
zéro erreur et avertissement**, **148 sources exportées vérifiées**,
`git diff --check` réussi. Revue indépendante des producteurs/consommateurs en
lecture seule, puis relecture des corrections : absence de résultat public dans
le DTO actuel, refus d’annulation public distinct de l’historique, coffrets
embarqués distincts des lots paginés serveur, conditions historiques et portées
de refus intégrés. Aucun écart bloquant documentaire restant identifié ;
les tests applicatifs et le rendu corrigé restaient à produire à cette étape.

#### Réalisation locale de la fiche publique

Arbres de travail du **9 novembre 2026**, bases Projet `e04248e` et Marketplace
`c40ee5a`, avec les travaux locaux antérieurs du header et des spécifications
de performance préservés. La variante publique Live est isolée dans
`LivePublicAnimationView` ; l’inscription, le jeu et les détails historiques
conservent leurs composants partagés et leurs règles.

| Critères | Réalisation / preuves de comportement |
| --- | --- |
| FD-01/02/07 | Promesse par moteur, conditions publiques intégrales avant inscription, guide de trois repères maximum, ouverture et focus des conditions par lien, clavier et hash direct. Helpers testés sur chaînes/tableaux historiques, objets malformés, null et zéro ; aucune clé technique ou solution divulguée. |
| FD-03/08/11 | Accès unique par UUID précis, choix explicite entre plusieurs accès, installation seule orientée récupération, favori et fiche sauvegardée distincts d’une inscription ; stockage refusé explicite. Futur ouvert/fermé, motif public, clôture et refus du catalogue testés. Aucun résultat public ni QR personnel ajouté. Récupération ouverte sans envoi implicite. |
| FD-04/05/06 | Une métrique dominante réelle, autres comptes y compris zéro dans En chiffres. Trois lots et deux partenaires en aperçu ; trois modes de dotation, quantités absentes, formation, pages de 25, panne/réessai et refus des lots distincts. Coffrets déjà embarqués paginés en présentation ; curseur serveur pour lots libres et bons. Chasse sans liste de lieux futurs. |
| FD-09/10 | Flyer configuré après le titre, aucun média de remplacement inventé ; image lente/en erreur sans déplacement des commandes. Cibles tactiles, texte à 200 %, largeur 320/393/768/1280, barre retour/actualisation, contraste et focus vérifiés. La revalidation silencieuse ne décale pas le titre. Le contexte d’origine, le focus et la position sont transportés à l’activation du lien vers l’annuaire ou le profil. |
| FD-12 | Identité de route isolée, requêtes annulables et réponse d’ID incorrect refusée ; A→B et réponses inversées, mutation de carnet/installation, focus+visibility après 60 secondes, double refresh, panne datée et refus confirmé distincts. L’échec privé ne détruit pas le public. Refus des lots propagé sans révocation du carnet ; pages remplacées atomiquement par révision publique. |
| Badge de notifications en découverte | Aucun POST d’installation lors de l’ouverture publique ; lecture de l’installation existante seulement. Réponse ancienne ignorée après changement d’identité et badge purgé sur refus, sans recréation silencieuse. Les autres parcours de notifications conservent leur fonctionnement. |

Les premiers essais ont fait corriger le contraste du CTA écrasé par un style
global, le POST d’installation déclenché par le badge, le déplacement du titre
pendant une revalidation et les portées de refus/identité. Le contrôle nominal
mobile avec titre et conditions longs a placé le flyer après les conditions
et les actions pour préserver le premier écran. Les fixtures
historiques de récupération acceptent maintenant les paramètres de capacité
du vrai transport ; l’assertion d’identité publique n’a pas été affaiblie.
Les anciens tests de fiche suivent la décision FD : une métrique dominante
et les comptes secondaires repliés remplacent les trois grands compteurs ;
les lots publics utilisent des pictogrammes, le flyer restant le seul visuel
configuré de la fiche. Les assertions de conditions, droits, sources, statuts,
dimensions, absence de faux chiffres et comportement mobile sont conservées.
Le test historique des dix communes vérifie maintenant le nom accessible et
le résumé « deux communes +8 », déjà présent dans `LiveDiscovery` au HEAD
`c40ee5a` : dix choix dépliables au clavier, hauteur compacte et absence de
débordement restent contrôlés. Aucun changement de cet accueil n’est imputé
à la réalisation FD.

**Impacts.** Marketplace et documentation canonique seulement. Les options
`signal` ajoutées aux deux méthodes HTTP sont compatibles avec leurs lecteurs
existants ; aucune route, payload ni génération OpenAPI ne change. Backend,
ERP, Pro, Animation, schéma de données et générateur métier sans adaptation :
la présentation et ses fixtures synthétiques utilisent les contrats existants.
Aucune migration ni configuration à appliquer. Le volume des coffrets
embarqués demeure une réserve LP-02 ; la capacité LA-16 et les 18 critères LP
restent distincts. Pas d’appel à une base d’exploitation, d’inscription,
d’email ou de notification réelle pour ces vérifications.

**Revue indépendante.** Les constats de refus de sous-page, changement
d’identité des notifications et restitution du contexte ont été intégrés ;
la dernière relecture statique ne relève plus de blocage sur ce périmètre.
Les résultats exécutés finaux et la recette graphique sont consignés à la fin
de cette section, sans valoir déploiement.

**Résultats exécutés.** Chromium/Playwright sur bundle Vite de production isolé,
API entièrement simulée, service worker bloqué, Node 24.14.0 ; aucune lecture
de configuration opérateur ou connexion à TEST. Commandes depuis Marketplace :

| Contrôle | Résultat réel |
| --- | --- |
| `node --test tests/security/live-adhesion-api.test.cjs tests/security/live-dashboard-api.test.cjs tests/security/live-personal-refresh.test.cjs tests/security/live-public-detail-presentation.test.cjs` | **25 réussis, zéro échec/skip**, exit 0. Comprend limites de trois GET, délai attente comprise, signaux d’annulation, secrets uniquement en en-têtes et sélecteurs publics. |
| `live-public-detail-fd.spec.cjs` | **44 cas distincts vérifiés** : 41 réussis en série complète, puis trois ajouts (retour complet, budget nominal et UUID majuscule) réussis ; 13 scénarios affectés par les dernières corrections rejoués sur le bundle final, exit 0. |
| `live-animation-challenge.spec.cjs` | **12 réussis**, exit 0, sur les attentes FD révisées et les quatre moteurs/états historiques. |
| `live-animation-surface`, `live-habitant-access`, `live-registration-clarity`, `live-messages-product`, `live-merchants`, `live-mobile-actions` | **57 cas distincts vérifiés**. Série initiale : 56 réussis et un ancien libellé de communes en échec (exit 1) ; assertion adaptée au composant déjà présent, puis **six cas mobiles rejoués réussis**, exit 0. |
| Dernier rejeu navigateur | **19/19 réussis**, exit 0 : 13 FD affectés et six cas mobiles, captures finales dans `test-results/fd-delta/`. Journaux locaux `tmp/fd-visual-delta.log`, `tmp/fd-visual-complete.log`, `tmp/fd-regression-final.log`. Aucun contrôle ignoré présenté comme réussi. |
| Lint / build | ESLint sur tous les JS/JSX/MJS/CJS versionnés et les quatre nouveaux fichiers : exit 0 ; derniers fichiers modifiés contrôlés à nouveau : exit 0. Build Vite production isolé du serveur `scripts/serve-visual-tests.cjs` réussi, sans réécriture de la configuration publique opérateur. |

Les preuves navigateur combinent les séries et leurs rejeux ciblés : il ne
s’agit pas d’un unique passage global de 113 cas. Les essais intermédiaires
en échec restent consignés ; chaque écart a été corrigé puis rejoué. Le lint
global `eslint .` rencontrait des `EPERM` de parcours des anciens répertoires
temporaires `output/` et `tmp/` ; le lint final sur la liste Git explicite et
les nouveaux fichiers vérifie les sources sans dépendre de ces sorties.

**Recette visuelle/accessibilité.** Captures finales inspectées en mobile
393 × 852 avec/sans flyer, texte long à 200 % en 320 × 568, tablette 768 × 1024
et bureau 1280 × 800. Conditions intégrales avant CTA, navigation basse sans
chevauchement des actions, image en erreur à géométrie stable, absence de
débordement horizontal et focus/retour contrôlés. Contrastes mesurés sur le
rendu : texte et actions ≥4,5:1, focus ≥3:1 ; CTA bleu nuit/blanc 15,13:1.
Pas de résultat public inventé, célébration sur lecture, inscription ou email
réel déclenché par la recette.

**Bilan du périmètre FD : 12/12 critères couverts par les preuves locales.**
Contrôles documentaires finaux : **103 guides, 1 388 liens locaux, zéro erreur
et avertissement**, **148 sources exportées vérifiées** et `git diff --check`
réussi dans les deux dépôts. Les trois dépôts applicatifs voisins restent
inchangés. La clôture
historique reste inchangée ; performance LP/LA-16, recette déployée, commit,
push et déploiement ne sont pas déclarés réalisés par cette livraison locale.

### Évolution — E73-EVO-LIVE-PERFORMANCE, 8 novembre 2026

**Phase de spécification uniquement.** Les onze constats identifiés API-01 à
API-08 et LIVE-01 à LIVE-03 de l’[audit performance](../../comptes-rendus/audits/backend/audit-performance-api-localeo-live-2026-11-08.md)
sont détaillés en [18 critères LP](localeo-live-entree-unique.md#évolution-du-8-novembre-2026--performance-des-lectures-live-e73-evo-live-performance),
avec [contrats, architecture et recette §8](localeo-live-adhesion-conception.md#8-performance-des-lectures--e73-evo-live-performance).
Les critères LP complètent LA-16 ; aucune preuve historique ni le statut terminé
d’E73 ne les valide. Les sources applicatives ne sont pas modifiées par cette phase.

| État de preuve | Résultat / reste à faire |
| --- | --- |
| Baseline publique de l’audit | 27 GET TEST mesurés, 27 réponses 200, trois essais par route ; fiche autour de 952 ms et ancien catalogue jusqu’à 1 251 ms. Pas un p95 ni une preuve de capacité. |
| Baselines isolées de l’audit | Benchmark : 1 test réussi en 73,91 s mais 3/8 objectifs p95 dépassés ; comptage SQL : 1 test réussi en 20,37 s, ancien catalogue 20/58 SELECT pour 12/50 cartes contre 7 constants sans filtre texte. Détails, matériel et limites au rapport, pas de charge sur TEST partagé. |
| Cible LP-01 à LP-18 | Tests d’implémentation et de compatibilité, nouvelles mesures HTTP/SQL, miniatures et charge mixte/saturation **non exécutés**. Chaque scénario de §8.9 reste à produire et à consigner ici. |
| Migrations / déploiement | Regroupements sans migration métier ; index/miniatures/projection éventuelle additifs à préciser à l’implémentation. Aucun numéro réservé, script exécuté, activation, commit ou push dans cette phase. |

La conception prévoit le diagnostic avant choix d’index ou compteur, les
variantes opt-in pour les anciens clients et la protection de chaque accès
privé. Aucun arbitrage métier bloquant identifié ; qualification matérielle
et plans restent nécessaires pour vérifier les critères concernés. Les
contrôles documentaires et la revue de contrats sont consignés à la fin de la
phase ; ils ne valent pas tests applicatifs réussis.

**Contrôles de spécification du 8 novembre 2026** — base projet `e04248e` et
travaux locaux préservés : **18 critères LP uniques, 11/11 références de constats
couvertes**, matrice des impacts cohérente ; guidance ciblée **103 guides,
1 380 liens locaux, zéro erreur et avertissement**, **148 sources exportées
vérifiées**, `git diff --check` réussi. Revue indépendante de contrats en lecture
seule et exploration ciblée des lecteurs : distinctions historique/badge,
valeurs nulles, identité privée, curseurs et ordre de l’UPDATE intégrés.
Le cache inter-requêtes de readiness est écarté en V1 pour préserver la détection
d’une projection invalide ; son coût reste mesuré. Aucun test applicatif nouveau
n’est exécuté ou déclaré réussi pendant cette spécification.

### Évolution — E73-EVO-LIVE-HIERARCHIE, 8 novembre 2026

Les huit recommandations du nouvel audit sont spécifiées en
[12 critères LH-01 à LH-12](localeo-live-entree-unique.md#évolution-du-8-novembre-2026--hiérarchie-et-fluidité-e73-evo-live-hierarchie).
Les matrices fonctionnelles et la [recette §7.6](localeo-live-adhesion-conception.md#76-recette-et-livraison)
décrivent les preuves à produire. **Réalisation locale dans Marketplace/Live**,
avec preuves applicatives propres à ce complément ci-dessous ; aucune migration
ou configuration nouvelle nécessaire.
La réserve LA-16 et les preuves des livraisons précédentes restent distinctes.
Les contrôles documentaires de cette phase ne valident pas les critères UX.

**Phase de spécification.** Contrôles du 8 novembre, base projet `598ae97` et modifications documentaires :
**12 critères uniques, R01–R08 tous référencés** ; contrôle de guidance sur les
documents touchés et guides : **103 guides, 1 334 liens locaux, zéro erreur et
avertissement** ; **148 sources exportées vérifiées** ; `git diff --check`
réussi. La revue indépendante a fait préciser le remplacement atomique des
fenêtres paginées, son budget et le repli du focus après disparition d’un élément.
Ces contrôles portent sur la préparation et restent distincts des résultats
applicatifs de la réalisation suivante.

#### Réalisation locale de la hiérarchie Live

Arbres de travail du **8 novembre 2026**, bases Projet `598ae97` et Marketplace
`498b939`, avec modifications locales. L’accueil affiche le contexte communal,
une prochaine action personnelle au plus, puis la navigation commune
Animations / Commerçants et les deux périodes. Les styles sont repris dans leurs
sources, sans nouvelle feuille globale de surcharges ni illustration inventée.

| Critères | Réalisation et preuves ciblées |
| --- | --- |
| LH-01/02 | Contexte compact nommé, action personnelle unique, raccourcis et titres de périodes distincts, vide réel séparé de l’attente. Suites `live-hierarchy-fluidity`, `live-home-community`, `live-home-communes` et `live-home-density`. Le premier CTA reste au-dessus de la navigation basse à 390 × 844, avec ou sans flyer. |
| LH-03/04/05 | Conservation des dernières lectures dans le seul contexte courant, fraîcheur datée en cas de panne, refus privés purgés, générations annulées/ignorées et refresh mutualisé. Fenêtres publiques reconstruites hors écran puis remplacées ensemble, y compris au réessai après une panne partielle multi-communes. Suites Node personnelles/navigation/fenêtres, `live-personal-refresh`, `live-discovery-continuity`, `live-hierarchy-fluidity` et annuaire. |
| LH-06 | Même navigation à deux liens, paramètres publics autorisés conservés séparément par vue, quatre entrées basses inchangées. Aucun appel annuaire pour afficher ce lien ; filtres d’animation explicites et retirables. Cas dédiés de hiérarchie et annuaire. |
| LH-07/08 | Promesse adaptée au moteur, dates courtes, une métrique réelle et un CTA principal ; favoris/partage secondaires. Variante graphique sans photo et ratio réservé pour le flyer connu, maintenu en cas d’échec. Suites `live-discovery-dynamics`, `live-discovery-unique` et hiérarchie. |
| LH-09/10 | Annuaire dans le cadre Live, fenêtre de cinq pages/60 commerces, revalidation atomique, ancre/focus au retour, photo autorisée ou icône et horaires absents explicites. Helper d’adresse : seules les lignes consécutives équivalentes sont masquées ; valeur source et itinéraire restent identiques. Suite annuaire et `live-merchant-window.test.cjs`. |
| LH-11/12 | Aides et fraîcheur secondaires, panne distincte du vide, indicateurs locaux et navigation sans animation bloquante. Mouvement réduit, clavier, focus, cibles tactiles et contrastes sur rendu vérifiés par les suites hiérarchie/accessibilité ; aucune nouvelle célébration sur lecture. Les règles de reçu confirmé du jeu sont inchangées. |

**Impacts.** Seuls Marketplace (code, styles, fixtures/tests, README) et ce dépôt
documentaire sont modifiés. Le backend conserve statuts, éligibilité, droits,
gains et révocation ; la conservation d’une lecture ne crée aucune autorisation
pour QR, PIN ou retrait. Aucun changement de domaine, API, contrat OpenAPI ou
embarqué, permission, schéma SQL, configuration ou générateur de démonstration.
Les anciennes origines et accès personnels utilisent les mêmes routes.
Les fixtures sont synthétiques, les API simulées et le build navigateur isolé
ignore les fichiers d’environnement opérateur ; aucune écriture TEST ni envoi.

**Vérification.** La revue indépendante a notamment corrigé le réessai d’une
période multi-communes et le bornage des pages brutes conservées hors DOM.
La correction du focus au réessai conserve l’assertion existante. La fixture des
participations accepte désormais le paramètre de capacités moteur déjà envoyé
par le producteur existant ; les assertions d’éligibilité QR sont inchangées.
Les premières passes en échec restent dans les rapports locaux, sans skip.
Le défilement progressif hérité du document marketplace est désactivé sur Live
pour restituer immédiatement l’ancre ; la trace initiale montrait le déplacement
avant tout remplacement de données. Le contrôle clavier final n’ajoute aucun
défilement depuis le test pour rendre artificiellement une commande visible.
Les rappels de restauration à 120/420 ms sont remplacés par une restauration
unique : l’annuaire respecte une interaction commencée pendant la première
lecture ; le catalogue attend aussi la stabilisation de la zone personnelle.
La revalidation des récompenses ne redevient pas une première attente et
n’insère plus une mention de couverture déplaçant le CTA. Accueil et Mes lots
gardent leurs contrôles occupés jusqu’à la fin de cette séquence.

| Commande / périmètre Marketplace | Résultat |
| --- | --- |
| `node scripts/run-security-tests.cjs` | **203 réussites, zéro skip**, rapport `tmp/lh-security-final.log` ; fenêtres brutes/visibles pour 1/2/3/4/10 communes, rollback, accès personnels, navigation publique et suites de sécurité existantes. |
| `npm run test:server` | **13 réussites, zéro skip**, rapport `tmp/lh-server-final.log`. |
| ESLint sur `src` et tous les tests nouveaux/modifiés | Réussi ; ce périmètre évite le répertoire temporaire Windows interdit déjà documenté, sans présenter `eslint .` comme exécuté avec succès. |
| Playwright, hiérarchie/continuité/accessibilité/bornes/lots/lectures privées | **45/45 réussis**, zéro skip, flaky ou erreur globale dans `tmp/lh-acceptance-results.json` ; build production isolé, deux workers. Le dernier rejeu de continuité inclut aussi le repli vers un titre visible quand l’animation a été retirée. |
| Playwright, annuaire | **20/20 réussis** dans la passe `tmp/lh-settled-results.json` : quatre largeurs, pagination, panne, curseur périmé, retour, défilement volontaire et saisie pendant la première attente. Les quatre échecs de retour catalogue de cette passe sont corrigés puis rejoués séparément ; ils ne sont pas assimilés à des succès dans ce rapport. |
| Playwright, dernier rejeu de `live-discovery-continuity.spec.cjs` | **9/9 réussis, zéro skip**, `tmp/lh-focus-final-results.json` ; code Playwright **0** conservé explicitement. Trois pages, retour navigateur/rechargement, panne/réessai, retrait du programme, refresh, changement de communes et nouvelle pagination. |

Les **105 cas distincts de 14 fichiers** de cette recette sont vérifiés sur les
passes successives ; les effectifs de rejeu ne s’additionnent pas. Les 39 autres
cas couvrent carnet, participations, métriques publiques, communes, communauté,
densité et découverte multicommunes (`tmp/lh-browser-final.log`,
`tmp/lh-postfix-results.json` et rejeux ciblés). Les échecs intermédiaires sont
conservés avec leur cause et leur correction ci-dessus ; aucun skip ajouté.
La redirection PowerShell des avertissements stderr peut renvoyer un code
d’enveloppe 1 malgré un processus Node réussi : une sonde Node de code 0 qui
écrit seulement sur stderr reproduit ce cas. Le JSON de la passe 45 contient
45 succès, zéro erreur globale ; le dernier rejeu conserve explicitement
`$LASTEXITCODE` pour distinguer le code Playwright de cette enveloppe.

Les suites navigateur passent par `playwright.desktop.config.cjs` ou une copie
temporaire ajoutant le rapport JSON, avec le même serveur de production isolé.
Les captures et mesures restent hors Git. La matrice couvre 320 × 568,
390 × 844, 768 × 1024, 1280 × 800 et le texte à 200 %. Les contrastes de texte,
pictogramme utile et contour de focus sont vérifiés sur leurs couleurs rendues,
y compris les fonds transparents composités ; ce contrôle ciblé ne certifie
pas toutes les pages ou tous les états de l’application.

**Mesures ciblées.** Sur la fixture reproductible à 390 × 844, le CLS initial
mesuré est **0,07544**, tous les déplacements observés inclus (seuil ≤ 0,1) ;
la stabilité pendant revalidation est vérifiée séparément par les rectangles
et le focus. Le scénario de 30 recherches et cinq changements de type effectue
**72 GET catalogue**, garde **24 cartes maximum** (borne 120) et n’appelle pas
l’annuaire. La réponse retenue du contexte 15 ne remplace jamais le contexte 16.
Après GC forcée Chromium : heap utilisé environ **5,95 à 6,67 Mo**, nœuds
**5 037 à 5 066**, écouteurs **360 au début et à la fin**. Ce sont des observations
locales sans seuil mémoire inventé ni garantie de capacité générale. Les JSON
de CLS, contrastes et compteurs sont attachés à `tmp/lh-acceptance-results.json`.

**Contrôles documentaires.** Guidance sur les guides et documents touchés :
**104 guides, 1 379 liens locaux, zéro erreur et avertissement** ;
`sync_documentation.py --check-sources` : **148 sources vérifiées**.
`git diff --check` réussi dans les deux dépôts modifiés. Ces contrôles ne
remplacent aucun test applicatif.

Ces preuves de navigateur ne constituent ni une certification d’accessibilité,
ni un essai sur appareil physique/lecteur d’écran humain, ni une mesure de
rétention. Aucun déploiement n’est annoncé et **la réserve de capacité LA-16
reste ouverte** : son benchmark backend, ses paliers de saturation et sa charge
mixte ne sont pas remplacés par ce travail de présentation. La clôture historique
E73 n’est pas modifiée ; aucun commit ou push n’est déduit de ce bilan.

#### Ajustement — titre et actualisation dans le header, 8 novembre 2026

Base Marketplace `c40ee5a` et Projet `e04248e`, avec modifications locales :
**Mon Live et son actualisation sont déplacés dans l’en-tête applicatif,
sur une seule ligne**, sans second titre dans le contenu. Le bouton utilise
toujours l’unique séquence de lecture de `LiveHome` via un portail React ; aucune
seconde instance des hooks ni nouvelle requête ajoutée. Jusqu’à 720 px, le menu
regroupe les actions secondaires, garde le non-lu visible et conserve réglages,
installation et notifications. Recherche et actualisation restent directes.
Le logo et le repère TEST restent présents ; Échap ferme le menu et restitue le
focus. Les styles sont déplacés vers leur source dans `live-play-shell.css`,
les anciennes règles du titre dans `live-home.css` sont retirées.

**37 cas navigateur distincts vérifiés sur passes successives** : 15 hiérarchie,
9 continuité, 5 densité/menu, 5 accessibilité et 3 lectures personnelles.
La passe finale en série des trois dernières suites est **13/13, code 0**
(`tmp/live-header-final.log`) ; les 24 cas hiérarchie/continuité sont verts dans
`tmp/live-header-home.log`. La première passe parallèle avait aussi un échec
de mise en place de la fixture personnelle, non reproduit dans le rejeu inchangé
en série ; sa cause temporelle exacte n’est pas établie. Le sélecteur de cibles
accessibles inclut maintenant le nouveau bouton de menu, sans baisser la borne
de nombre ou de taille des commandes. Le contrôle a révélé un contour de focus
insuffisamment contrasté sur ce bouton : corrigé à la source, seuil 3:1 conservé.

Alignement titre/bouton et absence de débordement vérifiés à **320/390/1280 px**
avec repère TEST ; clavier, contraste et texte 200 % sur la matrice existante.
Le haut de la première carte passe de **384 à 336 px** sur mobile, soit **48 px
libérés**. Captures mobile/bureau examinées ; lint ciblé et build production
isolé réussis. API entièrement simulées ; aucun essai distant annoncé.
Sans impact métier, API, droit, stockage, migration SQL, configuration ou
générateur : seule la présentation de commandes existantes change. La réserve
LA-16 et les résultats historiques restent distincts de cet ajustement.

### Évolution — E73-EVO-LIVE-ADHESION, 7 novembre 2026

Les **17 critères E73-LA-01 à 17** issus de l’audit habitant sont définis dans
la [spécification Live](localeo-live-entree-unique.md#évolution-du-7-novembre-2026--adhésion-habitant-e73-evo-live-adhesion).
La matrice de cette section porte leur préparation par lot et leurs tests prévus.
**Les preuves historiques ne valident pas automatiquement ces nouveaux critères.**
Leur réalisation et leurs tests locaux sont distingués ci-dessous des contrôles
documentaires et de l’activation. La [conception détaillée](localeo-live-adhesion-conception.md)
fixe désormais les contrats cibles, permissions, migration et budgets ; son §6
relie les 17 critères aux suites à produire. Les revues de contrats ont précisé
la révocation du suivi, les droits ERP et les trois révisions du lieu courant.
Les résultats portent sur l’arbre de travail local, en séparant les lots,
les contrôles non exécutés et les actions d’activation.

#### Phase de spécification

Contrôles de spécification détaillée du 7 novembre 2026, sur la base projet
`7245005` avec travaux locaux : 13 recommandations reliées à 17 critères uniques,
17 critères raccordés à la recette cible ; `check_guidance.py` sur les documents
touchés et guides : **104 guides, 1 453 liens locaux, zéro erreur et avertissement** ;
`sync_documentation.py --check-sources` : **148 documents vérifiés** ;
`git diff --check` réussi. Deux revues indépendantes en lecture seule des
contrats ont été intégrées. Seul le dépôt documentaire est modifié par cette
spécification ; ni test applicatif, ni benchmark, ni migration exécutés.

#### Réalisation locale de l’évolution

Arbres de travail du 7 novembre 2026, bases Projet `7245005`, Backend `868ce6f`,
Animation `d0b2afa`, Marketplace `e94201b`, avec modifications locales.
Les trois lots sont implémentés ; **la qualification de capacité LA-16 reste
partielle, avec trois dépassements du budget de latence mesurés**.
L’extension n’est donc pas déclarée terminée. La clôture historique
E73 n’est pas modifiée. Aucun commit, push, déploiement ou changement de TEST
n’est déduit de ces preuves locales.

| Critère | Réalisation et preuve de comportement |
| --- | --- |
| LA-01 | Une seule prochaine action, y compris une participation ordinaire ; priorité aux urgences confirmées, puis lots utilisables et tirages qualifiés. Helpers `live-adhesion-home.test.cjs` et Playwright `live-adhesion-home.spec.cjs`, régressions `live-home.spec.cjs`. Une couverture tronquée est annoncée, jamais présentée comme un classement exhaustif. |
| LA-02 | Écran tombola confirmé en deux étapes, sans nouvelle inscription ni e-mail. `tombola-email.test.cjs` et `e74-tombola-email.spec.cjs` vérifient succès, incertitude, reprise et absence de confirmation automatique. |
| LA-03 | Guide lien disponible/perdu/changement d’appareil, récupération et sauvegarde existantes ; installation facultative. Régressions de carnet, stockage et premier scénario `live-game.spec.cjs`. Aucun nouveau compte ni transfert automatique entre navigateurs. |
| LA-04 | Une promesse de défi et un indicateur de dynamique maximum ; image officielle uniquement. `live-discovery-dynamics.spec.cjs`, `live-discovery-continuity.spec.cjs` et accueil mobile. Les anciennes assertions de trois compteurs sont remplacées conformément à ce critère ; les contrôles de fraîcheur, retour, focus et pagination sont conservés. |
| LA-05 | Recherche en stockage, filtres publics, curseur lié au contexte et dates de Paris. `test_adhesion_live_reads.py`, `test_adhesion_live_reads_postgres.py`, tests de projection v304 et parcours LA05. Ancien backend : recherche locale explicitement limitée, nouveaux filtres désactivés ; une URL portant un filtre indisponible ne présente pas de résultats trompeurs. |
| LA-06 | Indicateur non-lu soumis à l’installation et au suivi courant ; filtres animation/non-lu conservés dans l’URL. Tests API/PG, `live-messages-product.spec.cjs` et cas messages/préférences du jeu. Afficher l’indicateur ne produit aucun acquittement ni accord implicite. |
| LA-07 | Réussite uniquement sur reçu confirmé corrélé aux versions ; répétition, ancien reçu et simple rafraîchissement restent neutres. Helpers et cas « seule une commande positive », « ancien reçu » de `live-game.spec.cjs` ; équivalent sans mouvement et statut ARIA unique. |
| LA-08 | Lots disponibles/nouveaux/échéances distincts de l’historique, trois modes existants conservés ; consignes ou dates manquantes explicitées. `live-lots-unified.spec.cjs`, helpers et cas de révocation, dont un accès valide après 50 refus. L’accueil ne synchronise pas automatiquement les accès par POST. |
| LA-09 | Qualification explicite, date connue ou « à annoncer », agenda existant sans synchronisation promise, résultat autorisé et suggestions publiques bornées. Cas tirages/suggestions de `live-game.spec.cjs` et helpers d’accueil. Aucun nouveau canal de notification. |
| LA-10 | Actions, titres et retours partagés ; styles consolidés dans leurs sources. Captures accueil, découverte, jeu, lots et messages ; aucune illustration, fréquentation ou progression inventée. |
| LA-11 | Lecture personnelle du seul lieu courant, protégée par token, étape et trois versions ; port dédié, aucune projection de lieu futur. Tests API/PG de la lecture pratique et cas de réponse tardive du jeu. Adresse/horaires absents ne deviennent pas des estimations. |
| LA-12 | Contact facultatif versionné, publication volontaire, permissions communales, révocation et audit. Domaine, orchestration, HTTP, PostgreSQL, Animation et ERP ; lecture publique/personnelle sans cache persistant. Une publication de contact n’envoie aucun message. |
| LA-13 | Bilan compact des faits attestés et résultat explicite ; absence de lot distincte de non-gagnant. Cas bilan personnel et résultats du jeu ; pas de récit reconstruit de lieux secrets. |
| LA-14 | Parcours automatisés bureau/mobile 320/390/1280 px, texte 200 %, focus, commandes accessibles, mouvement réduit et absence de débordement. Le guide mobile amène au défi sans déclencher sa validation. Lecteur d’écran humain, clavier virtuel et appareils physiques non essayés : actions d’activation séparées, pas des succès annoncés. |
| LA-15 | Annulation/ignorance des réponses obsolètes, reprise explicite, conservation filtres/carnet/focus, états partiels et erreurs distincts du vide. Tests transport, catalogue, messages, jeu et tombola ; aucun rejeu automatique d’une commande métier ajouté. |
| LA-16 | Pagination/filtrage SQL, enrichissement groupé, cache cinq contextes et plafond 120 cartes, trois lectures HTTP simultanées et délai de file inclus au timeout. Tests Node/PG et banc N/10N ci-dessous. **Charge mixte cinq minutes, paliers de saturation et environnement de référence non qualifiés : critère partiel.** |
| LA-17 | Six nouveaux événements à schéma fermé complètent le plan existant ; consentement et suspension de collecte inchangés. Suite de sécurité analytics/transport : aucun identifiant personnel, e-mail, token, position ou texte libre ajouté. Aucune rétention réelle ni amélioration chiffrée n’est annoncée. |

**Intégration et migrations.** Le domaine conserve inscription, qualification,
gains, étapes et autorisations. Les interfaces présentent leurs faits ; les
nouveaux ports couvrent contact et coordonnées publiées du lieu courant. Les
contrats E41/E42 sont générés depuis le producteur ; la copie E41 du portail
Animation est alignée. Les commandes moteur et contrats embarqués Pro restent
inchangés ; aucun changement applicatif dans Localeo Pro.

- `v303_contact_public_animation.sql` crée le contact public versionné.
  Publication/retrait sont transactionnels et idempotents ; les migrations et
  schémas incomplets sont testés. Aucun contact privé repris automatiquement.
- `v304_projection_planning_catalogue_live.sql` crée une projection technique
  séparée, indexée et synchronisée dans la transaction de ses sources. La parité
  inclut révisions publiées/non publiées, dates absentes/invalides, offsets,
  suppressions, rollback et concurrence. Les dates naïves suivent l’UTC du
  domaine ; les offsets explicites sont conservés. Les prédicats historiques
  d’autorisation restent appliqués avant la limite ; un index ne donne aucun
  droit d’accès.
- Sans schéma prêt, la capacité correspondante n’est pas annoncée active et la nouvelle route
  renvoie un 503 typé. Les anciennes lectures restent compatibles sans v304.
  Une erreur de schéma n’est pas maquillée en résultat vide ni en succès.
- Le générateur, le registre de tables, le chargeur et les contrôles de
  cohérence sont adaptés. Les tables dérivées sont restaurées après leurs
  producteurs. Sauvegarde/restauration locale PostgreSQL et rejeu des migrations
  sont vérifiés ; ces preuves n’attestent aucun objectif RPO/RTO hébergé.

**Suites exécutées.** Python 3.14, PostgreSQL 18 local dédié, API et données
synthétiques ; Node/Playwright sur build isolé avec API simulées. Aucun secret
opérateur, service d’envoi, analytics réel ni base TEST partagée utilisés.
Les effectifs ci-dessous ne s’additionnent pas : certaines passes se recouvrent.

| Dépôt / commande | Résultat et limites |
| --- | --- |
| Marketplace, `node scripts/run-security-tests.cjs` | **175 réussites, zéro skip**, rapport local `tmp/e73-adhesion-security-final.log` ; files de lectures, annulation, délai restant, analytics, contrats, suggestions et reprise. Après renommage du helper de suggestions pour éviter la résolution ambiguë Windows `.mjs`/`.jsx`, ses quatre cas sont rejoués : **4/4**. |
| Marketplace, `node --test tests/server.test.cjs` | **13 réussites**, `tmp/e73-adhesion-server.log`. |
| Marketplace, ESLint sur `src`, `scripts`, `tests` et fichiers JS racine | Réussi. Le parcours global `eslint .` rencontre un répertoire temporaire préexistant interdit par Windows ; il n’est pas présenté comme réussi. |
| Marketplace, Playwright sur accueil/inscription | Première passe **25/25** ; scénarios d’inscription complétés ensuite par l’assertion des deux étapes visuelles. |
| Marketplace, Playwright accueil/jeu/lots/messages/tombola | **40/43**, puis les **trois cas de densité passent** après déplacement des messages secondaires sous le programme. Rapports locaux `test-results/e73-adhesion-final` puis `e73-adhesion-recheck`. Les échecs initiaux sont conservés. |
| Marketplace, Playwright découverte/densité/guide | **18/23** ; cinq échecs : deux attentes de compteurs remplacées par LA-04, trois retours montrant un cache legacy ancien. Une seule métrique désormais attendue et revalidation des pages legacy au retour ; assertions de fraîcheur, focus, position et reprise maintenues. Les 18 réussites incluent densité 320/390/1280, métriques à 200 % et guide 390×844/320×568. |
| Marketplace, Playwright `live-discovery-continuity`, `live-discovery-unique`, `live-result-suggestions` | **19/19**, sur build final isolé ; les huit cas de continuité sont verts, ainsi que neuf cas communes/mobile et deux cas de périmètre des suggestions. Rapport `test-results/e73-adhesion-continuity-final`. Deux tentatives précédentes n’avaient pas démarré les tests à cause du nom de helper ambigu Windows ; renommage effectué, build normal réussi. |
| Animation, contrat HTTP contact confronté au canonique E41 | **1/1**, inclus dans les vérifications de consommateur ; ne remplace pas les parcours UI. |
| Animation, suites Node, navigateur contact et vérifications statiques | **302/302** Node avant ajout du contrat HTTP ci-dessus ; **15/15** cas composant, **12/12** cas ERP ; typecheck, lint et build réussis. Éditeur chargé à la demande, bundle principal 498,35 ko et chunk 6,04 ko. |
| Backend, runner isolé, contrôles d’architecture | **683 réussites** sur le groupe final, avec `-s`, après introduction du port du lieu courant. Le passage avec capture avait **682 réussites et un échec `WinError 6`** du sous-processus Git ; désactiver la capture rétablit les descripteurs Windows, sans modifier l’assertion. Une revue ne remplace pas ce contrôle. |
| Backend, tests API/PG/catalogue de lecture | **25 réussites**, puis **11 réussites** ciblées sur les dernières gardes/erreurs ; authentification, configuration absente/étrangère, révocation et cinq requêtes SQL sur la lecture personnelle du contact. |
| Backend, contact public, runner isolé | **63 cas distincts validés** : domaine 18, HTTP 6, repository 4, PostgreSQL 14, générateur 1, registre 20 ; dernier rejeu HTTP/repository **10/10**. Suites `test_contact_public_animation_dedicated.py`, `test_contact_public_animation.py`, `test_contact_public_repository.py`, `test_contact_public_animation_postgres.py`, `test_demonstration_contact_public.py` et tests de registre. |
| Backend, projection v304 et restauration | **44 cas distincts validés**, dont registre commun à la ligne précédente ; **41/42** initialement puis **4/4** en 69,54 s après correction du harnais de restauration. `test_projection_dates_catalogue_live_postgres.py`, `test_demonstration_projection_planning.py` et registre. Conserver les tables réfléchies du vrai chargeur évite le `onupdate` ORM Python ; égalité intégrale des tables conservée. Dump/restauration physiques PostgreSQL inclus. |

Le premier lancement du dump contact avait rencontré le pipe `stdin`
Windows : l’outil utilise ensuite un fichier physique, dont le rejeu réussit.
Les tests de restauration v304 vérifient ensuite une modification des sources :
les triggers restaurés restent opérationnels. Les tests PostgreSQL passent par
`scripts/validation/test_isolated.py ... --postgres-test-url <base locale jetable> -q` ;
le cluster est isolé sur localhost, sans fichier d’environnement opérateur.

Commande du groupe d’architecture final :
`python scripts/validation/test_isolated.py tests/architecture tests/domain/test_domain_dedicated_classes.py tests/application/use_cases/test_use_case_business_test_coverage.py tests/domain/animation_locale/test_lieu_courant_pratique_repository_dedicated.py -q -s --tb=short`.
Le job PostgreSQL du workflow backend intègre les trois nouveaux fichiers
fonctionnels `test_adhesion_live_reads_postgres.py`,
`test_contact_public_animation_postgres.py` et
`test_projection_dates_catalogue_live_postgres.py`. YAML et chemins vérifiés ;
aucune exécution CI distante annoncée. Le banc de performance reste une commande
explicite séparée, dont un succès SQL/mémoire n’atteste pas les budgets temporels.

**Relectures indépendantes.** Contrats, gardes de visibilité et accès personnels,
contact public, restitution des reçus et parcours habitant ont été relus par des
agents distincts. Les constats intégrés portent notamment sur l’appartenance de
la configuration publiée, les trois versions du lieu courant, la qualification
du tirage, les participations à 100 % non qualifiées, les bornes du fallback et
les filtres indisponibles. Les captures et traces restent hors Git.

**Mesure de capacité — LA-16 non accepté.** Le banc
`tests/security/test_adhesion_live_read_performance.py` est exécuté avec le runner
isolé et une base locale jetable. Il mesure les lectures de catalogue et conserve
les plans `EXPLAIN ANALYZE BUFFERS` dans
`tmp/e73-adhesion-catalogue-performance.json`. Le dernier passage : **1 test
réussi en 114,67 s** pour les assertions SQL/mémoire et l’intégrité des pages ;
ce résultat ne vaut **pas** validation des seuils de latence. Les booléens de
conformité de chaque mesure restent dans le rapport.

| Animations | Page | Lecteurs | p95 / p99, ms | Budget p95 500 ms |
| --- | --- | --- | --- | --- |
| 1 000 | 12 | 1 | 95 / 110 | Atteint dans cet essai |
| 1 000 | 50 | 1 | 117 / 297 | Atteint dans cet essai |
| 1 000 | 12 | 10 | 1 047 / 1 411 | **Dépassé** |
| 1 000 | 50 | 10 | 1 661 / 2 199 | **Dépassé** |
| 10 000 | 12 | 1 | 114 / 252 | Atteint dans cet essai |
| 10 000 | 50 | 1 | 86 / 109 | Atteint dans cet essai |
| 10 000 | 12 | 10 | 381 / 401 | Atteint dans cet essai |
| 10 000 | 50 | 10 | 509 / 560 | **Dépassé** |

Cent mesures après trente lectures de chauffe par cas ; pool 10 sans overflow,
index v276/v304 et statistiques à jour, garde BUM active. **Huit requêtes SQL**
par page, readiness incluse, indépendamment de 12/50 ; pic des allocations
Python 0,36–0,57 Mio. Ce pic n’est pas une mesure de RSS. La requête principale
sur 10 000 animations est ramenée d’environ 1,73 s au premier essai à environ
4,1 ms après projection et correction du plan ; cela ne suffit pas à expliquer
ni à valider la latence complète. Les premiers bancs rouges sont conservés.

Limites : machine Windows partagée avec les recettes navigateur, matériel non
qualifié 2 vCPU/4 Gio, dotations et médias vides dans la fixture ; seulement
catalogue mesuré, pas encore de banc de latence complet pour indicateur,
contact et lieu courant. Les grands volumes participations/messages, cinq
minutes de trafic, charge mixte avec écritures/notifications, paliers 20/40 et
reprise après saturation ne sont **pas exécutés**. Pour accepter LA-16,
reprendre le protocole §5 de la conception sur une cible isolée qualifiée,
profiler les dépassements, corriger puis rejouer sans relever les seuils.
Le cluster PostgreSQL local dédié est arrêté proprement à la fin des essais.

**Contrôles documentaires finaux.**
`check_guidance.py --changed --all-markdown` : **20 guides, 647 liens locaux,
zéro erreur et avertissement** ; `sync_documentation.py --check-sources` :
**148 documents vérifiés** ; `git diff --check` réussi dans les quatre dépôts
modifiés. Localeo Pro est propre et inchangé. La copie E41 du portail est
identique octet pour octet au canonique, SHA256
`de5b6537b6663319ac5111fe8eb15bba6e04ba69006d494e83f891615842346a` ;
E42 : `fd58f8ddf27edee80abb01e1ddf83ebab67119db734e440e6fe3d3c8a2a9dcaa`.

**Mise en service distincte.** Appliquer v303 puis v304, livrer les producteurs
avant leurs lecteurs et vérifier les capacités ; suivre le
[guide de configuration](../../exploitation/environnements/configurer-epic-73.md).
Les comptes, DNS, préférences de push et collecte analytics ne sont pas activés
par cette implémentation. Les migrations TEST ne sont pas exécutées.

#### Mise à jour SQL TEST — 8 novembre 2026

À la demande de commit/push de toutes les modifications et de mise à jour SQL,
la cible TEST est contrôlée par le profil privé `.env.test`, avec garde explicite
du serveur et du nom de base déjà utilisés pour v302. Le contrôle initial confirme
**v302**, deux migrations en attente et des empreintes historiques conformes.
Aucune connexion à la production.

Sauvegarde complète avant écriture au format PostgreSQL personnalisé :
**66 743 063 octets**, SHA256
`507bbdc88261e23914570678fe4ee9ba4db59678030b84c5f4d54661929e9702`.
Inventaire et lecture/décompression complète avec `pg_restore` réussis ; cela ne
constitue pas une restauration effective de cette sauvegarde. Archive et rapports
restent dans le stockage privé backend
`demonstrations/prive/operations/migration-v304-test-20261107/`, hors Git ; le
nom de ce répertoire conserve la date de préparation, les reçus datent l’exécution.

Le runner canonique `scripts/database/apply_migrations.py` applique ensuite
**v303_contact_public_animation.sql**, puis
**v304_projection_planning_catalogue_live.sql**, avec transaction par migration,
suivi des empreintes et délais SQL/verrou bornés. Contrôles réels après exécution :

- **v304**, aucune migration en attente, **182 contrôles de schéma réussis**.
- Les capacités `recherche_catalogue`, `indicateur_messages`, `contact_public`
  et `lieu_courant_pratique` valent toutes **1** selon le code local en lecture
  seule sur TEST.
- Nombres de lignes et empreintes des quatre tables métier sources contrôlées
  sont inchangés : animations, configurations, paramètres d’exploitation et
  participants. Le backfill ajoute uniquement la projection technique attendue.
- Aucun contact publié, inscription, notification ou droit ajouté ; aucun
  parcours HTTP authentifié ni test de charge exécuté sur TEST partagé.

Le profil `documentation-workspace` passe ses dix contrôles lors de cette
préparation de publication ; le PPTX modifié est une archive valide de douze
diapositives. Les preuves fonctionnelles datées ci-dessus sont réutilisées sur
leurs sources inchangées. La mise à jour SQL ne lève pas la réserve **LA-16**.
Les commits/push applicatifs et leur éventuel déploiement Render restent
distincts de cette preuve de migration.

### Règle de clôture actualisée le 1er novembre 2026

La décision utilisateur **E73-DEC-CLOTURE-TESTS**, tracée dans le backlog,
sépare l’acceptation du développement de l’activation opérationnelle.
Les tests fonctionnels, PostgreSQL, contrats, interfaces, migrations et reprise
isolée conditionnent la clôture. Le pilote, les avis humains, la bascule des
domaines et l’exercice sur l’hébergement restent des actions de mise en service,
sans être des conditions de clôture de l’epic. Leur absence n’est pas convertie
en preuve de réussite. Les résultats historiques de recette restent inchangés.

Cette règle s’applique à CA-28/63 et aux extensions ; les contrôles locaux
doivent toujours vérifier les gardes, refus, intégrité et reprises. Les objectifs
hébergés RPO/RTO et le fonctionnement des fournisseurs ne sont pas attestés par
ces tests. Les sections d’exploitation ci-dessous conservent leur portée avant
activation, distincte du verdict de développement.

### Revue technique du 1er novembre 2026

**Clôture technique prononcée le 1er novembre 2026**, selon
E73-DEC-CLOTURE-TESTS : les 63 critères et les extensions sont raccordés aux
preuves exécutées ou explicitement réutilisées ci-dessous. Références examinées :
Projet `79f687b`, Backend `590e38b`, Animation `df71e72`, Marketplace `6c1aaac`,
Pro `6c7489e`. Les modifications de cette revue sont identifiées séparément ;
aucun SHA à venir n’est présenté comme exécuté.

Trois revues ciblées ont suivi les critères jusqu’aux producteurs et consommateurs :
dotations/périmètres, SaaS/équipes/imports/campagnes, Live/Pro et extensions.
Aucun développement métier manquant n’est établi dans ces périmètres. Deux
défauts des tests ont été reproduits puis corrigés :

- `test_catalogue_versionne_erp.py` appelait une vue SQLAdmin avec `None` au
  lieu d’une requête authentifiée. Le montage de l’API par une suite précédente
  rendait ce test dépendant de l’ordre. La correction conserve le vrai garde,
  une session ADMIN synthétique, le refus de l’édition ORM et ajoute trois
  refus avant lecture SQL pour Backoffice, Support et Finance. Le fichier seul
  passait avant correction ; la suite assemblée révélait le défaut.
- `tests/browser/saas-journey.mjs` cherchait les anciens blocs de l’Assistant.
  Il ouvre désormais les contrôles secondaires et vérifiés, conserve le contrôle
  exhaustif des neuf points, ajoute un seul point développé et garde navigation
  clavier, destination, aide et absence de mutation.

La revue indépendante a aussi identifié une lacune de preuve **CA-63** : les
tests existants couvraient séparément le cycle de dump/restauration et la reprise
des suppressions/révocations. Un nouveau test PostgreSQL les enchaîne sur un
état E73 réellement sauvegardé et restauré ; aucune garde métier n’est retirée.

#### Preuves renouvelées

| Dépôt / commande ou rapport | Résultat exécuté | Portée et limites |
| --- | --- | --- |
| Backend, `test_isolated.py`, `tmp/e73-closure-core-final-20261101.xml` | 128 réussites, aucun skip | Domaine dotations/bons/produits, API, ERP catalogue et projection Pro ; première exécution 124 réussites/1 échec de harnais/3 skips PG conservée |
| Backend, `tmp/e73-closure-catalogue-fixed.xml` | 9 réussites | Montage API avant SQLAdmin ; reproduit l’ordre qui échouait |
| Backend, `tmp/e73-closure-saas-20261101.xml` | 213 réussites et 3 skips PostgreSQL | Domaine/API SaaS ; les trois cas modules sont repris dans la passe PostgreSQL ci-dessous, pas déclarés réussis ici |
| Backend, `tmp/e73-closure-saas-support-20261101.xml` | 104 réussites, aucun skip | Support et coûts, domaine/API/transport |
| Backend, `tmp/e73-closure-76609eddaab0/architecture.xml` | 623 réussites, aucun skip | Architecture, classes de domaine et use cases dédiés |
| Backend, `tmp/e73-closure-76609eddaab0/recovery-tools.xml` | 35 réussites, aucun skip | Copie cohérente, remappage de fichiers et anciennes sessions à compteur nul |
| Backend, trois bancs `recette-e73-{public-operations,isolated,registry}.test.mjs` | 106 réussites, aucun skip | Prérequis, preuves, refus de fausse réussite et matrice de recette ; ne valent pas 106 recettes hébergées |
| Backend, `tmp/e73-closure-76609eddaab0/core-pg.xml` | 123 réussites, aucun skip, 517,07 s | Bases et schémas jetables, transactions, concurrence, modules et conservation ; les trois cas modules précédemment ignorés sont exécutés |
| Backend, `tmp/e73-closure-76609eddaab0/import-pg.xml` | 2 réussites, aucun skip, 12,18 s | Compteurs d’import réellement persistés après les changements de leurs producteurs |
| Backend, `run_demo_compatibility_tests.py`, `tmp/e73-closure-76609eddaab0/demo/results.xml` | 10 réussites, aucun skip, 735,13 s | Migrations courantes jusqu’à v285, génération, export/restauration, reset et refus des skips ; sept avertissements de réflexion SQLAlchemy |
| Backend, `test_restauration_saas_dump_postgres.py`, `tmp/e73-ca63-ef52d8c49ceb/result-04.xml` | 1 réussite, aucun skip, 16,30 s | Dump/restauration E73 effectifs, journal externe, refus/reprise/idempotence, ancien lien refusé et nouveau parcours opérationnel ; PostgreSQL local avec SCRAM |
| Animation, `pnpm test` | 295 réussites, aucun skip | Inclut les contrats et destinations du nouvel Assistant |
| Animation, `account-app.mjs` | 126 assertions réussies | Compte et équipe, 1280/320 px |
| Animation, `modules.mjs` | 70 scénarios / 994 assertions réussis | Droits, paiements, reprises, 1280/390/320 px et texte 200 % |
| Animation, `merchant-imports.mjs` | 22 scénarios / 292 assertions réussis | Import, refus, reprise et mobile |
| Animation, `reversibilite-catalogue.mjs` | 12 scénarios / 100 assertions réussis | Export/fermeture et catalogue |
| Animation, `assisted-preparation.mjs` | 18 scénarios / 234 assertions réussis | Préparation accompagnée, attentes, reprise et mobile |
| Animation, `saas-journey.mjs` | 26 scénarios / 295 assertions réussis | Assistant, support, nouvelle édition et mesures, bureau/mobile/texte 200 % |
| Marketplace, cinq fichiers Playwright, `tmp/e73-closure-local-consumers-20261101.log` | 32 scénarios réussis | `live-entry-redirects`, `live-discovery-unique`, `live-public-detail`, `live-flyer-image`, `digital-lot` ; build isolé, API simulées |
| Pro, cinq fichiers Vitest, `tmp/e73-closure-contracts-20261101.log` | 73 réussites | Contrats généraux, préparation, animations, bons et origines publiques |
| Pro, trois contrats de transport contre le canonique E41, `tmp/e73-closure-canonical-contracts-20261101.log` | 44 réussites | Ces tests recouvrent les 73 précédents ; pas d’addition des effectifs |

Backend : Python 3.14.3, lanceurs isolés sans dotenv, bootstrap, ordonnanceur ni
transport externe. PostgreSQL 18 est lancé exclusivement sur trois clusters
locaux neufs sous `tmp/e73-closure-76609eddaab0/`, avec noms de bases jetables
autorisés par les runners. Le premier démarrage de l’outillage temporaire a été
arrêté proprement après attente sur un pipe Windows hérité ; ce n’est pas une
anomalie produit ni une preuve de test. Aucune base TEST partagée n’est utilisée.
Les scripts front emploient des configurations de build/test isolées ; aucun
fournisseur réel n’est contacté. Les captures restent hors Git.

CA-63 utilise un quatrième cluster dédié, arrêté proprement comme les trois
précédents. Le premier passage du nouveau test avait omis la simulation exigée
avant purge réelle : le harnais ajoute cette simulation, sans modifier le garde.
Une tentative pendant un redémarrage incomplet est interrompue, non comptée ;
le rapport `result-04.xml` porte sur la version finale portable avec SCRAM.
La sauvegarde SQL restaure le schéma E73 synthétique et son ancien état, puis
la reprise traite le journal indépendant et les familles de conservation
courantes. Dossier et produits restent cohérents ; l’ancien lien restauré est
refusé, un nouveau lien fonctionne et son rejeu est refusé. Le stockage hébergé,
RPO/RTO et un nouveau parcours QR/PIN après ce dump ne sont pas attestés par
ce test ; les tests QR/PIN restent des preuves séparées de la passe PostgreSQL.

Le job PostgreSQL de `.github/workflows/tests.yml` inclut ce nouveau scénario,
avec clients PostgreSQL 18 et `LOCALEO_TEST_PG_BIN`. Le YAML et la sélection
du test sont vérifiés ; aucune exécution GitHub Actions distante n’est annoncée.

#### Réutilisation des preuves et contrats

Les résultats antérieurs cités dans les raccordements ci-dessous et dans le
[suivi](suivi-implementation.md) sont **réutilisés**, sans annoncer un nouveau
rejeu. La comparaison des producteurs SaaS depuis `7f74166` montre des changements
sur la projection des modules actifs et les compteurs d’import, couverts par
les passes ciblées ; les règles équipes/password, campagnes, préparation
accompagnée, support, valorisation, coûts et réversibilité restent inchangées.
Les suites transactionnelles des lots 01/03/06/07/08/09/10 conservent donc leur
valeur pour ces règles, avec leurs limites initiales. Le cycle de démonstration
est renouvelé car sa dernière preuve consolidée précédait les migrations récentes.

Les rappels Live gardent les preuves domaine/PostgreSQL du 30 octobre : leurs
producteurs restent inchangés depuis `586a51f`. Les 38 scénarios de participations
et les menus Pro vérifiés le 1er novembre sont réutilisés sur leurs sources
inchangées. Les 60 scénarios Assistant, 40 parcours workspace et tests du guide
Chasse consignés juste avant `df71e72` restent applicables ; le nouveau banc
SaaS complète leur intégration.

Le contrat embarqué Pro a été confronté au canonique E41, avec déréférencement
et exécution des transports contre ce canonique. Quatorze différences sont
compatibles avec les opérations consommées : annotation de fichier multipart,
champs Flyer optionnels ignorés par le normaliseur, propriétés/état de gains
ou bilans d’opérations non consommées par Pro. Aucun champ obligatoire de
commande Pro ne change ; aucune édition manuelle de snapshot n’est nécessaire.
Empreintes SHA256 : Pro `dc2ef8ce8417d5da366001eb4b6a997e5b9d53e07212f9b409a7fb3707f5989f`,
canonique `ff15ee2576b51515a83fbf0cff3581c5aebe0b8d71ef54477c67ad3da91a58e2`.

#### Extensions incluses dans la revue

| Critères complémentaires | Code et preuves techniques | Actions d’activation séparées |
| --- | --- | --- |
| LIVE-01 à 12, DOMAINES-01 à 04 | Routage Live, catalogue public, communes, ancien carnet, redirections et contrats d’origines ; 32 navigateurs actuels et preuves de découverte/participations réutilisées | DNS/TLS, même API réelle, routes rechargées sur hébergement, anciens liens et PWA installée |
| UX-PUBLIC-01 à 03 | Géolocalisation, navigation et contexte public repris dans LIVE-UNIQUE ; l’ancienne interface marketplace Animation est remplacée par Live, les parcours Coffrets sont conservés | Autorisation GPS et liens sur les appareils cibles |
| LIVE-UX-01 à 04, HOME-01 à 06, ALERTE-01 à 05 | Priorités bornées, données serveur, refus sans consentement, déduplication/horaires/concurrence PostgreSQL et interface mobile ; preuves des 30 octobre/1er novembre reliées aux sources inchangées | Réception Push sur appareil avec accord volontaire, tâches et fournisseurs configurés |
| OA-01 à 04, CA-16/17/18/19 précisés | Référencement/onboarding par produit, absence de contrat/RDV/Stripe pour Animation seule, menus Pro ; preuves du 1er novembre et contrats Pro renouvelés | Vérifier après livraison les permissions et le commerce de recette explicitement qualifié |
| FLYER-01 à 05 | Backend droits/conflits/PDF/QR et UI du lot Flyer, image publique contrôlée ; nouveaux parcours `live-flyer-image` sans illustration inventée | Vérification du rendu et téléchargement réels après livraison |
| UX-ERP-01 à 03 et guide de publication | Navigation, headers/retours, états et actions, contrôles clavier/mobile/zoom ; preuves ERP et nouvelle recette SaaS | Validation d’usage et accompagnement, sans les annoncer effectués |

Les matrices détaillées restent dans leurs spécifications canoniques. Cette
synthèse les raccorde au bilan de clôture, sans créer un second backlog.

#### Verdicts des critères de base

Les raccordements par lot ci-dessous donnent les fichiers et comportements
détaillés. Cette table distingue les preuves renouvelées des résultats antérieurs
réutilisés ; elle couvre les 63 IDs sans additionner des suites qui se recouvrent.

| Critères | Propriétaire, preuve et résultat observable | Verdict technique au 1er novembre |
| --- | --- | --- |
| CA-01 à 11, 29 | Dotation/attribution dans le domaine Animation ; domaine et API renouvelés, PostgreSQL `test_dotation_animation_postgres.py` et `test_tirages_libres_postgres.py` : choix, gel, candidats, ordre, confirmation/remise/reprise et refus. Parcours Coffrets et navigateurs dotation/gain des lots 02/04/05 réutilisés | Vérifiés |
| CA-12 à 14, 37 à 41, 54 à 55 | Droits/modules et commandes commerciales ; domaine/API actuels, catalogue ERP authentifié, PostgreSQL modules/droits et navigateur modules renouvelés. Paiements/remboursements concurrents et factures du lot 03 réutilisés | Vérifiés |
| CA-15 à 22, 26 | Référencement/identités et engagements ; périmètres, onboarding, RDV Animation, droits courants et PIN historiques rejoués en PostgreSQL. Pro, OnBoard et extension OA du 1er novembre réutilisés ; refus de nouveaux usages après retrait et suspension prioritaire | Vérifiés |
| CA-23 à 24 | Catalogue public et Live ; redirections, découverte, fiche, anciens accès et bons dans les 32 parcours navigateur renouvelés ; reprise du carnet, consentement et stockage des lots 04/05/09 et LIVE réutilisés | Vérifiés dans les tests ; domaines/appareils réels à contrôler à l’activation |
| CA-25 | Projections ERP/Support/Atelier, jamais propriétaires des règles ; tests produits du lot 10 (75 réussites avec réversibilité) réutilisés, architecture et projection Pro renouvelées ; droits territoriaux, distinction des produits, refus fournisseur et CSV de page | Vérifié |
| CA-27 | Générateur, inventaire des tables, migrations et cycle réel de démonstration : 10 tests renouvelés, dont sauvegarde/restauration et reprise après interruption | Vérifié |
| CA-28 | Accès/tenants, contrats producteurs-consommateurs, readiness modules, harnais isolés et documentation de livraison ; suites backend/Animation/Pro renouvelées et contrôles du lot 10 réutilisés | Vérifié selon E73-DEC-CLOTURE-TESTS ; publication et pilote séparés |
| CA-30 à 36 | Inventaire, attribution numérique et consommation ; PostgreSQL inventaire/PIN/tirages/ordre renouvelé : exclusivité, concurrence, refus, remplacement et intégrité. Contrats Pro et parcours bon Live renouvelés ; incidents et email du lot 05 réutilisés | Vérifiés |
| CA-42 à 45 | Import commerçants ; domaine/API, 22 scénarios navigateur et deux tests PostgreSQL des compteurs renouvelés, reprise/concurrence du lot 06 réutilisée | Vérifiés |
| CA-46, 57 | Quota chasse, publication et préparation accompagnée ; concurrence du dernier crédit/readiness du lot 07 réutilisée, 18 scénarios navigateur et domaine/API renouvelés | Vérifiés |
| CA-47 à 49 | Campagnes, audience, consentement, quotas et diffusion ; transactions/concurrence/rollback/transport des lots 08/10 réutilisés, tests SaaS et navigateur communication renouvelés | Vérifiés ; aucune réception fournisseur réelle revendiquée |
| CA-50 à 53 | Identité et organisation ; tests sessions, invitations, transfert et concurrence du lot 01 réutilisés, domaine/API et compte/équipe navigateur renouvelés | Vérifiés |
| CA-56, 58 à 60 | Assistant, support et valorisation ; tests métier/API support renouvelés, PostgreSQL lot 09 réutilisé, guide/Assistant et 26 scénarios SaaS actuels. Une lecture ne publie ni ne consomme de quota | Vérifiés |
| CA-61 à 62 | Coûts, réversibilité et fermeture ; domaine/API coûts renouvelés, 43 tests coûts/lectures et 75 export/fermeture du lot 10 réutilisés, 12 scénarios navigateur renouvelés | Vérifiés |
| CA-63 | Conservation et reprise ; 123 tests PostgreSQL actuels incluent purges/révocations/gardes. Le nouveau `test_restauration_saas_dump_postgres.py` sauvegarde un état E73, détruit/restaure réellement son schéma jetable, rejoue le journal externe et les purges, puis vérifie réouverture et accès | Vérifié selon E73-DEC-CLOTURE-TESTS ; preuve intégrée locale réussie et raccordée à la CI |

Les mesures locales PERF-01/02/04/08 du lot 10 restent des résultats historiques
avec leurs volumes, distributions et budgets consignés dans le suivi. Elles
ne sont ni un nouveau benchmark du HEAD, ni un SLA hébergé. Les limites à vingt
acteurs et des lecteurs historiques restent visibles.

#### Actions de livraison distinctes de la clôture

Cette revue ne change ni contrat HTTP, ni migration, ni variable applicative.
Les prérequis existants restent ceux du [guide de configuration](../../exploitation/environnements/configurer-epic-73.md).
Les versions distantes n’ont pas été contrôlées pendant cette revue.

| Composant | Action de mise en service | Valeur attendue / contrôle |
| --- | --- | --- |
| Backend et PostgreSQL | Livrer les producteurs avant Animation, Pro et Live ; appliquer les migrations manquantes dans leur ordre | Schéma courant jusqu’à `v285_catalogue_animation_premium.sql`, incluant v284 Live ; readiness et lecture du catalogue Premium |
| API et workers | Partager base, stockage privé et trousseaux ; programmer les traitements réellement ouverts | Flags commerciaux, tirages, génération, imports, préparation, campagnes, coûts et exports fermés par défaut ; leur activation seule ne démarre pas les jobs |
| Bons, PIN et communication | Provisionner ou conserver les clés serveur, sans rotation destructrice lors de la livraison | `LOCALEO_BON_LOT_QR_KEYS_JSON` / `LOCALEO_BON_LOT_QR_ACTIVE_KID`, trousseau PIN existant, `LOCALEO_COMMUNICATION_IDENTITY_KEYS_JSON` / `LOCALEO_COMMUNICATION_IDENTITY_ACTIVE_KID` ; aucune valeur secrète dans un frontend |
| Reprise et conservation | Configurer journal indépendant, stockage/sauvegardes et garde ; isoler les écrivains durant une restauration | `LOCALEO_SAAS_RESTAURATION_GUARD_ENABLED=true` ; réouverture uniquement après preuve conforme. Mesurer RPO 4 h / RTO 8 h sur l’hébergement avant activation ; ne pas promettre de rollback des données |
| Live / Coffrets / gestion | Configurer domaines, TLS, origines API et routes directes | `animations.localeo.city` sert Live, `gestion-animations.localeo.city` la gestion ; en TEST, préfixe `test-`. Coffrets garde `LOCALEO_PUBLIC_SURFACE=COFFRETS`, Live `ANIMATION` ; conserver les anciennes origines des carnets et leur reprise volontaire |
| Documents et OnBoard | Générer le bundle depuis le prochain commit documentaire et vérifier manifeste/empreintes côté lecteur | La révision locale non commitée n’est pas publiée ; réapprouver le support Animation modifié avant toute communication facultative, sans réémettre les anciennes intentions |
| Recette de mise en service | Vérifier les parcours sur la version livrée, avec comptes et appareils dédiés | Accès public, inscription, reprise, historique, ancien lien, refus de droits et notifications consenties ; avis pilote suivis séparément, sans résultat inventé |

Les rapports privés et captures restent dans les dépôts applicatifs hors Git.
La campagne de recette historique conserve ses **40 scénarios entièrement validés
sur 130** et ses 90 partiels ; les tests techniques ci-dessus ne la réécrivent pas.

#### Lots de commit préparés et contrôles documentaires

| Dépôt | Contenu relu | Message proposé |
| --- | --- | --- |
| `localeo-backend` | Test catalogue ERP authentifié et refus, nouveau test de restauration réelle, raccordement au job PostgreSQL | `test(e73): verify authenticated catalogue and real restore recovery` |
| `localeo-animation` | Banc SaaS adapté au guide Assistant, contrôles exhaustifs et action courante unique | `test(e73): align SaaS journey with guided assistant` |
| `localeo-projet` | Décision utilisateur, matrice et bilan, statut Terminée, déplacement du backlog, index/compteurs/liens et distinction recette/activation | `docs(e73): close epic on verified technical tests` |

Marketplace et Pro sont vérifiés sans modification versionnée. Aucun code
applicatif, contrat API, migration ou générateur n’est modifié par cette revue ;
les contrôles correspondants prouvent la compatibilité avec les sources actuelles.
Les artefacts de recette, secrets et fichier `debug.log` préexistant restent
hors de ces lots. Aucun index Git, commit, push ou déploiement n’est effectué.
Contrôles documentaires finaux : `check_guidance.py` — **94 guides, 1 057 liens,
aucune erreur ni alerte** ; `--changed --all-markdown` — **18 documents,
647 liens, aucune erreur ni alerte** ; `sync_documentation.py --check-sources` —
**132 documents vérifiés**. `git diff --check` passe dans les trois dépôts
modifiés. Le déplacement ne change aucun alias d’export ni contrat de lecteur :
seuls les liens documentaires vers le backlog changent, contrôlés après déplacement.

L'évolution du 22 octobre ajoute une [matrice de cinq critères flyer](flyers-contextualises.md#critères-ajoutés)
E73-CA-FLYER-01 à 05, distincte de la base historique ci-dessous. Ses scénarios
RM-FLYER-01 à 05 et les preuves du suivi couvrent les modes de dotation, nombres,
illustration, droits et concurrence.

Le [plan de recette métier](recette-metier.md) complète cette matrice par 25 fiches
fonctionnelles : objet, accès, prérequis, manipulations et résultats observables.
Il prépare la validation humaine sans remplacer les preuves techniques ci-dessous.

Chaque ligne associe le CA à une preuve observable ; les identifiants `E73-T-*` nomment des scénarios à réaliser, pas des fichiers déjà présents. Les tests de domaine utilisent horloge/faits et ports doubles, les tests transactionnels une base PostgreSQL jetable, les contrats les DTO réels, les parcours navigateur des comptes synthétiques. Les références de documents, fixtures et livraison sont décrites après la matrice.

| Critère | Comportement / propriétaire | Preuve attendue — résultats dans les raccordements et le journal | Contrat / guide | Fixture | Livraison |
| --- | --- | --- | --- | --- | --- |
| E73-CA-01 | Cycle Animation seul, `animation_locale` | E73-T-01 : externe et numérique jusqu’à remise sans commande Coffret | D1 | F1/F2 | L2/L4 |
| E73-CA-02 | Coffrets seul, commercialisation/achats | E73-T-02 : acheter et consommer sans souscription ou onboarding Animation | D1/D3 | F3 | L1/L4 |
| E73-CA-03 | Choix explicite, Animation | E73-T-03 : omissions refusées, trois branches affichées sans présélection | D1 | F1/F2/F4 | L2 |
| E73-CA-04 | Publication libre, Animation | E73-T-04 : blocage commun pertinent ; aucun blocage paiement Coffrets | D1 | F1/F2 | L2 |
| E73-CA-05 | Parcours Coffrets acquis | E73-T-05 : commandes/réservation/envois et gains anciens identiques après migration | D1/D4 | F4/F12 | L1/L2 |
| E73-CA-06 | Ordre de lots, Animation | E73-T-06 : quantités multiples, ordre gelé, surplus en fin sans gagnants inventés | D1 | F1/F2 | L2 |
| E73-CA-07 | Tirage et population figée | E73-T-07 : 0/moins/autant de candidats, un lot par participant, suppléants stables au rejeu | D1 | F1/F2 | L2 |
| E73-CA-08 | Gain et communication | E73-T-08 : confirmation puis outbox email, consignes adaptées, aucun objet financier fictif | D1 | F1/F2 | L2 |
| E73-CA-09 | Reprise email | E73-T-09 : échec/timeout après acceptation, gain unique et statut d’envoi distinct de remise | D1 | F2 | L2/L5 |
| E73-CA-10 | Suivi externe / remplacement | E73-T-10 : contact/remise séparés, autorisations, refus avant 14 jours sans refus explicite, retirage explicite | D1 | F1 | L2 |
| E73-CA-11 | Gel de mode, Animation | E73-T-11 : changement contre engagement/publication en deux transactions ; un état final cohérent | D1 | F2/F4 | L2 |
| E73-CA-12 | Classement et forfait | E73-T-12 : passeport/tombola inclus, chasse distincte, variantes sans supplément | D2 | F5 | L3 |
| E73-CA-13 | Inclusion / droit explicite | E73-T-13 : droit inclus valide sans paiement fictif, consommation du bon quota | D2 | F5 | L3 |
| E73-CA-14 | Version catalogue | E73-T-14 : catalogue modifié par admin seulement, période acquise inchangée, renouvellement à confirmer | D2 | F5/F12 | L3 |
| E73-CA-15 | Périmètres ERP, référencement/identité | E73-T-15 : admin/Backoffice dédié autorisés ; principal/salarié/API non habilités refusés | D3 | F3/F4 | L1 |
| E73-CA-16 | Onboarding Animation | E73-T-16 : ouverture sans pièces Coffrets, prérequis Animation manquants explicités | D3 | F1 | L1 |
| E73-CA-17 | Ajout de périmètre | E73-T-17 : champs communs réutilisés, complément requis, ancien périmètre utilisable | D3 | F4 | L1 |
| E73-CA-18 | Communications OnBoard | E73-T-18 : contrats et séquences par périmètre, confirmation d’envoi conservée | D3 | F1/F4 | L1/L5 |
| E73-CA-19 | Navigation et accès directs Pro | E73-T-19 : trois périmètres, menus, appels API et liens profonds cohérents | D3 | F1/F3/F4 | L1/L4 |
| E73-CA-20 | Commerce Animation dans jeu à coffrets | E73-T-20 : accepter/valider passage sans devenir fournisseur Coffrets | D1/D3 | F4 | L1/L2 |
| E73-CA-21 | Scan/PIN/salarié | E73-T-21 : cible par périmètre, histoire autorisée, aucune élévation salarié | D1/D3 | F2/F3/F4 | L1/L2 |
| E73-CA-22 | Retrait et continuité | E73-T-22 : session ouverte, nouvelle action refusée ; seuls engagements préexistants continuent, suspension prioritaire | D3 | F7 | L1/L4 |
| E73-CA-23 | Site Animation | E73-T-23 : découverte/fiche commerce/inscription/Live sans dépendance Coffrets | D3 | F1/F2 | L4 |
| E73-CA-24 | Anciens liens et origines | E73-T-24 : reprise carnet, mêmes identités, QR/email anciens, accepter/refuser Push sans blocage | D3 | F12 | L4 |
| E73-CA-25 | ERP/Support/CRM/Atelier | E73-T-25 : projections typées, sommes sans lots libres, sélection fournisseur filtrée et refus serveur | D3/D4 | F1/F3/F4 | L1/L4 |
| E73-CA-26 | Migration manuelle périmètres | E73-T-26 : non vérifié bloque sa bascule, contrôle concurrent, pas de suggestion/activation automatique | D4 | F12 | L1 |
| E73-CA-27 | Générateur/restauration | E73-T-27 : génération par services normaux, export/restore et refus identiques aux données créées par UI | D4 | Toutes | L5 |
| E73-CA-28 | Tests de préparation de livraison | E73-T-28 : contrats/consommateurs, accès, isolation et gardes de readiness vérifiés ; versions/configuration/preuves documentées. Pilote séparé à l’activation selon E73-DEC-CLOTURE-TESTS | D4 | F12 | L1–L6 |
| E73-CA-29 | Gestion externe | E73-T-29 : aucun QR ni compte Pro imposé ; non renseigné différent de non remis | D1 | F1 | L2 |
| E73-CA-30 | Modèles/exemplaires | E73-T-30 : quantité exacte, commerçant unique/modèle, snapshots et secrets distincts, création hors commune refusée | D1 | F2 | L2 |
| E73-CA-31 | Affectation exclusive | E73-T-31 : deux animations concurrentes, libération confirmée jamais attribué seulement | D1 | F2 | L2 |
| E73-CA-32 | Attributions et remplaçants | E73-T-32 : concurrence attribution/rejeu/remplacement, ancien bon révoqué et nouvelle validité complète | D1 | F2 | L2 |
| E73-CA-33 | Accès bon et QR | E73-T-33 : durée 1/90/365 et bornes invalides, QR remplacé ancien refusé, renvoi sans nouveau gain | D1 | F2 | L2/L4 |
| E73-CA-34 | Consommation unique | E73-T-34 : course scan/PIN et réponse perdue, une consommation active, acteur PIN = commerce | D1 | F2/F7 | L2 |
| E73-CA-35 | Refus de consommation | E73-T-35 : autre commerce, QR remplacé, PIN bloqué, expiration/révocation/non-attribution, reçu déjà remis | D1 | F2/F7 | L2 |
| E73-CA-36 | Incidents bon | E73-T-36 : prolongations jusqu’au plafond, correction tracée, révocation/remplacement contre scan/PIN | D1 | F2 | L2 |
| E73-CA-37 | Catalogue modules | E73-T-37 : prix/quotas/échéances/permissions visibles, modules officiels et historiques acquis | D2 | F5 | L3 |
| E73-CA-38 | Achat module | E73-T-38 : paiement confirmé/échec/doublon/retour navigateur, droit une fois, prorata et autorisation Achat | D2 | F5 | L3 |
| E73-CA-39 | Cadeau/essai | E73-T-39 : habilitation ERP, motif, durée/quota ajustés, aucune transaction financière fictive | D2 | F5 | L3 |
| E73-CA-40 | Droits cumulés | E73-T-40 : inclus/acheté/offert/essai chevauchants, maximum sans recharge ni suppression du droit acheté | D2 | F5 | L3 |
| E73-CA-41 | Fin commerciale et retrait | E73-T-41 : module/base expiré ou retrait anticipé, opérations engagées bornées, historique conservé | D2/D3 | F7 | L3 |
| E73-CA-42 | Aperçu import | E73-T-42 : XLSX/CSV, mapping, 100/101 lignes, 2 Mo/dépassement, champs obligatoires et conflits email/SIRET | D2 | F6 | L3 |
| E73-CA-43 | Import confirmé | E73-T-43 : lignes valides seulement, droits courant/commune, fiche à vérifier sans accès/invitation, rapport | D2 | F6 | L3 |
| E73-CA-44 | Deltas | E73-T-44 : référence/source/local, cellules vides, email contact ≠ login, changement après aperçu | D2 | F6 | L3 |
| E73-CA-45 | Reprise import | E73-T-45 : crash après ligne réussie, expiration avant/après démarrage, reprise sans doublon ni nouvelle ligne | D2 | F6/F7 | L3 |
| E73-CA-46 | Quota chasse indépendant | E73-T-46 : 5/an, prorata plafond, publication concurrente dernier crédit, E55 prêt/non prêt | D2/D3 | F5/F10 | L3 |
| E73-CA-47 | Module Push et quotas | E73-T-47 : absent/actif/essai, premier mois, reset Paris/DST, dernier crédit concurrent, automatique indépendant | D2 | F8 | L3 |
| E73-CA-48 | Audience/permissions/fréquence | E73-T-48 : quatre groupes, fenêtre +30 jours, Live sans Push, plusieurs appareils/animations, révocation avant démarrage | D2 | F8 | L3/L4 |
| E73-CA-49 | Suivi/reprise Push | E73-T-49 : incertain/partiel, suspension et confirmation, fréquence 3×, alerte regroupée, aucun double dépôt Live | D2 | F8 | L3/L5 |
| E73-CA-50 | Mot de passe oublié | E73-T-50 : connu/inconnu réponse identique, 1 h/usage unique, anciennes sessions révoquées | D3 | F9 | L1 |
| E73-CA-51 | Mot de passe changé | E73-T-51 : identité revérifiée, sessions du seul compte invalidées, reconnexion explicite | D3 | F9 | L1 |
| E73-CA-52 | Organisation et invitations | E73-T-52 : rattachement ERP, 7 jours, renvoi/rejeu, compte existant réutilisé sans droits automatiques | D3 | F9 | L1 |
| E73-CA-53 | Équipe et responsabilité | E73-T-53 : retrait immédiat, tâches, transfert accepté concurrent au départ, récupération assistée | D3 | F9 | L1 |
| E73-CA-54 | Souscription autonome | E73-T-54 : renouvellement avant/après échéance, upgrade/downgrade, arrêt, remboursement concurrent plafonné | D2 | F5 | L3 |
| E73-CA-55 | Facturation | E73-T-55 : permission Achat, nouveaux documents seulement, anciennes pièces identiques, autre tenant refusé | D2 | F5/F9 | L3 |
| E73-CA-56 | Guide première animation | E73-T-56 : trois dotations, prérequis et attentes visibles sans bypass de publication | D3 | F1/F2/F4 | L4 |
| E73-CA-57 | Préparation chasse | E73-T-57 : 5 jours ouvrés, pause complément, alerte retard/relance même demande, validation terrain | D3 | F10 | L4/L5 |
| E73-CA-58 | Aide/support | E73-T-58 : guide/FAQ/échanges, réponse humaine 2 jours ouvrés, notes internes inaccessibles | D3 | F10 | L4 |
| E73-CA-59 | Prochaine édition | E73-T-59 : même commune, nouveau brouillon et sélection, aucune copie participants/gains/accords/QR | D3 | F10 | L4 |
| E73-CA-60 | Mesure de valeur | E73-T-60 : définitions et inconnues, source QR, objectifs gelés, satisfaction 1..5 sans identité affichée | D3 | F10 | L4 |
| E73-CA-61 | Coûts/budgets | E73-T-61 : constaté/estimé/absent, séparation client/interne, seuils 80/100 sans effet commercial | D2 | F11 | L5 |
| E73-CA-62 | Export/fermeture | E73-T-62 : responsable seul, CSV/médias/guide sous 5 jours ouvrés, accès 30 jours, fermeture distincte et continuité | D3 | F11 | L5 |
| E73-CA-63 | Tests de restauration et garde de reprise | E73-T-63 : restauration isolée, intégrité, tâches, suppressions/révocations et refus sans preuve conforme. RPO 4 h/RTO 8 h hébergés à vérifier avant activation selon E73-DEC-CLOTURE-TESTS | D4 | F12 | L6 |

### Lecture de la couverture par user story

Cette table relie les **38 US** aux lots effectivement réalisés et aux **63 CA**
ci-dessus. Elle ne remplace pas les résultats du [journal](suivi-implementation.md)
et ne transforme pas une preuve locale en validation humaine ou hébergée.
Les règles et parcours applicatifs sont distingués des opérations de bascule.

| US | Lots de réalisation | CA concernés | Limite d'acceptation |
| --- | --- | --- | --- |
| 01–02, 04–10 | 04–05, régressions Coffrets et continuité dans 02/10 | 01–11, 29–36 | Trois dotations couvertes par les tests locaux ; fournisseurs réels non sollicités |
| 03, 14–17, 27–28 | 03 puis raccords 06–08/10 | 12–14, 37–41, 54–55 | Catalogue, droits et facturation testés avec paiements/transports isolés |
| 11–13 | 02 puis numérique 05 et historique 10 | 15–22 | Périmètres/OnBoard/Pro testés ; aucune activation réelle de commerce |
| 18, 30 | 07 | 46, 57 | Quota et préparation accompagnée ; validation terrain de l'organisateur requise |
| 19–20 | 06 | 42–45 | Import/deltas/reprise synthétiques ; aucun fichier opérateur chargé dans un environnement |
| 21–22 | 08 puis conservation 10 | 47–49 | Campagnes/Live et refus locaux ; pas de livraison Push réelle |
| 23, 29, 31–33 | 09 | 23–24, 56, 58–60 | Site, assistant, support et résultats locaux ; DNS/origines et parcours hébergés non validés |
| 24 | 02 et 10 | 25 | ERP/Support et sélection Atelier ; E71 demeure une epic distincte, aucune vente automatique depuis une projection |
| 25–26 | 01 puis fermeture/conservation 10 | 50–53 | Identités et habilitations locales ; secrets/envois réels non activés |
| 34 | 10 | 61 | Coûts/alertes internes ; un coût estimé ou une marge indisponible n'est pas présenté comme constaté |
| 35 | 10 | 62 | Export et fermeture locaux ; seules les reprises réellement exécutables sont proposées |
| 36 | 02 et consolidation 10 | 26 | Outils de revue manuelle et refus testés ; saisie des périmètres existants et bascule communale non réalisées |
| 37 | 01–10 | 27 | Générateur et restauration locale ; résultat terminal du runner consigné dans le journal |
| 38 | 10 | 28, 63 | Procédures, contrats et contrôles locaux ; pilote, restauration hébergée RPO/RTO et mise en service **non exécutés** |

**Constat historique avant E73-DEC-CLOTURE-TESTS :** CA-28/63 et les branches
hébergées CA-23/24 empêchaient alors la clôture, même avec les commits locaux.
Le verdict courant figure dans la revue technique du 1er novembre ci-dessus.
Les recettes humaines et opérations hébergées restent à réaliser séparément ;
leur absence ne constitue plus une condition de clôture du développement.

### Raccordement des preuves locales du lot 04

Ces résultats portent sur la branche **Libre / Externe**. Les branches numériques
des critères partagés restent ouvertes jusqu’au lot 05. Les commandes, mesures,
limites et commits sont consignés dans le [suivi de réalisation](suivi-implementation.md).

| Critères | Preuves exécutées et portée |
| --- | --- |
| CA-01, 03, 04, 11 — branche externe | Domaine `test_configuration_dotation_dedicated.py`, PostgreSQL/HTTP `test_dotation_animation_postgres.py`, parcours navigateur Animation `tests/browser/dotation.mjs` : choix explicite, gel, publication sans paiement Coffrets, droits/tenant et reprise |
| CA-05 | Régressions financement/publication/tirage Coffrets et `test_valider_paiement_commande_lots.py` : paiement tardif après passage Libre à rapprocher, sans émission d’instances Coffrets |
| CA-06 à 10, 29 — branche externe | Domaine `test_attribution_lot_libre_dedicated.py`, PostgreSQL/HTTP `test_tirages_libres_postgres.py`, navigateur organisateur et `external-animation-gain.spec.cjs` : ordre, manque de candidats, un lot par participant, confirmation privée, email distinct de remise, réserve/remplacement/retirage, erreur et reçu |
| CA-07, 32 — limites externes | Mêmes tests PostgreSQL : confirmations concurrentes, remplacement contre remise et correction, reprise stable ; aucune preuve de révocation d’un bon numérique annoncée avant lot 05 |
| CA-08, 09 | Live `test_gains_live_projection_postgres.py`, jeu PostgreSQL, stockage réel IndexedDB et lien gagnant dans le navigateur : gain confirmé seulement, accès privé distinct du jeu, absence de faux QR/Coffret et versions inconnues refusées |
| Conservation / CA-27 partiel | `test_conservation_postgres_t6.py`, `test_demo_dotations_animation.py`, registre de démonstration et migrations locales : besoin d’identité externe et réserve, purge après remise, dotation synthétique par le domaine. La démonstration transverse de tous les lots et sa restauration restent au lot 10 |

Les preuves de volume couvrent 10 000 candidats, 1 000 lignes de lots, les index
réels, une préparation bornée et le coût constant du scellement externe. Elles
ne remplacent ni la charge simultanée transverse du lot 10 ni la recette humaine.

### Raccordement des preuves locales du lot 08

Les preuves ci-dessous complètent les règles commerciales du lot 03. Le
[suivi de réalisation](suivi-implementation.md#lot-08--communication-participants)
consigne les commandes exécutées, résultats, mesures et reprises de tests.

| Critères | Preuves exécutées et portée |
| --- | --- |
| CA-47 | Domaine `test_campagnes_organisateur_dedicated.py`, PostgreSQL `test_campagnes_organisateur_postgres.py` : débit unique au premier dépôt, concurrence du dernier crédit, audience sans destinataire autorisé sans débit, ouverture technique indépendante des notifications automatiques |
| CA-48 | Mêmes suites, `test_messages_organisateur_postgres.py` et navigateur Animation/Live : quatre groupes, préférence explicite, fenêtre publication/+30 jours, contrôle courant de session et autorisation, message Live sans installation Push, liaison personnelle vérifiée et retrait |
| CA-49 | `test_diffusion_messages_organisateur.py`, `test_execution_campagnes_organisateur.py`, `test_sollicitation_postgres_e73.py` et navigateur ERP : baux/reprises, absence de double dépôt, suspension et confirmation, réglage 1/24 h et seuil 3×, alerte regroupée et outbox transactionnelle |
| Performance / frontières | Suites `test_campagnes_organisateur_performance.py`, `test_messages_organisateur_performance.py` et cas volumineux de sollicitation : pages SQL bornées, index réels, audience traitée par lots, dix lecteurs locaux ; contrôles d'architecture et de contrat HTTP |

Ces preuves locales ne constituent pas un envoi fournisseur réel, une recette
humaine ni une capacité démontrée de l'hébergement. La purge transversale, les
gels et la réapplication des règles après restauration restent à vérifier au
lot 10 ; aucune durée supplémentaire n'est introduite pour ce lot.

### Raccordement des preuves locales du lot 09 — vérifié localement

| Critères | Preuves et limites |
| --- | --- |
| CA-23/24 | Site public Animation, fiche commerce, source d'inscription, continuité explicite du carnet et satisfaction Live ; navigateur mobile/bureau et texte agrandi. Origines/DNS et recette hébergée non exécutés |
| CA-56 | `test_assistant_animation_api.py` et `test_assistant_quota_postgres.py` : contrôles propriétaires sans publication, synchronisation de statut ni débit lors d'une lecture ; refus de session et de quota |
| CA-58 | `test_demande_organisation_dedicated.py`, `test_support_organisations_postgres.py`, `test_support_organisations_http_postgres.py`, `epic73-support-organisations.cjs` : deux jours ouvrés, notes privées, droits courants, concurrence, rollback, email unique, reçus et saisie préservée |
| CA-59/60 | Domaine Valorisation, `test_valorisation_animation_postgres.py`, API et navigateur : nouvelle édition sans données personnelles copiées, provenance, objectifs, sources, satisfaction et mesures agrégées ; réconciliation explicite hors GET |
| CA-27, partiel | Migration v276 depuis une base vide, rejeu, atomicité et correspondance aux modèles : trois réussites locales. Générateur/registre : 23 réussites ; démonstration complète, reprise après interruption et restauration : dix réussites, 571,16 s, aucune base partagée. La preuve hébergée et la consolidation de conservation restent au lot 10 |

Les résultats finaux, artefacts et corrections de revue sont consignés dans le
[suivi](suivi-implementation.md). Le [guide des parcours et du support](../../exploitation/operations-metier/animation/parcours-plateforme-animation.md)
décrit l'exploitation. Le lot 09 est terminé localement ; les critères du lot 10,
la recette humaine et les vérifications hébergées restent non réalisés. Le lot 10
n'est pas commencé, conformément à la consigne du 19 octobre.

### Raccordement des preuves locales du lot 10

Les commandes, résultats finaux et éventuels écarts de ces contrôles sont
consignés dans le [journal de réalisation](suivi-implementation.md). Les tests
ci-dessous s'exécutent sur les sources locales et des bases jetables, sans
transport externe. Leur existence ne remplace pas un résultat d'exécution.

| Couverture | Tests backend et consommateurs | Frontière vérifiée |
| --- | --- | --- |
| CA-25 / US24 | `test_suivi_produits_postgres.py`, `test_suivi_produits_api.py`, `epic73-suivi-produits.cjs` | ERP/Support réels, produits distincts, scope communal, trois dotations, attribution/remise/correction, CSV de page et index |
| CA-61 / US34 | `test_pilotage_economique_dedicated.py`, `test_pilotage_economique_postgres.py`, `test_pilotage_economique_http_postgres.py`, `test_pilotage_economique_performance.py`, `epic73-pilotage-economique.cjs` | Mesures constatées/estimées/absentes, corrections, budgets, alertes, droits internes et absence d'effet commercial |
| CA-62 / US35 | `test_reversibilite_organisation_dedicated.py`, `test_reversibilite_organisations_postgres.py`, `test_reversibilite_organisations_api.py`, `epic73-reversibilite.cjs` ; Animation `reversibilite-catalogue.mjs` | Export privé et médias, capture/reprise, révocation du responsable, engagements, fermeture et reprise réellement disponible |
| US37 / conservation | `test_conservation_saas_postgres.py`, `test_conservation_audit_saas_postgres.py`, `test_conservation_saas_live_postgres.py`, `test_conservation_saas_cli.py`, `test_conservation_saas_structure.py` | Dates sourcées, gels, dépendances, copies SQL/JSONL/Live, reçus expirés, minimisation et reprise |
| CA-63 / US38, partie locale | Tests de reprise dans `test_conservation_saas_postgres.py` et runner de compatibilité démonstration | Journal indépendant, droits et secrets restaurés, purge avant réouverture, refus HTTP/readiness ; **ne prouve pas RPO/RTO hébergés** |
| PERF-01/02/04/08, partie locale | `test_lectures_globales_animation_postgres.py`, `test_compteurs_lectures_v283.py`, `test_historique_cibles_v280.py`, `test_e73_charge_mixte_locale.py` ; Animation `global-read.mjs` | Pages et compteurs, fraîcheur, scopes, rollback, suppression, croissance et concurrence mesurées |
| Contrats et raccordement | `test_erp_animation_equipe_shell.py`, `test_saas_exploitation_batch.py`, tests OpenAPI ; Animation `lot10-http-contracts.test.mjs` | Modules JS réellement servis, tâches inactives par défaut, commandes/reçus/pages conformes au producteur |

Les suites de chaque lot se recouvrent : leurs nombres ne doivent pas être
additionnés pour annoncer un nombre de tests distincts. Les limites de charge
du banc et les dettes historiques restent explicitement séparées des preuves.
L'ouverture du pilote et la recette humaine Localeo puis Martignas-sur-Jalle,
ainsi que l'exercice sur l'hébergement, restent des étapes futures.

### Documents et guides associés

- **D1** : [dotation et lots](dotation-lots.md) ; actualiser à l’implémentation les parcours organisateur, les supports de gain, l’aide scanner Pro, E70 et les projections Live. Contrats gagnants discriminés et consommation.
- **D2** : [modules, souscriptions, import et communication](modules-souscriptions-import-communication.md) ; guides catalogue/finance ERP, espace « Mes modules », modèles CSV/XLSX, rapports, aide communication et alertes Ops. Contrats commerciaux, imports et campagnes.
- **D3** : [périmètres et parcours SaaS](perimetres-parcours-saas.md) ; guides OnBoard/contrats commerçants, rôles et aide partenaire, support, site Animation, réversibilité. Contrats identités/périmètres/projections et anciennes URL.
- **D4** : [architecture et contrats](architecture-contrats.md), présent plan et [recette générale](../../exploitation/recette/cahier-recette-generale-avant-mep.md) ; registre de conservation et procédures incident, migrations, démonstration, manifeste de livraison.

Ces références identifient les mises à jour futures des documents d’usage. Les guides aujourd’hui utilisés en exploitation ne sont pas réécrits comme si E73 était livrée.

## 2. Données de démonstration et preuves de non-régression

| Fixture | Cas à générer / vérifier |
| --- | --- |
| F1 | Animation seule, dotation externe, plusieurs modèles/quantités, responsable de remise sans compte Pro ; lot non renseigné/remis/refusé et aucun candidat |
| F2 | Animation seule, bons numériques : plusieurs exemplaires, disponible/affecté/attribué/consommé/expiré/révoqué/remplacé, commerce et salarié, gain en échec email |
| F3 | Commerce et client Coffrets seuls ; achat, prestation et règlement existants sans droits Animation |
| F4 | Commerce mixte, jeu à coffrets avec participant commerçant Animation seul ; onboarding complémentaire incomplet |
| F5 | Deux organisations et communes, droits inclus/achetés/offerts/essai/expirés avec chevauchements, conditions catalogue ancienne/nouvelle, factures et remboursements simulés |
| F6 | XLSX/CSV 100 lignes, 101 lignes refusées, fichier trop grand, conflit email partagé/SIRET, cellules vides, correction locale, crash/reprise et delta de version |
| F7 | Périmètre retiré avec bons attribués, jeu publié et prestations vendues ; module expiré ; salarié révoqué et commerce suspendu pour vérifier la priorité des refus |
| F8 | Participants communs à deux animations d’une commune, deux appareils, accord messages sans Push, suivi commune seul exclu, campagnes suspendues/en cours/incertaines |
| F9 | Un compte organisateur dans deux organisations, responsable/gestionnaire/lecteur et permissions distinctes ; invitation remplacée et transfert en attente |
| F10 | Préparation chasse complète/en attente client/en retard/prête, support interne/externe, nouvelle édition, objectifs et données manquantes, avis facultatif |
| F11 | Budget absent/80 %/100 %, coûts estimés/constatés, export prêt/expiré, fermeture avec engagement ouvert puis transfert documenté |
| F12 | Données historiques avec périmètre à revoir manuellement, ancien lien/QR, archives/suppressions/révocations, outbox et paiement en résultat incertain au moment d’une sauvegarde |

Le générateur reste dans le backend : [instructions locales](../../../../localeo-backend/scripts/demonstration/AGENTS.md), [générateur](../../../../localeo-backend/scripts/demonstration/generator.py), [registre des tables](../../../../localeo-backend/scripts/demonstration/table_registry.json), [schéma](../../../../localeo-backend/scripts/demonstration/schema.py), [archive](../../../../localeo-backend/scripts/demonstration/archive.py). Mettre à jour création, découverte des dépendances, inventaire, export des accès et restauration ensemble. Ajouter les nouvelles tables au registre avec leurs relations/ordre ; un schéma inconnu doit être signalé plutôt qu’omis de l’archive.

Le code actuel capture un schéma et ses migrations puis vérifie des empreintes de tables/lignes/séquences à la restauration ; conserver ces contrôles et couvrir aussi objets, QR/invitations et effets externes E73. Les profils synthétiques ne doivent pas contenir de comptes réels ; artefacts, accès, secrets et fichiers d’import restent dans le répertoire privé opérateur, pas dans ce dépôt documentaire. Aucun mode démo, contournement de droit ou donnée fictive financière dans `app/` pour faciliter le scénario.

Régressions obligatoires : E46 achat lots, E47 souscriptions, E55 moteur/publication/gel, E56 participation, E68 onboarding et confirmation des communications, E70 PIN/coffrets/passages/conservation, E72 salariés/scan/historique. Étendre les tests pertinents existants au lieu de prétendre que leur ancien succès couvre les nouveaux types. Les jobs PostgreSQL doivent réellement s’exécuter : un skip ne prouve ni contrainte d’unicité ni ordre de verrouillage.

## 3. Lots de réalisation et dépendances

Les neuf regroupements du backlog restent dans l’epic ; les jalons L1 à L6 ci-dessous organisent les dépendances techniques, sans promettre une livraison partielle du pivot complet.

| Jalon | Contenu | Conditions de passage |
| --- | --- | --- |
| L1 — Accès et données de base | Identité/appartenance, périmètres/prérequis, revue manuelle, filtres métier ERP/Pro/Atelier, lecture typée | Migration additive prouvée, isolation et droits contrôlés dès la requête suivante ; accès historiques conservés |
| L2 — Dotation et remise | Choix de mode, modèles/stock, gains libres, QR/PIN, incidents, Live/email | Tous les lecteurs savent distinguer les cibles ; concurrence et régressions Coffrets démontrées |
| L3 — Droits commerciaux | Conditions figées/catalogue, commandes et modules, quotas, import, chasse, campagnes | Permissions L1, souscription et paiements réconciliés ; aucun achat proposé pour une capacité non disponible |
| L4 — Parcours SaaS et site | Équipe/portail, facturation, assistant, accompagnement, support, réemploi/bilans, origine Animation | Modules utiles prêts, contrats et liens anciens vérifiés ; DNS/TLS/SW/cookies testés sur la cible |
| L5 — Exploitabilité | Exports/fermeture, conservation, coûts, alertes, documentation et générateur | Classes de conservation mappées, rapports exploitables, démonstration restaurable, transport simulé dans les tests |
| L6 — Pilote et reprise | Sauvegarde/restauration, recette réelle pilote, extension progressive | Preuves de CA-28/63, responsable de bascule identifié ; aucun commerce non vérifié basculé |

La chasse reste dépendante de la readiness E55, indépendamment du module payé ; refuser ou différer l’achat si le service ne peut pas être fourni, expliquer le diagnostic et utiliser une réconciliation support pour une commande déjà confirmée. Cette spécification ne clôture pas E55, E68, E70 ou E72.

## 4. Séquence de migration et d’ouverture

1. Épingler les SHAs des cinq dépôts, l’empreinte des contrats et l’état des travaux locaux. Préparer le pilote **Martignas-sur-Jalle**, choisi le 18 octobre, après validation interne Localeo ; désigner le responsable technique et le responsable de vérification métier, inventorier les engagements et sources de sauvegarde.
2. Sur copie jetable, tester les migrations additives avec [l’outil standard](../../../../localeo-backend/scripts/database/apply_migrations.py) ; aucune modification d’un SQL déjà appliqué. Vérifier interruption/reprise et checksums. La [procédure schéma](../../exploitation/deploiement/deployer-et-verifier-schema.md) demeure l’entrée opératoire.
3. Préparer les instantanés commerciaux et appartenances à partir des faits, signaler ambiguïtés ; faire saisir les périmètres commerce manuellement dans l’ERP. Pas de proposition automatique. Capturer les engagements autorisés à continuer sans élargir les rôles.
4. Déployer backend compatible en lecture, contrôles de readiness et workers comprenant les nouveaux types. Conserver fermées les nouvelles écritures/modules non vérifiés, sans couper les parcours historiques par un flag global.
5. Livrer les lecteurs Animation, Pro, Marketplace/Live et ERP, leurs contrats embarqués et emails typés. Les versions anciennes/PWA en cache ne doivent pas pouvoir confirmer un nouveau type qu’elles ne savent pas présenter ; proposer mise à jour ou erreur explicite.
6. Vérifier les paramètres non secrets : URL publique Animation et URL Live canonique, allowlists origines/CORS/CSP, cookies/session/SW, comptes fournisseurs de test, clés QR/PIN et rotations, plafonds import, calendrier de service, destinataires Ops, cadence des jobs et échéances. Réutiliser les clés existantes lorsqu’elles ont le même objectif ; nommer les nouveaux réglages lors de l’implémentation, aucun secret dans les docs.
7. Exécuter l’exercice de restauration §5 et la recette pilote sur données contrôlées. Ouvrir seulement les capacités livrées et vérifiées de la commune validée ; publier un rapport de bascule avec refus observés et conditions de retour. Étendre commune par commune sur le même contrôle.

Retour arrière : distinguer rollback binaire avant données nouvelles et correction compatible après usage. Après émission d’un bon ou droit module, ne pas effacer tables, attributions ou paiements pour revenir à l’ancienne version. Suspendre les nouvelles commandes touchées, garder les engagements lisibles et honorables dans le service compatible, réconcilier puis corriger. Un incident sécurité peut exiger une suspension plus forte, explicite et auditée ; la continuité commerciale n’est pas un contournement.

## 5. Exercice de reprise — CA-63

**Responsable : équipe technique Localeo.** Avant mise en service, puis chaque trimestre et après modification majeure du dispositif de sauvegarde/restauration. RPO **4 heures maximum**, RTO **8 heures maximum** ; ces valeurs sont des objectifs à démontrer, pas des garanties d’exploitation déjà vérifiées.

Périmètre cohérent : base et journal nécessaire au point de reprise, objets DAM/documentaires/private imports/export encore requis, configuration/version du code, références et accès aux secrets gérés séparément, habilitations/révocations/suppressions, état des tâches/outbox, idempotence et rapprochement des fournisseurs. Une sauvegarde base seule ne suffit pas si les documents ou clés nécessaires ne sont plus accessibles. L’exercice utilise un environnement isolé représentatif, avec interdiction d’envoyer aux vrais destinataires ou de rejouer des paiements réels.

Mesures : `incident_at`, `dernier_instant_restituable_coherent`, `reouverture_parcours_essentiels_at`. La perte mesurée doit être au plus 4 h ; le temps entre l’incident simulé et la réouverture validée doit être au plus 8 h. Inclure la préparation, la restauration et les contrôles, pas seulement la durée de `pg_restore`. Documenter l’hypothèse de détection et l’écart éventuel plutôt que déplacer le départ du chronomètre après le diagnostic.

Procédure d’exercice :

1. Définir le scénario de panne, sauvegarde choisie, volume représentatif, dernière transaction témoin et état des objets ; relever heures UTC et versions.
2. Restaurer sur cible vierge isolée, contrôler empreintes, relations, schéma/migrations et droits. Réappliquer les suppressions et révocations dues avant ouverture.
3. Maintenir les envois et tâches automatiques fermés pendant le rapprochement des effets externes. Pour paiement, message ou remise dont le résultat est incertain dans la fenêtre perdue, retrouver les preuves/IDs externes ou mettre la cible en attente de traitement ; ne pas autoriser une répétition aveugle au motif du RPO accepté.
4. Jouer accès/responsable/salarié, participation, lot externe, scan/PIN, bons corrigés/révoqués, droits module expirés et imports/campagnes partiels. Vérifier qu’un ancien accès révoqué et un ancien QR remplacé restent refusés.
5. Réouvrir les parcours essentiels sur la cible d’exercice après cohérence démontrée, reprendre les jobs sans duplication, mesurer RPO/RTO et consigner résultats des [DR-001 à DR-008](../../exploitation/recette/cahier-recette-generale-avant-mep.md).
6. Archiver rapport daté : environnement/versions, sauvegardes/objets, durées, échantillons rapprochés, refus, incertitudes, opérateurs, écarts et correction. Preuve absente ou objectif manqué : **mise en service concernée bloquée**, exercice à refaire après correction.

Une restauration locale éphémère de démonstration est une preuve utile de cohérence de l’outillage, pas la preuve hébergée de ce critère. Aucun exercice distant n’est exécuté par la rédaction de ce dossier.

## 6. Contrôles et bilan de cette spécification

### Preuves UX et accessibilité attendues

Exigence transverse du 18 octobre, détaillée dans les [parcours SaaS, section 5](perimetres-parcours-saas.md), applicable à US23/29 et aux parcours de gestion des lots, imports, campagnes et souscriptions. Les critères métier restent inchangés ; ces preuves complètent leur recette.

| ID | Parcours / preuve | Résultat attendu |
| --- | --- | --- |
| E73-UX-01 | Organisateur débutant : liste → création → brouillon → contrôle de publication, trois dotations | Contexte commune visible, prochaine action compréhensible, étapes et blocages expliqués ; retour à la liste conserve filtres/page, aucune réussite anticipée |
| E73-UX-02 | Visiteur : accueil public → animation → participation → retour Live | Compréhension dates/lieu/règles et action principale ; découverte sans compte, accès participant distinct de l’accès gestionnaire ; aucun détour imposé par Coffrets |
| E73-UX-03 | Import en conflit, campagne en attente, tirage `202`, réponse perdue et refus de droit | États lisibles et annoncés, saisie conservée, reprise de la même opération, action de résolution ou aide accessible ; aucune répétition involontaire d’un effet |
| E73-UX-04 | Clavier et lecteur d’écran sur les deux parcours, menus, formulaires et fenêtres | Noms et structure compréhensibles, focus visible/ordonné/restauré, aucune impasse ; erreurs et résultats annoncés, sens indépendant des couleurs |
| E73-UX-05 | Mobile 320 pixels CSS, texte 200 %, contrastes, réduction des animations | Informations et actions conservées, absence de débordement global ; contrôles tactiles et critères de contraste de conception vérifiés |
| E73-UX-06 | Essai des deux parcours par des personnes peu familières de Localeo, plus audit automatisé | Compte rendu des réussites, erreurs et hésitations ; obstacles essentiels corrigés avant généralisation. Un audit automatisé seul ne vaut pas validation de l’accessibilité |

Conserver captures/états, scénario, appareil/navigateur et technologie d’assistance, résultats et corrections dans les preuves de réalisation. Aucun essai utilisateur, recette navigateur ou audit d’accessibilité exécuté lors de cette rédaction.

Organisation de la validation confirmée le 18 octobre : **Localeo en premier**, puis essais avec la **commune pilote de Martignas-sur-Jalle**. La première passe corrige les obstacles internes avant présentation au pilote ; la seconde vérifie la compréhension et l’usage des parcours par les personnes concernées. Consigner les retours et corrections avant extension aux autres communes. Ce choix désigne les étapes de recette, pas une validation déjà obtenue.

### Preuves de performance attendues à l’implémentation

Appliquer [P01 à P08](../../architecture/general/performance-volumetrie.md) et la matrice d’accès E73. Ces scénarios complètent les CA, sans changer les tarifs, quotas commerciaux ou règles de tirage. Réutiliser le [banc E59](../epic-59-tests-performance-api/conception-technique.md) et des données synthétiques sur cible jetable ; la présente revue ne lance aucune campagne de charge.

| ID / couverture | Scénario discriminant | Critère observable |
| --- | --- | --- |
| E73-PERF-01 — listes, CA-12/18/20/25/37/53 | Pages 25 et 100, première et curseur profond ; faire croître séparément tenant consulté, tenants étrangers et historique à N/10N ; filtres rares/fréquents et liste vide | Limite effective en SQL et portée d’accès avant limite, enrichissement borné, nombre de requêtes stable, pas d’hydratation proportionnelle au volume global ; plans et buffers conservés |
| E73-PERF-02 — validations, CA-08/10/35/36 | Scan/PIN sous lecture d’historique, grand stock et nombreuses autres communes | Recherche ciblée et droits courants ; aucune double remise, index utile, pas de verrou de commune ou de chargement d’historique complet |
| E73-PERF-03 — campagne et quotas, CA-38/40/47/49 | Audience N/10N, deux campagnes d’une commune, publication simultanée et autres communes, derniers crédits, bail expiré | Premier débit unique, fréquence correcte ; continuation sans mutex de quota ; mémoire bornée, attente de verrous et âge de file mesurés, progression équitable |
| E73-PERF-04 — bilans/coûts, CA-60/61 | Même nombre d’animations affichées, croissance participants/passages/gains/avis ; cache froid/chaud | Totaux par agrégation/projection, détails paginés, pas de N+1 ni lecture complète des enfants ; fraîcheur annoncée et budget interactif tenu |
| E73-PERF-05 — import/jobs, CA-44/45/46 | Import 100 lignes puis nombreuses opérations indépendantes ; ambiguïtés, fichiers compressés, échéances massives, interruption/reprise | Limites 100/2 Mo et décompression/parseur maîtrisés ; rapprochement indexé, jobs bornés, aucun accès automatique ; pas de scan de l’annuaire par ligne ni de claim global |
| E73-PERF-06 — export, CA-62 | N/10N lignes et octets de médias, modifications pendant capture, arrêt capture puis assemblage, responsable retiré | Manifeste cohérent, mémoire et espace temporaire dans leurs budgets, reprise sans mélange d’instantanés ; aucun verrou métier pendant transfert ; archive complète ou échec explicite |
| E73-PERF-07 — tirage, CA-07/32 | Faire varier séparément population, nombre de lots et commerces ; double confirmation et retrait de périmètre | Préparation sans effet publié, réserve exhaustive/unicité, confirmation atomique, mémoire/temps sous verrou mesurés ; aucune troncature pour accélérer |
| E73-PERF-08 — frontend et charge mixte, CA-18/24/53 | Navigation/polling pendant imports, campagnes, exports et tirages, annulation/changement d’organisation | Aucun préchargement de toutes les pages, cache/DOM bornés, appels obsolètes annulés ; p95/p99 interactifs et taux d’erreur dans budgets, saturation explicite puis récupération |

Deux axes distincts : volume N/10N à trafic fixé, puis trafic par paliers à jeu fixé. Les valeurs de N, distribution par tenant, ancienneté, tailles de médias, durée et débit sont inscrits au rapport **avant** chaque campagne ; inclure une commune très active et beaucoup de petites communes. Ne pas tirer une conclusion de capacité d’un jeu minuscule ou d’un cache chaud seul.

Référence de départ confirmée le 18 octobre : **10 communes et 10 000 participants au total**, avec **10 utilisateurs actifs simultanément** pour représenter les connexions annoncées. Exécuter une répartition équilibrée puis une répartition concentrée, en gardant le total fixe. Pour l’axe volumétrie, comparer notamment 10 000 à 100 000 participants synthétiques à concurrence fixe ; pour l’axe trafic, augmenter par paliers au-delà de 10 utilisateurs sur le jeu de référence. Les scénarios notent cadence, temps entre actions, rôles, durée et requêtes/seconde réellement obtenues : connexions simultanées et débit HTTP ne sont pas équivalents. Les paliers supérieurs explorent la marge et la saturation, sans promettre leur prise en charge ni créer un quota commercial.

Budgets initiaux à calibrer : reprendre E59 pour Animation listes/détail (p95 700 ms), bilans (900 ms), ERP listes (1 000 ms), Pro écritures (1 000 ms), Live listes (600 ms), erreurs inattendues inférieures à 0,5 %. Ce sont des objectifs de départ, pas des résultats ni des SLA acquis. Définir aussi p99, mémoire, pool/verrous, débit soutenu et délai des jobs avant leur recette ; le délai de réponse d’acceptation d’un export/tirage ne représente pas son délai de fin. La phase terminale atomique du tirage doit disposer de son budget spécifique.

Archiver par scénario : SHA, migrations/index réellement installés, matériel, statistiques PostgreSQL, SQL/plans, nombre de requêtes/objets hydratés, latences, erreurs, ressources, attentes, débit/âge des files et comparaison. Une page dont le coût suit linéairement le volume global ou un budget dépassé reste un écart à traiter. La croissance linéaire du travail total d’un export/permutation est attendue ; la mémoire et l’impact interactif doivent rester bornés dans l’enveloppe déclarée. Les seuils et performances hébergées ne sont pas vérifiés par les contrôles documentaires.

### Preuves DDD attendues à l’implémentation

La [revue des frontières](architecture-contrats.md) complète les CA existants ; elle n’ajoute pas d’arbitrage produit. Chaque scénario ci-dessous doit distinguer test de règle pure, test d’orchestration et preuve transactionnelle réelle.

| Contrôle | Preuve attendue |
| --- | --- |
| Domaine indépendant | Construire agrégats/valeurs/politiques sans ORM, framework, configuration opérateur, réseau ni horloge implicite ; les contrôles d’import complètent les tests de refus et transitions, sans les remplacer |
| Frontières et adaptateurs | API, ERP et worker passent par les mêmes commandes ; faits interdomaines typés et versions courantes. Un frontend, un job ou un repository ne décide pas lui-même du quota, de la remise ou du périmètre |
| Remboursement | Politique pure du disponible : réservé, confirmé, rejet définitif, résultat inconnu et confirmation rejouée. Deux approbations concurrentes sous PostgreSQL ne dépassent jamais l’encaissement disponible ; réponse fournisseur perdue ne libère pas la réservation et ne retire pas implicitement un droit |
| Campagne volumineuse | Audience cohérente scellée, arrêt/reprise pendant préparation puis après premier message et au milieu du traitement. Aucune émission avant engagement ; quota débité une seule fois, aucun destinataire ajouté, aucune duplication Live et fréquence interanimations respectée |
| Verrous et bail | Deux connexions PostgreSQL font concourir démarrage, reprise et consommation du dernier crédit ; ordre commun conservé, worker au bail périmé refusé, aucun verrou de claim conservé dans la transaction métier |
| Projections et autorité | Tableau de bord volontairement retardé sans effet sur autorisation/quota/remboursement ; compteur de décision et journal atomiques, reconstruction contrôlée, refus sur incohérence |
| Transactions interagrégats | Échec injecté entre débit/publication, attribution/bon, ligne/fiche et message/fréquence : aucun état partiel acquis. Outbox non visible avant commit, livraison après commit reprenable sans recommencer la transition |

Les bornes techniques de capture/lot et les durées de transaction des campagnes seront mesurées à volume représentatif avant activation ; aucune performance n’est prouvée par cette seule conception. Les confirmations de tirage restent soumises à leur atomicité propre et doivent également faire l’objet de mesures de capacité.

À l’implémentation, lancer le [runner isolé backend](../../../../localeo-backend/scripts/validation/test_isolated.py) sur tests domaine/application/API ciblés, puis tests PostgreSQL/concurrence et contrôles d’architecture selon le [guide backend](../../../../localeo-backend/AGENT.md). Les scénarios E73-T-* doivent être rattachés aux fichiers réels dans cette matrice avec commande, SHA/arbre, environnement et résultat. Les contrats générés et consommateurs doivent être contrôlés ensemble. La démonstration utilise le [runner de compatibilité](../../../../localeo-backend/scripts/validation/run_demo_compatibility_tests.py) et ses bases jetables.

Lors de la rédaction initiale de la spécification, seuls les contrôles documentaires et la revue indépendante du [README](README.md) avaient été réalisés ; aucun contrôle applicatif ni déploiement n'avait été exécuté. Les preuves d'implémentation ajoutées depuis sont raccordées par lot ci-dessus et détaillées dans le [suivi de réalisation](suivi-implementation.md). Les exercices hébergés, la recette humaine et les déploiements restent non exécutés. Les travaux préexistants des dépôts voisins et du suivi moteur sont préservés.

## Harmonisation publique — recette locale du 21 novembre 2026

Les critères **E73-HV-01 à E73-HV-04** de la
[décision visuelle](localeo-live-entree-unique.md#harmonisation-visuelle-marketplace-live-et-e-mails--21-novembre-2026)
sont implémentés localement : tokens Marketplace dans Live, signature publique,
typographie compacte, actions orange à texte encre, liens secondaires encre,
tampons de validation verts et champs mobiles en unités relatives. Les règles
sont corrigées dans leurs feuilles sources ; aucune route, règle du domaine,
capacité personnelle ou donnée métier n'est modifiée.

Arbres vérifiés : `localeo-marketplace` sur base `fbcfe40` avec modifications
locales, `localeo-backend` sur base `d104a2ee` avec la fixture d'aperçu complétée,
`localeo-projet` sur base `a9410b9` avec les règles et cette recette actualisées.
Le backend de production ne change pas : son renderer est déjà aligné. La
galerie manquait la valeur fictive `duree`, requise par `acces_animation.html` ;
sa correction rétablit les trois tests de branding auparavant en échec.

| Contrôle exécuté | Résultat et preuve |
| --- | --- |
| Comparaison initiale | 44 succès / 4 échecs avant modification ; build conservé dans `test-results/visual-runs/2026-11-21T11-57-20-177Z-fdWjJL`. Les échecs CN07 portent sur les raccourcis de découverte ; CN08/11 mesure 402,47 px pour une limite de 400 px à 320 px. Assertions conservées. |
| Recette ciblée | **38 succès**, 0 échec, 0 skip dans `2026-11-21T12-16-35-478Z-yX8mqJ` : marque commune, menu/install/réglages, clavier, découverte, récupération, lots, carnet rempli, visite/QR, attente/confirmation et notifications avec texte agrandi. |
| Champs et marque à texte 200 % | **6 succès**, 0 échec, 0 skip dans `2026-11-21T12-20-26-790Z-vR78zs` : les deux surfaces COFFRETS/ANIMATION à 320/390/1280 px ; champs de récupération 16 puis 32 px, sans débordement. |
| Revue des états actifs | **8 succès**, 0 échec, 0 skip dans `2026-11-21T12-24-24-664Z-XzTJrB` : carnet, découverte, lots et fiche publique. Le fond actif hérité du CTA de carnet est remplacé par l'orange clair pour garder le texte encre lisible ; les icônes et liens neutres restants utilisent l'encre. |
| Cache public PWA | **318 tests Node réussis**, 0 échec, 0 skip via `npm run test:security` : logo public ajouté au précache, empreinte sensible à ses octets, lecture hors connexion vérifiée et protections des ressources privées conservées. Un nouveau build de production et le scénario de marque ANIMATION à 320 px passent dans `2026-11-21T12-26-06-117Z-VLEZ9H` (**1 succès**). |
| E-mails | **44 tests réussis** avec le lanceur backend isolé sur branding/préparation ; **25 aperçus, 75 contrôles Chromium** à 320/375/800 px, puis images bloquées. Aucun débordement, une enveloppe, logos carrés, boutons d'au moins 44 px, QR complets et carrés, aucune requête externe ni envoi. |
| Documentation | `py -X utf8 scripts/check_guidance.py` et `py -X utf8 scripts/sync_documentation.py --check-sources` réussis après actualisation de cette recette. |
| Analyse et compilation | ESLint des fichiers modifiés réussi ; compilation de production isolée par le lanceur visuel. `npm run lint` global bloqué par des répertoires locaux inaccessibles sous `output` puis `tmp` ; `npx eslint . --ignore-pattern 'output/**' --ignore-pattern 'tmp/**'` réussit sans modification de configuration. |

Les commandes visuelles passent par `node scripts/run-visual-tests.cjs`, ports
18174 à 18176 et builds/rapports distincts. Les commandes exactes, empreintes
des sources, compteurs et captures sont dans chaque `run.json` / `results.json`.
Deux tentatives intermédiaires ont été interrompues après diagnostic ; elles
ne sont pas des suites réussies. Une reprise à 37 cas a donné 32 succès et
5 échecs de rendu/attente ; les reprises ciblées ci-dessus couvrent ces cas,
sans skip ni affaiblissement d'assertion. Le test d'en-tête ouvre désormais le
menu existant pour vérifier installation/réglages et mesure les contrôles visibles.

Le comparatif local est dans
`localeo-marketplace/tmp/brand-harmony-20261121/index.html`, avec son inventaire
de sources `sources.json`. Il inclut carnet rempli/vide, visite, confirmation,
messages et lots, plus la référence Marketplace et les pages QR. Les deux
scénarios de carnet rempli ont aussi été exécutés sur le build initial conservé
(**2 succès**, diagnostic `2026-11-21T12-21-41-459Z-q75qwq`). Les sources de
production de la Marketplace et du renderer e-mail sont conservées ; les
captures ne sont pas enregistrées dans le dépôt documentaire.

La galerie e-mail et son résultat sont dans
`localeo-backend/tmp/email-harmony-20261121/` (`index.html`, `visual-results.json`,
`captures/`). Le PNG du logo Marketplace et sa copie e-mail sont identiques,
SHA-256 `f3ad28e2b4266aa1d61acba4a11455cac26afd8494facad8010464711ecacb94`.
Ce contrôle navigateur ne certifie pas Gmail, Apple Mail ou Outlook.

Une dette de test supplémentaire est reproduite sur le build initial : le
transfert QR attend `/live/passeports` alors que l'application ouvre déjà
`/live/carnet` (diagnostic `2026-11-21T12-17-38-060Z-MYaZGC`). Le cas de panne
de stockage réussit sur ce même build et dans la recette à 38 cas. Les quatre
échecs initiaux et cet attendu de navigation ne sont pas corrigés au titre de
l'harmonisation. Le statut de l'epic et ses autres réserves restent inchangés.

API, migrations, générateur de démonstration et configuration d'exploitation
sont sans impact : changements de présentation et de fixture locale seulement.
Aucun e-mail envoyé, commit, push ou déploiement effectué pendant cette recette.

## Optimisation mobile Live — 21 novembre 2026

Le correctif d'agencement est rattaché à E73 et aux principes
[LIVE-UX-07, LIVE-UX-10 et LIVE-UX-11](../../produit/design/marketplace/live/principes-ux.md#live-ux-11--composer-les-fiches-et-parcours-à-partir-du-premier-geste-mobile).
Il conserve la signature Marketplace adoptée le même jour et ne modifie ni le
statut de l'epic, ni les réserves des recettes antérieures.

### Cible approuvée

Les fiches Agenda et Live présentent retour, état/commune, titre, objectif/dates,
compteurs, conditions essentielles, action principale/récupération, mode d'emploi,
lots, partenaires puis informations complémentaires/règlement. Le retour se
rapproche du premier contenu (8 px visés), le visuel officiel suit l'action
principale, et les emplacements vides et raccourcis répétés vers lots/conditions
disparaissent. L'aperçu des lots reste directement consultable et les conditions
essentielles restent visibles avant l'inscription.

Les trois compteurs occupent une rangée à taille de texte standard, avec nombre,
pictogramme et libellé. Une mesure inconnue est masquée, un zéro connu conservé ;
« Lots prévus » remplace « Lots à gagner » après clôture. Grandes valeurs et
texte à 200 % ne sont pas tronqués ; le réagencement reste possible. Aucun chiffre
absent du contrat public n'est inventé.

Les marges extérieures sont de 12 px sous 390 px puis 16 px ; les colonnes
s'adaptent jusqu'à 1 240 px et les formulaires restent limités à 640 px.
Découvrir regroupe ses commandes avant les résultats ; carnet, coffrets et
participation rapprochent progression et prochaine action ; lots et messages
réduisent les répétitions et rendent de la largeur au contenu. Les avertissements,
états et consentements existants restent présents.

### Preuves attendues et impacts

Comparer les rendus avant/après avec données fictives à 320/390/1 280 px et
vérifier les colonnes à 768 px. Couvrir grandes valeurs, mesures absentes, titres
longs, visuels absents ou défaillants, animations ouvertes/futures/clôturées et
indisponibles ; vérifier texte 200 %, cibles de 44 px, contraste, clavier, focus,
mouvement réduit et navigation basse. Sur la fixture nominale à 390 × 844 px,
l'action principale précède les contenus secondaires et reste visible au-dessus
de cette navigation. Vérifier QR longs, saisies conservées, chargement, erreurs,
refus et restauration du contexte de retour avec les scénarios Playwright isolés.

Applications concernées : présentation publique dans `localeo-marketplace` et
documentation canonique dans `localeo-projet`. API, schémas, règles métier,
migrations, configuration d'exploitation et générateur de démonstration sont
sans impact : les données et décisions de droits restent celles du backend.
Les accès personnels, QR et consentements conservent leurs contrats. Les e-mails
et leurs gabarits ne sont pas modifiés par ce correctif.

### Exécution locale et limites

Bases : Marketplace `3ec94f6`, projet `1f682a9`, avec les changements locaux de
ce correctif. Version applicative enregistrée : `27c8f84`. La révision explicite de FD-04 est dans le
[correctif d'agencement](localeo-live-entree-unique.md#correctif-du-21-novembre-2026--agencement-mobile-des-parcours-live).
Les anciennes URL Agenda redirigent vers Live ; le second gabarit est donc
vérifié sur `/live/animations/:id/inscription` avec inscriptions fermées,
sans rouvrir cette inscription ni ajouter de route.

Les essais utilisent le lanceur `node scripts/run-visual-tests.cjs --port 18174`,
avec `--workers=1`, build production isolé et API fictives interceptées. Les
arguments complets, empreintes des sources, résultats JSON et captures restent
dans chaque `test-results/visual-runs/<identifiant>/run.json` du dépôt applicatif.

| Contrôle | Résultat et portée |
| --- | --- |
| Reproduction avant correction | Sur la base archivée `3ec94f6`, absence de rangée commune confirmée et captures conservées. Fiche Live : runs `2026-11-21T13-04-42-110Z-lwazAY` et `2026-11-21T13-08-34-804Z-DGi37P` (ce dernier dans le dossier baseline). Gabarit inscription fermée : `2026-11-21T13-13-11-863Z-uJBEh8`, 4 échecs attendus à 320/390/768/1280 px. Le passage intermédiaire `13-10-12-031Z-5F26G7` vérifiait encore des alias redirigés ; il ne prouve pas un second écran. |
| Fiches et protections FD | `2026-11-21T13-14-16-886Z-hDV1C9` : **65/66**. Unique échec : ancienne assertion FD-09 imposant la conservation de la hauteur du flyer défaillant. Elle est remplacée par la disparition du grand emplacement, un repli compact et la stabilité de position/dimensions de l'action, conformément au plan ; ce nouveau scénario réussit dans le passage suivant. Accès précis, refus, états, revalidation, pagination, focus et retours contrôlés. |
| Autres parcours mobiles | `2026-11-21T13-19-56-800Z-GvYAXA` : **75/76**. Carnet vide/rempli, Découvrir, lots/historique, messages, participation/QR, confirmation/incertitude, marque, contraste et texte agrandi réussis. Unique échec CN08/11 à 320 px : décalage du champ Prénom de **402,47 px**, limite de 400 px conservée. Le sous-titre redondant est retiré lorsque le contexte présente déjà l'objectif ; aucune condition, saisie ou déclaration n'est supprimée. |
| Reprise formulaire, QR longs et deux gabarits | `2026-11-21T13-26-27-613Z-jCuTme` : **16/16**. CN08/11 réussit à 320/390/1280 px, avec limite formulaire 640 px et champs 16 px ; décalages respectifs **373,67 / 330,28 / 219,89 px**. Identifiant QR long intact, texte doublé de 14 à 28 px, absence de débordement et retour clavier à 320/390 px. Consultation et impression du QR Marketplace vérifiées pour le style partagé. Deux gabarits, marges exactes et texte agrandi réussis. |
| Recette finale | `2026-11-21T13-28-03-723Z-QRnOdo` : **19/19**. Deux gabarits à 320/390/768/1280 px et texte 200 %, aperçu partagé de trois lots puis développement volontaire à 320/390/1280 px, quantité zéro conservée et quantité inconnue masquée. Inscriptions, déclarations, refus et reprise sans nouvelle demande réussis après le retrait du sous-titre redondant. |
| Contrats sensibles | `npm run test:security` : **318/318**, aucun échec, annulation ou skip. |
| Analyse statique | `npx eslint . --ignore-pattern 'output/**' --ignore-pattern 'tmp/**'` : code de sortie 0 ; seuls les dossiers locaux de sorties/travail sont exclus. `git diff --check` : code de sortie 0. |

Les commandes documentaires `py -X utf8 scripts/check_guidance.py` et
`py -X utf8 scripts/sync_documentation.py --check-sources` vérifient les guides,
liens et sources exportées. **121 guides, 1 837 liens locaux, zéro erreur ni avertissement et 155 sources
exportées vérifiées**, codes de sortie 0. Les deux échecs intermédiaires
ci-dessus ont leur reprise ciblée réussie ; aucune assertion de droit, de
concurrence, d'identité, de taille tactile ou de limite de 400 px n'a été retirée.

La galerie reproductible est dans `localeo-marketplace/tmp/mobile-layout-20261121/`
(`index.html`, `sources.json`, `make_gallery.py`), hors versionnement :
**19 paires** à 320/390/768/1280 px. Chaque paire
conserve ses chemins, dimensions et empreintes ; une capture ne transforme pas
un passage en échec en succès. Les données sont fictives. Les tests Chromium ne
constituent pas une recette sur appareils physiques, clavier virtuel ou lecteur
d'écran humain. Aucun envoi d'e-mail, migration ni déploiement
n'est réalisé dans ce correctif. Les statuts de roadmap restent inchangés.

<a id="iconographie-premium-21-novembre-2026"></a>

## Iconographie premium — 21 novembre 2026

Référence : **E73-EVO-LIVE-ICONOGRAPHIE-PREMIUM**,
[critères IP-01 à IP-06](localeo-live-entree-unique.md#e73-evo-live-iconographie-premium).
Bases avant modification : Marketplace `27c8f84`, projet `df5cafa`, arbres propres.
Deux dépôts modifiés : Marketplace et projet. Aucun commit, push ou déploiement.

### Réalisation et traçabilité

| Critères | Réalisation et preuves |
| --- | --- |
| IP-01/02 | `LiveObjectGlyph`, `LiveActivityIcon` et CSS communs : dix objets vectoriels, deux détails optiques, compatibilité des appels existants. Consommateurs du carnet, catalogue, lots, récupération et participation ; coupon séparé dans `liveRewards.mjs`. Les utilitaires/messages utilisent la famille commune sans nouvelle action. |
| IP-03 | `LiveJourneyStamps` : contours vides non validés, double cerclage et symbole uniquement sur preuve validée ; projection `journeyStampProjection` inchangée. Les tampons ronds et dentelés sont représentés dans la planche. Onze tests Node de projection, carnet et accès passent ; aucune qualification, remise ni progression recalculée. |
| IP-04 | Recette Chromium à 320/390/1280 px, texte 200 %, focus, noms accessibles, cibles 44 px et contraste des contours. Réduction des mouvements activée ; aucun nouveau mouvement ajouté. |
| IP-05 | Planche et galerie générées par `scripts/render-live-iconography.cjs` dans le dépôt applicatif. Sorties ignorées : `output/live-iconography-premium/`. Les captures avant/après correspondent aux mêmes scénarios simulés. |
| IP-06 | Suites `live-iconography-discovery`, `live-iconography-lots`, `live-maquettes-habitant` et nouvelle suite `live-iconography-premium` : refus, attente, erreur, états inconnus, retours et présentation volontaire du bon conservés. Les trois attendus ticket→coupon des bons changent suivant IP-01 ; les assertions de droits et d’états restent intactes. |

### Campagnes locales

Lanceur canonique, port 8186, un worker, build production isolé, aucune API réelle.
Les `run.json`, résultats JSON et captures sont conservés dans
`localeo-marketplace/test-results/visual-runs/`.

- Référence avant : `2026-11-21T13-46-29-834Z-2Ebp3x`, **37/37 réussis**.
- Première recette : `2026-11-21T13-51-39-896Z-Uc1hDW`, **41/41 réussis**.
  L’inspection des captures a ensuite précisé deux représentations : retirer
  les symboles des tampons dentelés non validés, comme pour les ronds ; utiliser
  le repère de participation pour « Mon inscription », qui concerne plusieurs moteurs.
- Recette finale : `2026-11-21T13-55-02-879Z-LzhLsZ`, **41/41 réussis**,
  zéro échec, skip ou interruption (code 0). Build production isolé réussi.
  La galerie comporte **25 paires avant/après**, complétées par la planche
  et les captures des trois familles dans Découvrir à 320/390/1280 px.

`node --test tests/security/live-journey-stamps.test.cjs tests/security/live-audit-carnet.test.cjs`
réussit : **11 tests**, zéro échec, annulation ou skip (code 0).
Le lint global initial échoue avec `EPERM` sur des répertoires de sorties locaux
`output/bum-politique/pytest-approval-1` puis `tmp/address-architecture`.
La commande `npm run lint -- --ignore-pattern 'output/**' --ignore-pattern 'tmp/**'`
contrôle les sources en excluant ces sorties, sans changer les règles ESLint.
Elle réussit avec le code 0 ; `git diff --check` réussit dans les deux dépôts.
Les contrôles documentaires `py -X utf8 scripts/check_guidance.py` et
`py -X utf8 scripts/sync_documentation.py --check-sources` réussissent avec
le code 0 : **121 guides, 1 838 liens, zéro erreur ni avertissement et
155 documents exportés vérifiés**.

### Revue et limites

Inspection directe des captures par l’agent principal : planche aux tailles
22/24/36/44 px, tampons 42/64 px, Découvrir à 390/1280 px, carnet à 390 px,
confirmation à 320 px et lots à 320 px. Les paires d’objets restent distinctes,
les actions nommées et les validations séparées des emplacements à compléter.
Une revue indépendante sur extrait transmis a ciblé les formes proches,
le fallback vignette et l’héritage des couleurs ; le sous-agent n’avait pas
d’accès fichiers/captures. Elle ne constitue donc pas une revue indépendante
du rendu. Aucun essai habitant, appareil physique ou lecteur d’écran humain.

API, domaine, données, permissions, migrations, configuration et générateur
sans impact : les SVG et leur présentation sont seuls modifiés. Aucun envoi
ni appel d’écriture externe. Les règles de progression, retrait, fraîcheur,
liens personnels, formulaire et navigation restent celles des parcours existants.
Les statuts de roadmap et réserves historiques sont conservés.

### Révision artistique 02 — planche et dessins affinés

Nouvelle demande utilisateur du 21 novembre : rendre la planche encore plus
premium. Les dix dessins sont retravaillés : couvertures encre, épaisseur des
feuillets, pli des rubans, gravures et relief par plans vectoriels. Les silhouettes
et noms des objets restent stables. Les tracés illustratifs utilisent 48 unités
ramenées au viewport de 24 ; les détails compacts restent simplifiés.

La planche présente désormais chaque objet en grand, puis à 22/24/36/44 px,
avec les polices locales DM Sans/Oswald et une section distincte pour les
empreintes. `planche-v1.html` et `planche-v1.png` conservent la première version
locale ; `planche.html` et `planche.png` présentent la révision courante.
Le contraste des tampons reste gouverné par les états existants, avec héritage
de leur palette pour les nouveaux plans clairs/ombrés. Aucun nouvel état, appel
API, changement de libellé métier ou de taille de commande.

Inspection directe de la planche à 1320 et 320 px et du catalogue à 390 px :
aucun débordement mobile, familles reconnaissables à petite taille, relief
visible dans les vues agrandies. Le lint des sources hors sorties `output/`
et `tmp/` réussit (code 0), ainsi que les contrôles documentaires (121 guides,
1 838 liens, zéro erreur/avertissement, 155 sources). Cette appréciation du rendu
ne remplace pas un essai habitant ; la validation reste locale, sans déploiement.

La campagne `2026-11-21T14-05-47-876Z-RY8YOC` réussit : **41/41 tests visuels**,
zéro échec ou skip, code 0. Même lanceur isolé et mêmes quatre suites que la
recette précédente, avec les assertions de planche adaptées aux dix dessins
agrandis supplémentaires. La galerie courante est régénérée en **25 paires**
entre la référence initiale `13-46-29-834Z-2Ebp3x` et cette révision 02.
Les sorties de chaque campagne antérieure restent dans leur dossier propre.

### Proposition B — Papier doux, 21 novembre 2026

Une seconde direction est proposée à la demande utilisateur : géométries plus
arrondies, crème et abricot, encre adoucie, détails simplifiés. Les dix objets
sont redessinés dans un générateur de proposition Marketplace distinct,
`scripts/render-live-iconography-soft.cjs`. Il produit la planche dans
`output/live-iconography-premium/variante-douce/`, avec tailles 22/24/36/44 px,
comparaisons A/B et référence complète A autonome. Cette proposition ne remplace
pas les composants applicatifs et n'emporte aucune décision d'adoption.

Preuves locales : rendu inspecté en grand et à 320 px ; aucun débordement à
320, 390 et 1280 px, ni à 320 px avec les tailles de texte doublées ; lien de
comparaison avec focus visible et hauteur minimale de 44 px ; lint ciblé du
générateur réussi. Le tampon représenté reste vide et sans signe de validation.
Ces contrôles portent sur la planche, pas sur l'intégration de B aux parcours.
Les tests applicatifs de la révision 02 restent les dernières preuves de l'UI
intégrée ; aucune nouvelle campagne applicative n'est revendiquée pour B.
La reconnaissance par les habitants et le choix artistique restent à évaluer.
API, règles métier, données, migrations, configuration et générateur de
démonstration sans impact : cette étape ne produit qu'une proposition visuelle.

### Papier doux retenu — finition 02, 21 novembre 2026

L'utilisateur préfère explicitement Papier doux et demande davantage de détails.
La planche est affinée sur les dix objets : coutures des livrets, chants du papier,
nervures de la vignette, topographie de la carte, plis du ruban, graduations et
gravures. Ces finitions tonales sont réservées aux versions illustratives ; les
dessins compacts restent identiques. Le tampon demeure vide, sans preuve ajoutée.
Le choix artistique est acté ; cette itération porte sur la planche et ne modifie
pas encore les composants de l'application.

Le générateur `scripts/render-live-iconography-soft.cjs` produit la planche
actualisée et trois comparaisons premier dessin / finition affinée. Les fichiers
locaux `planche-v1.html` et `planche-v1.png` conservent la proposition précédente ;
`details.png` montre les finitions en grand. Inspection visuelle du PNG complet
et de la section détails réalisée. Contrôles de débordement réussis à 320, 390,
1280 px et à 320 px avec texte doublé ; absence de finitions dans les SVG compacts
vérifiée. La reconnaissance par des habitants reste non testée. Aucun changement
d'API, données, règle métier, migration ou générateur de démonstration.

### Papier doux — famille complémentaire, 21 novembre 2026

Inventaire en lecture des usages Live, complété par une revue indépendante des
consommateurs et des symboles inline. La proposition ajoute 43 dessins (42
usages et une clé en réserve), répartis en lieux/personnes, messages/accès,
états et commandes. Les dix objets précédents restent la référence artistique.
Les symboles QR illustratifs ne remplacent pas les codes exploitables ; les
indicateurs de progression restent gouvernés par leurs données.

Sorties locales Marketplace dans `output/live-iconography-premium/variante-douce/` :
`autres-icones.html`, PNG complet et quatre PNG par famille, inventaire JSON avec
source d'usage et 86 SVG autonomes (compact/illustratif). Une section montre les
présentations normale, active, désactivée, confirmée, erreur, inconnue et vide.
Inspection visuelle des quatre familles réalisée. Aucun débordement à 320, 390
et 1280 px, ni à 320 px avec texte doublé. Lint ciblé des deux nouveaux scripts
réussi. Les tests des parcours applicatifs ne sont pas relancés : aucune source
de production n'est modifiée dans cette étape. L'intégration de Papier doux et
la reconnaissance par des habitants ne sont pas présentées comme acquises.
Sans impact API, métier, données, migrations, ops ou génération de démonstration :
seuls les outils de proposition graphique et leur suivi documentaire évoluent.

Les captures finales sont dans `captures-complementaires/` et le compte rendu
dans `controle-complementaire.json` : 43 entrées, 86 SVG, zéro finition fine en
compact, focus visible et liens de navigation de 44 px minimum. Une tentative
d'écrasement du PNG initial a échoué en écriture locale (`UNKNOWN`) ; le rendu
et tous les contrôles ont ensuite réussi dans ce dossier distinct (code 0).
Contrôles documentaires réussis : 121 guides, 1 838 liens, aucune erreur ni
avertissement ; 155 sources exportées vérifiées.

### Intégration Papier doux dans Live et Marketplace — 21 novembre 2026

Demande d'intégration autorisée après choix de la planche. Les 53 SVG passent
dans `PaperSoftGlyph`, commun au Live et aux repères pertinents du Marketplace.
Les sorties de recette de cette étape sont dans
`output/live-iconography-premium/integration-papier-doux/`. Les générateurs
de planches lisent désormais les composants réels ; les variantes de proposition
précédentes restent des preuves historiques, sans copie active des géométries.

Conformité visuelle : les planches sont produites depuis les composants intégrés.
Inspection des objets aux tailles 22/24/36/44 px, de Découvrir à 320 px, du carnet
et de la visite confirmée à 390 px. Une revue indépendante a également inspecté
la fiche publique, les lots à 320 px (dont les états vide, inconnu, expiré,
annulé et refusé), la récupération à 390 px et les pages Marketplace de
recherche et d'accueil. Aucun écart visuel actionnable observé sur ces captures.
Les paires tombola/bon, passeport/carnet et cadeau/coffret restent distinctes.
`comparatif.html` contient 33 paires avant/après des mêmes scénarios simulés,
avec la campagne précédente `2026-11-21T14-05-47-876Z-RY8YOC` comme référence.

Tests réussis : lint global hors sorties générées `output/` et `tmp/` (code 0),
11 tests Node accès/carnet/projection des tampons, aucun skip. La campagne isolée
`2026-11-21T14-31-50-793Z-9yU4AJ` termine à **103 réussis / 131**, zéro skip.
Les quatre suites iconographie/découverte/lots/maquettes passent leurs **41
scénarios** ; les **44 scénarios** de fiche publique et les **12 scénarios**
Marketplace de découverte passent également. Les preuves couvrent notamment
320/390/1280 px, texte à 200 %, contraste des contours, navigation nommée,
focus, cibles de navigation de 44 px, progression inconnue et refus de lecture.

Échecs et limites séparés : quatre attentes historiques de ville visaient encore
`/animations` ; elles sont corrigées vers la destination publique canonique
`/live/decouvrir`. Une assertion ajoutée à la fiche coffret attendait à tort un
coupon absent de sa fixture ; elle est remplacée par la vérification du calendrier
effectivement présent. Une autre exécution coffret a échoué sur délai de lecture.
Les 22 autres échecs appartiennent à `live-detail-installation`,
`live-habitant-audit-fixes` et `live-home-accesses`. La lecture du HEAD confirme
notamment que leurs attentes d'entrée sur Mon carnet, d'ancienne action primaire
et d'ancienne fiche personnelle précèdent cette refonte ; ces tests restent
signalés en échec et ne sont ni ignorés ni affaiblis.
La navigation « Mes communes » et l'ancien descriptif des lots sont également
absents du HEAD. Le réessai après première lecture refusée attend à tort une
actualisation au lieu du chargement initial. En revanche, l'échec du scénario
de liaison de 51 anciens accès (attente de 49 succès au premier lot) reste
**non diagnostiqué** : son calcul existe toujours dans le hook inchangé ; il
n'est pas présenté comme une attente obsolète ni comme une preuve de conformité.

Reprise ciblée terminée : `2026-11-21T14-48-38-052Z-uDa4KV`, port 8186,
**27/27 scénarios réussis**, zéro skip, code 0 : ville/commerçant, coffret,
iconographie, menu d'installation et navigation actuelle du carnet. Les six
échecs Marketplace de la première campagne ne se reproduisent plus après les
corrections d'attentes décrites ci-dessus, sans augmentation de délai. L'aide
d'installation conserve le focus, Escape, les commandes de fermeture de 44 px
et le comportement iOS/Android/bureau. La fiche coffret à 390 px a été inspectée.
Lint final réussi (code 0). Aucun serveur ou build exécuté en parallèle.
Contrôles documentaires finaux : 121 guides, 1 838 liens, aucune erreur ni
avertissement ; 155 sources exportées vérifiées.

La reconnaissance par de vrais habitants et une recette avec lecteur d'écran
ne sont pas acquises. Aucun changement d'API, règle métier, accès, données,
migration, configuration ou générateur de démonstration : les dessins, leurs
consommateurs visuels et les assertions de présentation évoluent seuls.
Les deux dépôts modifiés sont `localeo-marketplace` et `localeo-projet`.
Aucun commit, push ou déploiement ; la clôture historique d'E73 reste intacte.

<a id="vignettes-carnet-cadeau-et-agenda"></a>

## Vignettes carnet, cadeau et agenda — 21 novembre 2026

**E73-EVO-LIVE-VIGNETTES**, [critères VP-01 à VP-05](localeo-live-entree-unique.md#e73-evo-live-vignettes).
Implémentation locale dans Marketplace : reliure CSS des participations,
bandeau cadeau réservé aux lots, feuillet jour/mois et période complète avec
années dans Découvrir. Les symboles Papier doux sont réutilisés. Les actions
principales des vignettes concernées utilisent le vert Live avec texte blanc,
conformément au plan ; le HEAD de référence les affichait en orange Marketplace.
L'assertion de couleur IA-06 évolue donc explicitement d'orange/encre à vert/blanc,
sans supprimer les contrôles de hiérarchie, taille, outils, focus et état.

### Référence avant changement

Marketplace `7f39e73`, arbres initialement propres. Le premier lancement sur
8174 échoue avant scénario (`EACCES`, dossier `2026-11-21T15-15-06-939Z-N3669B`).
Reprise canonique sur 18174 : `2026-11-21T15-15-19-835Z-kxWE5q`, **34/34 réussis**,
code 0, suites `live-iconography-premium`, `live-iconography-lots` et
`live-unified-carnet`.

Pour comparer exactement les nouvelles scènes aux trois largeurs et avec texte
doublé, une archive du même HEAD a été extraite puis exécutée avec le lanceur
canonique et le nouveau scénario de captures. **3/3 réussis**, code 0, port
18176, `2026-11-21T15-19-44-971Z-BFNj0X`. Les artefacts ont été déplacés après
arrêt sous `localeo-marketplace/test-results/paper-objects-reference/` ; les
chemins absolus historiques du rapport désignent le dossier d'extraction initial.
Les 18 captures restent dans `test-results/visual-runs/<run>/captures/` de cette
archive, à comparer aux captures finales, sans environnement distant.

### Réalisation et contrôles

Première scène nouvelle : `2026-11-21T15-16-46-438Z-rnNZhU`, **3 échecs de
fixture** : le champ local `etat` était éliminé par l'assainissement existant des
participations. Correction de la fixture en `statut: TERMINEE`, sans modifier
le stockage ou la règle de classement. Reprise `2026-11-21T15-18-26-063Z-hshOeJ` :
**3/3 réussis**, code 0, et 18 captures à 320/390/1280 px, texte normal/doublé.
Cette première reprise précède la finition du bandeau et des actions vertes.

ESLint standard échoue à parcourir un ancien dossier de sortie protégé
(`output/bum-politique/pytest-approval-1`), puis `tmp/address-architecture`.
`npx eslint . --ignore-pattern output/ --ignore-pattern tmp/` réussit, code 0 :
sources, tests et outils restent analysés, sans changement de configuration.

Les campagnes intermédiaires sont conservées :

- `2026-11-21T15-21-18-148Z-h5XeQ0` : 70 réussites et 20 échecs, code 1.
  Deux assertions attendaient encore les anciennes couleurs ; neuf scénarios
  de lots visaient un lien ambigu ; trois nouveaux tests vérifiaient le focus
  sans avoir activé la modalité clavier. La première composition agenda
  repoussait l'action à 390/1280 px ; elle a été compactée sans changer les
  assertions de visibilité. Quatre scénarios carnet expirent ensuite au chargement.
- `2026-11-21T15-24-18-905Z-wVdfoQ` : 16 réussites et trois échecs de focus
  dans la nouvelle fixture. Le scénario effectue désormais Tab avant de
  vérifier `:focus-visible` ; aucun style de focus n'a été supprimé.
- `2026-11-21T15-26-50-095Z-tMJDaR` : cinq réussites, sept échecs, dont six
  comptages de lectures lots et un carnet expirant au chargement.
- `2026-11-21T15-30-08-834Z-a3NdCZ` : huit réussites, quatre échecs ; les trois
  carnets expirent au chargement et l'action à 390 px dépasse encore de 1,9 px
  la zone disponible. Dernier ajustement des espacements de 4 px, cible tactile
  et textes conservés. Ces campagnes se chevauchaient sur le poste ; la reprise
  finale est exécutée seule, sans augmenter les délais des assertions.

La dette des sélecteurs lots est reproduite sur le HEAD archivé :
`2026-11-21T15-25-27-263Z-wVxEIr`, code 1. La correction vise exactement
« Voir mon lot » ou « Voir les consignes de retrait », selon l'état de la fixture,
en conservant les assertions sur le focus, les lectures et les retours.
Une nouvelle exécution de cette suite corrigée sur le HEAD archivé
(`2026-11-21T15-27-43-900Z-B1X0L2`) reproduit six comptages à trois lectures
au lieu des deux attendues. Les assertions de nombre ne sont pas augmentées.
Cette campagne d'archive connaît aussi des expirations pendant les exécutions
simultanées ; elle ne prouve pas à elle seule la cause de ces délais.

### Captures et revue visuelle

La campagne finale `2026-11-21T15-33-00-112Z-N00daR`, port 18175, est exécutée
seule avec les dix suites ci-dessous. Les nouveaux scénarios réussissent aux
trois largeurs : jour/mois Paris vérifié depuis un navigateur Los Angeles,
dates civiles, date invalide ou absente, changement d'année, trois jeux,
trois natures de gains, historique et texte doublé. Les assertions vérifient
aussi les cibles ≥44 px, le focus clavier, l'absence de débordement et la
séparation géométrique ruban/en-tête et feuillet/période à texte doublé.

Le générateur existant `scripts/render-live-iconography.cjs` a produit
**18 paires avant/après** dans `test-results/paper-objects-review/comparatif.html`.
Inspection visuelle distincte des assertions : six planches avant puis six
planches après, chacune montrant le début et la fin des trois rubriques, aux
largeurs 320/390/1280 et en texte normal/doublé. Reliure et marge restent
distinctes des états, le bandeau n'empiète pas sur titre ou badge, le feuillet
reste lisible à côté des années complètes, les objets coffret/coupon/cadeau
restent différenciés. Aucun nouveau chevauchement observé dans les vignettes.
Les éléments fixes de navigation apparaissent dans les captures pleine page ;
les assertions de viewport/focus complètent cette inspection statique.

Une revue indépendante des extraits de code fournis ne relève aucun blocage ;
sa limite est explicite : pas de lecture locale ou de tests par le relecteur.
Son point de vigilance (feuillet et période à 320 px/texte doublé) est couvert
par les captures inspectées et les assertions de géométrie. Aucune préférence
habitant ni recette réelle avec lecteur d'écran n'est revendiquée.

### Résultat final et limites

**84 réussites, six échecs, zéro skip et zéro résultat flaky**, code 1,
durée 7,2 minutes. Le rapport global reste **failed**, sans assimilation à
une campagne verte. Les six échecs sont les comptages de lectures déjà
reproduits sur le HEAD archivé : retour d'historique (320/390), retour du 26e
lot (320/390), retour interrompu en 403/503. Les focus, positions et états
vérifiés avant ces comptages réussissent. Les assertions de nombre restent
intactes ; le diagnostic/correctif de cette dette d'accès est hors retouche visuelle.
Les expirations de chargement constatées pendant les campagnes simultanées
ne se reproduisent pas dans cette reprise isolée ; leurs rapports restent conservés.

| Critères | Suites exécutées (`tests/visual/*.spec.cjs`) | Résultat final |
| --- | --- | --- |
| VP-01 à VP-04 | `live-paper-objects`, `live-iconography-premium` | 7/7 ; 18 captures comparables, clavier, géométrie et dates Paris |
| VP-01, VP-02, VP-05 | `live-unified-carnet`, `live-carnet-refresh`, `live-iconography-lots`, `live-lots-mobile` | 40/40 ; participations, gains, états refusés/inconnus, fraîcheur, mises à jour et droits conservés |
| VP-03 à VP-05 | `live-discovery-continuity`, `live-iconography-discovery`, `live-participation-discovery` | 34/34 ; recherche, filtres, pagination, retours, première action visible et symboles conservés |
| VP-05 | `live-lots-continuity` | 3/9 ; six comptages préexistants en échec, autres assertions conservées |

VP-01 à VP-04 sont vérifiés localement dans le périmètre décrit. VP-05 conserve
la réserve explicite des six comptages ; aucune clôture complète ni conformité
globale du reste d'E73 n'est déduite de ce travail. Les fichiers de scénario
reprennent les assertions de nombre existantes, sans skip ni délai augmenté.

Lint final réussi hors anciens dossiers de sorties protégés, code 0. Le Python
du PATH est un alias Microsoft Store indisponible ; les contrôles sont exécutés
avec `C:/Program Files/PostgreSQL/18/pgAdmin 4/python/python.exe` : 121 guides,
1 840 liens, aucune erreur ni avertissement ; contrôle ciblé des six Markdown
modifiés : 462 liens, aucune erreur ni avertissement ; 155 sources exportées
vérifiées. Les liens ne prouvent pas les comportements navigateur.

Le comparatif non versionné reste disponible dans le dépôt Marketplace :
`test-results/paper-objects-review/comparatif.html` ; les PNG complets et les
planches de revue y restent consultables. Les données affichées sont des fixtures.
Les tests utilisent des API simulées et des accès synthétiques. Aucune API,
règle métier, donnée, migration, configuration d'exploitation, permission ou
générateur de démonstration modifié. Aucun appel, tri ou lot supplémentaire
ne justifie une nouvelle campagne de capacité. Backend, Pro et Animation
restent hors modification. Aucun commit, push ou déploiement ; essai habitant,
lecteur d'écran et appareil physique non réalisés.

### Finition Minimal contemporain — 21 novembre 2026

Plan complémentaire validé après la première livraison (`39ebd41` Marketplace,
`866be0b` Projet) : supprimer la largeur réservée à la reliure et affiner les
deux objets. Les preuves ci-dessus restent historiques ; cette finition
actualise VP-01/VP-02, avec les mêmes invariants et limites fonctionnelles.

Référence avant modification : `2026-11-21T15-55-44-783Z-sy9Qm5`, port 18175,
**3/3 réussis**, code 0, 18 captures des trois rubriques à 320/390/1280 px,
texte normal et doublé. Arbres initialement propres.

Réalisation : les participations reprennent les marges ordinaires de 16/12 px
et un double filet inférieur intérieur ; le lot conserve son pictogramme sur
fond transparent, avec filet abricot supérieur de 2 px et sans rangée de ruban.
Les filets sont atténués dans l'historique. Aucun élément de Découvrir modifié.
Les assertions propres aux anciens décors sont remplacées par la mesure des
marges normales et des 22 px récupérés, de la largeur de l'identité à texte
normal/doublé et de l'absence de rangée décorative. Les assertions fonctionnelles
et les comptages de lecture ne sont pas affaiblis.

Campagne ciblée `2026-11-21T15-57-30-973Z-ra97g8`, port 18175 : **39/39 réussis**,
zéro échec, skip ou flaky, code 0, durée 3,5 minutes. Suites `live-paper-objects`
(3), `live-unified-carnet` (17), `live-lots-mobile` (6) et
`live-iconography-lots` (13). Les marges des quatre participations, dont
l'historique, correspondent aux cartes ordinaires et les 22 px sont récupérés,
en texte normal/doublé. La largeur de l'identité utilise toute la zone de contenu.
Les accès, états, tampons acquis, actions, erreurs et actualisations restent testés.
Les campagnes de cette finition sont exécutées successivement, une seule à la fois.

Inspection visuelle distincte : six planches comparatives montrent le début et
la fin des deux rubriques à 320/390/1280 px et en texte normal/doublé. Les titres
retrouvent l'espace de la reliure, les filets restent à l'intérieur des cartes
et aucun nouveau chevauchement n'est observé. Les pictogrammes de lots restent
distincts sur fond transparent et l'historique conserve des textes et actions
pleinement lisibles. Les éléments fixes des captures pleine page conservent
leur comportement ; aucune recette physique ou avec lecteur d'écran revendiquée.
Galerie non versionnée : `localeo-marketplace/test-results/minimal-cards-review/comparatif.html`,
18 paires générées par l'outil applicatif existant, dont les 12 paires carnet/lots
inspectées et six paires Découvrir conservées par le scénario partagé.

Lint réussi hors anciens dossiers protégés `output/` et `tmp/`, code 0 ; aucune
configuration modifiée. Contrôles documentaires : 121 guides, 1 840 liens, puis
six Markdown modifiés et 462 liens, sans erreur ni avertissement ; 155 sources
exportées vérifiées. Le build isolé du lanceur correspond aux sources courantes.
Les six comptages de lectures historiquement en échec ne sont pas rejoués par
cette retouche de bordures : aucune lecture ni logique de restauration modifiée.
API, données, migrations, permissions, configuration et générateur de
démonstration sans impact ; aucun contrat ou champ consommé supplémentaire.
Les deux dépôts modifiés restent Marketplace et Projet. Aucun commit, push,
déploiement ou essai habitant réel pour cette finition.

## Correctif du 22 novembre 2026 — logistique des lots et remises

Demande : faciliter l’organisation des retraits depuis Localeo Animation,
tout en gardant une visibilité sur les bons et les coffrets utilisés.
[Cible et critères GL-01/03/04/15](gestion-lots-remises.md#correctif-du-22-novembre-2026--prioriser-la-logistique-des-retraits).
Bases propres : Animation `9ba1e8c`, Projet `90b63fd` ; preuves sur ces bases
avec les changements du correctif, avant les commits séparés demandés.
Code et guide embarqué committés et poussés dans Animation : `464711e`.

Le tableau précédent répétait distribution et consommation pour toutes les
natures, ne montrait pas les quantités du coffret et repliait le retrait sur
mobile. Il compare maintenant cinq colonnes : bénéficiaire/lot/animation,
état et consommation, retrait/échéance/rappel, sélection et actions. Remise et
distribution sont mises en évidence. Les actions autorisées, confirmations,
versions, reçus, idempotence, pagination et restaurations restent les mêmes.

La synthèse sépare retraits/distribution et utilisation des bons/coffrets.
Elle conserve le contexte animation, recherche, lieu et échéance, en omettant
les filtres de tâche nature, état et possibilité de rappel. Ouvrir une file
ne masque donc pas les autres natures. La portée est expliquée à l’écran ;
aucun compteur n’est recomposé depuis la page. Les raccourcis retirent les
critères contradictoires et gardent les filtres avancés dans leur position.
« Tous les lots » conserve le contexte. Les prestations encore utilisables
proviennent directement du serveur, sans soustraction des consommations.

La revue indépendante du diff n’a relevé aucun écart bloquant sur portée,
confidentialité, données inconnues, droits et reprise. L’inspection visuelle a
conduit à élargir la colonne Actions à 1024 px pour éviter des mots coupés.
Le cadrage du guide a aussi été réduit aux deux premières lignes pour garder
les libellés lisibles dans le PDF ; aucune capture n’est redessinée.

| Contrôle exécuté dans Animation | Résultat |
| --- | --- |
| `pnpm typecheck`, `pnpm lint` | Réussis après les dernières modifications de l’interface. |
| `pnpm test` | **400 tests réussis**, sans échec ni skip. Les trois nouveaux tests couvrent contexte de synthèse, critères contradictoires, consommation partielle et quantités inconnues. Les contrats, CSRF et reçus existants restent couverts. |
| `node scripts/build-check.mjs` | Builds synthétiques isolés réussis, dernier `tmp/quality-build-ZhDZiQ`, contenant le PDF final. Avertissement de taille de chunk conservé. Aucune configuration opérateur utilisée. |
| `ANIMATION_TEST_DIST=tmp/quality-build-fVJv7l node tests/browser/lots-remises.mjs` | **116 scénarios réussis** : 29 scénarios à 320/390/1280 px et texte 200 % à 1280 px. Remise, attestation, retrait exceptionnel, distribution incertaine, conflit/refus, rappels individuels/groupés et reçus, sélection, curseurs, contexte et erreurs locales. |
| Après finitions : `ANIMATION_TEST_DIST=tmp/quality-build-ZhDZiQ node tests/browser/lots-remises.mjs logistics compact-filters navigation` | **12 scénarios réussis**, quatre rendus : retrait mobile déplié, quantités du coffret, inconnus, synthèse conservée pendant le choix d’état, retour Tous les lots, filtres avancés repliés, clavier/focus, actions lisibles et absence de débordement du contenu principal. |
| `tests/browser/animation-guide.mjs --only=lots-remises --captures-only` sur le build `oOShOO` | **2 captures** à 1024/390 px, aucune requête inconnue, erreur navigateur ou écriture. Fixtures de session indépendantes de l’horloge ; données fictives, aucun QR exploitable. |
| `py -3.14 scripts/generate-animation-guide.py --preview-dir tmp/lots-guide/pdf-pages`, `guide:sync`, `guide:check` | **13 pages** rendues et relues, page 11 inspectée en détail ; source, captures et copie PDF embarquée actualisées. |
| `ANIMATION_TEST_DIST=tmp/quality-build-ZhDZiQ node tests/browser/animation-guide.mjs --access-only` | Accès au guide vérifié à 390/1024 px : clavier et nouvel onglet, HTTP 200, octets égaux au PDF canonique, PDF absent en 404 ; lien toujours accessible quand l’assistance répond HTTP 503. |
| `py -3.14 scripts/check_guidance.py --changed --all-markdown`, `py -3.14 scripts/sync_documentation.py --check-sources` | Liens sans erreur ni avertissement ; **155 sources vérifiées**. `git diff --check` réussi dans les dépôts modifiés. |

Rapports non versionnés : `tmp/gl-lots-ui-captures-yrksoj/report.json`,
`tmp/gl-lots-ui-captures-0xUqE1/report.json`, `tmp/guide-lots-diagnostic/`,
`tmp/guide-lots-access-final/` et `tmp/lots-guide/pdf-pages/` dans Animation.
Le premier essai du banc guide avait révélé une expiration de session synthétique
liée à l’horloge : la fixture expire désormais en 2099, sans modification de
l’authentification réelle. Le sélecteur du filtre de tâche a été précisé dans
la recette pour distinguer son option masquée de son libellé visible.

Applications modifiées : **Animation et Projet**. Aucun changement de contrat
API, règle de remise/consommation, migration ou configuration. Les données et
commandes du générateur de démonstration restent inchangées ; seules les fixtures
de recette UI évoluent. Guide Commerçant sans impact : ses écrans et procédures
ne changent pas. **GL-16 reste partiel** : aucune qualification de capacité de
la synthèse à forte volumétrie n’est revendiquée. Les preuves sont locales et
synthétiques ; aucune opération réelle de retrait, aucun appareil physique ni
déploiement ne sont attestés. Commits et push séparés selon la demande.

### Correctif du 22 novembre 2026 — Confirmation immédiate de remise

Cause locale reproduite : une heure navigateur future fait refuser le suivi
externe par `SUIVI_INVALIDE`, même avec la version actuelle ; l'ancien affichage
transformait ce refus 409 en conflit de version. L'identification du lot et de
l'environnement du signalement reste attendue : cette reproduction ne prouve
pas la cause du cas distant ni une remise réelle.

Le backend accepte désormais `occurred_at` omis ou nul pour son heure serveur.
L'empreinte reste calculée avant substitution et le reçu est relu avant toute
nouvelle écriture. Animation omet la date pour une remise immédiate et distingue
les motifs de refus. Les contrats canoniques E41/Live et les copies Animation/Pro
sont régénérés ; la copie Animation est reprise depuis la source canonique,
y compris les écarts antérieurs de synchronisation. Marketplace ne consomme
pas cette commande protégée et ne possède pas cette copie OpenAPI générale.

Preuves locales :

- Avant correction : quatre échecs attendus sur omission/null côté backend ;
  échec du test d'affichage du refus métier et du navigateur à horloge avancée.
- Backend : **27 tests réussis**, couvrant schéma, orchestration et domaine,
  dont heure serveur, dates explicites, futur refusé, version obsolète et rejeu
  cinq minutes plus tard sans nouvelle écriture. **764 contrôles d'architecture
  et couverture métier réussis**. Aucun changement des règles du domaine.
- Animation : types, lint et **403 tests Node réussis** ; build isolé réussi.
  **44 scénarios Chromium réussis**, à 320/390/1280 px et texte 200 % : remise
  nominale/horloge avancée, conflit/relecture, refus d'accès, lecture seule,
  retrait forcé, attestation, clôture, distribution incertaine/absente et rappel.
- Pro : **33 tests de contrats réussis** sur la copie régénérée.
- Revue indépendante des sources : aucun écart bloquant ; droits, version,
  reçu et empreinte conservés. Les nouveaux tests d'orchestration isolent
  l'autorisation ; le scénario navigateur de refus couvre son comportement UI.

Impacts : Backend, Animation, Pro (copie de contrat seulement) et Projet.
Guides utilisateur examinés, sans changement de procédure ou capture décrite.
Aucune migration, donnée réparée, opération réelle de remise ou recette
PostgreSQL de concurrence n'est exécutée. La livraison doit respecter l'ordre
backend puis Animation ; les preuves synthétiques ne prouvent pas un parcours
sur l'appareil utilisateur ni une livraison en production.

### Correctif du 22 novembre 2026 — Cohérence des détails Live et accès au passage

Les résumés du suivi répétaient la mission et les actions personnelles utilisaient
plusieurs styles. Live réutilise désormais un bouton vert commun et conserve une
seule mission principale, avec les rappels ciblés de passage et les explications
d’état. Les résumés des lots à gagner et des échanges partagent leur présentation,
icône et repère replier/déplier. Les badges d’échange occupent une ligne adaptée
sur petit écran ; les brouillons et acquittements restent indépendants du repli.

Animation et Découvrir convergeaient déjà vers la même fiche commerçant Live.
Les horaires publiés y disposent maintenant d’une section directement lisible.
Les parcours ajoutent l’itinéraire des seuls lieux physiques connus et autorisés,
avec un enrichissement public borné pour Vitrines, Juste Prix et l’aperçu public
des commerces. La fiche publique de chasse ne révèle aucun lieu. L’état du lot
est rapproché de son titre ; un état local ou ancien garde son incertitude.

Sur le passeport, chaque visite restante conserve l’accès au QR personnel et
propose directement le PIN si l’action serveur existe pour ce commerce. La
fenêtre utilise le cycle de demande existant, avec préparation unique au clic,
versions, effacement du PIN et reprise incertaine. Fermer le QR relit le passeport
sans valider localement. La recette clavier a reproduit une perte de focus
pendant cette lecture : le retour attend désormais sa fin et retrouve le bouton
ou l’étape si la visite vient d’être validée, sans déplacer un utilisateur qui
a déjà repris sa navigation.

Impacts : Marketplace/Live et Projet uniquement. Aucun contrat, règle métier,
stockage, migration, paramètre d’exploitation ou générateur modifié. Les guides
Commerçant et Animation ont été examinés et restent sans impact : leurs écrans,
procédures de validation et captures ne changent pas. Les données de recette
sont synthétiques ; aucun passage ou retrait réel n’est exécuté, aucun appareil
physique ni déploiement n’est attesté.

Preuves locales de ce correctif (base Marketplace `e5e461e` et modifications
de la livraison) :

- **346 tests Node de sécurité réussis**, dont missions, états de suivi,
  enrichissement borné des commerces et absence de lieu de chasse public.
- Chromium isolé : **110 scénarios principaux réussis** sur les six moteurs,
  parcours et pages d’étape, lots, horaires, échanges, navigation, refus et
  lectures incertaines ; **21 scénarios PIN complémentaires réussis**,
  **12 scénarios de cohérence publique/fiches commerçants réussis** et
  **3 recettes finales de fenêtre PIN réussies** à 320/390/1280 px, dont texte
  agrandi à 200 %. Ces lots se recouvrent ; ils ne constituent pas un total
  de scénarios distincts. Captures relues : parcours, lots, sections et fenêtre PIN.
- Les 10 anciens scénarios de retour PIN étaient bloqués avant toute validation
  par une fixture incomplète et des routes ignorant les paramètres de requête,
  déjà présents dans `HEAD`. Leur projection et leurs attentes de dates Live
  sans heure sont synchronisées ; délais, refus, reçus et absence de rejeu
  restent vérifiés. Aucun contrôle produit n’a été assoupli.
- Builds de production isolés réussis. ESLint réussi sur `src`, `tests`,
  `scripts` et `server.cjs` ; la commande globale rencontre `EPERM` sur des
  répertoires temporaires `output` et `tmp`, exclus de cette exécution ciblée.
- Contrôles Projet : guidance et sources exportées vérifiées, sans erreur.
- **4 scénarios PIN réussis sous React StrictMode**, dont les trois largeurs
  et la confirmation perdue : une seule préparation, aucun rejeu de confirmation.

### Coffrets à découvrir dans Live

Correctif du 22 novembre 2026, critères **E73-CD-01 à E73-CD-07**. Découvrir
propose les coffrets par commune, les fiches commerçants proposent Ses coffrets,
et les lots de type coffret ouvrent une présentation Live. Les droits d'achat,
les instances personnelles et les parcours QR/PIN ne sont pas modifiés.

Une dotation publique nécessite une lecture dédiée : le catalogue commercial
exclut légitimement certains modèles distribués mais non vendables. Le nouveau
lecteur réutilise la visibilité de l'animation et sa configuration publiée,
contrôle le modèle offert dans la même commune et projette une page minimale.
Un refus ne déclenche aucun repli commercial ou personnel. La revue indépendante
a fait corriger le retour depuis une participation (section des lots refermée),
la conservation de page/focus et la réponse HTTP 400 du contrat documentaire.

Preuves locales, données synthétiques et lectures API simulées pour Chromium :

- Backend : **32 tests ciblés réussis** (domaine sans ORM, orchestration,
  pagination SQLAlchemy sur SQLite en mémoire, filtrage HTTP et refus).
  Commande : `py -3.14 scripts/validation/test_isolated.py tests/application/services/test_coffret_lot_public.py tests/domain/commercialisation/services/test_consultation_lot_public.py tests/infrastructure/persistence/test_prestations_coffret_lot_public.py tests/api/test_coffret_lot_public.py -q --basetemp .artifacts/coffrets-animation-read-final`.
- Backend : **782 contrôles architecture et régressions réussis**.
  Commande : `py -3.14 scripts/validation/test_isolated.py tests/architecture tests/domain/test_domain_dedicated_classes.py tests/application/use_cases/test_use_case_business_test_coverage.py tests/application/services/test_catalogue_animations_publiques.py tests/application/use_cases/test_acces_public_coffret.py -q --basetemp .artifacts/coffrets-animation-read-architecture`.
- Marketplace : **348 tests Node de sécurité réussis**, dont filtrage des retours
  et conservation de la page de lots sans projection ni accès personnel.
- Chromium isolé : **67 scénarios réussis**, puis **3 compléments réussis**
  sur les onglets, la conservation du curseur et les communes invalides ou
  inaccessibles. Catalogue, commerces, dotation publique et personnelle,
  26e coffret, focus, rechargement, retour navigateur, refus sans repli, pagination
  contextuelle et suivi des six moteurs sont couverts. Largeurs 320/390/1280 px,
  clavier et texte à 200 %. Captures du détail et du catalogue relues séparément.
  Exécutions isolées : `2026-11-22T09-21-12-176Z-2LQqDy` et
  `2026-11-22T09-25-04-366Z-18NaXx`, rapports locaux dans Marketplace
  `test-results/visual-runs/` ; builds de production isolés réussis.
  Après ajustement du retour à la ligne des trois onglets sur petit écran,
  **10 scénarios repris ont réussi**, sans nouveaux cas distincts :
  `2026-11-22T09-25-53-204Z-uIPTv5`. Le texte agrandi conserve des libellés entiers
  et une navigation sur plusieurs lignes ; captures finales relues.
- ESLint réussi sur `src`, `tests`, `scripts` et `server.cjs`, ainsi que
  `git diff --check`. Les assertions anciennes interdisant toute lecture de coffret
  sur la fiche commerçant vérifient désormais le filtre serveur obligatoire.
  Une attente « Modifier » déjà divergente du libellé « Changer » est synchronisée.
  L'enregistrement technique existant de l'installation Live reste autorisé par
  les fixtures ; aucune mutation de coffret ni d'achat n'est admise.
- Contrats OpenAPI E41/E42 régénérés hors ligne ; guidance et sources exportées
  vérifiées. Le nouveau DTO n'est consommé que par Live : aucun contrat embarqué
  Animation/Commerçant ni schéma moteur à modifier. Guides opérateurs examinés,
  sans impact sur leurs écrans et procédures. Aucun stockage, migration,
  paramètre d'exploitation ou contenu obligatoire du générateur modifié.

Limites : PostgreSQL non exécuté (pas de cible jetable fournie), aucun appareil
physique, aucune donnée réelle ni déploiement vérifiés. Les liens personnels
des coffrets gagnés restent distincts de cette présentation publique.

### Vignettes, raccourcis et prix des coffrets — 22 novembre 2026

Complément demandé après la livraison des coffrets Live : les animations de
Découvrir et de Ses animations utilisent une miniature Flyer à droite. Le
parcours contient itinéraire, QR et PIN autorisé dans la vignette du commerce,
avec icônes nommées, infobulles et cibles de 44 px. La fiche publique reprend
l'itinéraire sous cette forme, sans fabriquer un accès personnel au QR.

La commune ne se choisit plus deux fois dans Coffrets. Catalogue et détail
affichent le prix public et une sortie explicite « Acheter sur Marketplace »
dans un nouvel onglet. L'URL réutilise `LOCALEO_MARKETPLACE_PUBLIC_ORIGIN` et ne
transmet que les identifiants publics du modèle et de la commune, sans référent.
Pour un lot d'animation, une lecture commerciale séparée intervient après le
succès de sa présentation contextuelle, une seule fois par détail/actualisation,
sans se répéter à chaque page. Elle ne remplace ni le contenu du lot ni les
gardes de contexte. Un refus de contexte interdit cette lecture ; un modèle
non vendu garde sa présentation, sans proposition d'achat. Aucun prix absent
n'est transformé en zéro. Paiement et activation restent dans leurs procédures.

La reproduction avant correction a montré deux défauts attendus à 320 px :
image absente de la carte et raccourci QR encore textuel. Les captures avec
texte agrandi ont aussi révélé une ancienne règle générique des listes du
passeport, qui réappliquait grille et bordure aux nouveaux raccourcis. Son
périmètre est corrigé à la source ; les outils ont leur variante visuelle
propre. Sur mobile, ils se répartissent dans une rangée à l'intérieur du même
cadre pour laisser le nom du commerce lisible. Aucun contrôle de validation,
reprise incertaine, focus, QR ou PIN n'est supprimé.

Impacts : Marketplace/Live et Projet. Contrats, backend, stockage, migrations,
générateur de démonstration et guides opérateurs Commerçant/Animation sans
impact : données et procédures inchangées. Les profils de déploiement portent
déjà la clé d'origine Marketplace ; aucune clé nouvelle ni vérification distante
n'est nécessaire à la preuve locale. Sans origine utilisable, le prix reste
visible et aucun lien d'achat n'est inventé. Aucun paiement réel, appareil
physique ou déploiement attesté.

Preuves de ce complément (base Marketplace `0fa31c1`, Projet `b832a8a`) :

- **350 tests Node de sécurité réussis** via `npm run test:security`, dont prix
  absent/zéro/invalide et construction d'URL limitée aux paramètres publics.
- Chromium isolé : **96 scénarios distincts validés par les lots successifs**,
  sur les sept fichiers `live-card-actions-layout`, `live-coffret-purchase`,
  `live-coffret-discovery`, `live-passport-direct-validation`,
  `live-common-participation-tracking`, `live-merchants` et `live-coffret-prizes`
  (`tests/visual/*.spec.cjs`). La passe large
  `2026-11-22T11-40-50-328Z-TU0Sia` a obtenu 95 succès et un dépassement de
  l'attente de contenu de 5 secondes sur un coffret non commercialisé. Ce cas
  avait passé le premier lot de 42 et a réussi à nouveau dans la reprise ciblée
  **60/60**, `2026-11-22T11-45-05-292Z-OokleY`, sans modifier délai ni assertion.
  La cause temporelle de cet incident isolé n'est pas établie.
- Après la dernière correction des bordures héritées, **7/7 recettes de mise
  en page** réussies dans `2026-11-22T11-47-53-866Z-ga29VP`. Photo à droite sur
  Découvrir/Ses animations, outils contenus dans la vignette, clavier, icônes
  de 44 px, largeurs 320/390/1280 px et texte à 200 % ; captures finales relues.
  Les lots se recouvrent, leurs comptes ne s'additionnent pas. Rapports et
  builds de production isolés dans Marketplace `test-results/visual-runs/`.
- QR/PIN : ouverture/fermeture avec relecture, versions, refus, suspension,
  clôture et reprise incertaine sans double commande ; suivi commun des six
  moteurs conservé. Achat : nouvel onglet mocké, absence de référent et d'accès
  privé, refus contextuel sans lecture commerciale, prix non disponible,
  origine absente, pagination sans multiplication des lectures et actualisation.
- ESLint `npx eslint src tests scripts server.cjs`, `git diff --check`, guidance
  et sources exportées Projet vérifiés sans erreur. Aucune preuve de paiement
  ou de déploiement réel n'est revendiquée.

### Passeport : raccourcis sans retour à la ligne — 22 novembre 2026

La règle mobile plaçait les raccourcis sous le commerce. La reproduction à
320 px échoue avant correction sur leur position : le début des outils coïncide
avec le bas de l'action principale. Une variante CSS propre au passeport les
garde à droite, sur une seule ligne. Des requêtes de conteneur réservent la
place nécessaire au commerce et conservent seulement le QR lorsque ses autres
raccourcis ne tiennent plus. L'itinéraire et le PIN autorisé restent dans le
détail de l'étape ; sans QR, l'itinéraire d'une visite validée reste visible.

Preuves locales, sur les bases Marketplace `189bbcf` et Projet `a87ade6` :

- Chromium, **18/18 scénarios réussis**, fichiers
  `live-card-actions-layout.spec.cjs` et
  `live-passport-direct-validation.spec.cjs`, via le runner canonique sur le
  port 35120. Build de production isolé et rapport
  `2026-11-22T15-23-06-901Z-EYavgO` dans Marketplace
  `test-results/visual-runs/`. Largeurs 320/390/1280 px, texte à 200 %, clavier,
  redimensionnement et captures relues. La première passe après correction
  avait deux attentes devenues obsolètes de raccourcis secondaires visibles
  sur mobile ; leur adaptation vérifie désormais le QR seul et le PIN dans
  le détail, sans retirer les contrôles de validation.
- QR : ouverture/fermeture et retour du focus, relecture serveur, absence de
  commande et de tampon anticipé. PIN : confirmation dans le détail à
  320/390 px et raccourci à 1280 px, refus et reprise incertaine sans double
  commande. Clôture, suspension et échec de lecture interdisent toujours les
  validations concernées.
- **350/350 tests de sécurité Node**, ESLint ciblé, `git diff --check`,
  `check_guidance.py` et `sync_documentation.py --check-sources` réussis.

Impacts limités à Marketplace/Live et aux critères/principes UX Projet.
Contrats, règles métier, stockage, migrations, générateur et exploitation
sans impact : seules disposition et visibilité des raccourcis changent.
Guides Commerçant et Animation examinés, sans impact : leurs écrans et leurs
procédures ne changent pas. Pas de recette sur appareil physique ni de
déploiement attesté.

## Tableau de bord quotidien — 22 novembre 2026

Réalisation locale **E73-EVO-DASHBOARD-JOUR**, critères DJ-01 à DJ-09 dans
[la spécification de productivité](ux-productivite-organisateur.md#évolution-du-22-novembre-2026--tableau-de-bord-quotidien).
Bases : Backend `f623c41`, Animation `bd64dcc`, Projet `2df6242`.

Le bloc quotidien est indépendant des graphiques historiques : totaux des
inscriptions effectives, passages validés, retraits et consommations sur toute
la commune autorisée, archives comprises. Les bornes Paris restent figées dans
les curseurs. La projection des validations ne compte ni anomalies ni annulations ;
les confirmations de tombola publique ne comptent pas les demandes restées en
attente. Le détail par animation conserve filtre, page et focus au retour du suivi.

Le bandeau de clôture attendue peut être supprimé puis restauré pour son seul
compte. La file « À traiter » et les autres signaux métier restent inchangés.
La préférence serveur vise l'échéance effective ; le PUT relit droits, horloge,
jeton et faits après acquisition des verrous. La revue indépendante a identifié
ce contrôle après attente : correction intégrée et test d'expiration ajouté.
L'exclusion des préférences intervient avant la limite des 50 bandeaux.

### Preuves locales

- **818 tests isolés réussis**, architecture, règles, services, API et contrôles
  CSRF inclus : rapport Backend `.artifacts/dashboard-jour/isolated.xml`.
- **12 tests PostgreSQL réussis**, y compris les six modèles, trois dotations,
  corrections, dates Paris/été-hiver, isolation, répétition, restauration,
  filtrage avant LIMIT et concurrence d'échéance. Même sélection rejouée avec
  le runner prescrit `--migrate --require-concurrency` : **11 réussites**,
  migration intégrale (**225 migrations jusqu'à v328**) et contraintes comprises. Rapports `postgres.xml`,
  `migrations.xml` et manifeste dans `.artifacts/dashboard-jour/` ; ces passes
  se recouvrent et ne représentent pas 23 scénarios distincts. Régression
  productivité : **3 réussites**, son ancien scénario de volumétrie désélectionné
  au profit du banc dédié ci-dessous. La première tentative concurrente avec
  l'installation des migrations avait une erreur d'extension `gin_trgm_ops` ;
  la reprise utilise une seconde base jetable, sans modification d'assertion.
- **408 tests Node Animation réussis**, zéro échec ni skip, journal
  `tmp/dashboard-daily-unit-final.log` ; types, lint et build PWA isolé réussis.
- Navigateur Animation : **4 profils complets réussis** à 1280/390/320 px et
  320 px avec texte 200 %, API synthétique, fuseau navigateur New York et dates
  Paris vérifiées. Pagination, filtres historiques indépendants, retour/focus,
  réponse obsolète, vide/erreur/refus, suppression après confirmation, Annuler,
  version obsolète et restauration paginée. Dernier rapport
  `tmp/dashboard-daily-report-kEoikr/report.json` et captures finales relues.
  La dernière passe couvre aussi la reprise depuis la première page après
  expiration d'un curseur des alertes masquées.
  Ancienne recette dashboard **8/8 réussie**, rapport dans
  `tmp/dashboard-daily-regression/animation-workspace-ux`.
- Capacité locale : banc HTTP ASGI/TestClient avec vrai Bearer, session, droits,
  UoW et SQL, **20 lectures à 1 000 puis 10 000 animations**, p95 **288/316 ms**,
  maximum **294/322 ms**, dix requêtes SQL constantes (authentification et droits
  compris). Le microbanc d'agrégation avec index v328 utilise une requête SQL,
  au maximum 26 lignes lues pour 25 rendues, p95 **65/207 ms**, EXPLAIN ANALYZE
  **9,9/183,5 ms**, pic Python **323 129/322 933 octets**. Rapports
  `performance-http.json` et `performance.json`. Les premières mesures prises
  pendant les autres contrôles ne sont pas les mesures finales. Ce banc local
  n'inclut ni socket/réseau/hébergement, ni p95 de rendu ou mémoire navigateur,
  ni trafic mixte : la qualification de capacité sur cible reste distincte.
- OpenAPI générée hors ligne, **1 220 chemins** ; source canonique E41 et copie
  Animation identiques, SHA-256
  `e681ac2576331f93606588639aa23c893c5a4cc4aba296e342775400d8951240`.
  La copie Animation rattrape aussi le contrat public de coffret déjà présent
  dans Backend/Projet ; aucun chemin ni schéma existant n'est supprimé.
- Guide Animation : source et quatre captures réelles actualisées ; **14 pages**
  rendues et relues, copie embarquée identique, accès clavier et PDF HTTP vérifiés
  à 1024/390 px dans `tmp/dashboard-guide-access-final`. La première génération
  refusait le débordement en 14 pages pour 13 chapitres ; le contenu quotidien
  et les rappels ont été répartis en deux chapitres, sans réduire les caractères.
  La capture initialement trop courte a été recadrée avant génération finale.

### Impacts et limites

Migration additive `v328_dashboard_activite_et_alertes.sql` avant le backend et
Animation ; ordre et vérifications dans le [guide de configuration](../../exploitation/environnements/configurer-epic-73.md#tableau-de-bord-quotidien-et-rappels-personnels--22-novembre-2026).
Pas de fournisseur, secret, notification réelle, flag ou job nouveau. Les
fixtures couvrent les lectures des six jeux ; aucune génération sur cible réelle
ni conversion des données historiques. Guide Commerçant sans impact : ses
procédures, écrans et contrats de validation restent identiques.

Projet comportait avant intervention 845 suppressions et un dossier non suivi,
hors périmètre. Elles sont préservées et exclues des commits de ce lot. Le
contrôle global sur cet arbre constate 17 liens absents liés à ces déplacements
en cours, dans les ateliers et les index associés ; ils ne sont pas corrigés
dans cette évolution. Les fichiers préparés pour le commit passent
`check_guidance.py --staged --changed --all-markdown` (**aucune erreur ni
alerte**) ; `sync_documentation.py --check-sources` valide
**155 documents**. `git diff --check` réussit dans les trois dépôts.
Aucun déploiement, recette sur téléphone physique ou mesure Render n'est attesté.

## Communication communale, 22 novembre 2026

[E73-EVO-COMMUNICATION-COMMUNALE et critères CC-01 à CC-06](modules-souscriptions-import-communication.md#e73-evo-communication-communale)

La migration additive `v331_campagnes_communales.sql` introduit les données
d’audience par installation, les reçus communaux et le suivi du transport.
Appliquer cette migration avant la livraison du backend et des traitements,
puis mettre à jour Animation et Marketplace/Live. Le registre de démonstration
classe les trois tables en remplacement. L’exemple crée une installation
active, abonnée à la commune, sans participation et sans abonnement Web Push.
Il n’émet aucune campagne communale.
Le contrôle du registre a aussi révélé que la table v328 des alertes masquées
du tableau de bord n’avait pas de politique. Ses lignes sont remplacées avec
les gestionnaires auxquels elles appartiennent.

### Preuves locales

- **CC-01 et CC-06 côté portail.** `node tests/browser/communication-communale.mjs`
  réussit sur bureau et mobile avec API simulées. Sont vérifiés l’accès par
  droits, le filtre combiné, l’aperçu, la confirmation, la lecture du reçu après
  une perte de réponse et le bilan. La création à 390 px conserve le contexte
  et tient dans la largeur disponible.
- **Démonstration, CC-02 et CC-05.** Le runner isolé réussit 38 tests, dont
  13 dans `tests/unit/test_demonstration_communication.py` et 25 dans le
  contrôle du registre. Le scénario PostgreSQL ciblé
  `test_communication_live_consentie_sans_push_et_relecture_personnelle`
  réussit la génération, la restauration et la lecture authentifiée de
  l’installation communale sans participation ni abonnement Push.
  Le lancement de la recette de compatibilité complète a été interrompu
  après un échec Vitrines dont la cause reste à qualifier.
- **Compatibilité du module.** Le runner isolé réussit 93 tests de
  non-régression des campagnes par animation, de la diffusion et de la
  messagerie. Les générateurs hors ligne produisent les contrats E41 et E42,
  avec dix routes protégées communales et une lecture de détail Live.
- **CC-01 à CC-05 côté backend.** Le lot final réussit 21 tests, dont
  huit scénarios PostgreSQL et le contrôle de couverture du domaine.
  Ils couvrent notamment le ciblage combiné, le dépôt et sa
  lecture privée, la concurrence pour le dernier crédit, l’interruption et
  la reprise, le retrait avant Push ainsi que le transport incertain simulé.
- **Volumes locaux.** Le temps cumulé d’une création suivie de l’aperçu était
  de 670 ms avec 200 installations synthétiques et de 711 ms avec 2 000, sur
  un passage local sous charge.

Le contrôle transversal de conservation signale deux index manquants pour
les rappels de lots dans le code et la migration v320 de la révision de départ.

Le guide Commerçant n’est pas affecté. Ses écrans, procédures et règles
de participation restent les mêmes. Les sections du guide Animation sur
la communication couvrent désormais l’accès communal et le compteur partagé.
Les 17 pages ont été rendues et relues. `npm run guide:sync` et
`npm run guide:check` confirment l’identité de la copie embarquée.
`node tests/browser/animation-guide.mjs --access-only` vérifie le PDF servi,
son accès au clavier à 390 et 1 024 pixels et sa disponibilité lorsque le
support répond 503.
La [notice Live 1.1](<../../juridique/live/LOCALEO - Notice de confidentialité Localeo Live - V1.pdf>)
détaille la préférence et le ciblage. Ses cinq pages ont été rendues et
relues. Le convertisseur balisé retrouve le texte de l’édition précédente,
les ajouts de cette édition et le lien de la section sur les droits.
`publier_documents.py preparer` a qualifié les 12 documents du lot local.

La recette de la cible TEST doit couvrir la compatibilité avec un ancien
client Live, l’ouverture des liens dans une PWA, l’activation et le retrait
des préférences ainsi que la reprise des traitements sur une audience figée.
Les tests simulés ne démontrent aucune remise sur téléphone physique ni
aucune capacité Render. Les étapes et la procédure de diagnostic sont dans le
[guide d’exploitation](../../exploitation/operations-metier/animation/communiquer-participants-animation.md#communication-communale).

## Traitement des imports depuis Animation — 25 novembre 2026

- **IT-01 et IT-03.** Le [scénario navigateur](../../../../localeo-animation/tests/browser/merchant-imports.mjs)
  exerce le lancement au clavier depuis un lot confirmé, la poursuite du même lot,
  le rapport final et l’absence d’action en lecture seule. Les 45 scénarios
  d’import réussissent à 320, 390 et 1 280 px. Sur PostgreSQL jetable, la
  [recette du worker](../../../../localeo-backend/tests/security/test_imports_commercants_postgres.py)
  couvre le ciblage, le rejeu avec la même clé, les versions obsolètes,
  la poursuite après limite de temps, la finalisation et un échec tardif.
- **IT-02.** Les 12 tests du client d’import et de son contrat HTTP passent.
  L’opération et ses schémas de référence ont été vérifiés sur l’OpenAPI généré
  hors ligne depuis le backend. L’opération est également présente dans la
  copie embarquée par Animation. La suite backend d’architecture, de domaine,
  de routes et de sécurité des sessions totalise 935 tests réussis.
- Le [guide Animation](../../produit/formation/animation/guide-quotidien-animation.md)
  présente la nouvelle action avec une capture du lot confirmé. Les 21 pages
  ont été rendues et relues. L’accès au PDF embarqué est vérifié à 390 et
  1 024 px. Le guide Commerçant ne couvre pas ce parcours d’organisateur.

Le lancement est vérifié localement. La recette sur TEST consiste à ouvrir
un lot déjà confirmé, lancer le traitement, contrôler le nombre de lignes
appliquées et télécharger le rapport lorsque le lot est terminé.

Pour la recette déléguée, ouvrir **Import de commerçants** en consultation
et vérifier que le lot confirmé est lisible. Passer en intervention pour
la même organisation et la même commune. Vérifier que **Lancer le traitement**
est proposé, puis que **Poursuivre le traitement** dépend de l’état renvoyé.
Contrôler le reçu et l’attribution du traitement dans le journal de l’intervention.
Utiliser un lot de recette pour exercer l’écriture. [Parcours support de référence](../epic-76-impersonification-support-pro-animation/README.md#recette-de-référence--import-pour-un-gestionnaire)

Les 27 tests locaux API et PostgreSQL ont réussi. Ils couvrent le lancement
par le support sur le lot ciblé, le rejeu de la commande avec la même clé,
la conservation de l’engagement pris à la confirmation et le contrôle de sa
révocation. Le parcours navigateur support a réussi en consultation et en
intervention à 390 et 1 280 px. Pour l’organisateur, 45 scénarios ont réussi
à 320, 390 et 1 280 px, soit 620 vérifications.

## Liens des points d’attention — 25 novembre 2026

Les [critères PA-01 à PA-03](perimetres-parcours-saas.md#évolution-du-25-novembre-2026--liens-des-points-dattention) ont été vérifiés en local avec des réponses API fictives.

- **PA-01**. `pnpm test` a réussi ses 437 tests. Les contrôles de navigation
  couvrent la déduplication, les destinations par modèle, les avertissements
  et l’aide contextualisée. `assistant-guidance-ux.mjs` a réussi 48 scénarios,
  dont 320 px et texte agrandi à 200 %.
- **PA-02**. `animation-guide.mjs --only=assistant --captures-only` vérifie
  les deux liens, le focus, le retour et l’absence d’écriture à 390 et 1 024 px.
  `hunt-preparation.mjs --assistant-only` vérifie Calendrier et Terrain à 390
  et 1 280 px. La recette Chasse complète échoue ensuite sur la visibilité du
  champ « Nom de la chasse » après l’ouverture d’Organisation et lots. Le
  même échec est reproduit avec la recette et un build antérieurs à l’évolution.
- **PA-03**. Les 25 pages du guide Animation ont été rendues et relues. Les
  liens du sommaire, la copie embarquée et l’accès au PDF depuis Animation
  ont été vérifiés avec `pnpm guide:check` et `animation-guide.mjs --access-only`.
  La mise à jour du guide porte sur le parcours organisateur dans Animation.

`pnpm typecheck`, `pnpm lint` et le build isolé `build-generation-tests.mjs`
ont réussi.

<a id="enseignes-peintes-live-26-novembre-2026"></a>

## Enseignes peintes dans Live — 26 novembre 2026

La [décision E73-EVO-LIVE-ENSEIGNES-PEINTES](localeo-live-entree-unique.md#e73-evo-live-enseignes-peintes)
s’appuie sur la planche affinée choisie par l’utilisateur. La planche locale
et les exports SVG sont générés depuis les composants de production.

Les 45 scénarios Playwright des suites `live-iconography-premium`,
`live-iconography-discovery`, `live-iconography-lots` et
`live-coffret-discovery` ont réussi. Ils couvrent les dessins compacts et
illustratifs, les cartes, les états, le clavier, le texte à 200 % et le rendu
à 320, 390 et 1 280 px. La planche vérifie aussi le rendu en couleurs forcées
et l’usage des dessins de contraste hors du contexte Live. Les captures de
Découvrir et de Mes lots à 320 px ont été relues. Le test ciblé du fil
d’actualités confirme les icônes des filtres Commerçants et Coffrets.

ESLint ciblé et contrôles des liens et des sources documentaires réussis.
La recette utilise Chromium et des réponses API synthétiques.

<a id="suppression-alerte-popin-26-novembre-2026"></a>

## Suppression d’une alerte depuis son détail — 26 novembre 2026

Les [critères AP-08a à AP-08c](ux-productivite-organisateur.md#évolution-du-26-novembre-2026--suppression-dune-alerte-depuis-son-détail)
sont vérifiés sur Animation à partir de `a69d11c` avec les modifications locales.
Le [banc de la liste](../../../../localeo-animation/tests/browser/animation-list-alerts.mjs)
réussit à 320 et 1 280 px dans Chromium avec des réponses API synthétiques.
Il couvre la lecture seule, la suppression après réponse 204, le refus 403,
les activations répétées pendant la commande, le rafraîchissement du compteur
et le signal d’actualisation envoyé à la cloche. La suppression de la dernière notification conserve les
filtres et restitue le focus à la recherche lorsque le compteur disparaît.
Le rappel **Clôture attendue** conserve l’action de clôture. Résultats sous
`tmp/animation-list-alerts-RNoGah/results.json`.

`pnpm typecheck`, `pnpm lint`, les 442 tests de `pnpm test` et
`node scripts/build-check.mjs` ont réussi. La commande de notification, ses
protections serveur et le générateur de données réutilisent les contrats et
données existants. Le parcours relève de l’interface organisateur.

Le [guide Animation](../../produit/formation/animation/guide-quotidien-localeo-animation.pdf)
présente le geste au sommaire et en page 5. La capture utilise l’application
avec une notification fictive à 390 et 1 024 px. Les 28 pages rendues et les
liens du PDF ont été vérifiés. `guide:check` confirme l’égalité des copies et
`animation-guide.mjs --access-only` valide l’accès au PDF servi dans le build.
Le guide Commerçant décrit les notifications propres à Pro et sa copie passe
également le contrôle de synchronisation.

## Filtre des animations dans Suivre l’activité — 26 novembre 2026

[E73-EVO-SUIVI-ARCHIVES](ux-productivite-organisateur.md#évolution-du-26-novembre-2026--filtre-des-animations-dans-suivre-lactivité)
a été vérifiée sur PostgreSQL local jetable et dans Chromium avec des API
synthétiques. Les contrôles portent sur les modifications locales.

| Critères | Preuves exécutées |
| --- | --- |
| SAA-01 | Les bancs Animation `global-read` (6 scénarios), `animation-read-filter-ux` (16), `tirages-global` (7), `lots-remises archive-scope filters force` (12), `messages-habitants` (18), `flyer-navigation` (3) et `activity-profile` (4) réussissent. Ils couvrent les sept vues à 390 et 1 280 px, le focus, la reprise en première page, les autres critères et les réponses tardives. Certains parcours couvrent aussi 320 px et le texte à 200 %. |
| SAA-02 | Quatre tests PostgreSQL réussis. Le nouveau `test_perimetre_suivi_animations_postgres.py` vérifie Participants, Validations, Flyers et Bilans, avec deux états d’édition, une organisation étrangère, une page de taille 1, les synthèses et le rejet d’un curseur d’un autre périmètre. Les tests Tirages, Lots et remises et Messages habitants couvrent leurs lectures filtrées, dont le stock sans gagnant. Rapport `tmp/suivi-archives-postgres-valide.log` dans Backend. |
| SAA-03 | `public-tombola` réussit à trois largeurs, et `global-read` exerce le lecteur spécialisé depuis une archive. Le test API valide les trois valeurs et le refus d’une valeur inconnue. `check_consumed_contracts.py` compare 436 opérations Animation et 70 Commerçant sans écart. |
| SAA-04 | Le chapitre de suivi global figure en page 18 du guide Animation. Les 29 pages ont été rendues et relues. Les 27 chapitres précédents ont gardé leur contenu visuel, hors pagination. `guide:check` et `animation-guide.mjs --only=participants-global` vérifient le PDF synchronisé et servi depuis le build synthétique à 390 et 1 024 px. Le guide Commerçant couvre des gestes propres à Pro, hors de ces rubriques. |

`pnpm typecheck`, `pnpm lint`, les 442 tests de `pnpm test` et le build PWA
synthétique ont réussi. Côté backend, 801 tests d’API ciblés et d’architecture
ont réussi. Deux scénarios historiques de `test_lectures_globales_animation_postgres.py`
échouent au même endroit avec le lecteur de référence `275c1be4`. Leur fixture
omet la table `animation_qualifications_reconstruction`. Le nouveau scénario
utilise la migration existante dans son schéma jetable.

Le filtre réutilise le statut et les index existants. Le lecteur Flyers
applique le périmètre avant chaque page et renvoie le nom et les dates, ce qui
évite une seconde collecte du catalogue. La recherche et les compteurs Flyers
chargent les pages du périmètre côté client. La recette locale n’inclut pas de
mesure de capacité sous charge.

## Disposition compacte de Lots et remises — 27 novembre 2026

Le [correctif Animation](gestion-lots-remises.md#parcours-organisateur) retire le
contexte répété dans l’en-tête. La recherche reste au-dessus du tableau. Le
volet **Filtres** regroupe le périmètre des animations, l’édition et les autres
critères. Il compte les critères actifs et conserve sa position pendant la
relecture. Les quatre raccourcis restent visibles et **Détails** donne accès
au reste de la synthèse.

La recette locale utilise la base Animation `7e936e4` et les changements du
répertoire de travail. Les positions sont mesurées depuis le haut de l’écran,
avec les filtres repliés et les mêmes données fictives avant et après.

| Largeur du viewport | Début de la première ligne avant | Après |
| --- | ---: | ---: |
| 1 280 px | 1 221 px | 517 px |
| 390 px | 1 560 px | 556 px |
| 320 px | 1 890 px | 701 px |

- `node tests/browser/lots-remises.mjs` sur `tmp/lots-table-final-layout`
  réussit les **128 scénarios** à 320, 390, 768, 1 024 et 1 280 px, ainsi qu’à
  200 % de taille de texte. Le rapport `tmp/gl-lots-ui-captures-szxAWZ/report.json`
  couvre la recherche, le focus, la pagination, les archives, les permissions,
  les remises et les rappels. Le test de position échoue sur le build initial
  `tmp/lots-table-before`.
- `pnpm typecheck`, `pnpm lint`, `pnpm test` (443 tests) et le build PWA
  synthétique réussissent. Vite garde son avertissement de taille de bundle.
- Les captures du [guide Animation](../../produit/formation/animation/guide-quotidien-animation.md)
  sont actualisées. Les 30 pages rendues, les 29 liens du sommaire et les
  signets ont été relus. `pnpm guide:check` et `animation-guide.mjs --access-only`
  vérifient l’égalité des PDF et l’accès au clavier dans le build local
  `tmp/lots-table-verified-guide` à 390 et 1 024 px.

Le correctif porte sur la présentation Animation et réutilise ses lectures,
commandes et données existantes. Les scénarios synthétiques du portail
suffisent à la recette de cette disposition. Le guide Commerçant documente la
validation côté commerce et sa copie embarquée correspond à son PDF canonique.

<a id="e73-evo-iconographie-commune"></a>

## Iconographie commune — 28 novembre 2026

La recette locale porte sur les [critères d’iconographie E73](localeo-live-entree-unique.md#e73-evo-iconographie-commune).
Elle utilise les bases Projet `c245781`, Marketplace `576011c`, Pro `81ae781`,
Animation `4c5aa96` et Backend `4b83233d`, avec les changements de ce lot.
Les commandes et illustrations continuent d’utiliser les projections des
parcours existants. Les changements de présentation et de cache public ne
requièrent ni migration ni adaptation du générateur de démonstration.

- **E73-IP-01 et IP-05.** Les deux SVG sont identiques dans les cinq dépôts.
  Leurs empreintes SHA-256 commencent par `5cedc99b3dea` et `f978d1f04bf5`.
  Chromium a chargé et rendu les 124 symboles d’interface et les 20
  illustrations depuis ces fichiers. La planche est disponible dans
  `localeo-marketplace/test-results/planche-catalogue-integre-808c9b14.png`.
- **E73-IP-05 et IP-06.** Dans l’ERP, les recettes locales couvrent 35
  scénarios de navigation, 24 scénarios de fiche commerçant, les six bandeaux
  à huit largeurs et Control à cinq largeurs. La fiche et Control vérifient le
  repli monochrome. La fiche et le menu couvrent le clavier, le focus, les
  filtres et le texte à 200 %. Les 36 tests PWA isolés et les 796 contrôles
  d’architecture et de domaine réussissent. Les recettes navigateur sont
  `erp-menu-ux.cjs`, `header-mobile.cjs`, `commercants-erp-ux.cjs` et
  `control-header-mobile.cjs`. Le dossier
  `localeo-backend/tmp/iconographie-erp-mx0ompqu/` contient leurs captures et
  les rapports `pwa-python-pinned.xml` et `architecture.xml`.
- **E73-IP-01, IP-03 et IP-06 dans Live.** Le build `c10a0ca847a83f544ef0`
  du rapport `test-results/visual-runs/2026-11-28T17-45-06-785Z-ms4X5T`
  couvre la planche des composants et ses sept empreintes, les trois titres,
  Tout, et les 18 combinaisons des six moteurs à 320, 390 et 1 280 px avec
  le texte à 200 %. Les trois largeurs E85 vérifient le repli à 44 px et la
  position du bouton avec couverture fournie, défaillante ou absente. Les
  captures du Passeport, du sceau confirmé et de Découvrir ont été relues.
  Le Passeport distingue aussi la dernière progression connue d’une lecture
  confirmée. La navigation a été vérifiée en couleurs forcées.
- Le passage `ms4X5T` réussit 40 scénarios sur 49. La reprise `eJfvch`
  valide sept des neuf scénarios restants, dont la marque Coffrets et les
  fiches IA-05, après attente du rendu. L’assertion de lecture des récompenses
  dans Mes lots suit la mutualisation de `aaf7d5b`, avec un GET récompenses et
  un GET tirages. Des changements concomitants du gabarit et des actions de
  Mes lots ont été inclus dans les builds suivants.
- Le rapport `test-results/visual-runs/2026-11-28T18-01-09-591Z-YgAANH`
  vérifie le repli E85 à 1 280 px et le pictogramme de 44 px des nouvelles
  vignettes carrées à 320 et 390 px. Les deux anciennes assertions E85
  mobiles attendent le bandeau pleine largeur en cours de remplacement.
  À ces deux largeurs, Mes lots réussit les contrôles des pictogrammes, des
  états, du compteur et des lectures. Le scénario échoue ensuite sur
  l’ouverture de la vignette de lot externe dans la présentation concomitante.
- Le rapport `test-results/visual-runs/2026-11-28T18-07-50-880Z-UpJHw0`
  réussit dix scénarios sur douze. Il vérifie le centrage à 44 px aux trois
  largeurs et le Passeport dans la carte personnelle compacte. Le parcours
  présente une seule rangée de tampons à 48 px au-dessus du détail, avec
  commande clavier et distinction entre une lecture confirmée et la
  dernière progression connue. La chasse a aussi été vérifiée dans ce
  build. Les captures à 390 px ont été relues. Les deux parcours intégrés
  LM 4–7 s’arrêtent sur la couleur attendue pour l’ancien bouton du carnet
  dans la nouvelle vignette compacte.
  La vérification ciblée du parcours QR, lecture incertaine et confirmation
  réussit à 320 et 390 px sur ce même build. Le sceau « VALIDÉ » apparaît
  à la confirmation, avec mouvement réduit respecté. Le résultat et les
  captures sont dans `captures/verification-ciblee-sceau/`.
- **Mise à jour Live.** Les 18 tests de `tests/security/live-update.test.cjs`
  réussissent, dont le calcul d’empreinte par contenu des deux SVG. La
  recette `live-update-lifecycle.spec.cjs` du build `c10a0ca847a83f544ef0`
  vérifie le cycle multi-onglets et le chargement des 124 symboles et 20
  illustrations avec le worker actif et le réseau coupé.
  Le contrôle hors ligne réussit également sur le build `59b7227fbc9c6813b8d0`
  du rapport `UpJHw0`.
- **Pro.** Les cinq scénarios Chromium vérifient le scanner et la remise
  de lot, dont le repli monochrome du scanner. Le guide Commerçant reprend
  11 captures. Ses 18 pages, 18 signets et 34 liens ont été vérifiés. Le
  contrôle `capture-merchant-guide.mjs --check-guide --verify-only` vérifie
  l’accès au PDF à 390 et 1 440 px avec l’assistance indisponible.
  Les preuves sont dans `localeo-commercant/tmp/iconographie-20261128/`.
- **Animation.** Le profil `gains` de `animation-workspace-ux.mjs` valide le
  pictogramme de remise et son repli en couleurs forcées sur quatre largeurs.
  Les 128 scénarios de `lots-remises.mjs`, la recette PWA à cinq largeurs
  et les contrôles `pnpm typecheck` et `pnpm lint` réussissent. Le Pilotage
  est rendu à 390 et 1 024 px.
  Le guide Animation reprend 24 captures. Ses 31 pages, 31 signets et
  60 liens sont relus. `animation-guide.mjs --access-only` vérifie l’accès
  au PDF à 390 et 1 024 px. Les preuves sont dans
  `localeo-animation/tmp/iconographie-20261128/`.
- Les deux copies embarquées correspondent aux PDF canoniques. Leurs
  empreintes SHA-256 commencent par `b113fda989f2` pour Pro et `23aa338bce2f`
  pour Animation. Les contrôles `check_guidance.py --changed --all-markdown`
  et `sync_documentation.py --check-sources` réussissent dans Projet.

La suite générale `npm run test:security` de Marketplace rencontre des
erreurs dans les fixtures navigateur qui chargent directement le carnet.
Les erreurs `saveParticipationEntry`, `saveLibraryEntry` et `getLiveMeta`
ont été reproduites depuis la base `576011c` isolée. La mesure WL-10, qui a
dépassé le budget pendant la campagne large, passe en relance isolée sur la
base et sur l’arbre livré avec `node --test tests/security/live-workshop-presentation.test.cjs`.

La chaîne critique d’Animation s’arrête sur le retour vers « Résultats et
objectifs ». Le même échec est reproduit sur le build de la base `4c5aa96`
dans `tmp/iconographie-20261128/shell-original-rapide/report.json`. Le profil
Pilotage `--critical` rencontre également un appel de fixture absent
(`daily-second/workflow`) avec le catalogue précédent.
La recette complémentaire de rafraîchissement de session a été interrompue
pendant les rechargements de Vite.

## Numéro de retrait des lots externes — 29 novembre 2026

L’évolution E73-EVO-NUMERO-RETRAIT a été réalisée localement sur les bases
Projet `00a442c`, backend `e5d5eed6`, Animation `a1b52cf` et Marketplace
`8244339`. Le gagnant présente le numéro affiché dans Live et l’organisateur
attend la confirmation dans Animation avant de remettre le lot. [Critères NR-01 à NR-06](gestion-lots-remises.md#e73-evo-numero-retrait).

| Critères | Preuves et résultats |
| --- | --- |
| NR-01, NR-03 et NR-05 | Les tests `test_attribution_lot_libre_dedicated.py`, `test_suivi_lots_externes.py` et `test_tirages_libres_postgres.py` vérifient l’attribution, la reprise, le remplacement, le refus du numéro d’un autre lot, la limite d’essais, le reçu, les confirmations concurrentes et la correction d’une remise. |
| NR-02 | Les tests d’API et PostgreSQL vérifient le secret courant de l’installation, l’accès au gain et la disparition du numéro après retrait, refus, remplacement ou perte de preuve. Quatre scénarios Playwright réussis sur le build Live isolé couvrent le détail **Mes lots**, le lien personnel, la fiche publique et le flux Analytics. |
| NR-03 et NR-04 | Le build Animation et les recettes ciblées de **Lots et remises** et du détail de gain réussissent. Ils vérifient la saisie, le refus, la reprise, la confirmation avant remise physique et la dérogation. `test_fin_animation_postgres.py` vérifie la décision de retrait exceptionnel. |
| NR-06 | Le comparateur contrôle 445 opérations Animation et 70 opérations Commerçant sans écart. `pnpm test` passe ses 445 tests Animation, ainsi que les contrôles de types et le lint. La recette E73 passe 32 tests Node. Le guide Animation est régénéré et synchronisé. Ses 31 pages sont relues et le lien vers le PDF réellement servi est vérifié à 390 et 1 024 px. |

La reprise ciblée du backend réussit ses 16 tests, dont les scénarios
PostgreSQL de validation, de reprise et de lecture privée, avec le correctif
de projection du reçu. Le contrôle d’architecture a réussi ses 796 tests.
La suite générale de
sécurité Marketplace a réussi 380 des 386 tests. Les six erreurs concernent
les fixtures IndexedDB déjà recensées. Les scénarios Live du numéro de
retrait et de confidentialité Analytics réussissent sur le build isolé.

Les rapports restent sous `localeo-backend/tmp/numero-retrait-pg-52bc5e80/`,
`localeo-animation/tmp/numero-retrait-animation-revalidation-20261129/`,
`localeo-animation/tmp/numero-retrait-guide-20261129/` et
`localeo-marketplace/test-results/visual-runs/`.

Les contrôles Projet vérifient 16 guides et 1 062 liens locaux, ainsi que
155 sources exportées. La commande de reprise a été essayée en simulation
et en écriture sur la base jetable déjà à jour. Les tests PostgreSQL exercent
la reprise effective d’une attribution existante et son rejeu.

Dans la recette de démonstration Vitrines, le scénario Noël confirme le
retrait avec le numéro lu sur l’accès personnel. La variante avec passages
atteste désormais les passages du participant non qualifié avant ses
mauvaises réponses, conformément à la transition de jeu existante. Le
premier essai enregistrait ces réponses avant leurs passages et échouait
avant le tirage. Le même refus est reproduit sur le backend de départ
`e5d5eed6`. La variante corrigée valide le retrait jusqu’à la remise et à
la relecture du reçu sur PostgreSQL dans `demo-passages-fix.xml`. Les
campagnes élargies ont été interrompues pendant la qualification ciblée.

Sur TEST, le 29 novembre 2026, le lanceur Python a enregistré la migration
v339. Le script autonome charge les modèles de dotation et des bons avant
l’écriture. La reprise a équipé les deux gains éligibles en deux passages.
La simulation finale et la lecture du schéma confirment que chaque gain
éligible a son numéro.

La qualification des interfaces est locale et la recette connectée RM-10-03
reste à jouer sur son jeu dédié. L’activation du contrôle côté serveur suit
la livraison des interfaces et du backend compatibles. [Procédure d’activation](../../exploitation/environnements/configurer-epic-73.md#numero-de-retrait-des-lots-externes).

## E73-EVO-ACQUITTEMENT-GAIN · 7 décembre 2026

| Critère | Preuve locale |
| --- | --- |
| FA-ACQ-01 | Les 16 cas sur PostgreSQL 18 avec réponses Brevo synthétiques passent. Ils couvrent le lien du message, le constat daté, les refus et le rejeu concurrent. La migration `v360` a été appliquée sur une base vierge. Sur 1 000 puis 10 000 e-mails synthétiques avec 1 % de candidats, la recherche historique rend cinq lignes en 0,249 puis 1,128 ms. L'index partiel est utilisé à 10 000. [Tests PostgreSQL](../../../../localeo-backend/tests/security/test_cloture_acquittement_gain_postgres.py) |
| FA-ACQ-02 | Le bon QR reste utilisable après archivage et le Coffret prend en compte la validation réelle d'une prestation. Le dossier conserve l'acquittement quand l'usage du lot évolue. L'API et son contrat embarqué exposent la décision et la date fournisseur. Les 61 contrôles de fin, remises, transport et scénarios de démonstration de fin passent. |
| FA-ACQ-03 | Un dossier fourni à la liste et au détail apparaissait deux fois avec le build de référence. Sur le build corrigé, 20 scénarios de fin et quatre scénarios de productivité passent à 320 et 1 280 px, dont retour à la page d'origine, confirmation et reprise sur conflit. Les scénarios élargis de blocage avant clôture et de rapport d'archive échouent aux mêmes assertions sur la version de référence. [Tests navigateur](../../../../localeo-animation/tests/browser/fin-animation.mjs) |

Le lanceur de compatibilité de la démonstration a passé ses 14 scénarios
sur deux clusters PostgreSQL 18 jetables après migration v360, avec
génération, installation, reprise et restauration. La recette utilise des
réponses fournisseur simulées.

Le guide Animation a été mis à jour avec les captures de l'action et de la
décision automatique. Les 43 pages ont été rendues et relues, et les 42 liens
du sommaire contrôlés. Le PDF servi correspond au canonique sur ordinateur et
mobile. Le guide Commerçant conserve ses gestes de validation des lots.
[Guide Animation](../../produit/formation/animation/guide-quotidien-localeo-animation.pdf)

## Optimisations des lectures Live · 9 décembre 2026

| Parcours | Résultat et périmètre de la mesure |
| --- | --- |
| Découvrir et Mon carnet | Sur Chromium à cache froid, les fichiers JS/CSS effectivement demandés passent d’environ 470 à 421 ko gzip recalculés. Mesure sur les builds de production avant/après, API simulées et service worker neutralisé pour ce contrôle. Le catalogue mono-commune visiteur envoie 5 requêtes au lieu de 8. La recette retarde **À venir** et vérifie que la première carte en cours est déjà visible. |
| PWA | Le manifeste précache 43 ressources au lieu de 111, environ 715 ko gzip contre 877 ko sur les fichiers correspondants. Le jeu reste dans les dépendances hors ligne de Live et est chargé à l’ouverture d’une participation lors d’une consultation en ligne. Les tests incluent l’échec d’une installation de mise à jour et la disponibilité du carnet installé. |
| Coffrets Live | Sur 600 offres dont 100 vendables en PostgreSQL, la première lecture de la recherche fournit les mêmes 12 premiers identifiants que le filtre de référence. Elle passe de 86 113 à 9 357 octets JSON et de 36 à 7 `SELECT`. La variante avec aperçu borne les candidats examinés à 400 et permet la poursuite. [Contrat de lecture](../epic-57-bornage-pagination-api-marketplace/catalogue-coffrets.md) |
| Fenêtre de lecture, messages et lots | Le programme borne chaque période à cinq pages de douze, avec reprise au curseur de la fenêtre lors d’un retour. La cloche lit un compteur borné après le contrôle d’accès. Sur 20 000 messages et notifications synthétiques, le plan s’arrête à 10 entrées lisibles et le chemin utilise deux `SELECT` avec l’authentification, contre cinq pour la liste complète. Les lots restent filtrés par installation et par appareil, avec arrêt dès que `99+` est établi et reprise si les filtres locaux changent. |
| Baromètre communal | Le regroupement des visites permet de vérifier la visibilité par référence d’animation. Sur PostgreSQL migré avec les gardes BUM et Stripe, au volume cible de 100 000 faits, la médiane dans le dépôt passe de 440 à 361 ms et les blocs en cache parcourus diminuent de 80 403 à 15 230 dans le plan mesuré. Le scénario de croissance étrangère au périmètre passe de 140 à 185 ms. Le regroupement testé pour le commerce augmente le coût dans plusieurs scénarios, ce qui conduit à limiter le changement à la commune. |
| Inscriptions sans jauge | Le parcours classique évite le comptage de capacité quand la jauge est absente. La lecture de la date, la première inscription, le verrou transactionnel et le rejeu sont vérifiés sur la base de test migrée. |

Déployer le backend compatible avant le frontend pour servir la nouvelle
recherche Coffrets. Les contrats par défaut couvrent les lectures d’un ancien
frontend. Les changements visibles concernent l’espace habitant. Les guides
Commerçant et Animation couvrent les fonctions de gestion et de validation,
dont les gestes de remise et de présentation du QR. Les jeux de démonstration
utilisent les règles et le schéma courants.

Les mesures navigateur sont consignées dans le dossier ignoré
`localeo-marketplace/test-results/visual-runs/` et les comparatifs PostgreSQL
dans `localeo-backend/.artifacts/`. Les captures locales ne donnent pas un p95
HTTP en hébergement ni un temps de rendu sur un réseau mobile réel.
Sur le jeu cible avec dix lecteurs et quarante mesures par périmètre, le
baromètre communal atteint un p95 de 4,27 s pour la garde et la lecture du
dépôt, dont 4,15 s cumulées en SQL. Le p95 d’attente d’une connexion par la
garde est de 97 ms. La qualification de capacité dépend d’un banc HTTP et
d’une charge représentative du déploiement.

Les 847 contrôles backend d’architecture et de couverture métier réussissent.
Les recettes ciblées vérifient également les contrats HTTP, les motifs de refus,
le retour depuis une fiche du programme et le repli si un module de jeu manque.
Les campagnes élargies ont rencontré des délais de montage, des sélecteurs
visuels se référant à d’anciens libellés et des seuils SQL dépassés dans les
mesures historiques. Le détail reste dans les rapports de chaque tentative.

## Préparation journalière du baromètre communal · 9 décembre 2026

La migration v361 ajoute la couverture journalière, les agrégats et le journal
d’invalidation. Les cinq tables dérivées sont classées techniques pour DEMO.
Le lecteur public applique la même visibilité, les mêmes sept jours de Paris
et le même seuil de publication. Les tests PostgreSQL comparent les lectures
brutes et préparées, y compris au changement d’heure, après une correction ou
un retrait, et pour une transaction qui se termine après la préparation.
Le cycle de réconciliation E87 prépare un jour clos par passage.
[Conception](localeo-live-adhesion-conception.md#810-baromètre-communal-journalier) ·
[Exploitation](../../exploitation/environnements/configurer-epic-73.md#baromètre-communal).

Les cinq cas PostgreSQL de projection, les 26 contrôles ciblés des lectures
publiques et les 848 contrôles d’architecture et de couverture métier passent.
Les 14 scénarios de compatibilité DEMO réussissent sur deux bases PostgreSQL
jetables, génération complète, instantané, restauration et reprise comprises.
Le rapport `tmp/demo-barometre-communal-20261209/results.xml` contient aussi
13 avertissements de réflexion SQLAlchemy.
Le contrôle exhaustif des profils E87 échoue aussi sur les modules de `HEAD`
avec 48 profils observés pour 49 attendus. La campagne élargie du registre
retrouve également cinq index ORM attendus avant ce lot.

Sur PostgreSQL 18 migré, le banc HTTP local utilise la garde de restauration,
le pool 5 + 5 et un client TCP dans un processus distinct. Le jeu 10N inclut
360 000 participants, 60 000 confirmations de tombola, 300 000 passages et
300 000 prestations répartis entre activité récente, historique et étrangère.
Les 300 réponses ont le même contenu et gardent `Cache-Control: no-store`.

| Lecteurs | Appels par version | p50 HTTP brut → préparé | p95 HTTP brut → préparé |
| --- | ---: | ---: | ---: |
| 1 | 30 | 384 → 42 ms | 511 → 50 ms |
| 10 | 120 | 1 254 → 369 ms | 2 056 → 707 ms |

À dix lecteurs, le débit passe de 6,25 à 23,61 réponses par seconde et le
p95 SQL de 1 998 à 306 ms. La lecture préparée exécute quatre requêtes SQL
avec la garde et évite l’agrégation des tables sources. L’amorce des sept
jours a demandé 2,74 s cumulés. Le repli sans couverture restitue les mêmes
chiffres dans les 40 réponses vérifiées. La première série concurrente
dépasse le budget de 500 ms au p95 HTTP.

Après la recette DEMO, trois blocs successifs de 120 appels à dix lecteurs
donnent le tableau suivant sur le même jeu, sans autre campagne en parallèle.
Les 360 réponses ont le même contenu et gardent `Cache-Control: no-store`.

| Bloc | p50 HTTP | p95 HTTP | Réponses par seconde | p95 SQL |
| --- | ---: | ---: | ---: | ---: |
| Préparé | 205 ms | 387 ms | 41,77 | 150 ms |
| Brut | 966 ms | 1 275 ms | 9,07 | 1 199 ms |
| Préparé | 224 ms | 505 ms | 35,53 | 226 ms |

Le gain se reproduit sur les deux blocs préparés. Le budget de 500 ms
est tenu sur un bloc. L’acquisition des connexions, garde comprise, atteint
respectivement 137, 26 et 184 ms au p95. Ces percentiles sont calculés séparément.

Sur `animation_participants`, trois blocs de 80 insertions en transactions
annulées donnent une médiane SQL de 2,129 ms avec le déclencheur, 1,162 ms
déclencheur désactivé et 1,335 ms avec le déclencheur rétabli. L’écart médian
observé est de 0,17 à 0,97 ms. La variation entre les lots de 1 000 lignes
ne permet pas d’isoler un coût reproductible de lot. Le banc confirme un
marqueur par jour et par transaction, y compris pour deux insertions le même
jour. Les mesures d’écriture excluent le `COMMIT` et la charge mixte.

Artefacts dans `localeo-backend/.artifacts/localeo-live-perf-http-20261209/`
pour le banc et `.artifacts/barometre-communal-journalier/` pour la parité.
Les chiffres relèvent du poste et du jeu locaux. Les optimisations concernent
la lecture habitant. Les gestes couverts par les guides Animation et
Commerçant restent des opérations de gestion, de validation et de remise.

## Démarrage mobile et chargement par écran · 10 décembre 2026

Découvrir et Mon carnet téléchargent la vue demandée en parallèle de la coque
sur un accès direct. Les fiches, les notifications, les lots et la récupération
du carnet ont leurs modules différés. L’en-tête, les badges et la navigation
accompagnent le chargement ou le repli d’une vue. Le découpage conserve la même
vue entre les volets de Découvrir pour laisser en place ses filtres et son
contexte de lecture. [Chargement et PWA](../epic-42-localeo-live/frontend-pwa.md#6-exigences-pwa).

Les mesures comparent les deux builds de production isolés sur Chromium 151,
à 390 × 844 px et à cache froid. Le banc mobile sert les fichiers compressés
directement sur une boucle locale et simule les API. Il effectue trois
ouvertures par écran et par version en alternant l’ordre des builds, avec
1,6 Mbit/s en réception, 0,75 Mbit/s en émission, 120 ms de latence et un CPU
ralenti quatre fois. Le service worker est bloqué pendant cette mesure. Le
délai s’arrête quand le contenu de la première carte est visible.

| Écran | JS/CSS gzip avant → après | Fichiers JS/CSS avant → après | Délai médian avant → après |
| --- | ---: | ---: | ---: |
| Découvrir | 421 485 → 303 489 octets | 28 → 57 | 7 517 → 6 914 ms |
| Mon carnet avec une participation | 421 485 → 274 191 octets | 28 → 47 | 6 390 → 5 826 ms |

Le nombre d’appels API observés est de cinq pour Découvrir et trois pour le
carnet dans les deux builds. Sur ce profil, la première carte apparaît environ
0,6 s plus tôt dans les deux écrans. Les premières séries avec interception des
requêtes locales ont donné des délais plus variables. L’installation prépare
davantage de fichiers publics. Son précache
passe de 43 à 145 ressources et de 715 347 à 783 618 octets gzip recalculés. La
recette installée vérifie le carnet local et l’ouverture hors ligne de
Découvrir et de la reprise du carnet quand ces deux écrans n’ont jamais été
visités. Le contrôle de panne vérifie que la navigation permet de quitter un
écran dont le téléchargement a échoué.
Un échec de chargement des notifications ouvertes en modale conserve aussi
l’écran de récupération du carnet. Fermer la modale rend le focus à la cloche.

La recette de continuité vérifie le suivi des six moteurs, le retour au
carnet, la messagerie et l’accès direct aux fiches. Le style de masquage
accessible est chargé par la coque et les styles de règlement et d’inscription
suivent leurs composants. Les contrôles ciblés du Passeport à 390 px, du
règlement et de la confirmation de tombola vérifient ces accès directs.
Neuf échecs de la campagne élargie se reproduisent sur le build de référence
avec les mêmes assertions du programme, du carnet ou des participations.
Les dix derniers scénarios ciblés passent dans la reprise du lanceur.

Les rapports locaux `test-results/demarrage-live-20261210-octets.json` et
`test-results/demarrage-live-20261210-mobile-direct.json` détaillent les
ressources et les mesures. Le lot porte sur les modules et la navigation habitant dans
Marketplace. Les écrans différés utilisent les contrats et validations
habituels. Les guides Animation et Commerçant concernent les parcours de
gestion, de validation et de remise.

## Installation et mise à jour de la PWA · 10 décembre 2026

Le service worker prépare jusqu’à six ressources simultanément à priorité
basse. Il reprend les fichiers compilés à empreinte par URL exacte depuis le
cache public versionné précédent. Le cache HTTP peut fournir les fichiers à
empreinte qui manquent à ce cache. Le réseau fournit les huit URL fixes.
En cas d’échec, le worker annule les transferts de la version candidate et
attend les écritures en cours avant de supprimer son cache. [Exigences PWA](../epic-42-localeo-live/frontend-pwa.md#6-exigences-pwa).

Sur trois premières visites de Découvrir dans Chromium avec le cache HTTP
actif, le serveur local partage 1,6 Mbit/s et 120 ms de latence entre la page
et le worker. Le contenu métier est simulé. Le précache passe de 145 à 86
requêtes ayant atteint le serveur et de 784 037 à 415 128 octets transférés.
Les 145 ressources sont présentes dans Cache Storage à l’activation. Le
contrôle du worker intervient en médiane à 9,73 s avec l’optimisation et
13,24 s sur la référence. La première carte est visible à 5,91 et 6,04 s
respectivement. Ces délais mesurent un scénario local sans installation
préalable. La série observe une demande de ressources de précache avant
l’affichage de la carte. Le délai de la carte reste du même ordre que celui
des témoins avec le worker bloqué.

La simulation d’une mise à jour change une ressource à empreinte de la
version installée. Les 137 fichiers versionnés identiques sont repris dans
la version candidate. Le précache passe de 146 à 9 requêtes réseau et de
784 083 à 88 759 octets transférés. Les neuf requêtes chargent la nouvelle
ressource et les huit URL fixes. Les deux versions préparent chacune leurs
146 ressources. La durée du cycle de détection est distincte du transfert.

Les rapports locaux `test-results/pwa-precache-comparatif-http.json` et
`test-results/pwa-precache-mises-a-jour.json` détaillent les requêtes, les
octets et les temps. Les 413 tests Node, les 22 tests serveur et les trois
scénarios navigateur ciblés passent. La recette ouvre des vues jamais visitées
hors ligne et confirme la reprise après une mise à jour interrompue, la reprise
du fichier versionné et l’activation explicite entre deux onglets. Le lot
concerne le transfert des fichiers publics de
la PWA habitant. Les guides Animation et Commerçant portent sur les gestes
de publication, de validation et de remise qui utilisent les accès métier
existants.

## Première page du carnet et des participations · 10 décembre 2026

Mon carnet et Mes participations présentent jusqu’à douze cartes locales
pendant la lecture des suivis. Une lecture groupée enrichit la fenêtre depuis
le tableau de bord. Mon carnet publie les résumés disponibles avant les
rattachements manquants et relit les cartes nouvellement rattachées. Mes
participations ouvre le détail personnel à la demande et pagine séparément
les inscriptions à retrouver. [Conception du chargement](localeo-live-adhesion-conception.md#chargement-des-listes-habitant--10-décembre-2026).

Le comparatif charge 1, 50 et 200 accès fictifs déjà rattachés, sur Chromium
mobile 390 × 844 avec une API locale à 40 ms de latence nominale. Trois
répétitions alternent la référence et le candidat, soit 36 navigations. Les nombres
ci-dessous comptent les requêtes à l’API avant stabilisation de la première
page, y compris les lectures communes de l’application. Le service worker est
bloqué pendant l’essai. Les écarts de charge du poste rendent les durées
d’affichage moins comparables que les nombres de requêtes.

| Accès locaux | Mon carnet, référence → candidat | Mes participations, référence → candidat |
| --- | --- | --- |
| 1 | 4 GET + 1 POST → 4 GET | 6 GET → 4 GET |
| 50 | 4 GET + 1 POST → 4 GET | 85 à 88 GET → 4 GET |
| 200 | 4 GET + 1 POST → 4 GET | 86 GET → 4 GET |

L’ancien Carnet engageait un rattachement de cinquante accès à 50 et à 200
entrées avant la lecture des résumés. Dans l’ancienne liste Mes participations,
la file saturait et 158 cartes sur 200 signalaient une actualisation indisponible.
Le candidat affiche douze cartes à 50 et 200 entrées, sans avertissement, et
effectue une lecture de tableau de bord pour cette fenêtre. La première carte
locale précède la réponse de cette lecture. Les quatre sentinelles ouvrent une
participation exacte, reviennent à sa carte et vérifient une carte clôturée.
Le rapport `test-results/comparatif-carnet-volume.json` détaille les mesures.

Le test de 200 accès suspend la lecture puis le rattachement et vérifie que les
cartes locales sont déjà visibles, que les résumés confirmés arrivent pendant
le rattachement et que sa confirmation déclenche une seule relecture ciblée.
Le test de 50 accès confirme que l’actualisation relit la fenêtre sans relancer
de rattachement. Les scénarios de refus, de retrait et de renouvellement borné
utilisent les décisions du backend simulé. Les 414 tests Node, les 22 tests
serveur et les 13 tests du lanceur navigateur passent. Le lot concerne le
chargement de la Marketplace habitant. Les guides Animation et Commerçant
portent sur les gestes de gestion, de validation et de remise.

La recette du carnet et des moteurs compte 34 succès sur 37 au premier
passage. La Chasse au trésor à 393 px passe à la reprise isolée après un délai
de chargement dépassé. La campagne couvre les six moteurs de suivi, les quatre
pages de parcours à 1280 px et le parcours Passeport commerçant à 390 px.
Le décalage de défilement de 41 px lors d’une actualisation à deux pages et
l’alignement du chevron pendant un échec de masquage à 200 % se reproduisent
aux mêmes valeurs sur le build de référence. Les résultats se trouvent dans
les exécutions `5Tp4wA` et `CUa2lK` du lanceur isolé.

La recette de Mes participations vérifie les trois volumes, la suppression
attestée, le refus, la reprise de l’inscription à distance et la pagination
d’une page de cinquante doublons. Elle ouvre la participation choisie,
conserve la page distante à son retour et vérifie la progression mise à jour
après le jeu par les deux chemins de retour. Le refus de présenter un QR et
l’arrivée tardive d’un QR restent couverts. Le premier passage `YJOGGi`
compte 29 succès sur 31. Les deux reprises à 320 et 390 px passent dans
`wPWHHR` après un délai de préparation dépassé et la vérification de la
position visible du bouton de retour.

## Première lecture de Mes lots · 10 décembre 2026

La lecture groupée publie les gains et tirages, puis partage la première page
des récompenses avec le badge. Le tableau de suivi peut encore attendre.
Avec un ancien serveur ou après un `503` de la lecture groupée, les lectures
séparées publient chaque source dès son succès. [Conception du chargement](localeo-live-adhesion-conception.md#84-chargement-live-et-ordonnancement--lp-12-à-15).

Sur Chromium mobile à 390 × 844 et avec des accès synthétiques, le banc
suspend la réponse du tableau de bord. Le gain confirmé, le tirage et le
badge sont visibles pendant cette attente.

| Accès enregistrés | GET groupé récompenses et tirages | GET de suivi en parallèle | POST de rattachement à l’ouverture |
| ---: | ---: | ---: | ---: |
| 1 | 1 | 1 | 0 |
| 50 | 1 | 1 | 0 |
| 200 | 1 | 1 | 0 |

Le test de rattachement part de 52 accès et d’un gain déjà visible. Le clic
envoie jusqu’à 50 preuves exactes en une requête. Le gain reste ouvert pendant
l’attente. Une liaison confirmée provoque une nouvelle lecture groupée de la
première page et rend le lien exact du nouveau gain. La recette vérifie aussi
la reprise avec une nouvelle installation, l’arrivée tardive d’un refus et le
retour depuis un gain avec une page de suivi supplémentaire.

Les 416 tests Node et les 22 tests serveur passent. Les 17 scénarios ciblés
passent sur le build final, dont la reprise isolée de la confirmation
« Marquer comme vu » après un délai de remontage dépassé. La campagne plus
large donne 27 succès sur 31. Les quatre écarts se reproduisent sur la
référence `YJOGGi`, pour la couleur du lien de participation aux trois
largeurs et le sélecteur d’état d’animation dans le carnet. Les rapports
navigateur sont dans les exécutions `PlBZLV`, `NY1jDJ` et `GXmckS` du
lanceur isolé, et `test-results/reference-lots-results.json` pour la référence.

Le lot porte sur les écrans habitant de Marketplace et les contrats de lecture
et de rattachement existants. Les guides Animation et Commerçant décrivent les
gestes de gestion, de validation et de remise. Les mesures caractérisent les
appels déclenchés dans un navigateur local avec une API simulée.

## Ouverture d’une participation · 10 décembre 2026

Le même lien enregistré vers un Passeport commerçant est ouvert dans Chromium
à 393 × 844 avec une API simulée et une installation déjà présente. Comparaison
de la référence `NY1jDJ` et du build final `hkK2Ww`. [Règles de chargement](localeo-live-adhesion-conception.md#84-chargement-live-et-ordonnancement--lp-12-à-15).

| Lecture à l’ouverture | Avant | Après |
| --- | ---: | ---: |
| Participation exacte | 2 | 1 |
| Fiche contextualisée | 1 | 1 |
| Fiche publique supplémentaire | 1 | 0 |
| **Total participation et fiche** | **4** | **2** |

Le tableau de bord reste hors du chemin d’un lien personnel. Dans le test
depuis la liste, la fiche contextualisée démarre pendant que la réponse
personnelle est suspendue. La recette couvre aussi un ancien carnet sans
identifiant d’animation, un identifiant devenu incorrect, la création de la
première installation pendant la lecture et deux inscriptions à une même
animation. Le retour annule la lecture précédente et restaure le focus.
Une nouvelle ouverture ou une actualisation explicite relit l’état du serveur.
Le rapport est dans `test-results/comparatif-ouverture-participation.json`.

Le lien e-mail actuel aboutit avec une lecture exacte, y compris le contact.
L’ancien format par identifiant d’animation conserve la résolution du token
suivie d’une lecture exacte. Le rechargement relit la participation depuis son
propre accès. La recette vérifie l’adresse du participant, l’historique de
navigation et le repli si l’adresse est absente.

Les 416 tests Node et les 22 tests serveur passent. La campagne
`LitOz8` couvre les six moteurs à 393 px, quatre détails de parcours à
1280 px et le parcours Passeport commerçant à 390 px. Elle compte 37 succès
sur 39. Les deux tests qui attendent un lien de gain Coffret ou Bon numérique
dans la participation échouent aux mêmes assertions sur la référence
`NY1jDJ`. Deux anciens scénarios de récupération attendent également la classe
et le libellé de boutons que la référence affiche déjà différemment.
Les échecs de référence sont consignés dans
`test-results/reference-opening-results.json`.

Les treize scénarios ciblés sont validés dans `hkK2Ww` et dans la reprise
`BInD7v`. Le scénario d’échanges sélectionne désormais la seconde inscription
par son identifiant, les deux cartes portant le titre de la même animation.
La réponse tardive de la première inscription reste isolée du nouvel échange.

Marketplace réutilise les contrats de lecture existants et les données de
démonstration courantes. La revue des guides Animation et Commerçant a porté
sur le suivi organisateur, la validation des passages et la remise des lots.
Le changement de cadence intervient à l’ouverture du parcours habitant.

## Fiche d’animation et pagination des coffrets · 10 décembre 2026

Live demande trois coffrets au plus sur la fiche publique et sur la fiche
contextualisée. **Voir tous les lots** charge la première page complète
quand l’aperçu est partiel. La recette ouvre le dernier coffret de la seconde
page, puis retrouve cette page et son focus dans les deux parcours. Elle
couvre aussi la liste embarquée des anciens serveurs, les lots libres,
le refus, l’annulation de la lecture et la reprise après un curseur périmé.
[Contrat de lecture](../epic-42-localeo-live/backend-api.md#fiche-danimation-et-pages-de-coffrets--10-décembre-2026).

Le banc `test_live_animation_detail_performance.py` utilise PostgreSQL 18
jetable et exécute les routes HTTP via ASGI, sérialisation incluse. Il mesure
des fiches avec 1, 10 et 50 partenaires et coffrets synthétiques, garde BUM
active et inscription de test sur la route contextualisée.

| Lecture avec 50 coffrets | Instructions SQL avant → après | Objets ORM Coffret avant → après | JSON avant → après |
| --- | ---: | ---: | ---: |
| Fiche publique | 13 → 9 | 100 → 0 | 14 318 → 8 853 octets |
| Fiche contextualisée | 17 → 13 | 100 → 0 | 14 522 → 9 057 octets |
| Page de 25 lots Coffrets | 3 par page | 0 par page | 3 181 octets |

À dix lecteurs, le dernier banc donne un p95 de **611, 490 et 613 ms** pour
l’aperçu public à 1, 10 et 50 coffrets. À 50, deux passages avec l’aperçu ont
mesuré **380 et 613 ms** côté public et **719 et 791 ms** côté contextualisé.
La référence donne respectivement **465 et 685 ms** au même volume.
La page de 25 lots atteint **262 ms** au p95 au dernier passage à dix lecteurs.
Le plafond de 12 instructions SQL est vérifié sur l’aperçu public. L’objectif
HTTP de 500 ms reste dépassé selon les scénarios. Les mesures ASGI utilisent
un pool local et la qualification de capacité hébergée reste ouverte.
Les distributions et temps SQL sont dans
`.artifacts/live-animation-detail-lp02/{reference,candidate,candidate-final}.json`.

La fiche complète historique conserve la pagination existante des lots
libres et la dotation embarquée des coffrets. Le producteur réutilise la garde
SQL sur toutes les références et les résultats des lectures bornées. Le
contrôle de parité porte notamment sur une promesse constituée d’espaces
Unicode dans un coffret situé au-delà de l’aperçu. Le backend refuse aussi
les curseurs d’une autre animation ou d’une autre configuration publiée.

Les 41 tests Python ciblés et les 848 contrôles d’architecture réussissent.
Le dernier passage PostgreSQL valide quatre scénarios ciblés, dont
les identifiants historiques, la reprise des lots libres et la visibilité
de la dotation entière. La campagne Playwright `BaDjfa` valide 27 scénarios,
dont les six moteurs et les quatre pages de parcours. La reprise `9XFx9a`
valide 17 scénarios ciblés, dont le retour à l’ancien serveur entre la
lecture de la fiche et l’ouverture de la page des lots. Les 418 tests Node
et 22 tests serveur Marketplace réussissent.

Les contrats E41 et E42 intègrent les paramètres optionnels. Les données
s’appuient sur les configurations publiées déjà stockées. Les guides
Animation et Commerçant ont été revus sur la préparation de la dotation,
la publication et la remise. Le changement de chargement intervient dans
la consultation habitant.

## Recherche d’animations de Découvrir · 10 décembre 2026

La première page avec total lit ensemble les clés de page et l’effectif du
périmètre visible. PostgreSQL compte avant la limite et hydrate au plus
`page_size + 1` animations. La recherche sans total s’appuie sur la même
sélection SQL et les pages suivantes réemploient le total porté par le curseur.
Lors d’une première demande de total en cours de navigation, le périmètre est
compté avant la borne du curseur, même quand la page est devenue vide. Les
tests PostgreSQL vérifient ces deux cas ainsi que l’exclusion d’une animation
du total et de la page dès qu’un de ses coffrets est bloqué par la garde BUM.
[Règles de la recherche](localeo-live-adhesion-conception.md#31-capacité-et-recherche-publique--la-05).

Le banc utilise les routes FastAPI réelles via Uvicorn local, PostgreSQL 18.3
jetable, un pool de dix connexions, les index v276/v304, la garde BUM active et
des pages de douze cartes. Une commune publiée contient 1 000 puis 10 000
animations synthétiques, sans dotations ni médias. Chaque série comprend
40 réponses après chauffe, à un ou dix lecteurs, sur les animations en cours
dont la fin prévue reste à venir. Les recherches avec texte demandent le total
comme Découvrir, sauf pour la comparaison dédiée sans total.

| Scénario | 1 000, 1 lecteur | 1 000, 10 lecteurs | 10 000, 1 lecteur | 10 000, 10 lecteurs | SQL avant → après |
| --- | ---: | ---: | ---: | ---: | ---: |
| Nom fréquent, avec total | 103/112 → 89/97 | 644/695 → 602/643 | 464/581 → 271/388 | 993/1 098 → 487/538 | 9 → 8 |
| Nom rare, avec total | 56/157 → 51/55 | 876/942 → 493/890 | 83/211 → 53/71 | 475/554 → 776/1 202 | 9 → 8 |
| Nom absent, avec total | 36/41 → 38/40 | 300/337 → 319/403 | 28/36 → 35/112 | 386/481 → 342/520 | 5 → 4 |
| Chargement sans texte | 72/74 → 55/69 | 814/832 → 705/729 | 188/243 → 132/154 | 965/1 012 → 501/524 | 7 → 7 |
| Nom fréquent, sans total | 91/248 → 59/59 | 655/1 006 → 709/835 | 227/230 → 242/362 | 659/761 → 797/872 | 8 → 8 |

Les cellules indiquent les p95/p99 HTTP en millisecondes. À 10 000 animations,
pour le nom fréquent avec total, les plans PostgreSQL cumulent **222 597 →
60 443 accès aux blocs en cache**, pour treize lignes de page avec la sentinelle.
À dix lecteurs, le p95 SQL cumulé passe de 894 à 347 ms. Le p95 d’acquisition
reste inférieur à 0,1 ms et celui de l’encodage JSON inférieur à 1 ms. Sur la
recherche rare, le plan de sélection et comptage utilise 49 blocs au lieu de
160 cumulés, avec un p95 HTTP plus élevé dans ce passage. Six plans alternés
sur le même corpus de 10 000 confirment la baisse du travail SQL pour le nom
fréquent sans total, de 114 221 à 60 441 accès de blocs en cache en médiane.
Le slot vide des animations en attente de clôture lit 7 puis 4 blocs sur
le même corpus de 10 000 animations. Le travail de comptage exact continue
de croître avec le périmètre de résultats visibles.

La répétition avec instrumentation de la projection mesure pour le nom
fréquent avec total à 10 000 animations et dix lecteurs un p95/p99 HTTP de
627/703 ms. Le p95 de projection est de 114 ms, SQL d’enrichissement inclus.
Le p95 de chargement sans texte est de 607 ms sur cette répétition. Celui
du nom fréquent sans total est de 645 ms.

La charge mixte répète 90 recherches fréquentes et 30 lectures de fiche avec
dix lecteurs. Une écriture locale de configuration publiée est tentée toutes
les demi-secondes après la précédente, et active le producteur de planning
dans la même transaction. Pour la recherche, le p95/p99 passe de **1 457/1 650
à 987/1 084 ms**. Le p95 des fiches passe de 304 à 555 ms. Celui des écritures
passe de 112 à 362 ms, pour 20 puis 9 écritures sur des séries de durée
différente. La répétition relève 1 089/1 230 ms pour la recherche, un p95
de 635 ms pour les fiches et de 372 ms pour onze écritures. La variabilité du
banc partagé et l’absence du middleware de production limitent la comparaison
des latences. Le seuil de dix SQL est
respecté sur les pages mesurées. Les seuils de 500 ms au p95 et 1 s au p99
restent dépassés selon les scénarios. La qualification LA-16 reste ouverte,
avec la tenue sur cinq minutes, les paliers 20/40 et les données de
participation, messages et dotations représentatives à mesurer.

Rejouer depuis le backend avec la base locale jetable indiquée par
`--postgres-test-url`. Le banc utilise le port HTTP local 8128 et enregistre
les distributions, volumes JSON et `EXPLAIN ANALYZE BUFFERS` dans
`.artifacts/live-search-http/`. Les rapports de comparaison se nomment
`reference.json`, `candidate-finale.json`, `reference-mixte.json` et
`candidate-projection.json`.

```powershell
$env:LOCALEO_LIVE_SEARCH_MIXTE = '1'
py -3.14 scripts/validation/test_isolated.py --postgres-test-url 'postgresql+psycopg://audit_test@127.0.0.1:55402/localeo_audit_test' tests/performance/test_live_search_http_performance.py -q
```

La livraison porte sur le backend et les preuves E73. Les guides Animation
et Commerçant ont été revus sur la publication et la visibilité. Le changement
intervient dans la lecture de Découvrir, avec les filtres, cartes et règles
visibles actuels. Les contrôles et les données réutilisent le schéma et les
producteurs v276/v304 existants.

Les 860 contrôles API et d’architecture et les huit tests PostgreSQL ciblés
réussissent. La suite PostgreSQL étendue a reproduit sur la référence un échec
de lieu courant et un échec de publication chez un adhérent. Le test de parité
de recherche couvre désormais séparément une animation encore publiée dont la
fin prévue est dépassée et une animation à l’état `TERMINEE`.

## Inscriptions avec jauge · 10 décembre 2026

Le prédicat d’ouverture des cartes de Découvrir, de la fiche publique et du
filtre historique cherche si la ligne située au rang du plafond existe, pour
les jauges de 1 à 1 000. Le parcours ordonné suit l’index existant sur
l’animation, la date d’inscription et l’UUID. Pour une jauge de trois places,
la troisième ligne établit que la jauge est atteinte. Pour les jauges
supérieures à 1 000, PostgreSQL peut regrouper les accès aux pages récemment
écrites en comptant les inscriptions de l’animation. Le seuil de 1 000 est
un choix de lecture SQL issu de la comparaison des plans à 1 000 et 10 000
inscrits. Le nombre d’inscriptions retenu pour la commande est calculé dans
sa transaction sous coordination.

Les huit tests PostgreSQL ciblés vérifient le plafond absent, le zéro historique,
le comptage d’une inscription conservée après anonymisation et la place libérée
par une suppression. Les tests de dernière place couvrent le parcours classique,
la tombola avec vérification d’adresse et l’inscription directe à la tombola.
Ils vérifient également la réouverture et la fermeture après attente d’un verrou.

Le banc utilise PostgreSQL 18 jetable et les routes FastAPI réelles via Uvicorn
local, avec les compteurs d’activité v283, la garde BUM active et un pool de dix
connexions. Chaque groupe comprend trois animations de la même commune, chacune
avec 0, 1 000 ou 10 000 inscriptions selon le groupe. Les scénarios couvrent
une jauge absente, une jauge à 3 et un plafond supérieur d’une place à l’effectif.
Le banc mesure les trois cartes ensemble et chaque fiche séparément, sur vingt
réponses après chauffe à un et dix lecteurs. Les écritures du scénario mixte
sont des insertions SQL isolées, avec un verrou de ligne pour les deux tentatives
de dernière place.
Les commandes réelles d’inscription sont vérifiées dans les tests PostgreSQL
métier. [Banc HTTP](../../../../localeo-backend/tests/performance/test_live_registration_capacity_performance.py).

Une première variante avec une limite seule a parcouru 33 000 lignes pour
une fiche sans inscription. L’ordre indexé ramène ce cas à zéro ligne
participante examinée. Pour la dernière place après 10 000 insertions,
le rejeu sur le même schéma mesure 265 blocs en cache avec le comptage et
10 065 avec le parcours ordonné, dont 10 000 vérifications de visibilité
dans la table. Après `VACUUM`, ces vérifications retombent à zéro et le
parcours ordonné utilise 104 blocs. La branche de comptage pour les grandes
jauges préserve le plan du décompte sur les données fraîchement écrites.

Les mesures finales à dix lecteurs donnent les p95/p99 HTTP suivants, en
millisecondes. La colonne des lignes examinées concerne la seule lecture de
jauge dans les plans PostgreSQL.

| Lecture | Inscrits par animation | Lignes examinées avant → après | p95/p99 avant → après |
| --- | ---: | ---: | ---: |
| Recherche, trois cartes | 0 | 0 → 0 | 605/741 → 725/906 |
| Recherche, trois cartes | 1 000 | 2 000 → 1 003 | 550/782 → 455/515 |
| Recherche, trois cartes | 10 000 | 20 000 → 10 003 | 883/1 118 → 575/685 |
| Fiche, sans jauge | 10 000 | 0 → 0 | 409/410 → 374/435 |
| Fiche, jauge de trois places | 10 000 | 10 000 → 3 | 598/663 → 441/461 |
| Fiche, une place disponible | 10 000 | 10 000 → 10 000 | 423/444 → 374/486 |

Sur la fiche avec jauge de trois places, le plan passe de 261 à 10 blocs en
cache et de 4,355 à 0,506 ms d’exécution. Sur la fiche à 10 001 places, le
plan de comptage visite 265 blocs en cache sur les deux versions. Le banc
vérifie huit instructions SQL par recherche et sept par fiche.

La charge mixte à dix lecteurs exécute 75 recherches et 25 lectures de fiche.
Le p95 recherche passe de 863 à 759 ms et celui de la fiche de 798 à 744 ms.
Les deux tentatives simultanées accordent exactement une inscription et le
total final atteint 10 001. La comparaison HTTP reste sensible à la charge du
poste partagé et porte sur des séries courtes. L’objectif de 500 ms au p95
reste dépassé dans certains cas. La qualification de capacité LA-16 reste
ouverte.

Rejouer depuis le backend sur une base locale jetable. Les rapports et plans
`EXPLAIN ANALYZE BUFFERS` sont conservés dans
`.artifacts/live-registration-capacity/`, notamment dans `reference.json`,
`candidate-final.json` et `rejeu-jauge-10k.json`.

```powershell
$env:LOCALEO_LIVE_REGISTRATION_RAPPORT = 'candidate-final'
py -3.14 scripts/validation/test_isolated.py --postgres-test-url 'postgresql+psycopg://audit_test@127.0.0.1:55402/localeo_audit_test' tests/performance/test_live_registration_capacity_performance.py -q
```

La livraison porte sur l’adaptateur PostgreSQL et les preuves E73. Les guides
Animation et Commerçant ont été relus sur la gestion du plafond, la suppression
d’une inscription et la validation commerçante. Le changement intervient dans
la lecture publique de la disponibilité. Le banc emploie les schémas et index
existants, avec des inscriptions synthétiques distinctes des données de
démonstration.

Les 873 tests de domaine, d’API et d’architecture réussissent.

## Recherche dans l’annuaire public · 10 décembre 2026

L’annuaire sélectionne les partenaires à partir des configurations publiées
des animations autorisées. Les deux tableaux de références suivent les règles
du catalogue. Le tableau historique s’ajoute au tableau courant uniquement
en l’absence de la clé `participation_migree`. La jointure retrouve les UUID
canoniques des commerces et le retrait s’applique à chaque paire
animation–commerce. Le curseur conserve l’ordre par nom et UUID.

La recette PostgreSQL couvre les doublons, les références mal formées et
non canoniques, le marqueur présent à `null` ou `false`, le retrait d’un
partenaire d’une seule animation, la garde BUM, les chasses et les partenaires
hors commune. La fiche de commerce relit le profil publié et son
rattachement par identifiant.

Le banc utilise PostgreSQL jetable et les routes FastAPI réelles via Uvicorn
sur boucle locale. Il compare 1 000 et 10 000 commerces avec les index v177,
v274 et v327. À 10 000, le jeu comprend huit communes, 282 animations et
6 760 partenaires visibles. Les séries couvrent la page de douze cartes,
le nom courant, rare ou absent, les filtres par commune et animation et
une page communale atteinte par curseur. Le banc relève le p95/p99 HTTP à
un ou dix lecteurs et le plan `EXPLAIN ANALYZE BUFFERS`. Le délai SQL du
banc vaut deux secondes pour limiter les séries en surcharge.
[Banc HTTP](../../../../localeo-backend/tests/performance/test_live_merchants_http_performance.py).

À 10 000 commerces, l’ancien plan de recherche globale rejette 1 755 872
paires animation–commerce et dure 6 504 ms lors de l’`EXPLAIN`. Pour un nom
courant, le même plan dure 1 649 ms et le filtre de nom seul prend 5,18 ms.
Le coût principal observé se trouve dans la recherche d’associations.

Le jeu intermédiaire de références contient l’identifiant d’animation, son
modèle et la référence textuelle. Sa matérialisation empêche le plan de
relire la table des commerces à chaque expansion JSON. Un rejeu sur le même
corpus mesure 6–10 ms en contrôle direct pour deux commerces candidats et
28–30 ms en lecture groupée. À 21 candidats, les plans sont proches. À 222
candidats, ils mesurent respectivement 140–166 et 31–37 ms. Le sondage de
treize candidats privilégie le contrôle direct jusqu’à douze correspondances.

Le tri borne la page avant les jointures du type de commerce et du profil
publié. L’essai groupé sans cette borne intermédiaire exécutait chacune de
ces jointures 6 760 fois pour produire une page de douze cartes.

| Lecture à 10 000 commerces | EXPLAIN SQL avant → après, ms | p95/p99 HTTP avant, ms | p95/p99 après, ms | p95/p99 au rejeu seul, ms |
| --- | ---: | ---: | ---: | ---: |
| Globale | 6 504 → 74 | 10 délais SQL sur 10 | 863/949 | 394/443 |
| Nom courant | 1 649 → 62 | 10 délais SQL sur 10 | 753/811 | 371/386 |
| Nom rare | 4 → 8 | 184/196 | 447/482 | 193/198 |
| Nom absent | 4 → 10 | 263/279 | 460/476 | 302/327 |
| Commune | 73 → 19 | 578/578 | 531/560 | 256/271 |
| Commune et nom | 79 → 17 | 399/413 | 480/522 | 237/251 |
| Animation | 102 → 20 | 942/958 | 473/512 | 206/220 |
| Animation et nom | 64 → 35 | 432/433 | 377/379 | 366/397 |
| Animation et commune extérieure | 16 → 16 | 339/358 | 205/215 | 428/448 |
| Page communale au rang 576 | 45 → 28 | 367/391 | 285/321 | 408/421 |

Les percentiles HTTP portent sur dix lecteurs. Le temps `EXPLAIN` indique
l’instruction de page à un lecteur, sur le premier passage. Le plan global
touche 5 214 blocs au lieu de 43 375 et limite la page à treize clés,
sentinelle incluse. L’index du type de commerce passe de 6 760 à une lecture
grâce à la réutilisation du type. La lecture du profil passe de 6 760 à treize.

Le rejeu du même code et du même protocole, sans autre contrôle en parallèle,
mesure 30,15 ms pour le plan global, avec les mêmes 5 214 blocs. Pour le nom
rare, le sondage prend 3,82 ms et l’instruction de page 4,29 ms. Les dix
scénarios à dix lecteurs atteignent alors les cibles de 500 ms au p95 et
1 s au p99. Le premier passage dépasse encore 500 ms dans plusieurs cas.
La qualification de capacité LA-16 reste ouverte.

Les pages comparables ont les mêmes identifiants dans le même ordre, y
compris les pages profondes aux rangs 72 et 576. Pour la recherche globale
à 10 000, le premier GET de référence dépasse le délai et la réponse
candidate est contrôlée par la liste attendue du jeu synthétique. Le banc
mesure deux SQL par page, ou trois avec le sondage du nom, et utilise des
profils vides avec configurations sans lots. Il passe par le routeur HTTP
local, avec la garde fiscale active.

Les **15 tests PostgreSQL ciblés** et les **865 contrôles d’API, de domaine
et d’architecture** réussissent. Les guides Animation et Commerçant ont été
revus sur la visibilité du profil et les parcours de gestion. Le changement
intervient dans la lecture de l’annuaire habitant. Les données synthétiques
du banc utilisent les schémas et index existants.

Rejouer depuis le backend sur une base jetable locale. Les rapports
`reference-{1000,10000}.json`, `candidate-final-{1000,10000}.json`,
`candidate-final-rejeu-10000.json` et le rejeu des sélectivités sont dans
`.artifacts/live-merchants-http/`.

```powershell
$env:LOCALEO_LIVE_MERCHANTS_RAPPORT = 'candidate-final'
py -3.14 scripts/validation/test_isolated.py --postgres-test-url 'postgresql+psycopg://audit_test@127.0.0.1:55402/localeo_audit_test' tests/performance/test_live_merchants_http_performance.py -q
```

### LA-16 et LP-16 — recherche publique en charge mixte, 11 décembre 2026

La recherche moderne contrôle l’existence d’un abonnement actif avec une
jointure latérale limitée à une ligne. Le planning est joint par identifiant
d’animation et sa ligne doit correspondre à la configuration publiée. Cette
forme évite de traiter les deux identifiants corrélés comme des clés de
jointure indépendantes. Les filtres de visibilité, l’ordre, le curseur et
le total exact sont évalués sur les mêmes faits. Le correctif utilise les
index existants et ne nécessite aucune reprise des données.

Le banc utilise l’application FastAPI et son middleware sur HTTP local,
Python 3.14.3 et PostgreSQL 18.3 sur le même poste Windows. Le pool partagé
par les lectures et les écritures compte dix connexions sans débordement,
avec une connexion d’observation séparée. Le jeu comprend 8 000 animations
dans la commune lue, 2 000 dans une autre commune, 100 000 participants et
1 000 commerces. La fiche de référence comporte dix partenaires et dix
lots. Le mélange inclut 40 % de recherches avec texte et total, 30 % de
recherches sans texte sans total, 20 % de fiches et 10 % d’annuaire communal.
Le générateur alterne inscriptions et validations à raison de deux
transactions par seconde et simule le traitement de la notification en base.
Les écritures passent directement par SQL. Le banc exerce les contraintes
et déclencheurs d’origine, notamment la maintenance des compteurs.

| Lecture, latences HTTP en ms | Référence p50 / p95 / p99 | Candidate p50 / p95 / p99 |
| --- | ---: | ---: |
| Recherche fréquente avec total | 865 / 1 856 / 2 763 | 543 / 981 / 1 415 |
| Recherche sans texte ni total | 888 / 1 905 / 2 945 | 540 / 997 / 1 360 |
| Fiche publique | 586 / 1 156 / 1 687 | 439 / 779 / 1 282 |
| Annuaire communal | 1 564 / 3 566 / 4 507 | 856 / 1 527 / 1 941 |

Sur cinq minutes à dix lecteurs, le débit passe de 2 932 à 4 822 réponses
HTTP 200 (+64 %). Les deux exécutions valident chacune 300 inscriptions
et 300 validations dans la fenêtre. Le p95 de ces transactions passe
respectivement de 598 à 351 ms et de 499 à 332 ms. Le p95 d’acquisition
d’une connexion passe de 88–123 à 54–59 ms selon la route. Aucun verrou
PostgreSQL n’apparaît dans les observations toutes les 0,5 s.

La sélection de la page avec total passe de 885 à 233 ms au p95 au niveau
du pilote SQL. Sur le corpus mixte, `EXPLAIN ANALYZE BUFFERS` confirme
45 408 → 18 748 blocs partagés et 68,0 → 47,5 ms pour cette instruction.
Sur un corpus distinct de 10 000 animations de la même commune, le plan
passe de 60 454 à 1 019 blocs et sa durée médiane de 76,8 à 38,8 ms.
Le temps HTTP couvre aussi les autres lectures, la projection, la
validation de la réponse et l’ordonnancement. L’annuaire reste le chemin
le plus lent. Son plan consulte 120 433 blocs dans les deux versions.
Il relit les paramètres de date pour chacune des 8 000 animations locales.
Le banc compte 9 instructions applicatives pour la recherche avec texte,
8 sans texte, 9 pour la fiche et 2 pour l’annuaire. Le sondage de connexion
du pool est mesuré dans l’acquisition et peut ajouter un `SELECT 1`.

À 20 lecteurs, le banc relève 225 réponses 200 et termine les 30 écritures
du palier. À 40 lecteurs, il relève 223 réponses 200, 13 réponses
`429 RECHERCHE_SATUREE` avec `Retry-After: 3` et une erreur de transport
`ReadError`. Aucun HTTP 500 ne survient. Le refus le plus lent est observé
à 5,87 s côté client. L’admission sans attente borne les demandes de
recherche actives par processus. Les autres routes et les écritures continuent
de partager le pool. Les délais de pool, SQL et verrou de toutes ces routes
restent à qualifier ensemble.

À dix lecteurs après le second palier, les 136 réponses de la première
fenêtre de dix secondes et les 975 réponses de la minute sont des HTTP 200.
Cette mesure commence après 3,68 s de vidange du palier. Le banc vérifie
les compteurs et les notifications après les 780 écritures candidates.
Le p95 de 500 ms et le p99 de 1 s sont dépassés en charge mixte et aucune
fenêtre de reprise n’atteint les deux seuils pour toutes les routes.
La qualification LA-16 et LP-16 reste ouverte. Le client et l’API
partagent le même processus Python. Son CPU moyen est de 0,98 puis
1,03 cœur et son pic de mémoire résidente de 700 puis 705 Mio, données
et instrumentation du banc comprises. Le profil de référence avec
2 vCPU/4 Gio pour chacune des deux instances reste à mesurer.

Le lot concerne la recherche publique Live, en dehors des gestes de
publication et de gestion couverts par les guides Animation et Commerçant
revus pour cette livraison. Les 20 tests PostgreSQL ciblés vérifient les
droits, la configuration publiée, les totaux et la pagination à 1 000 et
10 000 animations. Les 910 contrôles d’API, d’application et d’architecture
réussissent, dont le refus HTTP avant l’unité de travail et la réutilisation
de la place après la requête. Les opérations de recherche des deux
contrats OpenAPI documentaires correspondent à la génération hors ligne.

Rejouer les cinq minutes depuis le backend sur une base
`localeo_audit_test` jetable et dédiée. La variante candidate ajoute deux
paliers de 15 secondes à 20 et 40 lecteurs, puis 60 secondes à dix lecteurs.
Les rapports locaux `reference.json` et `candidate.json` sont produits dans
`.artifacts/live-mixed-capacity/`. Ils comprennent les plans SQL, les
statuts et durées HTTP, les écritures, l’acquisition des connexions et
l’échantillonnage des attentes PostgreSQL. Pour la référence, lancer la
version précédente avec `LOCALEO_LIVE_MIXED_RAPPORT=reference` et les
paliers désactivés.

```powershell
$env:LOCALEO_LIVE_MIXED_RAPPORT = 'candidate'
$env:LOCALEO_LIVE_MIXED_SATURATION = '1'
py -3.14 scripts/validation/test_isolated.py --postgres-test-url 'postgresql+psycopg://audit_test@127.0.0.1:55402/localeo_audit_test' tests/performance/test_live_mixed_capacity.py -q
```

### LP-08 et LP-16 — dates de l’annuaire communal, 12 décembre 2026

La liste communale ensembliste de l’annuaire lit les dates préparées par
v304. Le catalogue rattache chaque ligne à l’animation, à la configuration
publiée et à la commune de pilotage. Quand la ligne courante manque, la
requête reprend le calcul historique pour cette animation. Si la projection
échoue au contrôle des index, contraintes ou déclencheurs, l’annuaire utilise
la requête historique pour la demande entière. Les dates nulles, les droits
d’accès et les associations par territoire gardent leur sens. Le lot
réutilise le schéma et les index existants.

La comparaison rejoue deux fenêtres de cinq minutes à dix lecteurs avec
10 000 animations et deux écritures SQL par seconde. Elle utilise le même
banc HTTP local, le même pool de dix connexions et le même scénario
que la phase mixte du 11 décembre. Le client et l’API partagent un processus
Python sur le même poste que PostgreSQL. Les rapports
`annuaire-dates-reference.json` et `annuaire-dates-candidate.json` sont dans
`.artifacts/live-mixed-capacity/`. Les mesures de ce lot portent sur la
charge mixte à dix lecteurs.

| Mesure de l’annuaire | Référence | Projection |
| --- | ---: | ---: |
| HTTP p50 / p95 / p99 | 817 / 1 434 / 2 779 ms | 610 / 1 231 / 1 716 ms |
| SQL cumulé au p95, mesuré au pilote | 954 ms | 737 ms |
| Acquisition de connexion au p95 | 53 ms | 53 ms |
| `EXPLAIN ANALYZE BUFFERS` de la page, durée | 343,0 ms | 177,0 ms |
| Blocs partagés consultés par ce plan | 120 433 | 48 460 |
| Exécutions des sous-plans des paramètres de date | 48 000 | 0 |

Le contrôle de disponibilité porte le nombre d’instructions applicatives
de deux à trois par page dans ce banc avec la garde fiscale active.
Son plan isolé prend 0,56 ms et consulte 45 blocs. Le sondage de connexion
reste compté dans l’acquisition. Les deux passages ne montrent aucun verrou
dans les échantillons PostgreSQL espacés de 0,5 s.

Les deux passages terminent les 600 transactions prévues dans la fenêtre
et retrouvent les compteurs et notifications attendus. Le débit global
passe de 4 854 à 4 596 réponses HTTP 200. Le p95 des inscriptions monte de
323 à 504 ms, tandis que celui des validations passe de 314 à 313 ms.
Les trois autres routes ont aussi un p95 HTTP plus élevé. Ce rejeu laisse
ouverte la qualification de la latence des écritures et du débit global.
L’annuaire dépasse encore 500 ms au p95 et 1 s au p99. La qualification de
capacité sur le profil de référence reste ouverte.

Le diagnostic séparé compare les deux plans sur le même corpus de chaque
taille, avec trois répétitions par requête. Pour la première page, il
mesure 12 214 → 2 627 blocs à 1 000 animations et 120 475 → 48 476 blocs à
10 000. Dans les deux cas, la première page, le filtre par nom courant et
la page suivante donnent des réponses et des curseurs identiques. Les
plans sont conservés dans
`.artifacts/live-mixed-functional/annuaire-planning-n-{1000,10000}.json`.

Les 21 tests PostgreSQL ciblés passent, dont la pagination, la relecture
après changement de configuration, le repli sur ligne manquante et
producteur désactivé, la garde fiscale et les droits intercommunaux.
Les 864 tests d’architecture, de domaine, d’application et de contrat
passent également. Les guides Animation et Commerçant ont été revus sur
leurs gestes de gestion et de publication. Le changement de ce lot porte
sur la requête de l’annuaire habitant. Les producteurs de v304 et le
générateur de démonstration utilisent les mêmes contrats.

Rejouer les deux versions du backend avec le banc
`tests/performance/test_live_mixed_capacity.py` et la base locale jetable
indiquée dans la section précédente. Utiliser
`LOCALEO_LIVE_MIXED_RAPPORT=annuaire-dates-reference` puis
`LOCALEO_LIVE_MIXED_RAPPORT=annuaire-dates-candidate` et garder
`LOCALEO_LIVE_MIXED_SATURATION=0` pour ces deux fenêtres.
