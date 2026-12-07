# Captures du guide utilisateur Animation

## Régler les dossiers de fin — 7 décembre 2026

La [confirmation dans le dossier](dossier-fin-action-1280.png) montre où
indiquer le motif lorsqu’une attestation reste à faire. Le
[dossier clôturé automatiquement](dossier-fin-acquitte-1280.png) présente la
décision datée et le commentaire d’acquittement après confirmation de livraison.
Les captures proviennent de Localeo Animation sur la base `2c049c7` avec
l’évolution des dossiers de fin, dans Chromium avec une édition et des lots
fictifs.

Depuis `localeo-animation`, reproduisez le parcours à 1 280 et 390 px.

```powershell
$env:ANIMATION_TEST_DIST = 'tmp/cloture-guide-20261207/dist'
$env:ANIMATION_GUIDE_CAPTURE_ROOT = 'tmp/cloture-guide-20261207/captures'
$env:ANIMATION_GUIDE_ARTIFACTS = 'tmp/cloture-guide-20261207/recette'
node scripts/build-pwa-tests.mjs
node tests/browser/animation-guide.mjs --only=dossiers-fin --captures-only
```

Le scénario ouvre le dossier seul dans **À résoudre**, puis simule le retour
de confirmation de livraison et relit le motif dans **Tous les dossiers**.
Les deux captures à 1 280 px servent au PDF.

Les 43 pages ont été rendues et relues. Le sommaire mène aux 42 gestes.
Après synchronisation du PDF, un second build et le même scénario sans
`--captures-only` vérifient l’accès au clavier à 390 et 1 280 px. Le PDF
servi est identique au PDF canonique. Le lien reste accessible quand
l’assistance est indisponible.

## Lire le détail d’un coffret et ses envois — 7 décembre 2026

Le [détail du coffret à 1 280 px](fiche-express-coffret-1280.png) montre les
prestations, l’échéance, les actions disponibles et l’état du dernier e-mail à
l’ouverture. [L’historique des envois à 390 px](fiche-express-suivi-envois-390.png)
s’affiche après avoir choisi **Suivre les envois**, puis **Voir le message**.
Les données sont fictives.
Les captures proviennent du build local Animation sur la base `7f7da71` avec
l’évolution du détail du lot, Chromium et une API simulée.

Depuis `localeo-animation`, reproduisez le parcours dans un build isolé.

```powershell
$env:ANIMATION_TEST_DIST = 'tmp/fiche-express-lots-browser-dist-final'
$env:ANIMATION_BROWSER_ARTIFACTS = 'tmp/fiche-express-lots-browser'
New-Item -ItemType Directory -Path $env:ANIMATION_BROWSER_ARTIFACTS -Force | Out-Null
node scripts/build-pwa-tests.mjs
node tests/browser/lots-remises.mjs fiche-express
```

## Consulter les messages envoyés aux gagnants — 6 décembre 2026

Les derniers e-mails et SMS sont visibles dans le détail d’un lot de **Lots et
remises**. **Suivre les envois** donne le détail de chaque tentative. Les deux
captures utilisent le portail construit sur `50f2095` avec API fictive et le
suivi enrichi. [Détail du lot à 1280 px](suivi-messages-lot-1280.png) ·
[Historique des tentatives à 390 px](suivi-envois-detail-390.png).

Depuis `localeo-animation`, reproduisez les captures avec Chromium.

```powershell
$env:ANIMATION_TEST_DIST = 'tmp/trace-envois-ui-dist'
$env:ANIMATION_BROWSER_ARTIFACTS = 'tmp/trace-envois-ui-artifacts'
node scripts/build-pwa-tests.mjs
node tests/browser/lots-remises.mjs trace-envois
node tests/browser/draw-awards.mjs
```

## Annoncer un tirage après une clôture anticipée — 6 décembre 2026

La recette utilise une édition fictive clôturée le 21 novembre, dont le dernier
jour prévu était le 29 novembre. Le rendez-vous du 27 novembre est confirmé dans
**Clôture → Tirage → Date annoncée du tirage**. La confirmation et l’horaire
viennent du portail construit sur `50f2095` avec une API de recette.
[Capture à 1024 px](exploitation-tirage-cloture-anticipee-1024.png).

Depuis `localeo-animation`, reproduisez le cas avec les variables de capture
ci-dessous et `node tests/browser/animation-guide.mjs --only=exploitation-tirage-cloture-anticipee --captures-only`.

## Corriger une date de tirage annoncée — 6 décembre 2026

Le formulaire dans **Dossier → Informations → Date annoncée du tirage**
conserve la date saisie et affiche le motif du refus. La capture utilise le
build local Animation sur `50f2095` avec le correctif et une API fictive.
[Capture à 390 px](exploitation-tirage-390.png).

Depuis `localeo-animation`, reproduisez la capture avec Chromium.

```powershell
$env:ANIMATION_TEST_DIST = 'tmp/date-tirage-annonce-build'
$env:ANIMATION_GUIDE_CAPTURE_ROOT = 'tmp/date-tirage-annonce-captures'
$env:ANIMATION_GUIDE_ARTIFACTS = 'tmp/date-tirage-annonce-guide'
node scripts/build-pwa-tests.mjs
node tests/browser/animation-guide.mjs --only=exploitation-tirage --captures-only
```

## Traiter les résultats depuis Lots et remises — 6 décembre 2026

La [confirmation de l’annulation à 390 px](ouvrir-tirage-apres-annulation-390.png)
montre l’accès au tirage après le traitement du lot. Capture de l’interface
sur la base `b007c49` avec les changements de Lots et remises et une API
locale simulée. Depuis `localeo-animation`, précompiler avec
`node scripts/build-pwa-tests.mjs`, puis exécuter
`node tests/browser/lots-remises.mjs resultats-provisoires` avec
`ANIMATION_TEST_DIST` pointant sur le même répertoire de build.

## Valider un gagnant et suivre ses envois le 6 décembre 2026

La confirmation montre le choix des canaux dans **Clôture → Tirage au sort → Résultats du tirage**. L’historique montre les états et les actions de renvoi après **Suivre les envois**. Les deux vues utilisent les composants de l’application sur la base `a05edcf` avec les changements de validation individuelle, Chromium et une API fictive. [Confirmation à 1280 px](confirmation-gagnant-1280.png) · [Historique à 390 px](canaux-gagnant-390.png)

Depuis `localeo-animation`, exécuter `node tests/browser/draw-awards.mjs`. Le script enregistre les panneaux et le rapport dans `tmp/gagnants-ui-*`. Les deux images portent le même nom dans la sortie de recette et dans ce dossier.

La [consultation des coordonnées à 390 px](coordonnees-gagnant-390.png) a été capturée le 6 décembre 2026 avec la même recette Chromium sur la base `b007c49` et les changements de détail du gagnant. Ouvrir **Voir les coordonnées** dans un résultat **À valider** pour retrouver la vue. L’inscription et ses coordonnées sont fictives.

## Modifier les dates, les inscriptions ou la capacité le 5 décembre 2026

Le [formulaire de réglage](modifier-parametres-1024.png) montre une capacité et
son commentaire avant enregistrement dans **Dossier → Informations → Dates,
inscriptions et capacité**. La capture utilise le build local Animation sur
`fca5121` avec l’évolution E85, Chromium et une API fictive.

```powershell
$env:ANIMATION_TEST_DIST = 'tmp/e85-dates-dossier-20261205/build-final'
$env:ANIMATION_GUIDE_CAPTURE_ROOT = 'tmp/e85-dates-dossier-20261205/captures-finales'
$env:ANIMATION_GUIDE_ARTIFACTS = 'tmp/e85-dates-dossier-20261205/recette-guide-finale'
node scripts/build-pwa-tests.mjs
node tests/browser/animation-guide.mjs --only=exploitation --captures-only
```

Le guide reprend les 278 derniers pixels de hauteur de `exploitation-1024.png`
sous le nom `modifier-parametres-1024.png`, avec la capacité, le commentaire et
le bouton d’enregistrement.

## Préparer et modifier la remise d’un lot externe le 4 décembre 2026

Le build local Animation sur `c274fe9` avec l’évolution E73 utilise des lots
fictifs. Le [formulaire de création](lot-libre-1024.png) montre les champs
de remise facultatifs dans **Préparation → Lots**. La [liste globale](lots-remises-recherche-1024.png)
est recadrée sur le titre, la recherche et les filtres. La [modification du retrait](modifier-remise-externe-1280.png)
est recadrée sur les champs et leur enregistrement, dans **Dossier →
Informations → Configuration publiée → Lots** d’une animation clôturée.

Depuis `localeo-animation`, reproduisez les captures avec Chromium et les
réponses d’API fictives.

```powershell
$env:ANIMATION_TEST_DIST = 'tmp/guide-lots-externes-20261204/build-captures'
$env:ANIMATION_GUIDE_CAPTURE_ROOT = 'tmp/guide-lots-externes-20261204/captures'
$env:ANIMATION_GUIDE_ARTIFACTS = 'tmp/guide-lots-externes-20261204/recette-captures'
node scripts/build-pwa-tests.mjs
node tests/browser/animation-guide.mjs --only=lot-libre,lots-remises --captures-only

$env:ANIMATION_TEST_DIST = 'tmp/e73-stock-externe-build'
$env:DOTATION_TEST_DIST = $env:ANIMATION_TEST_DIST
$env:ANIMATION_BROWSER_ARTIFACTS = 'tmp/e73-stock-externe-handoff'
node scripts/build-generation-tests.mjs
node tests/browser/dotation.mjs handoff-closed
```

Les cadrages du PDF conservent la largeur des captures. Retenez les 121
premiers pixels verticaux de `lots-remises-1024.png` et les pixels 146 à 418
de `remise-externe-1280.png`.

## Programmer une actualité le 4 décembre 2026

La [saisie du jour et de l’heure de publication](programmer-actualite-1024.png)
provient de l’application Animation sur la base `659fb19` avec l’évolution
horaire. Chromium ouvre **Dossier → Communication → Actualités** dans le
build local, avec une animation et une actualité fictives.

```powershell
$env:ANIMATION_TEST_DIST = 'tmp/e41-horaire-guide-build'
$env:ANIMATION_GUIDE_CAPTURE_ROOT = 'tmp/e41-horaire-guide-captures'
$env:ANIMATION_GUIDE_ARTIFACTS = 'tmp/e41-horaire-guide-browser'
node scripts/build-pwa-tests.mjs
node tests/browser/animation-guide.mjs --only=programmer-actualite --captures-only
```

## Consulter les réponses d’une tombola le 3 décembre 2026

Le build local d’Animation sur `5a897f7` avec l’évolution E74 utilise une
tombola fictive. Les captures montrent le [total provisoire](eligibles-tombola-1280.png)
et la [réponse dans le détail](reponse-tombola-390.png). Les deux images
proviennent des éléments affichés dans l’application.

```powershell
$env:ANIMATION_TEST_DIST = 'tmp/e74-suivi-reponses-build-final'
$env:ANIMATION_BROWSER_ARTIFACTS = 'tmp/e74-suivi-reponses-navigateur-final'
node scripts/build-pwa-tests.mjs
node tests/browser/public-tombola.mjs
```

## Fermer les participations et supprimer une inscription le 3 décembre 2026

