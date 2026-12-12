# Audit ergonomique — Localeo Pro et Localeo Animation

## Lisibilité des pages Animation dans Pro — 21 novembre 2026

Demande : réduire l’empilement des onglets sur mobile et PC pour remonter les
informations utiles. Base Commerçant `f96bdff`, arbre propre avant intervention.
Correctif Commerçant `7afabd2`, commité et poussé sur `main`.
La reproduction locale à 320 px plaçait le titre de la première animation à
677,7 px : en-tête, navigation sur deux lignes, grand encart d’invitations puis
catégories occupaient presque tout le premier écran.

Le correctif distingue les destinations et les catégories : navigation dans
l’en-tête, **Rubriques** replié sur mobile, trois catégories sur une ligne et
raccourci d’invitations compact. La mission précède le kit dans la fiche ; les
actions scanner/préparation sont regroupées. Une préparation individuelle garde
son retour et ses étapes sans répéter la navigation générale. Le changement de
catégorie conserve aussi le focus clavier sur l’onglet actif.

### Preuves locales

- Reproduction avant correction : `animation-layout.spec.js --grep 320`, un
  échec géométrique attendu et un succès à texte agrandi. Après correction :
  **11/11** nouveaux scénarios, largeurs 320, 390, 1280 et 1440 px, clavier,
  texte à 200 %, chargement/vide/erreur, retours et absence de commande à la
  consultation. Le premier titre est désormais au-dessus de 420 px.
- Recette navigateur élargie : **47/49 succès** avec `animation-layout`,
  `animations`, `animation-kit`, `suivi-animation`, `e78-vitrines` et
  `business-ux` (dont axe). Les deux échecs de `animation-kit` attendent un
  ancien guide replié ; ils sont reproduits au même endroit sur `f96bdff` dans
  un worktree isolé. Les assertions ne sont pas modifiées. La comparaison est
  conservée localement dans `test-results/animation-kit-baseline`.
- `npm test` : **695 tests réussis, 95 fichiers réussis** ; la commande sort en
  échec car Vitest collecte `tests/release-receipt.test.cjs`, conçu pour Node.
  Cette erreur de collecte est reproduite sur `f96bdff` ; le lanceur prévu
  `npm run test:release-receipt` réussit ses **2/2** tests.
- Build isolé du lanceur Playwright réussi. Captures finales examinées : liste
  320/1280 px, détail et préparation 390 px, texte agrandi 320 px. Rapports et
  captures locaux non versionnés dans `localeo-commercant/test-results/animation-ux-final` ;
  reproduction initiale dans `test-results/animation-layout-before`.

