# EPIC 81 — Bilan de réalisation locale

18 novembre 2026. **État produit à cette date · En cours.** Ce bilan concerne la réalisation locale des orientations de présentation O-01/O-02/O-03/O-06/O-07. La [clôture forcée du 30 novembre 2026](#clôture-forcée-du-30-novembre-2026) consigne les recettes d’ouverture et les vérifications juridiques restantes. L'[epic](../../roadmap/terminees/epic-81-parcours-ux-marketplace-20261118-backlog.md) et la [spécification](README.md) portent le périmètre.

## Comportements réalisés

- **O-01 :** l'accueil explicite sur mobile et ordinateur le parcours d'expériences locales auprès de plusieurs commerçants, sans supprimer recherche, coffrets ni animations.
- **O-02 :** la fiche distingue la promesse garantie des exemples indicatifs et rassemble validité, adresses et précaution de réservation dans le bloc de décision. Les données de garantie et d'exemples restent celles de l'API ; aucun droit supplémentaire n'est calculé par le frontend.
- **O-03 :** le formulaire dit que le coffret consommateur est activé après confirmation du paiement, que la durée commence alors, que la confirmation arrive à l'acheteur et que la carte peut ensuite être préparée et partagée par lui, sans envoi automatique au proche. Cette rédaction suit le comportement vérifié du backend et du composant de carte cadeau.
- **O-07 :** prix total, validité, rappel de réservation et liens CGV/confidentialité précèdent le bouton final. La soumission et la redirection conservent leur code existant.
- **O-06 :** les actions des cartes nomment Localeo Live et distinguent consulter du fait de s'inscrire ; une animation clôturée n'annonce pas une inscription même si le booléen source est incohérent. Le retour depuis une fiche Live utilise l'origine Marketplace publique configurée et la commune validée de la projection ; un paramètre de retour arbitraire ne choisit jamais la destination. En l'absence d'origine valide, le faux retour n'est pas affiché. La navigation same-origin vers Live convertit l'URL canonique en chemin React local, évitant une page introuvable tout en conservant l'état de retour. La recette déployée doit vérifier les deux domaines réellement configurés.

## Critères et preuves

| Critère | État au 18 novembre | Preuve ou limite |
| --- | --- | --- |
| E81-CA-01 | Réalisé localement ; qualification humaine ouverte | Quatre largeurs 320/390/430/1440 px dans `epic81-home.spec.cjs`, comprises dans la suite finale de 41 tests Playwright réussis. |
| E81-CA-02 | Présentation réalisée ; validation contractuelle du catalogue ouvert | `purchase-promise.test.cjs`, `purchase-premium.spec.cjs`, tests de fiche à 200 % et plusieurs largeurs ; les textes de chaque offre publiée restent à confronter aux CGV et aux partenaires. |
| E81-CA-03 | Présentation réalisée ; recette du message réel ouverte | Code backend de validation de paiement et carte cadeau relus ; test navigateur de la fiche et du cadeau après achat simulé. Aucun envoi réel effectué. |
| E81-CA-04 | Réalisé localement ; recette juridique publiée ouverte | Test navigateur vérifiant l'ordre DOM des liens et du bouton, le prix et la lisibilité mobile/200 %. Aucun POST d'achat. |
| E81-CA-05 | Réalisé localement ; recette déployée du changement de domaine ouverte | Tests de deux origines distinctes, contexte communal, rejet d'un retour forgé et d'une origine invalide, animation clôturée, retour depuis recherche et focus. Les domaines réellement servis et la configuration publique restent à vérifier sur TEST déployé. |
| E81-CA-06 | Non vérifié | L'environnement de lancement et l'inventaire du catalogue ne sont pas identifiés ici. Les placeholders de TEST ne prouvent pas leur présence en production. |
| E81-CA-07 | Non vérifié | Aucune relecture de fiches ou droits visuels par des commerçants réels n'a eu lieu. |
| E81-CA-08 | Protocole préparé, porte non levée | [Protocole TEST](recette-stripe-test.md) : isolation et innocuité des effets métier doivent être établies avant tout appel. |
| E81-CA-09 | Non exécuté | Ni session Stripe ni paiement, retour, webhook ou état d'achat issus d'une recette EPIC 81 ; aucun succès n'est déduit des mocks. |
| E81-CA-10 | Non exécuté | Les six scénarios avec de [vrais utilisateurs](../../../ateliers/ux-workshops/marketplace/2026-11-18/synthese/plan-tests-utilisateurs.md) restent à organiser. Les votes de l'atelier étaient simulés. |

## Contrôles exécutés

- `node --test tests/security/purchase-promise.test.cjs` : **5/5 réussis**, 0 échec/skip.
- `node scripts/run-visual-tests.cjs --port 8273 tests/visual/epic81-home.spec.cjs tests/visual/purchase-premium.spec.cjs tests/visual/discovery-premium.spec.cjs tests/visual/live-context-return.spec.cjs tests/visual/live-entry-redirects.spec.cjs --workers=2` : **41/41 réussis**, rapport `test-results/visual-runs/2026-11-18T22-47-37-868Z-15iADi` (sortie locale non versionnée).
- `node scripts/run-visual-tests.cjs --port 8273 tests/visual/desktop-layout.spec.cjs --grep "la fiche coffret reste contenue sur mobile|la fiche coffret reste lisible à 200" --workers=1` : **2/2 réussis**, rapport `test-results/visual-runs/2026-11-18T22-49-43-411Z-REb8mM`.
- Après la revue indépendante, `node scripts/run-visual-tests.cjs --port 8273 tests/visual/epic81-home.spec.cjs tests/visual/discovery-premium.spec.cjs tests/visual/live-context-return.spec.cjs --workers=2` : **26/26 réussis**, rapport `test-results/visual-runs/2026-11-18T22-52-51-685Z-z0Nqbe`. Le test mobile vérifie l'absence de doublon ; ceux de Live vérifient l'origine distincte/invalide et l'animation clôturée.
- `node --test tests/security/public-config.test.cjs tests/security/purchase-promise.test.cjs` : **7/7 réussis** après ajout de la configuration d'origine Marketplace.
- `npx eslint` sur les fichiers JS/JSX touchés : **réussi** ; `git diff --check` : **réussi**. Le `npm run lint` global a rencontré un `EPERM` en parcourant `output/bum-politique/pytest-approval-1` (signalé pendant la revue), sans résultat global exploitable.
- Contrôles documentaires `py -3 scripts/check_guidance.py` et `py -3 scripts/sync_documentation.py --check-sources` : **réussis**, sans erreur ni alerte (151 sources).

Le premier passage Playwright a exposé un lien same-origin aboutissant à une page introuvable et des assertions anciennes sur l'URL d'inscription. Le chemin a été corrigé, les assertions alignées sur la route canonique et la suite finale ci-dessus a été rejouée d'un seul tenant. Un autre scénario de retour attendait une étape intermédiaire qui n'existe plus pour une participation déjà enregistrée ; il vérifie désormais le trajet direct, l'erreur puis le retour avec focus et position conservés. Les échecs initiaux ne sont pas comptés comme des succès du passage final.

## Impacts et reste à faire

**Dépôts modifiés :** `localeo-marketplace` pour les textes, la navigation, les styles et leurs tests ; `localeo-projet` pour la spécification, le protocole et la roadmap. `localeo-backend`, `localeo-animation` et `localeo-commercant` ont été consultés ou évalués sans modification applicative. Aucun endpoint, schéma, règle de paiement, permission, migration, requête supplémentaire ou traitement périodique n'a été modifié ; les tests restent sur fixtures locales. Le générateur de démonstration n'a pas été modifié, car l'origine et la destination des contenus provisoires O-05 ne sont pas établies.

Avant une clôture ou une ouverture publique : vérifier les contenus et droits visuels de l'environnement effectivement publié, confirmer les textes juridiques et chaque promesse coffret, injecter `LOCALEO_MARKETPLACE_PUBLIC_ORIGIN` dans la configuration publique du service frontend puis tester le changement de domaine sur les deux domaines déployés, lever la porte de sécurité de la recette Stripe puis documenter son résultat, et réaliser les tests auprès de vrais utilisateurs. Aucun achat réel, commit, push ou déploiement n'a été effectué dans cette réalisation.

## E81-EVO-01 — Présentation publique et continuité du parcours

L'accueil PC présente la photographie existante en grand format à droite, sur un bandeau crème. Les cinq vues publiques utilisent les données de catalogue et les liens existants. Le détail du coffret annonce son nombre d'expériences dès l'entête. La nature du contenu, la promesse et les modalités restent lisibles au point de décision et dans la section ouverte par ce compteur.

| Critère | Résultat de la recette locale |
| --- | --- |
| E81-CA-11 | Les quatre scénarios `epic81-home.spec.cjs` passent à 320, 390, 430 et 1 440 px. La capture PC a été relue après le décodage de l'image. Rapport `2026-11-29T13-36-17-457Z-PN0oLA`. |
| E81-CA-12 | Les cas `discovery-premium.spec.cjs` passent, dont deux communes partageant le même code postal, le clavier, la lecture partielle, les filtres et la pagination. Rapport `2026-11-29T13-31-55-209Z-KJaTj6`. |
| E81-CA-13 | Les cas `city-premium.spec.cjs` passent. Les contrôles de rendu de `desktop-layout.spec.cjs` couvrent les onglets, les raccourcis flottants, la photographie à droite et les horaires publiés. Rapports `2026-11-29T13-31-55-212Z-4ihaZO`, `2026-11-29T13-38-31-857Z-zKCA0G` et `2026-11-29T13-40-42-080Z-SSgHT6`. |
| E81-CA-14 | Les cas d'achat, de validité, de cadeau et de consultation sans paiement passent sur données simulées. Achat et compteur sont accessibles à 320 px. La fiche reste lisible à 200 %. Le test `purchase-premium.spec.cjs` vérifie le prix avant l'action, le focus et la mention des prestations indicatives lorsque le texte éditorial est renseigné. Rapports `2026-11-29T13-31-55-209Z-KJaTj6` et `2026-11-29T13-38-31-857Z-zKCA0G`. |
| E81-CA-15 | Le trajet Accueil → Recherche → Ville → Commerce → Coffret et les retours retrouvent les sélections, la saisie et le contrôle d'origine. Depuis une autre origine, le lien Live identifie l'onglet Animations de la commune. Rapports `2026-11-29T13-31-55-209Z-KJaTj6` et `2026-11-29T13-35-09-392Z-4ExtB4`. |

Les rapports sont sous `test-results/visual-runs/` dans Marketplace. Les reprises ciblées vérifient la photographie à l'arrêt des animations, le compteur après resserrement du bandeau mobile, les raccourcis après changement d'onglet et le focus sur la fiche publique. ESLint ciblé et les huit tests Node des promesses et contenus de coffret passent.

Les scénarios historiques `MARKET-007` et `MARKET-008` échouent aux mêmes attentes dans le comparatif sur le SHA de départ `d5b4636`. Rapport de référence `2026-11-29T13-33-02-208Z-WO4Gje`. Ils couvrent des routes d'inscription et de suivi distinctes de la présentation du coffret. Les vérifications d'exploitation et de paiement réel E81-CA-08/09 restent ouvertes.

L'évolution est réalisée localement dans Marketplace et documentée dans Projet. La vérification des guides Commerçant et Animation confirme que les gestes de publication, leurs libellés et leurs captures de gestion restent applicables. Les contrats et données publiées sont consommés sans évolution du producteur.

### Écran d’achat du coffret

**Acheter ce coffret** ouvre l’écran d’achat avec le formulaire et le
récapitulatif du coffret. Le résumé à droite sur PC se réorganise sur mobile.
Le retour retrouve la fiche, le point de consultation et le bouton d’origine.
L’ancien lien `#coffret-buybox` permet toujours d’ouvrir directement l’achat.
Le prix et le nombre d’expériences se lisent dès le premier écran de la
fiche. La validation du formulaire et le suivi du paiement continuent
d’utiliser la demande et la confirmation du service d’achat.
Après un retour à la fiche pendant l’envoi, l’habitant rouvre l’écran d’achat
et relance la demande pour ouvrir le paiement. La reprise réutilise la même
clé et la saisie.

La recette `2026-11-29T15-09-50-661Z-qadHU8` valide l’écran d’achat à
320, 390 et 1 440 px, les liens juridiques, l’ancre historique et le retour.
Les commandes précédent et suivant restituent la saisie et le choix
**À offrir**. Les captures de l’achat à 390 et 1 440 px ont été relues.
La recette navigateur utilise une réponse de paiement simulée.
La reprise `2026-11-29T15-15-48-876Z-UAn33U` vérifie le retour pendant
l’envoi, la reprise de la même demande et la redirection après relance.
Le contrôle mobile `2026-11-29T15-16-36-776Z-OC9M3f` vérifie le retour au
bouton d’achat flottant avec sa position et son focus.

## Clôture forcée du 30 novembre 2026

E81 passe en **Terminée** sur demande explicite de clôture forcée lors de la préparation DEMO et PROD. Le candidat Marketplace `129be5e` inclut la refonte `8244339` et les ajustements d’achat du 29 novembre.

| Critères | Preuves disponibles et actions restantes |
| --- | --- |
| E81-CA-01 à CA-05 et CA-11 à CA-15 | Les campagnes Playwright locales documentent la présentation et la navigation. Les réponses de paiement étaient simulées. ESLint a réussi sur le périmètre ciblé. Le lint global a rencontré un `EPERM` et les échecs `MARKET-007/008` sont reproduits sur `d5b4636`. |
| CA-06/07 | Vérifier le catalogue d’ouverture, les contenus, les droits visuels et les promesses sur la cible. |
| CA-08/09 | Vérifier l’isolement de la recette Stripe TEST puis effectuer ses essais et contrôler l’issue du paiement. |
| CA-10 | Exécuter les six scénarios auprès d’utilisateurs réels. |

Configurer le retour Live vers `https://demo-coffrets.localeo.city` sur DEMO via `LOCALEO_MARKETPLACE_PUBLIC_ORIGIN`. L’origine PROD correspond au domaine attendu. Vérifier les liens interdomaines après la promotion, avec les textes et CGV de la cible. Le périmètre de présentation publique est sans impact sur les parcours des guides Animation et Commerçant.