[Clôture des participations](cloture-anticipee-1024.png) montre la revue
et la confirmation dans **Dossier → Informations**, avec l’effet d’une
fermeture anticipée. [Dates, inscriptions et capacité](dates-dossier-1024.png)
montre l’entrée de clôture à côté du réglage des dates.
[La confirmation de suppression](participant-suppression-390.png) présente
l’inscription et sa référence avant la décision. Les captures viennent du
portail Animation `5a897f7` avec le correctif local, sous Chromium avec
des données fictives sur un port local.

```powershell
$env:ANIMATION_TEST_DIST = 'tmp/e85-dossier-actions-build'
$env:ANIMATION_GUIDE_CAPTURE_ROOT = 'tmp/e85-dossier-guide/captures'
$env:ANIMATION_GUIDE_ARTIFACTS = 'tmp/e85-dossier-guide/browser'
node scripts/build-pwa-tests.mjs
node tests/browser/animation-guide.mjs --only=cloture,cloture-anticipee,exploitation,participant-suppression --captures-only
```

Le guide reprend `exploitation-1024.png` sous le nom
`dates-dossier-1024.png` pour identifier l’édition de cette capture.

## Repérer le bouton d’actualisation le 2 décembre 2026

Sur la base Animation `56ee12d` avec le correctif local, les captures
montrent l’icône d’actualisation dans
[les propositions du Juste Prix](juste-prix-produits-1024.png),
[le visuel de l’animation](visuel-animation-1280.png),
[les tirages à venir](tirages-a-venir-1280.png) et
[le panneau de période du pilotage](pilotage-indicateurs-1024.png).
Les recettes utilisent Chromium et une API synthétique sur port local.

```powershell
$env:ANIMATION_TEST_DIST = 'tmp/actualisation-gestion-guide-build'
$env:ANIMATION_GUIDE_CAPTURE_ROOT = 'tmp/actualisation-gestion-guide-captures'
New-Item -ItemType Directory -Force -Path $env:ANIMATION_GUIDE_CAPTURE_ROOT | Out-Null
node scripts/build-pwa-tests.mjs
node tests/browser/juste-prix-products.mjs --guide-captures
$env:ANIMATION_VISUAL_GUIDE_ONLY = '1'
$env:ANIMATION_VISUAL_MANIFEST = '../localeo-backend/app/infrastructure/animation_locale/assets/visuels_modeles/manifest.json'
node tests/browser/flyer-navigation.mjs
node tests/browser/tirages-global.mjs
node tests/browser/dashboard-pilotage-guide.mjs
```

Les scripts Visuel et Tirages indiquent leurs propres dossiers de capture.
Les autres images sont produites dans le dossier spécifié ci-dessus.

## Suivi et renvoi des emails le 1er décembre 2026

Les captures ont été réalisées dans Localeo Animation sur la base
`a3e9ed5` avec l’évolution locale, un build PWA synthétique et des adresses
fictives. [Détail du participant](participant-email-390.png) montre le statut
et l’action pour l’email d’inscription.
[Invitations](invitations-email-390.png) présente l’adresse utilisée, l’échec
du dernier envoi et le renvoi disponible pour une demande en attente.

Depuis `localeo-animation` :

```powershell
$env:ANIMATION_TEST_DIST = 'tmp/email-inscription-invitation-guide-dist'
$env:ANIMATION_GUIDE_CAPTURE_ROOT = 'tmp/email-inscription-invitation-captures'
$env:ANIMATION_GUIDE_ARTIFACTS = 'tmp/email-inscription-invitation-browser'
node scripts/build-pwa-tests.mjs
node tests/browser/animation-guide.mjs --only=invitations-email,participant-email --captures-only
```

## Ouvrir les suivis depuis le tableau de bord le 1er décembre 2026

[Suivi de l’activité](pilotage-suivi-1024.png) montre les quatre liens et
l’accès aux interventions du jour de la commune fictive. La capture utilise Chromium à
1 024 px et le portail construit depuis `916a07f` avec l’évolution locale. Les
compteurs de l’exemple valent 4, 12, 2 et 3. La recette vérifie aussi la lecture
des liens et des chiffres à 390 px, avec une API simulée et un port local
éphémère.

```powershell
$env:ANIMATION_TEST_DIST = 'tmp/guide-suivi-dashboard-build-20261201'
$env:ANIMATION_GUIDE_CAPTURE_ROOT = 'tmp/guide-suivi-dashboard-20261201/captures'
$env:ANIMATION_GUIDE_ARTIFACTS = 'tmp/guide-suivi-dashboard-20261201/capture'
node scripts/build-pwa-tests.mjs
node tests/browser/animation-guide.mjs --only=pilotage-suivi --captures-only
```

## Repérer les compteurs du menu le 6 décembre 2026

[Les extraits du menu](compteurs-menu-1280.png) proviennent du portail
construit depuis `1a27f27` avec le nouveau compteur. La capture sous Chromium
à 1 280 px montre la ligne **Animations** et les trois lignes de **Suivre
l’activité** qui portent une pastille. La pastille **Lots et remises** affiche
15 pour 12 retraits externes et 3 lots à valider. Les données sont fictives.
Le banc vérifie aussi les pastilles dans le tiroir **Plus** sur
téléphone et leur disparition à zéro. Il utilise un port local éphémère.

```powershell
$env:ANIMATION_TEST_DIST = 'tmp/guide-compteurs-navigation-build-capture-20261206'
node scripts/build-pwa-tests.mjs
node tests/browser/navigation-counts.mjs
```

Les coordonnées de `rapport.json` repèrent les lignes dans `menu-bureau.png`.
Le montage place les trois lignes autour d’**Animations** à gauche et les
lignes de **Tirages** à **Messages habitants** à droite. Les marges blanches
encadrent les extraits dans la page du guide.

## Afficher le code du jour sur place le 1er décembre 2026

[Le code du jour](code-du-jour-1024.png) apparaît dans **Vue d’ensemble**
d’une tombola publique en cours configurée pour une inscription sur place.
La capture provient du portail construit depuis `e3b5c72` avec l’évolution
locale. Elle montre un code fictif, sa date en heure de Paris et l’action
**Actualiser le code**. Le banc utilise une API simulée et ouvre un port
local éphémère. Il vérifie l’accès à 1 024 et 390 px.

```powershell
$env:ANIMATION_TEST_DIST = 'tmp/e85-code-guide-dist'
$env:ANIMATION_GUIDE_CAPTURE_ROOT = 'tmp/e85-code-guide/captures-guide'
$env:ANIMATION_GUIDE_ARTIFACTS = 'tmp/e85-code-guide/recette-capture-guide'
node scripts/build-pwa-tests.mjs
node tests/browser/animation-guide.mjs --only=code-du-jour --captures-only
```

## Ouvrir les sous-vues de la fiche le 1er décembre 2026

Les captures proviennent de Chromium sur le portail construit depuis
`e3b5c72` avec l’évolution locale. Les données sont fictives et chaque banc
ouvre un serveur local sur un port éphémère.

- [Dates, inscriptions et capacité](exploitation-1024.png) montre les trois
  sous-vues de **Configuration publiée** dans **Dossier → Informations**.
  [La vue Règles](configuration-publiee-1024.png) montre le titre et le fil
  d’accès. [Sur téléphone](configuration-publiee-390.png), **Rubriques du dossier**
  montre la sélection. [Le panneau replié](dossier-replie-1024.png) donne
  accès aux conversations depuis l’icône **Communication**.
- [Les liens et QR](supports-diffusion-1024.png), [les participants](suivi-1280.png)
  et [le bilan provisoire](bilan-1024.png) montrent les titres des vues dans
  leur contexte. Le tableau des participants est cadré à 1 280 px avec le
  panneau replié.
- [Terrain sur téléphone](preparation-mobile-detail-390.png) se trouve sous
  **Commerces et terrain** dans la préparation d’une chasse au trésor.

Depuis `localeo-animation`, reproduire les écrans à 1 024 et 390 px, puis
reprendre les captures relues dans ce dossier. Le banc de la chasse produit
`guide-preparation-mobile-detail-390.png`.

```powershell
$env:ANIMATION_TEST_DIST = 'tmp/e85-tree-guide-dist'
$env:ANIMATION_GUIDE_CAPTURE_ROOT = 'tmp/e85-tree-guide/captures-finales'
$env:ANIMATION_GUIDE_ARTIFACTS = 'tmp/e85-tree-guide/recette-navigation-finale-2'
node scripts/build-pwa-tests.mjs
node tests/browser/animation-guide.mjs --only=suivi,bilan,supports-diffusion,exploitation,configuration-publiee --captures-only
$env:ANIMATION_BROWSER_ARTIFACTS = 'tmp/e85-tree-guide/chasse-finale'
$env:HUNT_GUIDE_CAPTURE_ONLY = '1'
node tests/browser/hunt-guided-workflow.mjs
Remove-Item Env:HUNT_GUIDE_CAPTURE_ONLY
```

## Ouvrir les vues du panneau latéral le 1er décembre 2026

Les captures ont été prises dans Localeo Animation sous Chromium à 1 024 et
390 px sur la base `a1fca4f` avec la navigation latérale de la fiche. La vue
des participants est cadrée à 1 280 px avec le panneau replié.
Les noms, inscriptions et réponses API sont fictifs. Le banc ouvre un
serveur local sur un port éphémère.

- [La revue](navigation-edition-1024.png) montre les trois rubriques et la
  frise. [Le reçu](recu-publication-1024.png) montre une édition publiée
  avant son démarrage et le lien **Consulter les inscriptions**.
- [Les liens de diffusion](supports-diffusion-1024.png) montrent la
  préparation des supports. [Les participants](suivi-1280.png) montrent
  le suivi et le bilan provisoire pendant le jeu.
- [La gestion des dates](exploitation-1024.png) s’ouvre au premier passage
  dans **Dossier** si le gestionnaire dispose de l’accès. Le panneau donne
  directement accès aux autres vues. [Replié](dossier-replie-1024.png), il
  présente les icônes de groupe. [Sur téléphone](exploitation-390.png),
  **Rubriques du dossier** ouvre les entrées disponibles.
- [La confirmation](cloture-390.png) expose les conséquences de la clôture.
  Dans [Suivi de l’édition](suivi-apres-cloture-1024.png), les raccourcis
  donnent accès aux participants, aux validations, aux événements et au
  [bilan provisoire](bilan-1024.png) de l’édition déjà clôturée.

Depuis `localeo-animation`, reconstruire le portail et produire les captures
dans un dossier distinct. La recette vérifie les accès avant démarrage,
depuis Dossier et après clôture. Elle suit notamment l’accès direct à
**Messages habitants** et la reprise de cette vue après un retour à Dossier.

```powershell
$env:ANIMATION_TEST_DIST = 'tmp/e85-guide-panneau-dist'
$env:ANIMATION_GUIDE_CAPTURE_ROOT = 'tmp/e85-guide-panneau/captures'
$env:ANIMATION_GUIDE_ARTIFACTS = 'tmp/e85-guide-panneau/recette-captures'
node scripts/build-pwa-tests.mjs
node tests/browser/animation-guide.mjs --only=publication,recu-publication,supports-diffusion,suivi,exploitation,cloture,bilan,remise,lot-libre --captures-only
```

Après vérification des cadrages, reprendre les images dans ce dossier.
Générer le PDF, rendre ses pages et synchroniser sa copie embarquée.
Reconstruire le portail pour vérifier le fichier réellement servi et ses
deux accès dans l’application.

