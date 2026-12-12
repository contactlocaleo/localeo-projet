# Adaptation mobile de Localeo Animation

L'application conserve son interface de bureau. Sous 768 px, les tableaux métier
deviennent des listes de fiches : identité, deux informations prioritaires,
détails dépliables et actions. Les cellules et les gestionnaires d'événements
proviennent du même rendu React ; aucun appel API spécifique au mobile n'est ajouté.
Les tableaux intégrés doivent utiliser `ResponsiveTable`. Les cellules partagées
doivent être des éléments `td` ou des fragments React, comme `participantIdentityCells`.
Le composant prend en charge les lignes de chargement et les états vides avec `colSpan`.

Les filtres sont dépliables sur téléphone. Le menu latéral devient un tiroir sous
1024 px ; il ferme l'accès au contenu sous-jacent et gère le focus et Échap.
Les rubriques de l'animation et les étapes de création disposent de sélecteurs
mobiles. Les boutons précédent/suivant de création restent hors de la zone de
défilement. Les formulaires, factures, montants et actions passent sur plusieurs
lignes lorsque nécessaire.

Les contrôles tactiles ont une hauteur minimale de 44 px et les champs mobiles
utilisent une police de 16 px. Les fenêtres et la hauteur de l'application suivent
`visualViewport` pour tenir compte de l'espace disponible lorsque le clavier
s'affiche. Les graphiques chronologiques conservent un défilement horizontal
local pour garder leurs axes lisibles. Les animations du menu respectent la
préférence de réduction des mouvements.

La typographie suit les [repères des applications de gestion](../general/conventions-backoffice.md#typographie-des-applications-de-gestion) :
police système, titres de page 25 px (23 px sur mobile), sections 18 px et
sous-sections 15 px, corps de travail 14 px selon la charte CRM du 4 novembre 2026.
Les unités relatives accompagnent l'agrandissement du texte ;
l'allègement des titres ne réduit pas les champs ou cibles tactiles.
Les couleurs suivent la [déclinaison Pro et Animation du 22 novembre 2026](../general/identite-entetes-applications.md#déclinaison-pro-et-animation--22-novembre-2026) :
bleu nuit, orange et papier, avec les couleurs sémantiques des états conservées.
Les [preuves du 3 novembre 2026](../../comptes-rendus/audits/typographie-applications-gestion-2026-11-03.md)
distinguent les essais locaux de la recette sur appareils physiques.

## Vérification automatisée

### Animations et préparation mobile first

La rubrique Animations expose les vues **Animations / Préparations** avant les
listes. La recherche reste visible ; les filtres avancés et vues enregistrées
se déplient. La sélection multiple est explicite sur téléphone. La reprise des
préparations conserve des curseurs bornés, la position et le focus en mémoire.

Sous 768 px, la configuration présente une partie à la fois ; les autres parties
restent montées et sont masquées au clavier comme aux lecteurs d'écran. Le guide
Chasse nomme les étapes et leurs états dans un sélecteur. Les déplacements entre
panneaux retenus conservent les saisies, y compris dans l'historique navigateur ;
quitter l'espace garde sa confirmation et une commande non confirmée bloque
toute navigation. Cette exception de continuité est limitée aux coordonnées
`preparation` et `parametres` d'une même animation/configuration.

Les pieds d'actions rassemblent navigation et enregistrement explicite. Ils
reviennent dans le flux à faible hauteur, avec le clavier ou lorsque leur taille
dépasse 35 % de l'espace de travail disponible ; aucune sauvegarde ne découle
d'un simple changement d'étape. Les erreurs restent près de la commande.

Les recettes `mobile-first-lists.mjs`, `preparation-section-navigation.mjs`,
`hunt-guided-workflow.mjs` et `wa-b1-preparations.mjs` utilisent un build fourni
par `ANIMATION_TEST_DIST`, des API synthétiques et des ports éphémères.

### Socle responsive

Les tests de composants font partie de `npm test` : conservation des coordonnées
masquées, des libellés, des actions désactivées, des sélections, des états vides et
des tableaux de bureau.

La recette navigateur utilise des réponses API synthétiques. Toutes les requêtes
externes sont interceptées : aucun compte réel, envoi, achat ou suppression serveur.
Elle parcourt 27 vues aux largeurs 320, 390, 768 et 1440 px, puis vérifie les
interactions du menu, le chargement de lignes supplémentaires, les détails et
confirmations, les sélections, l'édition d'actualité, la facturation, le paiement
avec une hauteur réduite et les huit étapes de création.

Installer l'outil de recette dans le dossier temporaire, sans changer les
dépendances de l'application :

```sh
npm install --prefix tmp/mobile-qa --no-audit --no-fund playwright@1.63.0
node tmp/mobile-qa/node_modules/playwright/cli.js install chromium
npm run dev -- --host 127.0.0.1
```

Dans un second terminal, à la racine du dépôt :

```sh
node tests/browser/mobile-smoke.mjs
```

Le serveur doit écouter sur `127.0.0.1:5173`. Pour utiliser un Chromium déjà
installé, définir `PLAYWRIGHT_CHROMIUM_EXECUTABLE` avec son chemin absolu.
Le rapport et les captures sont écrits dans `tmp/mobile-qa/`.

## Composition et actions partagées

Repères techniques rapprochés du README le 17 novembre 2026 : `WorkspaceHeader` compose `SectionHeading` et `WorkspaceBackButton` ; `WorkspaceTabs` et `WorkspaceSelect` restent contrôlés par les parents et leurs gardes de navigation. Les tableaux/fiches et leur pagination réutilisent `ResponsiveTable` et `ListPagination`/`ListPageButton` : total seulement connu, cibles de 44 px, libellés accessibles et curseurs existants. `FeedbackMessage` et `ListState` ne gèrent ni transport ni renvoi de commande ; `autoFocus` reste réservé aux confirmations qui le prévoyaient déjà.

Les callbacks de `ActionButton` et `ActionForm` retournent la promesse pour rendre l’attente et verrouiller les nouvelles activations ; `loading` raccorde un bouton externe. Les parcours appelants restent responsables des erreurs/résultats incertains. `ManagementDialog` retient le focus, revient au déclencheur et autorise Échap hors commande, sans envoi à la fermeture. Les messages temporaires utilisent un portail au-dessus des fenêtres, en préservant le focus clavier.

Le cadre connecté défile dans `#app-main` ; les fenêtres et menus gardent leur propre défilement utile. Les rubriques montées conservent leurs brouillons. `application-frame.css` porte le cadre et `theme.css` les tokens, sans police externe. Les règles de composition et exceptions de hauteur de la barre d’action sont dans les [parcours SaaS E73](../../specifications/epic-73-animation-et-ou-coffrets/perimetres-parcours-saas.md) ; les [recettes isolées](../../exploitation/recette/animation/recettes-locales.md) donnent les sélections `shell`, `navigation`, `scroll`, `ergonomics` et les bancs de composants. Les attentes de dates et d’identité restent dans leurs conventions transverses.

## Recette sur appareils physiques

La simulation Chromium et une fenêtre de hauteur réduite ne remplacent pas un
essai sur Safari iOS et Chrome Android. Vérifier le clavier réel, les zones sûres,
les sélecteurs de dates, les téléchargements PDF/CSV, la lecture du QR et le retour
depuis Stripe dans l'environnement de test avant mise en production.
