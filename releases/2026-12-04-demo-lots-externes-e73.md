# DEMO du 4 décembre 2026 — Lots externes E73

La livraison porte sur les lots externes dans Backend, Marketplace et Live, et Animation. Les trois branches `demo` reprennent les arbres `main` publiés. Le service Commerçant sert déjà un arbre identique à son `main`. [Livraison DEMO précédente](2026-12-04-demo-integrale.md)

| Application | Version servie au relevé | Version candidate sur `demo` |
| --- | --- | --- |
| Backend | `bb05c55067976a44c98c2b58c270fa0d9c516d8f` | `9db009ac73563fbb06fb42f87a0898c44750c5fc` |
| Marketplace et Live | `fec982cabc55c318974b3c33271f4c43c7b2aeb2` | `ea13d5753cf14b7e6df375b6c5acb4d7a1e88e45` |
| Animation | `9bad25878ed5bdde99e2c5d6d59973e1c8ac3063` | `463715b2cb9b6b4287b4e4708d777a7cfa7ac0dd` |

## Changements livrés

- Dans **Animation**, les organisateurs habilités peuvent publier la dotation externe avec les modalités de remise à compléter. Pendant la période effective de jeu, ils peuvent ajouter un lot ou des exemplaires. Les ajouts prolongent l’ordre du tirage et les quantités sont regroupées par lot à l’écran.
- Le gestionnaire peut renseigner le responsable et les consignes après le tirage, jusqu’au gel terminal. Dans **Mes lots** sur Live, le bénéficiaire d’un lot encore à remettre retrouve les modalités à jour lors de sa prochaine lecture.
- Le tableau de pilotage Animation affiche **Qualification** comme intitulé de colonne. Le guide de l’organisateur décrit les ajouts et la remise. [Spécification des lots externes](../docs/specifications/epic-73-animation-et-ou-coffrets/dotation-lots.md#e73-evo-dotation-externe) · [Guide Animation](../docs/produit/formation/animation/guide-quotidien-localeo-animation.pdf)

## Configuration et migration

Au relevé, le registre PostgreSQL DEMO compte 252 entrées jusqu’à v355. La migration **v356** ajoute une relation nullable entre les exemplaires supplémentaires et leur lot source, avec une contrainte qui impose la même animation. Les lignes historiques restent valides avec cette colonne vide. Le workflow sauvegarde la base, applique v356, puis déploie Backend, Marketplace et Live, et Animation. [Procédure d’exécution et de reprise](../docs/exploitation/deploiement/deployer-localeo-github-actions.md#7-migrer-et-déployer-les-sha-approuvés)

Le lot utilise les paramètres Render actuels. L’exécuteur injecte le SHA de cette révision documentaire via `LOCALEO_DOCUMENTATION_REVISION`. Le générateur de démonstration tient compte de l’ordre d’insertion des lots sources et de leurs exemplaires.

## Vérifications et recette DEMO

Les contrôles ciblés couvrent v356 sur PostgreSQL 18 jetable, les règles de dotation et de projection privée, le contrat Animation, la remise dans Live et la concordance des PDF. Les 12 tests ciblés Animation ont réussi. Les parcours du guide Commerçant restent centrés sur les bons numériques et leur validation. La recette élargie du générateur s’est arrêtée au délai imparti après huit succès et les suites élargies Live restent incomplètes. Le test de passage hors période échoue aussi sur la version de référence. [Preuves et réserves E73](../docs/specifications/epic-73-animation-et-ou-coffrets/verification-livraison.md#e73-evo-dotation-externe)

Après déploiement, vérifier v356 dans le registre et la santé du Backend. Sur une animation de recette, vérifier l’ajout d’exemplaires pendant la période active, le refus après gel, la mise à jour des consignes dans **Mes lots** et l’accès au PDF depuis Animation.

L’epic E73 garde son statut **Terminée**. Cette livraison porte sur l’évolution du 4 décembre. [Roadmap commune](../docs/roadmap/README.md)