```powershell
py -3.14 scripts/generate-animation-guide.py --preview-dir tmp/e85-guide-panneau/apercu
npm run guide:sync
npm run guide:check
node scripts/build-pwa-tests.mjs
$env:ANIMATION_GUIDE_ARTIFACTS = 'tmp/e85-guide-panneau/recette-acces'
node tests/browser/animation-guide.mjs --access-only
```

## Ajouter une question et corriger la réponse publiée le 3 décembre 2026

La [capture du formulaire de création](question-qualification-1280.png)
montre les réglages et la plage de réponses acceptées dans **Informations**.
La [capture de correction](modifier-reponse-publiee-1280.png) montre la
réponse en vigueur, la nouvelle valeur et le motif dans **Configuration
publiée → Information**. Le banc utilise les API fictives de la recette E74
et le portail construit depuis `e7f759f` avec l’évolution locale. Les captures
sont cadrées sur le bloc **Question de qualification**.

```powershell
$env:ANIMATION_TEST_DIST = 'tmp/e74-correction-reponse-build-03'
$env:ANIMATION_BROWSER_ARTIFACTS = 'tmp/e74-correction-reponse-navigateur-04'
node scripts/build-pwa-tests.mjs
node tests/browser/public-tombola.mjs
```

## Choisir le public et la difficulté le 30 novembre 2026

La [capture du brief](chasse-public-difficulte-1280.png) montre les listes de
l’étape **Mission & règles** après la sélection du public et de la difficulté.
Le banc utilise des données fictives et le portail construit depuis `2dc262b`
avec les modifications locales. Il produit les captures `hunt-brief-choices`
à 1 280 et 390 px.

```powershell
$env:ANIMATION_TEST_DIST = 'tmp/hunt-brief-choices-20261130/generation-build-final'
$env:ANIMATION_BROWSER_ARTIFACTS = 'tmp/hunt-brief-choices-20261130/generation-report-final'
node scripts/build-generation-tests.mjs
node tests/browser/generation-preparation.mjs
```

## Suivre les emails d’invitation le 30 novembre 2026

La [ligne d’invitation](invitations-email-390.png) montre sur téléphone le
destinataire de la relance et son état **Échec temporaire**. Le commerce reste
**En attente** de réponse. Le banc utilise des adresses fictives et le portail
construit depuis `b2192f1` avec l’évolution locale du suivi des emails. Il
produit aussi les vues à 1 024 et 1 280 pixels et vérifie l’actualisation au
clavier, les filtres et le texte à 200 % sur un écran de 320 pixels.

```powershell
$env:ANIMATION_TEST_DIST = 'tmp/suivi-email-invitations-20261130/browser-dist'
$env:ANIMATION_GUIDE_CAPTURE_ROOT = 'tmp/suivi-email-invitations-20261130/captures-finales'
$env:ANIMATION_GUIDE_ARTIFACTS = 'tmp/suivi-email-invitations-20261130/recette-finale'
node scripts/build-pwa-tests.mjs
node tests/browser/animation-guide.mjs --only=invitations-email --captures-only
```

## Saisir un lot libre pendant la création le 30 novembre 2026

La [saisie du lot et l’ordre d’attribution](creation-lot-libre-1280.png)
montrent l’étape **Dotation** d’une Tombola publique. Le scénario `confirmed`
utilise les réponses API fictives du banc de création, avec le portail construit
depuis la base `bb96ec4` et l’évolution locale E85 de la saisie des lots libres.
Le cadrage `creation-lot-libre-guide-1280.png` montre les champs et l’aperçu
après la saisie de deux exemplaires du même lot. Le banc produit aussi les vues
complètes à 1280 et 390 pixels.

```powershell
$env:ANIMATION_TEST_DIST = 'tmp/lot-libre-guide-build'
$env:ANIMATION_BROWSER_ARTIFACTS = 'tmp/lot-libre-guide-captures'
node scripts/build-pwa-tests.mjs
node tests/browser/po-creation-continuite.mjs
```

## Sélectionner au moins un commerçant le 30 novembre 2026

La [sélection des commerçants](selection-reseau-creation.png) indique qu’un seul
commerçant suffit pour continuer. Les noms et les données API sont fictifs.
La recette utilise le portail construit depuis la base `bb96ec4` avec
l’évolution E85 du seuil. Le scénario `merchant-network` produit le cadrage
`network-guide-1280.png` repris dans le guide.

```powershell
$env:ANIMATION_TEST_DIST = 'tmp/minimum-commercants-20261130/recette-build'
$env:ANIMATION_BROWSER_ARTIFACTS = 'tmp/minimum-commercants-20261130/captures-creation'
node scripts/build-generation-tests.mjs
node tests/browser/po-creation-continuite.mjs
```

## Vérifier le numéro de retrait d’un lot externe le 29 novembre 2026

Le formulaire de confirmation montre **Numéro de retrait** avec la valeur
fictive `00123456` sur [ordinateur](remise-1024.png) et sur
[téléphone](remise-390.png). L’encart indique d’attendre la confirmation à
l’écran avant de remettre le lot. Le portail est construit depuis la base
Animation `a1b52cf` avec les modifications locales de remise. Les réponses API
sont synthétiques et la capture est prise avant la confirmation.

```powershell
$env:ANIMATION_TEST_DIST = 'tmp/numero-retrait-guide-20261129/confirmation-build'
$env:ANIMATION_GUIDE_CAPTURE_ROOT = 'tmp/numero-retrait-guide-20261129/confirmation-captures'
$env:ANIMATION_GUIDE_ARTIFACTS = 'tmp/numero-retrait-guide-20261129/confirmation-capture-report'
node scripts/build-pwa-tests.mjs
node tests/browser/animation-guide.mjs --only=remise --captures-only
```

## Pictogrammes communs du 28 novembre 2026

Les captures de cette édition proviennent du portail construit sur la base
`4c5aa96` avec les sprites communs. Les données et réponses API sont fictives.
La recette utilise Chromium sur un port local éphémère.

Depuis `localeo-animation`, reproduire les écrans de gestion et le Pilotage
dans des dossiers de travail.

```powershell
$env:ANIMATION_TEST_SUPPORT = 'true'
$env:ANIMATION_TEST_DIST = 'tmp/iconographie-20261128/guide-capture-build'
$env:ANIMATION_GUIDE_CAPTURE_ROOT = 'tmp/iconographie-20261128/guide-captures'
$env:ANIMATION_GUIDE_ARTIFACTS = 'tmp/iconographie-20261128/guide-capture-report'
node scripts/build-generation-tests.mjs
node tests/browser/animation-guide.mjs --captures-only
$env:ANIMATION_GUIDE_ARTIFACTS = 'tmp/iconographie-20261128/pilotage-capture-report-'
node tests/browser/dashboard-pilotage-guide.mjs
```

Les cadrages spécialisés reprennent les scénarios de création et choix des
commerces (`po-creation-continuite.mjs`), de préparation mobile
(`hunt-guided-workflow.mjs`, `HUNT_GUIDE_CAPTURE_ONLY=1`), de produits du Juste
Prix (`juste-prix-products.mjs --guide-captures`), de visuel
(`flyer-navigation.mjs`, `ANIMATION_VISUAL_GUIDE_ONLY=1` avec le manifeste des
modèles), de messages (`communication-communale.mjs`) et de tirages
(`tirages-global.mjs`) sous `tests/browser/`. Les commandes complètes et les
correspondances des fichiers sont détaillées dans leurs rubriques ci-dessous.

## Repérer le visuel d’une animation le 28 novembre 2026

La [liste sur ordinateur](liste-animations-1024.png) montre une édition
illustrée et une édition qui affiche **Aucun visuel**. La
[liste sur téléphone](liste-animations-390.png) et
[l’arrivée dans Animations](accueil-animations-390.png) montrent la miniature
à gauche du titre et la prochaine action.

Les captures proviennent du portail construit depuis la base `6ab648c` avec
l’évolution E85. L’API simulée de Valmont sert une vignette carrée tirée du
visuel modèle **Vitrines de fête**. Depuis Animation, utiliser un build et
des sorties isolés sur un port local éphémère.

```powershell
$env:ANIMATION_TEST_DIST = 'tmp/visuel-liste-qa/build-v2'
$env:ANIMATION_GUIDE_ARTIFACTS = 'tmp/visuel-liste-qa/guide-capture-v2'
$env:ANIMATION_GUIDE_CAPTURE_ROOT = 'tmp/visuel-liste-qa/captures-v2'
node scripts/build-pwa-tests.mjs
node tests/browser/animation-guide.mjs --only=liste-animations --captures-only
```

## Retrouver les lots de plusieurs animations le 27 novembre 2026

Le geste « Retrouver les lots et rappeler les bénéficiaires » utilise la
[capture sur ordinateur](lots-remises-1024.png). Elle montre la recherche,
le bouton **Filtres**, le périmètre actif et le premier lot. La
[capture sur téléphone](lots-remises-390.png) présente les mêmes repères.

Les captures proviennent du portail Animation construit depuis la base
`7e936e4` avec le correctif local et des réponses API fictives. Depuis Animation,
la recette écrit les captures et le relevé des requêtes dans un dossier local.

```powershell
$env:ANIMATION_TEST_DIST = 'tmp/lots-table-final-layout'
$env:ANIMATION_GUIDE_ARTIFACTS = 'tmp/lots-table-guide-final'
$env:ANIMATION_GUIDE_CAPTURE_ROOT = $env:ANIMATION_GUIDE_ARTIFACTS
node scripts/build-pwa-tests.mjs
node tests/browser/animation-guide.mjs --only=lots-remises --captures-only
```

## Filtrer les tirages à venir le 27 novembre 2026

Le portail construit depuis la base Animation `7e936e4` avec le correctif
local affiche **À venir** et le résultat d’une animation fictive clôturée
dont la date reste à annoncer. Le PDF utilise la
[capture sur ordinateur](tirages-a-venir-1280.png). La recette produit aussi
une [capture sur téléphone](tirages-a-venir-390.png).

Depuis le dépôt Animation, lancer `node tests/browser/tirages-global.mjs`.
La recette construit le portail, joue le parcours avec des réponses
API fictives et écrit les captures dans `tmp/tirages-global-*`.

## Filtrer les participants de plusieurs éditions le 26 novembre 2026

Le portail construit depuis la base Animation `bc1c9ae` avec l’évolution
E73-EVO-SUIVI-ARCHIVES affiche **Actives** dans le filtre **Animations**.
Le cadrage montre aussi le choix d’une édition dans **Animation**, sur
[ordinateur](participants-global-1024.png) et [téléphone](participants-global-390.png).
Les participants et éditions sont fictifs. Le PDF utilise la capture à 1 024 px.

```powershell
$env:ANIMATION_TEST_DIST = 'tmp/suivi-archives-guide-build'
$env:ANIMATION_GUIDE_CAPTURE_ROOT = 'tmp/suivi-archives-captures-reprise'
$env:ANIMATION_GUIDE_ARTIFACTS = 'tmp/suivi-archives-guide-report-reprise'
node scripts/build-pwa-tests.mjs
node tests/browser/animation-guide.mjs --only=participants-global --captures-only
```

## Actions du détail d’un gain du 26 novembre 2026

Le portail construit depuis la base `a69d11c` avec l’évolution locale affiche **Déclarer la remise du lot** avant **Ajouter un suivi** sur un gain externe fictif. La recette vérifie les boutons à l’ouverture et capture la [confirmation de remise](remise-1024.png) à 390 et 1 024 px avant enregistrement. Le PDF illustre la confirmation. Les captures de la barre d’actions sont produites par la même recette.