La [spécification commerçant](../../specifications/transverses/espace-commercant/README.md#navigation-et-lisibilité-des-animations--21-novembre-2026)
décrit le nouvel agencement. Sans impact sur les contrats/API, droits, règles
backend, persistance, migrations ou générateur : seules la présentation et la
gestion du focus changent, les données et commandes sont conservées. Aucun
paramètre d’exploitation ni guide PDF à régénérer : ses accès restent valides.
Recette sur navigateur Chromium avec données synthétiques ; pas de contrôle sur
appareil physique ni de déploiement. Les limites de tests ci-dessus restent
distinctes du correctif UX.

## Harmonisation sur Localeo CRM — 4 novembre 2026

À la demande de l’utilisateur, la référence visuelle devient Localeo CRM.
Cette évolution complète l’audit initial ci-dessous, sans modifier les parcours
métier ni rouvrir ses décisions. Bases applicatives : Pro `054feab` et
Animation `4f4b5e6`, dépôts propres avant intervention. Les travaux locaux de
carte CRM dans Backend/Projet et le classeur de prospection sont préservés.

| Divergence constatée | Correction dans les sources |
| --- | --- |
| Fonds beige/bleutés, couleurs de texte différentes | Fond de travail `#f5f7f9`, texte `#183243`, secondaire `#526575`. |
| Navigation latérale sombre et sélection orange/bleue | Menu clair, sélection vert doux et repère actif accessible, mêmes rubriques et accès autorisés. |
| Actions orange dans Pro, bleues dans Animation et certains workspaces Pro | Primaire vert `#09685e` avec texte blanc ; secondaire bordé ; survol cohérent et commande destructive distincte. |
| DM Sans, titres et dimensions variables | Police système, corps 14 px, titres 25/18/15 px (23 px pour le titre mobile), signature conservée. |
| Rayons, champs et contours hétérogènes | Tokens locaux communs aux composants : panneaux 12 px, boutons 9 px, champs 7 px, contour `#d8e1e7`, focus ocre. |

Les cibles de 44 px, champs mobiles de 16 px, navigation au clavier, confirmations,
messages d’erreur et préférences de réduction des mouvements sont conservés.
La cohérence concerne les repères et composants : le scanner commerçant et le
guide de préparation organisateur gardent leur rôle et leur place.

Les règles sont corrigées dans les feuilles et composants propriétaires, sans
nouvelle feuille de surcharges. Les couleurs de gravité, séries des graphiques,
aperçus Live et visuels personnalisés des flyers restent distinctes des couleurs
de commande. La revue indépendante a notamment identifié et fait corriger une
discordance de légende graphique, des survols bleus résiduels, un fond de
progression CSS invalide et un focus de liste rogné. L’inspection visuelle du
scanner a conduit à conserver des repères de visée orange clair sur la caméra sombre,
indépendants du vert des commandes.

Les contrastes calculés de la palette commune sont de **6,66:1** pour blanc sur
primaire, **7,01:1** pour la navigation active et **5,62:1** pour le texte secondaire
sur fond de travail. Le focus ocre sur blanc est à **4,12:1**. Ces mesures ne
remplacent pas les recettes navigateur des composants.

### Vérifications de l’harmonisation

Les recettes utilisent des réponses synthétiques, sans environnement opérateur
ni API réelle. Les captures PC/mobile ont été examinées, y compris le menu à
320 px, l’accueil Pro, la liste/édition des prestations, la fiche Animation et
son assistant. Les scénarios comprennent le texte agrandi et l’accès au clavier.

| Application / contrôle | Preuve locale |
| --- | --- |
| Pro — unités isolées | `node node_modules/vitest/vitest.mjs run --config scripts/audits/vitest-ergonomie.config.mjs --maxWorkers=2` : **53 tests réussis**, sans `.env` opérateur. |
| Pro — build et navigateur | Build Playwright isolé réussi ; **54 scénarios distincts**, **84 exécutions réussies** en comptant les replays après corrections. Bancs `management-ergonomics`, `business-ux`, `mobile-header`, `operational-ux`, `employee-management-ux`, `employee-confirmation`, `validation-merchant-ux`, `security-headers` et `employees` via `node node_modules/@playwright/test/cli.js test … --workers=2`. |
| Pro — vérification visuelle finale | Captures 390/1280 px de l’accueil, du focus des prestations et du scanner réellement prêt avec média Chromium synthétique. Badge blanc et repères de visée lisibles, sans caméra utilisateur. |
| Animation — TypeScript, ESLint | `node node_modules/typescript/bin/tsc --noEmit` et `node node_modules/eslint/bin/eslint.js src vite.config.ts` réussis. |
| Animation — tests Node | `node --test tests/*.test.mjs` : **299 tests réussis**. |
| Animation — builds | `node scripts/build-generation-tests.mjs` et build de la configuration Vite de production en isolation réussis, service worker généré. Avertissement de taille du chunk principal supérieur à 500 ko. |
| Animation — cadre et pages | `WORKSPACE_CASE=shell node tests/browser/animation-workspace-ux.mjs` : **10 formats** ; même banc sans sélection : **40 parcours** réussis. |
| Animation — composants et abonnement | `node tests/browser/workspace-primitives.mjs` : **188 contrôles** ; `node tests/browser/modules.mjs` : **70 scénarios, 994 assertions** réussis. |

Les assertions historiques de police et de couleur du renouvellement Animation
sont adaptées au changement demandé (DM Sans → système, primaire bleu → vert).
La distinction entre action principale et secondaire, ainsi que les contrôles de
clavier, de largeur et de droits, sont maintenus. La revue indépendante finale
ne relève plus de défaut bloquant sur les écarts qu’elle avait signalés.
Dans Pro, le test de sécurité vérifie désormais la police système et l’absence
de requête de police après retrait de l’import et du préchargement DM Sans devenus
inutiles ; les assertions CSP, blocage du script en ligne, cache et compression
restent présentes. Les contrôles documentaires et `git diff --check` réussissent.
Le build Pro signale l’import dynamique également statique de `ValidationHistory`,
sans échec ; aucune modification de découpage de bundle n’est introduite ici.

Impacts : présentation dans Pro/Animation et documentation transverse uniquement.
Aucun contrat API, règle métier, droit, format de données, migration, générateur
de démonstration ou paramètre serveur modifié. Les styles restent locaux aux
dépôts pour préserver leurs déploiements indépendants. Aucun commit, push ou
déploiement n’est réalisé au titre de cette demande ; les preuves locales ne
valent pas une recette authentifiée sur TEST ou sur appareil physique.

## Audit initial du 1er novembre 2026

Date : **1er novembre 2026**. Périmètre : applications de gestion sur PC et
mobile, avec Localeo Pro comme référence de présentation et corrections dans
les deux applications. Bases : Pro `6c7489e`, Animation `9b0eb7a`, complétées
par les travaux locaux conservés, notamment le défilement unique Animation.
Cet audit décrit le code local et des recettes isolées, pas un déploiement.

## Référentiel et méthode

Lecture des composants partagés et des parcours, revue indépendante des
confirmations et reprises d’erreur, puis tests navigateur avec API synthétiques.
Les critères retenus sont : repères de navigation stables, action principale
identifiable, commandes nommées, confirmations explicites, visibilité des états,
reprise après erreur, usage clavier, lisibilité au zoom et accès tactile.

Références : [WCAG 2.2](https://www.w3.org/TR/WCAG22/), notamment noms des champs,
focus et identification des erreurs ; [recomposition du contenu à 320 pixels](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html),
[fenêtres modales accessibles](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/)
et [cibles de 44 × 44 pixels](https://www.w3.org/WAI/WCAG22/Understanding/target-size-enhanced.html).
Le confort tactile de 44 pixels est une convention Localeo, correspondant au
critère renforcé AAA, et non une présentation du minimum AA. Les essais de texte
à 200 % complètent les petits formats ; ils ne constituent pas une certification
WCAG ni un audit exhaustif RGAA.

## Constats et corrections

| Sujet | Écart démontré | Correction appliquée |
| --- | --- | --- |
| Navigation clavier Pro | Aucun accès d’évitement ; Échap dans Compte pouvait laisser le focus sur le corps de page. | Lien « Aller au contenu » et restitution du focus au déclencheur du menu. |
| Menus Pro sur écran bas | La déconnexion pouvait sortir de l’écran en paysage avec texte agrandi. | Menu Compte borné et défilant ; actions conservées et accessibles. |
| Lisibilité Pro | Champs à taille fixe malgré le zoom ; pied de page débordant à 320 pixels avec texte agrandi. | Tailles adaptatives et retour à la ligne à la source ; liens du compte portés à 44 pixels. |
| Navigation mobile Pro | Au texte agrandi, les mots du menu se coupaient en plusieurs morceaux et la réserve sous le contenu était fixe. | Grille adaptative comme Animation ; réserve ajustée à la hauteur réelle du menu pour garder les dernières actions accessibles. |
| Reprise d’erreur Pro | Les prestations ne proposaient aucune reprise après un échec de lecture. | « Réessayer » relance uniquement le GET ; aucune commande métier rejouée. |
| Erreurs de formulaire Pro | Le retour du changement de mot de passe restait sans focus explicite. | Réutilisation du message partagé, avec focus sur le retour et présentation homogène. |
| Confirmations salariés Pro | Confirmation générique après une longue liste, hors champ et sans focus. | Confirmation auprès du salarié, verbe, cible et conséquences explicites ; focus et défilement, puis retour au déclencheur après abandon. |
| Navigation Animation au zoom | En-tête et barre mobile trop hauts ; libellés découpés dans quatre colonnes. | Repères compacts ; disposition adaptative des mêmes destinations sans supprimer les accès. |
| Alertes Animation | Actions et titres comprimés en colonnes étroites, notamment Publication/Actualiser. | Retour à la ligne et place réservée au message ; pictogramme et action lisibles. |
| Reprise de configuration Animation | Après un conflit sur les lots, une action pouvait être recouverte par la barre fixe. | La zone de défilement réserve la hauteur réelle de la barre lors du positionnement d’une action ; reprise vérifiée par clic ordinaire. |
| Liste Animation | Filtres sans nom accessible et contraste insuffisant du badge Brouillon. | Filtres nommés et contraste renforcé ; vérification automatique ciblée de la liste. |
| Fenêtres Animation | Des fenêtres manuelles n’isolaient pas le clavier et ne rendaient pas le focus. | Primitive `ManagementDialog` commune : nom accessible, focus contenu, fond isolé, Échap avant commande et retour au déclencheur. |
| Retrait d’un commerçant | Annuler le prompt de motif déclenchait néanmoins le refus ; boutons et cases sans nom accessible. | Abandon sans requête et commandes nommées avec la cible. |
| Actualités Animation | Bouton de publication blanc sur orange ; commande trop large au zoom ; confirmation générique. | Action principale bleue comme Pro, contenu adaptable, confirmation « Publier », « Programmer », « Masquer » ou « Supprimer ». |

Les modales communes couvrent notamment la suppression des brouillons,
la préparation de publication, les invitations commerçants, les actualités,
la commande de lots et les demandes de factures. Les boutons, champs et
messages sont corrigés dans leurs composants ou styles sources, sans ajout
d’une feuille globale masquant les défauts par accumulation de surcharges.

## Principes conservés et harmonisés

- Sur PC : rubriques regroupées, titres et contexte de travail, accès secondaire
  distinct de l’action principale ; tableaux pour les données comparables.
- Sur mobile : navigation principale accessible, filtres repliables, listes
  présentées en fiches lorsque nécessaire, champs et actions dans la largeur.
- Clavier : focus visible, confirmations accessibles, fermeture volontaire et
  retour au point d’entrée ; pas de validation déclenchée par la fermeture.
- Retours : chargement, vide, erreur et succès distincts ; relecture explicite
  après une lecture échouée, sans répétition automatique d’une écriture.
- Commandes sensibles : conséquence et cible annoncées, état en cours visible,
  doubles activations bloquées, droits et versions du serveur préservés.

Pro et Animation gardent leurs tâches et leurs composants propres. L’homogénéité
porte sur les comportements observables, les repères, les tailles et les états,
sans imposer les mêmes fonctionnalités à un commerçant et à un organisateur.

## Preuves et limites

Les bancs utilisent des comptes et données synthétiques, sans fichier
d’environnement opérateur ni réseau métier réel. Les reproductions avant
correction couvrent notamment le focus perdu, l’absence de lien d’évitement,
le menu inaccessible en paysage, les confirmations salariés et les débordements
au zoom. Les scénarios d’abandon vérifient l’absence de commande.

| Dépôt / contrôle | Résultat |
| --- | --- |
| Pro — `npx vitest run --config scripts/audits/vitest-ergonomie.config.mjs --maxWorkers=2` | **36 tests réussis** dans 7 fichiers : cadre, compte, navigation, focus, salariés et reprise de lecture des prestations. Configuration isolée versionnée, sans `.env` opérateur. |
| Pro — Playwright : `management-ergonomics`, `employee-confirmation`, `business-ux`, `mobile-header`, `operational-ux` | **32 scénarios distincts réussis** ; 16 écrans métier à 390/1024/1440 pixels, contrôles clavier et zoom 320/390/1280/1440, paysage 844 × 390. Axe ne détecte aucune violation dans les états contrôlés. Build isolé réussi. |
| Pro — `perimetres` | **4 scénarios Animation seule réussis** ; travaux locaux antérieurs conservés. |
| Animation — `node --test tests/*.test.mjs`, TypeScript et ESLint | **295 tests unitaires réussis**, types et lint réussis. Adaptation du chargement CSS du banc d’invitations, sans changement de ses assertions. |
| Animation — `node scripts/build-generation-tests.mjs`, puis `WORKSPACE_CASE=ergonomics node tests/browser/animation-workspace-ux.mjs` | Build isolé réussi et **10 formats réussis**, de 320 à 1600 pixels, dont paysage 844 × 390 et texte à 200 %. Axe ne détecte aucune violation sur la liste et ses filtres dans ces états. |
| Animation — même banc avec `WORKSPACE_CASE=shell`, puis `WORKSPACE_CASE=scroll` | **8 parcours du cadre partagé et 8 parcours de défilement réussis** ; régression des travaux locaux antérieurs vérifiée. |
| Animation — `node tests/browser/news-action-feedback.mjs` | **165 contrôles réussis** : publier, annuler, reprise du focus, confinement clavier et verrouillage pendant la commande, succès/échec, 1280/390/320 pixels dont texte à 200 %. |
| Animation — `node tests/browser/finance-workspace-ux.mjs` | **215 contrôles réussis** : lecture, filtres, droits, confirmation de demande de factures, Échap et abandon sans écriture, PC/mobile/texte agrandi. |
| Animation — `node tests/browser/merchant-consent-ergonomics.mjs` | **4 formats réussis** : annuler le refus ou l’acceptation d’un retrait n’émet aucune commande ; refus confirmé envoyé une fois ; confirmation d’annulation d’invitation accessible. |
| Animation — `node tests/browser/passport-publication.mjs` | **158 contrôles réussis** sur la publication et ses confirmations, dont traitement en cours et réconciliation. |
| Animation — `node tests/browser/hunt-preparation.mjs` | **294 contrôles réussis** à 1280/390 pixels, dont boutons de fermeture désactivés et Échap sans effet pendant l’annulation d’une commande de lots. |
| Animation — `node tests/browser/animation-lots.mjs` | **Parcours complet réussi** : sélection, sauvegarde, commande, annulation, conflit concurrent 409, verrous après paiement/publication, erreurs de lecture et reprise, permissions et mobile. Clics ordinaires, sans forcer les actions masquées. |
| Revue indépendante des diffs | Aucun blocage introduit repéré sur les confirmations, le consentement et les gestionnaires de commandes. Revue en lecture, distincte des tests exécutés. |
| Documentation — `python scripts/check_guidance.py --changed --all-markdown` et `python scripts/sync_documentation.py --check-sources` | **5 guides, 140 liens locaux et 132 sources exportées vérifiés**, aucune erreur ; `git diff --check` réussi dans les trois dépôts modifiés. |

Les commandes Playwright complètes figurent dans le README Pro. Dans PowerShell,
définir `$env:WORKSPACE_CASE='ergonomics'` avant le banc Animation, puis changer
cette valeur pour `shell` et `scroll` et retirer la variable à la fin.

Les anciens tests `business-ux` Pro utilisaient des sélecteurs et des réponses
de facturation dépassés. Ils ont été alignés sur les sources et contrats déjà
présents dans HEAD, sans modifier ces écrans ni retirer leurs assertions métier.
Le banc `animation-lots` a également reçu la réponse synthétique manquante de
`selecteurs/coffrets/synthese`, appelée par un composant inchangé dans HEAD.
Ses assertions métier sont conservées ; les notifications sont fermées avec
leurs boutons explicites avant la reprise de saisie.
La suite unitaire Pro complète a été interrompue, sans résultat global ; aucun script lint ou
typecheck n’y est déclaré. Les captures locales restent dans leurs répertoires
`tmp/`, non versionnés.
Les essais sur appareils physiques, lecteurs d’écran et PWA installées ainsi
que les parcours de paiement réel ne sont pas exécutés. Toutes les combinaisons
de données, de droits et de pages ne sont pas couvertes par ces recettes.

## Impacts

Applications modifiées : **Commerçant et Animation** ; documentation canonique :
**Projet**. Pas de contrat API, règle d’éligibilité, permission, migration,
configuration d’exploitation ou générateur modifié. Le backend reste propriétaire
des transitions et refus : la correction du retrait porte sur l’émission de la
commande par l’interface après consentement, pas sur sa règle métier.

Les états de la roadmap et les conditions de clôture E73 restent inchangés.
Les modifications de scan Pro et de défilement Animation préexistantes sont
conservées. Aucun commit, push ou déploiement ne fait partie de cette demande.