```powershell
$env:ANIMATION_TEST_DIST = 'tmp/guide-priorite-remise-build'
$env:ANIMATION_GUIDE_CAPTURE_ROOT = 'tmp/guide-priorite-remise-outputs'
$env:ANIMATION_GUIDE_ARTIFACTS = 'tmp/guide-priorite-remise-report'
node scripts/build-pwa-tests.mjs
node tests/browser/animation-guide.mjs --only=remise --captures-only
```

## Suppression depuis le détail d’une alerte du 26 novembre 2026

Le portail construit depuis la base `a69d11c` avec l’évolution locale affiche l’action **Supprimer l’alerte** dans le [détail d’une notification](suppression-alerte-1024.png). La recette ouvre la fenêtre depuis le compteur d’une édition fictive de Valmont et s’arrête au moment du choix de l’action. Elle vérifie cet accès à 390 et 1 024 px.

Depuis le dépôt Animation, construire le portail et capturer le détail sur un port éphémère.

```powershell
$env:ANIMATION_TEST_DIST = 'tmp/guide-alertes-build'
$env:ANIMATION_GUIDE_CAPTURE_ROOT = 'tmp/guide-alertes-captures'
$env:ANIMATION_GUIDE_ARTIFACTS = 'tmp/guide-alertes-capture-report'
node scripts/build-pwa-tests.mjs
node tests/browser/animation-guide.mjs --only=suppression-alerte --captures-only
```

## Statut dans la liste Animations du 26 novembre 2026

Le portail construit depuis la base `764b06c` avec le correctif local affiche le badge **En cours** avant les dates dans la [liste sur ordinateur](liste-animations-1024.png), dans la [liste sur téléphone](liste-animations-390.png) et à [l’arrivée dans la rubrique](accueil-animations-390.png). La recette utilise les données fictives de Valmont.

Depuis le dépôt Animation, construire l’application et capturer la liste sur un port local éphémère.

```powershell
$env:ANIMATION_TEST_DIST = 'tmp/status-list/build'
$env:ANIMATION_GUIDE_CAPTURE_ROOT = 'tmp/status-list/captures'
$env:ANIMATION_GUIDE_ARTIFACTS = 'tmp/status-list/guide'
node scripts/build-pwa-tests.mjs
node tests/browser/animation-guide.mjs --only=liste-animations --captures-only
```

## Repères de création, clôture et remise du 26 novembre 2026

Le portail Animation est construit depuis la base `8d7e0e1` avec les corrections locales, sur des données fictives. [L’aide de l’étape Dotation](aide-dotation-1280.png) montre le modèle près du titre **Nouvelle animation** et l’encart **Pour continuer**. Dans [la fiche avant l’échéance](navigation-cloture-1024.png), **Clôture** donne directement accès à la revue. [La confirmation de remise](remise-1024.png) montre le motif, la date facultative et la confirmation de la remise au gagnant. Les captures de l’onglet **Gains et remises** s’arrêtent avant l’enregistrement.

Depuis le dépôt Animation, utiliser les réponses synthétiques du guide et de la création manuelle.

```powershell
$env:ANIMATION_TEST_DIST = 'tmp/nov26-ux/build'
$env:ANIMATION_BROWSER_ARTIFACTS = 'tmp/nov26-ux/creation'
$env:ANIMATION_GUIDE_CAPTURE_ROOT = 'tmp/nov26-ux/guide-captures'
$env:ANIMATION_GUIDE_ARTIFACTS = 'tmp/nov26-ux/guide-report'
node scripts/build-generation-tests.mjs
node tests/browser/po-creation-continuite.mjs
node tests/browser/animation-guide.mjs --only=cloture,remise,exploitation,suivi --captures-only
```

Reprendre les captures relues, régénérer et synchroniser le PDF. Reconstruire ensuite le build avec la copie synchronisée et vérifier les liens et les octets servis avec `node tests/browser/animation-guide.mjs --access-only`.

## Rubriques selon l’état de l’édition E85-EVO-02 du 26 novembre 2026

Le portail construit sur la base `29c71f3` avec E85-EVO-02 utilise les données fictives de Valmont. La [liste des animations](liste-animations-1024.png) affiche **Préparations** près de **Mes archives**. La [revue du brouillon](navigation-edition-1024.png) montre les vues de Publication sous leur rubrique. Après publication, [Exploitation sur ordinateur](exploitation-1024.png) et [son sélecteur sur téléphone](exploitation-390.png) donnent accès aux réglages et à la configuration publiée. Le [suivi](suivi-1024.png) présente l’objectif courant et **Bilan provisoire**. La [clôture attendue](navigation-cloture-1024.png) ajoute la rubrique dédiée. Un [ancien lien vers le tirage](tirage-avant-cloture-1024.png) affiche la condition de fermeture.

Depuis le dépôt Animation, construire le portail de test et lancer Chromium sur un port local éphémère avec les réponses synthétiques du guide.

```powershell
$env:ANIMATION_TEST_SUPPORT = 'true'
$env:ANIMATION_TEST_DIST = 'tmp/e85-evo2-guide-build'
$env:ANIMATION_GUIDE_CAPTURE_ROOT = 'tmp/e85-evo2-guide-captures'
$env:ANIMATION_GUIDE_ARTIFACTS = 'tmp/e85-evo2-guide-report'
node scripts/build-generation-tests.mjs
node tests/browser/animation-guide.mjs --only=liste-animations,assistant,preparation,configuration,publication,supports-diffusion,recu-publication,communication,suivi,exploitation,cloture,tirage-avant-cloture,tirage,remise,bilan --captures-only
```

Après relecture des captures, construire le guide avec `py -3.14 scripts/generate-animation-guide.py --preview-dir tmp/e85-evo2-guide-pages`. Synchroniser le PDF avec `npm run guide:sync`, vérifier la copie avec `npm run guide:check`, reconstruire dans `tmp/e85-evo2-guide-access` et exécuter `node tests/browser/animation-guide.mjs --access-only` avec ce build.

## Fiche et préparation E85-EVO-01 du 26 novembre 2026

La recette utilise le portail Animation construit depuis la base `a0a3f3d` avec l’évolution locale E85, et des réponses API fictives. La liste présente **Cloner** sous le nom de l’édition. La [gestion des vues](vues-enregistrees-1024.png) montre une vue modifiable et une vue partagée en consultation. L’[aide à la création](creation-aide-1024.png) décrit la préparation, les accords et la publication. La [frise et la navigation](navigation-edition-1024.png) sont visibles dans la revue du brouillon. Le [formulaire de lot libre](lot-libre-1024.png) montre ce que gagne le participant et comment il le récupère. Les [supports de diffusion](supports-diffusion-1024.png) présentent les outils accessibles avant publication.

Depuis le dépôt Animation, construire l’application puis lancer Chromium sur un serveur local à port éphémère. Reprendre les captures relues depuis le dossier de recette.

```powershell
$env:ANIMATION_TEST_SUPPORT = 'true'
$env:ANIMATION_TEST_DIST = 'tmp/e85-refonte-guide-build'
$env:ANIMATION_GUIDE_CAPTURE_ROOT = 'tmp/e85-refonte-guide-captures'
$env:ANIMATION_GUIDE_ARTIFACTS = 'tmp/e85-refonte-guide-report'
node scripts/build-generation-tests.mjs
node tests/browser/animation-guide.mjs --only=liste-animations,assistant,configuration,lot-libre,creation-aide,publication,supports-diffusion,recu-publication,communication,suivi,cloture,tirage,bilan --captures-only
```

Après génération et synchronisation du guide, reconstruire le même build et jouer `node tests/browser/animation-guide.mjs --access-only` pour vérifier le lien et les octets servis à 390 et 1 024 px.

## Décisions du gestionnaire du 26 novembre 2026

Les captures ci-dessous proviennent du portail Animation construit depuis la base `a464ae9` avec les évolutions locales de pilotage et de pictogrammes. Le tableau de bord de Valmont et ses éditions utilisent des données fictives. La [file du jour](pilotage-priorites-1024.png) montre une clôture à vérifier et trois lots à justifier. Le [reçu de publication](recu-publication-1024.png) donne accès au suivi. La [liste des participants](suivi-1024.png), le [quota des messages](communication-390.png), la [revue de clôture](cloture-390.png), le [tirage avant clôture](tirage-avant-cloture-1024.png) et le [bilan](bilan-1024.png) illustrent les opérations de l’édition.

Depuis le dépôt Animation, reproduire les écrans sur le serveur local, puis copier les captures relues depuis le dossier de recette.

```powershell
$env:ANIMATION_TEST_DIST = 'tmp/decisions-guide/dist'
$env:ANIMATION_GUIDE_CAPTURE_ROOT = 'tmp/decisions-guide/captures'
$env:ANIMATION_GUIDE_ARTIFACTS = 'tmp/decisions-guide/edition'
node scripts/build-generation-tests.mjs
node tests/browser/animation-guide.mjs --only=assistant,liste-animations,preparation,configuration,publication,recu-publication,communication,suivi,cloture,tirage-avant-cloture,tirage,remise,bilan --captures-only
$env:ANIMATION_GUIDE_ARTIFACTS = 'tmp/decisions-guide/dashboard-run-'
node tests/browser/dashboard-pilotage-guide.mjs
$env:ANIMATION_BROWSER_ARTIFACTS = 'tmp/decisions-guide/hunt'
$env:HUNT_GUIDE_CAPTURE_ONLY = '1'
node tests/browser/hunt-guided-workflow.mjs
```

## Liste des animations et navigation locale du 26 novembre 2026

Les vues de cette édition du guide proviennent du portail Animation après la révision `1d7eaf1`. Les captures de la liste, de la gestion des vues, de la publication, de la clôture, du tirage et du bilan utilisent les mêmes données fictives sur ordinateur et téléphone. Dans la [liste des animations](liste-animations-1024.png), on repère la recherche, la vue et la prochaine action. La [fenêtre de gestion des vues](vues-enregistrees-1024.png) présente les opérations de gestion. La [navigation de Clôture](navigation-cloture-1024.png) montre l’accès direct aux deux rubriques. Le [tirage avant clôture](tirage-avant-cloture-1024.png) présente le raccourci vers la revue.

Rejouer depuis le dépôt Animation sur le serveur de recette local.

```powershell
$env:ANIMATION_TEST_DIST = 'tmp/v2-guide/dist'
$env:ANIMATION_GUIDE_ARTIFACTS = 'tmp/v2-guide/run'
$env:ANIMATION_GUIDE_CAPTURE_ROOT = 'tmp/v2-guide/captures'
node scripts/build-generation-tests.mjs
node tests/browser/animation-guide.mjs --only=liste-animations,publication,cloture,tirage-avant-cloture,tirage,bilan --captures-only
```

## Parcours de l’édition du 26 novembre 2026

Les gestes de publication, de communication, de suivi des participants, de clôture, de tirage et de bilan utilisent les écrans de la refonte locale, sur la base Animation `892895e`. Les noms, les participants et le message de l’historique sont fictifs. Les captures `navigation-edition`, `publication`, `communication`, `suivi`, `cloture`, `tirage` et `bilan` proviennent du portail à 1024 et 390 px. Le scénario utilise un serveur local à port éphémère et des lectures API simulées.

Depuis le dépôt Animation, construire et vérifier les captures avec les commandes suivantes.

```powershell
$env:ANIMATION_TEST_DIST = 'tmp/refonte-guide/dist'
$env:ANIMATION_GUIDE_ARTIFACTS = 'tmp/refonte-guide/edition'
$env:ANIMATION_GUIDE_CAPTURE_ROOT = 'tmp/refonte-guide/captures'
node scripts/build-generation-tests.mjs
node tests/browser/animation-guide.mjs --only=publication,communication,suivi,cloture,tirage,bilan --captures-only
```

## Parcours organisateur du 25 novembre 2026

Les images du pilotage des priorités, de la publication, du suivi, de la revue de clôture mobile et du tirage illustrent les gestes 2, 11, 14, 17 et 18. Elles proviennent du portail sur la base `658836e` avec les modifications locales E85 et des données fictives. Les captures utilisent le build de test isolé, les scénarios `tests/browser/dashboard-pilotage-guide.mjs` et `tests/browser/animation-guide.mjs --only=publication,cloture,tirage,suivi --captures-only`. La capture pleine largeur de Participants provient du scénario Participants de `tests/browser/animation-workspace-ux.mjs`, à 1600 px. Les tests vérifient les lectures simulées et l’absence d’écriture.

## Points d’attention de l’Assistant du 25 novembre 2026

`assistant-1024.png` et `assistant-390.png` montrent un règlement manquant et
un avertissement sur la présentation, ainsi que les liens vers leurs rubriques.
La capture de bureau figure dans le geste **Créer un brouillon d’animation**.
Elle provient de l’interface Animation sur la base `3189f02`, avec cette
évolution et des réponses API fictives.

Depuis `localeo-animation`, générer la capture et vérifier les destinations
au clavier et au clic sur un serveur local à port éphémère.

```powershell
$env:ANIMATION_TEST_DIST = 'tmp/assistant-attention-guide-dist'
$env:ANIMATION_GUIDE_CAPTURE_ROOT = 'tmp/assistant-attention-captures'
node scripts/build-generation-tests.mjs
node tests/browser/animation-guide.mjs --only=assistant --captures-only
```

## Choix des commerces pendant la création du 25 novembre 2026

`selection-reseau-creation.png` illustre le geste **Choisir les commerces à
solliciter**. La case de restriction à la commune est décochée. Les noms de
commune sous les établissements permettent de repérer un adhérent extérieur.
La capture utilise l’écran de création de Localeo Animation sur la base
`3189f02`, avec le filtre du réseau et des commerces fictifs.

Depuis `localeo-animation`, la recette utilise un build isolé, des réponses
API simulées et un serveur HTTP local sur port éphémère.

```powershell
$env:ANIMATION_TEST_DIST = 'tmp/selection-reseau-guide-dist'
$env:ANIMATION_BROWSER_ARTIFACTS = 'tmp/selection-reseau-guide-captures'
node scripts/build-generation-tests.mjs
node tests/browser/po-creation-continuite.mjs
```

Le scénario `merchant-network` produit `network-guide-1280.png` dans le
répertoire des captures. Ce cadrage du formulaire à 1 280 px est repris
sous le nom `selection-reseau-creation.png`.

## Pagination du réseau de commerçants du 25 novembre 2026

`commercants-1280.png` montre la deuxième page d’un réseau fictif de
27 commerces. La capture provient du parcours **Commerçants** sur la base
`6236a43` avec la pagination enrichie. La recette ouvre la deuxième page
depuis la première et contrôle le compteur à 1 280 et 390 px.

Depuis `localeo-animation` :

```powershell
$env:ANIMATION_TEST_DIST = 'tmp/merchant-pagination-build'
$env:ANIMATION_GUIDE_CAPTURE_ROOT = 'tmp/merchant-pagination-guide-captures'
node scripts/build-pwa-tests.mjs
node tests/browser/animation-guide.mjs --only=commercants --captures-only
```

## Lancement du traitement d’un import du 25 novembre 2026

`import-traitement-1024.png` montre un lot fictif confirmé, ses compteurs et
le bouton **Lancer le traitement**. La capture est issue de l’application
Animation sur la base `e35e1ba` complétée par l’action de lancement. La recette
exécute le même contrôle dans Chromium à 390 px et 1 024 px.

Depuis `localeo-animation` :

```powershell
$env:ANIMATION_TEST_SUPPORT = 'true'
$env:ANIMATION_TEST_DIST = 'tmp/import-traitement-guide-build'
$env:ANIMATION_GUIDE_CAPTURE_ROOT = 'tmp/import-traitement-guide-captures'
$env:ANIMATION_GUIDE_ARTIFACTS = 'tmp/import-traitement-guide-capture-report'
node scripts/build-generation-tests.mjs
node tests/browser/animation-guide.mjs --only=import-traitement --captures-only
```

Copier la capture à 1 024 px dans ce dossier, puis suivre la
[procédure commune](../../../../../organisation/maintenance-guides-utilisateurs.md)
pour régénérer et synchroniser le PDF. Après reconstruction du build local,
le scénario `node tests/browser/animation-guide.mjs --access-only` vérifie le
lien du guide et les octets servis à 390 et 1 024 px.

Les captures E84 du 24 novembre 2026 montrent la liste **Commerçants** dans
son rendu du 24 novembre (`commercants-1024.png`) et un import fictif dont
les lignes portent sur Valmont et Beaulieu.

## Import des commerçants du 24 novembre 2026

`import-colonnes-1024.png` montre la reconnaissance du séparateur et les cinq
champs obligatoires. `import-apercu-1024.png` montre les résultats de deux
lignes, dont une catégorie à résoudre. Les captures proviennent de
l’application Animation sur la base `15d3bab` avec la mise à jour de l’import,
dans Chromium et avec des données fictives. La même recette contrôle le rendu
à 390 px et la lecture des exemples sans commande d’écriture.

Depuis `localeo-animation` :

```powershell
$env:ANIMATION_TEST_SUPPORT = 'true'
$env:ANIMATION_TEST_DIST = 'tmp/import-guide-build'
$env:ANIMATION_GUIDE_CAPTURE_ROOT = 'tmp/import-guide-captures'
$env:ANIMATION_GUIDE_ARTIFACTS = 'tmp/import-guide-report'
node scripts/build-generation-tests.mjs
node tests/browser/animation-guide.mjs --only=import-colonnes,import-apercu --captures-only
```

Copier les captures à 1024 px dans ce dossier, régénérer le PDF et vérifier
la copie embarquée selon la [procédure commune](../../../../../organisation/maintenance-guides-utilisateurs.md).

Les 20 pages rendues dans `tmp/import-guide-pdf-final` ont été relues. Après
synchronisation, refaire le build et relancer le scénario sans
`--captures-only` pour vérifier les liens au clavier et les octets du PDF
servi, y compris quand l’assistance est indisponible. Les rapports de la
passe finale à 390 et 1024 px sont dans `tmp/import-guide-final-report`.

## Historique des interventions actualisé le 26 novembre 2026

Les captures `interventions-1024.png` et `interventions-390.png` montrent la modification d’une animation en brouillon, le suivi d’un import terminé et la trace d’un import supprimé sans compteurs ni détails. Elles utilisent Chromium et des données fictives, avec les évolutions locales sur la base Animation `c4879ce`.

```powershell
$env:ANIMATION_TEST_SUPPORT='true'
$env:ANIMATION_TEST_DIST='tmp/suppression-guide-intervention-build'
$env:ANIMATION_GUIDE_ARTIFACTS='tmp/suppression-guide-intervention-report'
$env:ANIMATION_GUIDE_CAPTURE_ROOT='tmp/suppression-guide-intervention-captures'
node scripts/build-generation-tests.mjs
node tests/browser/animation-guide.mjs --only=interventions --captures-only
```

Copier les deux captures relues dans le dossier d’illustrations. Régénérer le PDF et vérifier sa copie embarquée selon la [procédure commune](../../../../../organisation/maintenance-guides-utilisateurs.md).

## Ancienne provenance des captures d’interventions du 23 novembre 2026

La première version montrait uniquement la modification d’un brouillon et le suivi d’un import de vingt lignes, sur la base Animation `4852017` avec E76. Les fichiers distribués ont été remplacés le 26 novembre par les captures décrites plus haut, qui incluent la trace d’un import supprimé.

## 23 novembre 2026 - sélecteur de période du tableau de bord

`pilotage-indicateurs-1024.png` et `pilotage-indicateurs-390.png` montrent le
sélecteur de période et les indicateurs avec des données fictives. Depuis
Animation, sur la base `e3957eb` complétée par la retouche du tableau de bord :

```powershell
$env:ANIMATION_TEST_DIST = 'tmp/pilotage-text-20261123-build'
$env:ANIMATION_GUIDE_CAPTURE_ROOT = 'tmp/pilotage-text-guide-captures'
New-Item -ItemType Directory -Force $env:ANIMATION_GUIDE_CAPTURE_ROOT | Out-Null
node scripts/build-pwa-tests.mjs
node tests/browser/dashboard-pilotage-guide.mjs
```

Copier les deux captures `pilotage-indicateurs` depuis le dossier de sortie.

## Palette bleu nuit et orange du 22 novembre 2026

Les illustrations de cette édition reprennent le fond papier, les actions bleues,
la navigation pêche et les pictogrammes métier à accent orange de Pro et Animation.
Les parcours et les états métier sont conservés. Les captures montrent la vraie
application avec des données fictives et des API synthétiques, sans accès externe.

Build : `localeo-animation/tmp/charte-animation-20261122`. Captures générales :
`tmp/charte-animation-guide-20261122` ; Pilotage :
`tmp/charte-animation-pilotage-guideA4bB56` ; Juste Prix :
`tmp/juste-prix-products-2E0an8` ; préparation mobile :
`tmp/charte-animation-hunt-guide` ; maximum d'essais :
`tmp/attempts-guides-captures-4pJnQ0` ; seuil : `tmp/threshold-report-1IwSvs`.
Le cadrage du seuil est une capture seule, sans exécution de commandes métier.
Le banc des essais passe par le sélecteur réel « Règles » sur téléphone avant de
capturer le champ, afin de respecter la navigation mobile existante.

Commandes depuis Animation : `node scripts/build-pwa-tests.mjs`,
`node tests/browser/animation-guide.mjs --captures-only`,
`node tests/browser/dashboard-pilotage-guide.mjs`,
`node tests/browser/juste-prix-products.mjs --guide-captures`,
`node tests/browser/wrong-answer-guide.mjs` et le mode
`HUNT_GUIDE_CAPTURE_ONLY=1` de `hunt-guided-workflow.mjs`.
La génération PDF utilise `py -3.14 scripts/generate-animation-guide.py
--preview-dir tmp/charte-animation-guide-pdf`, puis `npm run guide:sync` et
`npm run guide:check`. Cette passe locale ne constitue pas un déploiement.

Les seize pages ont été rendues dans `tmp/charte-animation-guide-pdf` et relues
sur deux planches intégrales, avec la page 11 inspectée à sa taille de rendu.
Le PDF canonique et sa copie embarquée partagent l'empreinte SHA-256
`e8d25ff6de5cec507f2b65004360287793586373023fb67774006893410c329d`.
Après reconstruction du même build, `animation-guide.mjs --access-only` a
vérifié l'accès clavier, l'ouverture du guide, le type PDF et les octets servis
à 390 et 1024 px, y compris quand l'assistance est indisponible. Les rapports
`tmp/charte-animation-guide-access-final/requests-390.json` et
`requests-1024.json` ne contiennent aucune requête inconnue, erreur navigateur
ou écriture.

La recette du cadre (`WORKSPACE_CASE=shell node
tests/browser/animation-workspace-ux.mjs`) a réussi dix parcours dans
`tmp/charte-animation-shell-complete/report.json` : 320, 390, 768, 1024, 1280
et 1600 px, paysage 844 px, texte à 200 % sur 320, 1280 et 844 px.
Navigation, clavier, notifications, compte et protection des saisies sont
vérifiés sans mutation API. Les attentes de l'ancienne couleur du bandeau ont
été remplacées par le bleu nuit ; les attentes de visibilité après navigation
attendent le rendu React et la fixture de lecture de l'équipe est explicite.

## Iconographie de gestion du 22 novembre 2026

Les captures de Pilotage, Commerçants, Préparation, Configuration, Publication,
Communication, Suivi, Juste Prix, Bilan et Aide ont été refaites dans le frontend
React, base `08aef5a` avec les évolutions locales. L’extrait du tableau **Lots et
remises** a lui aussi été reproduit et reste identique. Les deux captures
recadrées sur les champs de seuil et de nombre d’essais gardent leurs repères.
Les textes et les seize chapitres de l’édition Pilotage sont repris.

Depuis `localeo-animation`, avec les API synthétiques et Chromium :

```powershell
$env:ANIMATION_TEST_DIST = 'tmp/management-icon-final-build'
$env:ANIMATION_GUIDE_CAPTURE_ROOT = 'tmp/management-icon-guide-png'
node scripts/build-pwa-tests.mjs
node tests/browser/dashboard-pilotage-guide.mjs
node tests/browser/juste-prix-products.mjs --guide-captures
node tests/browser/animation-guide.mjs --captures-only --only=commercants,preparation,configuration,publication,communication,suivi,lots-remises,bilan,aide
node tests/browser/animation-guide.mjs --captures-only --only=publication,aide
py -3.14 scripts/generate-animation-guide.py --preview-dir tmp/management-icon-guide-pdf
npm run guide:sync
npm run guide:check
```

Les captures bureau du guide sont produites à 1024 px. La recette groupée
s’arrête sur Dotation à 390 px. Les captures mobiles de Publication et Aide
sont produites par la relance ciblée. Les rapports de ces deux exécutions sont
dans `tmp/management-icon-guide-report-final` et
`tmp/management-icon-guide-access-captures`. Les vues mobiles et bureau de
Pilotage et Juste Prix proviennent de leurs propres recettes synthétiques.

Les seize pages du PDF ont été rendues et relues. Le nouveau build
`tmp/management-icon-guide-final-build` inclut le PDF synchronisé. La recette
`node tests/browser/dashboard-pilotage-guide.mjs --access-only` a vérifié
les liens, le clavier et le PDF effectivement servi à 390 et 1024 px, y compris
quand l’assistance est indisponible. Le rapport est
`tmp/dashboard-pilotage-guides-captures-UGpOIw/provenance.json`.

## Évolution du 22 novembre 2026 - pilotage unifié des animations

Les captures `pilotage-indicateurs-1024.png`, `pilotage-resultats-1024.png` et
`pilotage-priorites-1024.png`, avec leurs variantes `390`, remplacent les vues
du tableau de bord dans les trois premiers chapitres. Elles montrent la vraie
interface React avec une commune et des chiffres fictifs, sans donnée privée.

Le guide distingue choix de période et indicateurs, résultats par animation et
export CSV, puis priorités et rappels personnels. Cette édition comporte
**seize chapitres**, avec une page par chapitre afin de conserver la lisibilité.
Les captures historiques ci-dessous restent conservées comme archives de leur
édition ; elles ne décrivent pas le tableau de bord courant.

Depuis `localeo-animation`, avec Chromium et les dépendances du générateur :

```powershell
$env:ANIMATION_TEST_DIST = 'tmp/dashboard-pilotage-guides-build'
node scripts/build-pwa-tests.mjs
node tests/browser/dashboard-pilotage-guide.mjs
py -3.14 scripts/generate-animation-guide.py --preview-dir tmp/dashboard-pilotage-guides-pdf
npm run guide:sync
npm run guide:check
node scripts/build-pwa-tests.mjs
node tests/browser/dashboard-pilotage-guide.mjs --access-only
```

Le premier build et la capture utilisent une API locale simulée vers
`api.test.invalid`, une horloge pédagogique au 22 novembre 2026 à midi UTC et
un port HTTP éphémère. Les fichiers `provenance.json` des rapports
`localeo-animation/tmp/dashboard-pilotage-guides-captures-*` conservent le
chemin exact du build, les largeurs et les requêtes inconnues éventuelles.
Le second build incorpore le PDF final pour vérifier son accès et ses octets.
Ces recettes locales ne prouvent aucun déploiement distant.

Passe intégrée exécutée sur Animation `54efabe`, après reprise des évolutions
de préparation mobile et d'iconographie de `main` (`5acced0`) : captures du
build `tmp/dashboard-pilotage-integrated-build`, rapport
`tmp/pilotage-integrated-guide-captures-3aGLnh`. Les trois zones sont prises
à **1 024 et 390 px**, sans retouche du DOM, erreur navigateur, requête inconnue
ni écriture. Les rappels sont dépliés par une action réelle dans l'interface.
Les **seize pages** du PDF ont été rendues et relues, avec inspection détaillée
des premiers chapitres et de la création mobile. Le build intégré sert
la copie PDF finale synchronisée : HTTP 200, type PDF, contenu identique au canonique, accès
clavier et nouvel onglet vérifiés à 1 024 et 390 px, y compris avec l'assistance
en HTTP 503. Rapport d'accès :
`tmp/pilotage-integrated-guide-access-QbgulY/provenance.json`.

Cette passe utilise les checkouts propres `localeo-animation-pilotage-1795371720466`
et `localeo-projet-pilotage-1795371720466`. La racine documentaire est transmise
au banc par `ANIMATION_GUIDE_PROJECT_ROOT` et au générateur par `--project-root`.
Le PDF est ensuite copié explicitement vers `public/guides` et le dossier
`guides` du build servi, sans reconstruire ni modifier son JavaScript.
Les chapitres et illustrations hors pilotage conservent les évolutions mobiles
et iconographiques déjà livrées dans Projet `89b97ed`. Les nouvelles captures
du pilotage utilisent également cette iconographie. La numérotation des seize
chapitres reste continue. Les aperçus relus sont dans
`tmp/pilotage-integrated-guide-pdf` ; le PDF canonique, la copie embarquée et
le fichier servi partagent le SHA-256
`e8a8b59eb7fc435c805b1d043a0f9c73da3f00aa3f139f393d45e3c1273e5413`.
Le préfixe de rapport est fourni au banc par `ANIMATION_GUIDE_ARTIFACTS` afin
d'isoler cette passe des autres recettes.

La modification concerne l'espace organisateur. Le guide Commerçant est sans
impact : ses parcours de scanner, préparation et activité ne changent pas.

## Ajout du 22 novembre 2026 - maximum de mauvaises réponses

Les captures `mauvaises-reponses-1280.png` et `mauvaises-reponses-390.png`
montrent la section réelle **Réponses des participants** dans la configuration
d'un Juste Prix Local en brouillon. Le maximum de trois mauvaises réponses est
un exemple fictif ; le même réglage existe pour le Jeu des vitrines. Base Git
Animation `d72bb29`, avec les modifications du plan « Limiter les mauvaises
réponses et rendre les étapes invalides visibles ». Aucun écran n'est redessiné.

Le chapitre 4 explique le réglage de 1 à 10, sa fixation à la publication,
l'épuisement des essais, le tampon invalide et le maintien de la qualification
si le seuil est atteint. Cette édition comporte **quinze chapitres et pages**.
Les quinze pages ont été rendues et relues, dont la nouvelle page 4 en détail.

Depuis `localeo-animation`, avec Chromium installé :

```powershell
$env:ANIMATION_TEST_DIST = 'tmp/attempts-animation-build'
node scripts/build-pwa-tests.mjs
node tests/browser/wrong-answer-guide.mjs
py -3.14 scripts/generate-animation-guide.py --preview-dir tmp/attempts-guides-animation-pdf
npm run guide:sync
npm run guide:check
$env:ANIMATION_TEST_DIST = 'tmp/attempts-guides-build-animation'
node scripts/build-pwa-tests.mjs
$env:ANIMATION_GUIDE_ARTIFACTS = 'tmp/attempts-guides-access-animation'
node tests/browser/animation-guide.mjs --access-only
```

Le banc de capture utilise un port éphémère, l'origine `api.test.invalid` et des
API simulées, sans écriture métier ni accès réel. Sa provenance est dans
`localeo-animation/tmp/attempts-guides-captures-fgQu40/provenance.json`.
La recette d'accès utilise le port 4182 : lien visible et accessible au clavier,
ouverture dans un nouvel onglet, HTTP 200, type PDF et contenu identique au
canonique, y compris avec l'assistance en erreur. La copie PDF embarquée est
identique au canonique. Ces preuves concernent un build local synthétique,
sans démontrer un déploiement distant.

## Ajout du 22 novembre 2026 — tableau de bord quotidien

Les captures `tableau-de-bord-1024.png`, `tableau-de-bord-390.png` et
`alertes-tableau-de-bord-1024.png`, `alertes-tableau-de-bord-390.png` montrent
le tableau de bord React réel, sur base Animation `bd64dcc` avec l'évolution
E73-EVO-DASHBOARD-JOUR du même lot. L'API est simulée, les chiffres sont fictifs
et l'horloge pédagogique reste fixée au 21 novembre 2026 à midi UTC. Aucun
compte ou accès utilisable n'est exposé. Les deux premiers chapitres séparent
l'activité de la gestion des rappels pour garder les caractères et captures
lisibles ; cette édition comporte **quatorze chapitres**.

Depuis `localeo-animation` :

```powershell
$env:ANIMATION_TEST_DIST = 'tmp/dashboard-guide-build'
$env:ANIMATION_GUIDE_ARTIFACTS = 'tmp/dashboard-guide-captures-final'
node scripts/build-pwa-tests.mjs
node tests/browser/animation-guide.mjs --captures-only --only=tableau-de-bord
py -3.14 scripts/generate-animation-guide.py --preview-dir tmp/dashboard-guide-preview-final
npm run guide:sync
node scripts/build-pwa-tests.mjs
node tests/browser/animation-guide.mjs --access-only
npm run guide:check
```

Port local 4182 ; build et rapports séparés du banc fonctionnel quotidien.
Les captures remplacent seulement celles du tableau de bord et ajoutent les
rappels personnels. Les autres images conservent leur provenance ci-dessous.
Toutes les pages du PDF sont rendues et relues après génération ; la recette
d'accès vérifie la copie PDF servie, ses liens et l'absence d'écriture métier.

## Captures initiales du 21 novembre 2026

Captures du 21 novembre 2026 : application React réelle de `localeo-animation`,
base Git `292f036` avec les modifications du guide présentes dans le même lot.
Elles ne sont ni des maquettes dessinées, ni des captures d'un environnement de
production. Les noms « Valmont (exemple) », « Camille Exemple » et les contacts
`example.invalid` sont synthétiques.

Le banc `localeo-animation/tests/browser/animation-guide.mjs` sert un build isolé
sur `127.0.0.1:4182`, intercepte l'API vers `api.test.invalid` et utilise les
fixtures applicatives `saas-journey.mjs`, `dotation.mjs`, `activity-profile.mjs`
et `campaigns.mjs`. Chaque capture porte sur le titre et la zone utile d'un
véritable écran. La navigation et les composants ne sont pas redessinés.

Les vues sont prises à 1 024 px (zone utile d'environ 800 px) et 390 px ; l'heure
de référence est le 21 novembre 2026 à midi UTC, avec le fuseau Europe/Paris.
Le dossier conserve les variantes bureau/mobile des douze écrans, même lorsque
le PDF ne retient qu'une variante. Le guide utilise des états adaptés à chaque
chapitre : brouillon en préparation, animation en cours dont la fin prévue est
atteinte pour la clôture, animation clôturée pour les remises et le bilan.

Depuis `localeo-animation`, après installation des dépendances et de Chromium :

```powershell
$env:ANIMATION_TEST_DIST = 'tmp/guide-animation-dist-current'
node scripts/build-pwa-tests.mjs
node tests/browser/animation-guide.mjs --captures-only
py -3.14 scripts/generate-animation-guide.py --preview-dir tmp/guide-refresh-animation-current/pdf-pages
npm run guide:sync
node scripts/build-pwa-tests.mjs
node tests/browser/animation-guide.mjs --access-only
npm run guide:check
```

Le second build incorpore le PDF final. La recette complète vérifie aussi le
lien au clavier sur bureau et mobile, l'ouverture dans un nouvel onglet, le type
PDF servi et l'égalité avec le livrable canonique. Les requêtes inattendues, les
erreurs JavaScript et les écritures métier font échouer la recette. Les rapports
de capture restent dans `localeo-animation/tmp/guide-refresh-animation-current`.
Cette recette locale ne prouve pas un déploiement ou une recette sur appareil réel.

Le PDF est rendu intégralement en PNG et relu visuellement après génération.
Il faut recapturer les écrans affectés lorsqu'un parcours, un libellé, un état ou
une action change, puis régénérer et synchroniser le guide.

## Ajout du 22 novembre 2026 — produits du Juste Prix Local

Les captures `juste-prix-produits-1024.png` et `juste-prix-produits-390.png`
montrent le composant React réel **Produits et prix proposés**, cadré sur les
compteurs de la page et la première proposition à examiner d'un commerce fictif.
Base Git Animation `4960688`,
avec le correctif d'approbation et de présentation du même lot. Le guide retient
la variante 1 024 px dans son nouveau chapitre 5 ; la variante 390 px documente
la présentation mobile. Cette édition du guide comporte treize chapitres.

Depuis `localeo-animation`, avec les dépendances et Chromium installés :

```console
node tests/browser/juste-prix-products.mjs --guide-captures
```

Ce banc construit un build isolé, sert l'interface sur `127.0.0.1:8191` et simule les lectures et décisions
avec des données synthétiques. Il ne contacte pas un environnement de production.
Ces captures complètent celles du 21 novembre ; elles ne prouvent pas un
déploiement distant.

## Logistique des lots et remises — captures actualisées le 25 novembre 2026

Les captures `lots-remises-1024.png` et `lots-remises-390.png` présentent la
liste globale **Lots et remises** : bénéficiaires, états, lieux de retrait,
utilisation des bons et coffrets et actions disponibles. La recette utilise
des données fictives. Base Git Animation `4a86877` avec l’alignement de la
liste sur Tirages. Au chapitre « Tirer au sort et suivre la remise des lots »,
la capture bureau de 702 × 440 pixels cadre les en-têtes et les deux premières
lignes. La capture mobile de 390 × 772 pixels va du titre de liste au bas de
la première fiche, avec le lieu de retrait et l’action de remise.

La capture s'effectue avec le banc applicatif et les API simulées décrits plus
haut, dans le build isolé du guide sur `127.0.0.1:4182` :

```powershell
$env:ANIMATION_TEST_DIST = 'tmp/alignement-suivi-lots'
node scripts/build-pwa-tests.mjs
node tests/browser/animation-guide.mjs --only=lots-remises --captures-only
```

Le 25 novembre, les 25 pages ont été rendues et relues, avec une vérification
détaillée de la page 19. Le texte, les signets, les liens et les 24 autres
pages sont identiques au PDF avant le correctif. La copie embarquée est identique
au PDF canonique. Le mode `--access-only` a vérifié le lien au clavier et le
PDF servi depuis le build `tmp/alignement-suivi-final` à 390 et 1 024 px.

Le [bilan de livraison E73](../../../../../specifications/epic-73-animation-et-ou-coffrets/verification-livraison.md)
conserve les preuves de la première livraison. Passe du 22 novembre avec
l’ancien cadrage : captures depuis `tmp/quality-build-oOShOO`, aucun appel
inconnu, aucune erreur navigateur ni écriture. Les treize pages du PDF ont été
rendues et relues ; la page 11 a été inspectée en détail. La copie embarquée
est identique au PDF canonique. Le build `tmp/quality-build-ZhDZiQ` a servi le
nouveau PDF : accès clavier, HTTP 200, contenu identique et aide disponible
avec assistance HTTP 503 vérifiés à 390/1024 px par le mode `--access-only`.

## Ajout du 22 novembre 2026 — parcours mobile first

`preparation-mobile-detail-390.png` illustre le chapitre 7 : sélecteur nommé,
étape Terrain et contrôles. Cadrage navigateur de 390 × 480 px, sans modification
du DOM ni retouche. `animations-mobile-390.png` conserve la preuve de l'entrée
Animations : première action visible à 390 × 844 sans défilement. La base Git
Animation est `08aef5a`, complétée par le lot mobile first du répertoire de travail.

Les captures proviennent de la vraie application avec API synthétiques,
origine `api.test.invalid`, données fictives et ports HTTP locaux éphémères :

```powershell
$env:ANIMATION_TEST_DIST = 'tmp/mobile-first-release-build'
node scripts/build-pwa-tests.mjs
node tests/browser/hunt-guided-workflow.mjs
$env:HUNT_GUIDE_CAPTURE_ONLY = '1'
node tests/browser/hunt-guided-workflow.mjs
Remove-Item Env:HUNT_GUIDE_CAPTURE_ONLY
$env:ANIMATION_TEST_DIST = 'tmp/mobile-first-delivery-build'
node scripts/build-pwa-tests.mjs
node tests/browser/mobile-first-lists.mjs
```

Sources des captures : `tmp/mobile-first-hunt-1795373098393` et
`tmp/mobile-first-lists-AiyQ5s` dans Animation. Le mode de capture est annoncé
`captured` ; la recette Chasse distincte a réussi 5 scénarios / 166 contrôles
dans `tmp/mobile-first-hunt-1795373016340/report.json`. Les listes ont réussi
5 scénarios, y compris texte 200 %, dans leur propre rapport.

Le PDF comporte seize pages. Elles ont toutes été rendues et relues, avec
inspection détaillée des chapitres 4 et 7, puis la copie embarquée a été
synchronisée et contrôlée. Prévisualisations : `tmp/mobile-first-guide-preview`
et nouveau rendu du PDF final dans `tmp/mobile-first-guide-final-render`.
Cette recette locale ne qualifie ni appareils physiques ni environnement distant.

Le build final `tmp/mobile-first-verified-build` embarque le PDF actualisé.
`tests/browser/animation-guide.mjs --access-only` a vérifié ses liens au clavier,
son contenu servi identique au canonique et l'accès avec assistance indisponible
à 390/1024 px. Rapports de requêtes : `tmp/mobile-first-guide-access` (aucune
requête inconnue, erreur navigateur ou écriture).

## Ajout du 22 novembre 2026 - seuil de validation

La capture `seuil-validation-1280.png` cadre le champ réel **Seuil de validation**
dans la configuration d'un Passeport commerçant : six commerces fictifs
sélectionnés, choix de six validations. Base Git Animation `063c229`, avec
le correctif du seuil du même lot. Le guide utilise ce cadrage au chapitre 2 ;
l'ancienne illustration de l'Assistant reste conservée dans ce dossier.

Depuis `localeo-animation`, le banc utilise un build synthétique, l'origine
`api.test.invalid`, des API simulées et un port HTTP local alloué dynamiquement,
sans dotenv opérateur :

```powershell
$env:ANIMATION_TEST_DIST = 'tmp/threshold-build'
node scripts/build-pwa-tests.mjs
node tests/browser/qualification-threshold.mjs
```

La capture de référence provient de
`localeo-animation/tmp/threshold-report-16OWJ0/seuil-validation-1280.png`.
Elle mesure 1 006 × 94 pixels, sans modification du DOM, donnée personnelle,
QR ni secret. Le banc vérifie les trois jeux concernés à 320, 390 et 1 280 px
ainsi qu'à 1 280 px avec texte agrandi à 200 %. Cette recette locale ne prouve
pas un déploiement distant.

## Actualisation du 24 novembre 2026 - condition d’achat du Passeport

Le cadrage `achat-passeport-1280.png` montre le champ **Achat pour valider un
passage**, avec **Visite sans achat** sélectionné. Il provient de la
configuration d’un brouillon fictif à 1 280 px, sur la base
Animation `475e063` avec l’évolution locale de la condition d’achat. Le même
banc vérifie la modification au clavier et le choix pendant la création.

```powershell
$env:ANIMATION_TEST_DIST = 'tmp/passport-purchase-build'
node scripts/build-pwa-tests.mjs
node tests/browser/qualification-threshold.mjs
```

Le fichier est produit dans le dossier `tmp/threshold-report-*` annoncé par
le scénario. Il cadre le champ réel sans modifier le DOM, avec des données
fictives, sans QR ni identifiant de participant.

Le PDF mis à jour conserve treize chapitres et treize pages, rendues en PNG
dans `localeo-animation/tmp/threshold-guide-preview/pages` puis relues, avec
une inspection détaillée du chapitre 2. La génération et la synchronisation
utilisent les commandes de maintenance ci-dessus.

## Ajout du 22 novembre 2026 - communication communale

Le chapitre **Informer les abonnés de la commune** utilise une capture du
formulaire réel de Localeo Animation avec des données fictives. Le cadrage
isole le message, le filtre personnalisé et le choix du lien dans la capture
bureau de 1 024 × 1 200 pixels. La capture provient du banc navigateur
Communication communale, depuis la sortie
`localeo-animation/tmp/communal-campaigns-browser/communication-communale-1024.png`.

Depuis `localeo-animation` :

```powershell
$env:ANIMATION_TEST_DIST = 'tmp/communal-campaigns-dist'
node scripts/build-generation-tests.mjs
node tests/browser/communication-communale.mjs
```

Le banc utilise des appels API simulés. Il vérifie l’accès, la rédaction,
les filtres combinés, l’aperçu, le reçu après perte de réponse et le bilan
au clavier sur ordinateur, ainsi que la création dans le menu mobile à
390 pixels et les refus sans module ou sans autorisation.

Les 17 pages du guide ont été rendues et relues. Après synchronisation et
reconstruction, `node tests/browser/animation-guide.mjs --access-only`
vérifie l’accès clavier à 390 et 1 024 pixels depuis le menu du compte et
**Support**. Le PDF reste accessible quand le support répond 503. Le fichier
servi en HTTP 200 est identique au PDF canonique.

## Suppression d’un import d’essai le 26 novembre 2026

La capture [bureau](import-suppression-1024.png) montre la confirmation de suppression depuis l’historique d’un import fictif. Elle provient de l’application Animation construite sur la base Git `c4879ce`, avec les modifications locales de suppression, et d’un scénario navigateur à API synthétiques. La recette a aussi capturé l’écran à 390 px dans `localeo-animation/tmp/suppression-guide-captures/import-suppression-390.png`.

Depuis `localeo-animation`, reconstruire et capturer le scénario :

```powershell
$env:ANIMATION_TEST_SUPPORT = 'true'
$env:ANIMATION_TEST_DIST = 'tmp/suppression-guide-20261126-build'
$env:ANIMATION_GUIDE_CAPTURE_ROOT = 'tmp/suppression-guide-captures'
$env:ANIMATION_GUIDE_ARTIFACTS = 'tmp/suppression-guide-report'
node scripts/build-generation-tests.mjs
node tests/browser/animation-guide.mjs --only=import-suppression --captures-only
```

La capture utilisée par le PDF est copiée sans retouche depuis ce dossier. Les deux largeurs ont été relues avant la génération du guide.

## Suivi des produits du Juste Prix Local le 26 novembre 2026

Les captures montrent le total des commerces sans proposition soumise et les
compteurs de la page. Le scénario utilise trois commerces fictifs qui doivent
encore envoyer leur produit et deux propositions à examiner. Les captures
proviennent du composant Animation sur la base `c1fef0e` avec le compteur global,
à 1 024 et 390 px. [Bureau](juste-prix-produits-1024.png) et [mobile](juste-prix-produits-390.png).

Depuis `localeo-animation`, relancer `node tests/browser/juste-prix-products.mjs --guide-captures`
pour reproduire ces captures à partir de l’API simulée.

## Télécharger le bilan PDF le 27 novembre 2026

Les captures [ordinateur](bilan-1024.png) et [téléphone](bilan-390.png)
montrent les repères de l’édition et le téléchargement du rapport dans
**Bilan → Résultats**. Elles proviennent de l’application Animation construite
sur la base `7e936e4` avec E85-EVO-BILAN-DIFFUSION et des données fictives.

Depuis `localeo-animation`, produire les captures de recette dans un dossier
de travail puis recopier les deux images relues dans ce dossier d’illustrations.

```powershell
$env:ANIMATION_TEST_DIST = 'tmp/bilan-guide-build'
$env:ANIMATION_GUIDE_CAPTURE_ROOT = 'tmp/bilan-guide-captures/images'
$env:ANIMATION_GUIDE_ARTIFACTS = 'tmp/bilan-guide-captures'
node scripts/build-pwa-tests.mjs
node tests/browser/animation-guide.mjs --only=bilan --captures-only
```

## Visuel de l’animation le 28 novembre 2026

`visuel-animation-1280.png` montre **Publication → Visuel de l’animation** à 1 280 px dans l’application, sur la base Animation `5b324bc` avec la légende mise à jour. La fiche est fictive et les trois WebP proviennent du manifeste du modèle Passeport commerçant. **Passage validé en boutique** est déjà enregistré. La légende du paysage mentionne **Découvrir** et **Mon carnet**. La capture est produite par `node tests/browser/flyer-navigation.mjs` avec `ANIMATION_VISUAL_GUIDE_ONLY=1` et le manifeste backend des visuels des modèles.

Depuis le portail, construire le bundle isolé avec `node scripts/build-pwa-tests.mjs` et `ANIMATION_TEST_DIST=tmp/e85-visuel-decouvrir-guide-dist`. Lancer `node tests/browser/flyer-navigation.mjs` avec le même répertoire de build, `ANIMATION_VISUAL_GUIDE_ONLY=1` et `ANIMATION_VISUAL_MANIFEST` pointant vers le manifeste des visuels dans le backend. La recette simule la session et les API de la fiche sur un port local éphémère.

## Cadrage des cartes Live sur mobile — 28 novembre 2026

[Visuel de l’animation](visuel-animation-1280.png) montre le paysage pour la
fiche et les cartes sur grand écran, et le carré pour les cartes mobiles et
les miniatures. La capture provient du portail Animation basé sur `4c5aa96`
avec les deux légendes locales, à 1 280 px avec données fictives. Elle est
issue de `tmp/flyer-navigation-5MhjJV/visuel-animation-1280.png`.

Depuis `localeo-animation`, la recette utilise le build isolé
`ANIMATION_TEST_DIST=tmp/live-vignettes-mobiles-guide-dist` généré par
`node scripts/build-pwa-tests.mjs`. Elle exécute
`node tests/browser/flyer-navigation.mjs` avec
`ANIMATION_VISUAL_GUIDE_ONLY=1`, `ANIMATION_VISUAL_PORT=8183` et
`ANIMATION_VISUAL_MANIFEST` pointant vers le manifeste du backend. Le
scénario vérifie les cinq images et les deux légendes avant de capturer la
rubrique.

## Communication communale le 27 novembre 2026

La [capture de la liste](communication-communale-liste-1280.png) montre les
crédits disponibles, l’aide et l’historique des messages dans le geste 14.
Elle vient du portail construit sur la base `c3812d9` avec la nouvelle
présentation et un message fictif servi par l’API simulée.

Depuis `localeo-animation`, reconstruire le portail et rejouer le parcours.

```powershell
$env:ANIMATION_TEST_DIST = 'tmp/communale-organisation-dist'
$env:ANIMATION_BROWSER_ARTIFACTS = 'tmp/communale-organisation-browser'
$env:ANIMATION_TEST_SUPPORT = 'true'
node scripts/build-generation-tests.mjs
node tests/browser/communication-communale.mjs
```

Recopier `communication-communale-guide-1280.png` depuis le dossier des
captures sous le nom `communication-communale-liste-1280.png`.

## Exploiter une animation publiée le 30 novembre 2026

Les captures proviennent de Localeo Animation, base `ac59271` avec les
modifications de la fiche E85. Le Passeport commerçant et ses participants
sont fictifs. La recette utilise les API simulées sur un port local
éphémère du navigateur Chromium.

- [La frise de publication](navigation-edition-1024.png) situe l’étape en cours.
- [Participants](suivi-1024.png) présente les filtres, **Bilan provisoire**
  et l’accès à [Événements](evenements-1024.png) dans la même rubrique.
- [Les dates](exploitation-1024.png) et [le sélecteur mobile](exploitation-390.png)
  montrent les accès à **Contacts**, **Tirage** et **Configuration publiée**.
- [L’onglet Clôture](navigation-cloture-1024.png) ouvre la revue.
  [La confirmation sur téléphone](cloture-390.png) présente les effets de la clôture.

Depuis `localeo-animation`, reconstruire et rejouer les parcours.

```powershell
$env:ANIMATION_TEST_DIST = 'tmp/e85-exploitation-guide-dist'
$env:ANIMATION_GUIDE_ARTIFACTS = 'tmp/e85-exploitation-guide-report/capture-03'
$env:ANIMATION_GUIDE_CAPTURE_ROOT = 'tmp/e85-exploitation-guide-report/capture-03/images'
node scripts/build-pwa-tests.mjs
node tests/browser/animation-guide.mjs --only=publication,suivi,evenements,exploitation,exploitation-contacts,exploitation-tirage,cloture --captures-only
```

## Correction de la file de traitement du 3 décembre 2026

Les captures `participant-email-390.png` et `cloture-traitement-occupe-390.png`
proviennent de Localeo Animation sur la base de `8a943df` avec le correctif E87.
Le participant fictif affiche **Envoi à vérifier**. Le Juste Prix relit une
progression de neuf participants après un refus temporaire de poursuite.
Les deux parcours utilisent des réponses API simulées et vérifient le clavier.

```powershell
$env:ANIMATION_TEST_DIST = 'tmp/e87-guide-build'
$env:ANIMATION_GUIDE_CAPTURE_ROOT = 'tmp/e87-guide-captures'
node scripts/build-pwa-tests.mjs
node tests/browser/animation-guide.mjs --only=participant-email --captures-only
node tests/browser/section-refresh-juste-prix.mjs
```

Le banc couvre les deux largeurs de 390 et 1 024 pixels. L’image du sélecteur
mobile provient du cadrage de la rubrique **Exploitation**
(`capture-04/images/exploitation-390.png`). La liste des participants a été
recapturée après la dernière simplification de l’en-tête
(`capture-05/images/suivi-1024.png`).

Les 31 pages du PDF ont été rendues et relues dans
`tmp/e85-exploitation-guide-pdf`. Le sommaire mène aux 30 gestes et chacun
propose un retour au sommaire. Après synchronisation de la copie embarquée,
reconstruire le bundle et rejouer le scénario sans `--captures-only` pour
vérifier le fichier servi et l’accès au clavier.
Dans `tmp/e85-exploitation-guide-report/livraison`, le passage final vérifie
les sept parcours, l’ouverture du PDF au clavier, son contenu identique au
canonique et l’accès depuis **Aide et support** quand l’assistance est
indisponible à 390 et 1 024 pixels.

## Sélection des commerces et quota de préparation du 30 novembre 2026

La [sélection du réseau](selection-reseau-creation.png) et la [jauge de la Chasse](quota-generation-1280.png) proviennent de l’application Animation sur la base `b2192f1` avec les changements de préparation communs. Les commerces de Bouliac et de Latresne ainsi que le quota sont fictifs. L’exercice à 390 et 1 280 px vérifie les filtres, la sauvegarde et la reprise avant génération.

```powershell
$env:ANIMATION_TEST_DIST = 'tmp/preparation-commune-guide-build'
$env:ANIMATION_BROWSER_ARTIFACTS = 'tmp/preparation-commune-guide-captures'
node scripts/build-pwa-tests.mjs
node tests/browser/po-creation-continuite.mjs
node tests/browser/generation-preparation.mjs
```

Copier `network-guide-1280.png` vers `selection-reseau-creation.png` et `quota-generation-1280.png` vers le dossier des illustrations. `commercants-generation-390.png` montre la jauge et les commandes de sauvegarde sur téléphone.

## Colonne Qualification du 4 décembre 2026

Les captures [bureau](pilotage-resultats-1024.png) et
[mobile](pilotage-resultats-390.png) montrent l’intitulé **Qualification**.
Elles proviennent de Localeo Animation sur la base de `c274fe9` avec le nouveau
libellé. Le banc `node tests/browser/dashboard-pilotage-guide.mjs` utilise
des données fictives aux largeurs de 1 024 et 390 pixels.

## Reprise du paiement et actions de création du 6 décembre 2026

La capture du [paiement interrompu](paiement-interrompu-390.png) montre l’interface Animation sur la base de `fe20abb` avec le correctif local. Les coffrets, la commande et la page Stripe sont simulés. Les bancs vérifient le parcours et l’alignement des actions de création à 320, 390 et 1 280 pixels, avec une commande au clavier.

```powershell
$env:ANIMATION_TEST_DIST = 'tmp/e46-resume-final-dist'
$env:ANIMATION_BROWSER_ARTIFACTS = 'tmp/e46-resume-footer'
node scripts/build-pwa-tests.mjs
node tests/browser/po-creation-continuite.mjs
node tests/browser/animation-lots.mjs --reprise-paiement
```

L’image provient de `tmp/animation-lots-qa`. Le pied de page de création est visible sur les captures de recette `creation-actions-*.png` dans `tmp/e46-resume-footer`.

Les 42 pages ont été rendues et relues. `pnpm guide:check` confirme l’égalité avec la copie embarquée. `node tests/browser/animation-guide.mjs --access-only` vérifie le lien au clavier et le PDF servi par le build à 390 et 1 024 pixels.
