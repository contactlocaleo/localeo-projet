# Préparation DEMO et PROD du 6 décembre 2026

Le lot reprend les sources publiées sur `main` de Backend, Marketplace et Live,
Animation et Pro. Pro entre dans la livraison PROD. En DEMO, son site sert déjà
un arbre identique au candidat. Marketplace livre ensemble Coffrets et Live.

## Parcours livrés

- **Animation et Backend.** Les résultats du tirage restent provisoires jusqu'à
  validation par lot. La liste **Lots et remises** permet de traiter les résultats
  à valider et le badge de navigation compte ces dossiers avec les lots à remettre.
  Les envois aux gagnants suivent la validation de chaque lot. [Validation et annonces](../docs/specifications/epic-73-animation-et-ou-coffrets/validation-gagnants.md)
- **Live.** Un lien de gain valide donne accès à **Ajouter à mes lots** sur
  l'appareil courant. Le lot enregistré se rouvre dans **Mes lots**. Le lot de
  livraison apporte aussi les résultats personnels du tirage, les fiches et
  parcours mobiles et l'ouverture d'un bon ou Coffret depuis la participation.
  La livraison PROD reprend en plus la récupération groupée, le retrait des
  participations supprimées et la lecture des modalités de remise à jour.
  [Parcours habitant](../docs/specifications/epic-73-animation-et-ou-coffrets/localeo-live-entree-unique.md)
- **Pro.** La livraison PROD met à jour les contrats embarqués. La remise d'un bon
  en commerce suit le parcours décrit dans le guide. [Guide Commerçant](../docs/produit/formation/commercant/guide-quotidien-commercant.md#4--remettre-un-lot-à-un-gagnant)

## DEMO

| Application | Version servie au relevé | Candidat de livraison |
| --- | --- | --- |
| Backend | `dc061bdcd71a62657f933dec5a46c6a47e99d2cd` | `b658bbb0f6f8462017cb639a91926cd09e67d5db` |
| Marketplace et Live | `ea13d5753cf14b7e6df375b6c5acb4d7a1e88e45` | `14f814edbcff823fa93b8897cce97c6fcfee071b` |
| Animation | `fac297560885baf357a425f31abff4d499da2abf` | `0725205a0cddbe808413df2ee8e55d4c6d88ea91` |
| Pro, déjà servi | `b46ca13942be65a8530ac0af9842e327e64f60f2` | Même arbre que `main` |

Le registre DEMO contient 254 entrées jusqu’à **v357**. Le dossier couvre les
migrations **v358 et v359**. Le workflow sauvegarde la base, puis le job
`transition` attend la confirmation opérateur de la pause des nouveaux
tirages libres et Coffrets, de leurs traitements et du drainage des
transactions actives. Il poursuit ensuite les deux migrations et livre
Backend, Marketplace et Live, puis Animation dans le même lancement.
[Exécution de la transition](../docs/exploitation/deploiement/deployer-localeo-github-actions.md#déploiement-avec-une-phase-intermédiaire)

Après vérification des versions livrées, contrôler la reprise des opérations
déjà préparées et rouvrir les commandes avec les workers compatibles.
[Bascule des tirages](../docs/exploitation/operations-metier/animation/gerer-tirages-libres-animation.md#bascule-vers-la-validation-individuelle)

La comparaison des sources ne relève aucune nouvelle clé de configuration
sur ces trois services en DEMO. Conserver les valeurs de la cible, notamment
le mode actuel de l'ordonnanceur. Le workflow fournit la révision du bundle
documentaire au Backend.

## PROD jusqu’à v359 en un lancement

| Application | Version servie au relevé | SHA de livraison sur `prod` |
| --- | --- | --- |
| Backend | `ce72a9b668cbfdd6f7d59ba5f7aec97697780fd2` | `f05fd9c0bc84b97bcb1621540d4e1291b21c7de3` |
| Marketplace et Live | `c2796eff1b89290db3d54956306ac25388f25e1a` | `178737820b4e0ae521ab0d26c242e77ae911a64d` |
| Animation | `4511f98b835171423e832b73405496a6831c2ec8` | `049ef2479ba625392b91ac6d80f355e42541bbf2` |
| Pro | `dd0584331915f5d1e5f1a6309cf90ed573cf9482` | `001c0cb2d5ae0e50f060b1a5350555d158f4c1db` |

Les quatre branches `prod` contiennent les arbres de `main` retenus. Le registre
relevé compte 243 entrées jusqu’à **v346**. La publication du dossier exige la
revue de l’isolation PROD. [Installation et publication](../docs/exploitation/deploiement/installer-executeur-deploiement.md#3-fixer-le-dossier-et-la-révision-autorisés)

1. Après la sauvegarde, appliquer **v347 à v354**, déployer le lecteur Live
   `33b10413f6a7e963d14948f993c3539d650c1a2a` puis le Backend compatible
   `7f95395f90905594f743b097172567fb7ef7635a` sur v354.
2. Dans le même run, confirmer le drainage de la version précédente, de l’ancien
   ordonnanceur et de la purge Live. Constater la suspension des tirages libres
   et Coffrets, de leurs traitements et le drainage de leurs transactions.
   [Retrait du limiteur Live](../docs/exploitation/deploiement/deployer-localeo-github-actions.md#retrait-du-limiteur-de-lectures-live) · [Pause des tirages](../docs/exploitation/operations-metier/animation/gerer-tirages-libres-animation.md#bascule-vers-la-validation-individuelle)
3. Le workflow applique **v355** depuis le checkout du Backend compatible, puis
   **v356 à v359** depuis celui du Backend final. Il livre les quatre révisions
   finales et contrôle leurs reçus. La recette précède la réouverture des tirages.
   [Déploiement avec une phase intermédiaire](../docs/exploitation/deploiement/deployer-localeo-github-actions.md#déploiement-avec-une-phase-intermédiaire)

La recette sur PostgreSQL 18 jetable a confirmé les 13 migrations, la readiness
sur v354 et v359, et le refus de la suite avant la confirmation. GitHub et
Render ont été simulés pour cet essai. Les [paliers du 5 décembre](2026-12-05-prod-v354-v356.md)
retracent la préparation antérieure.

Pour PROD, vérifier la politique de l'ordonnanceur E87 lors de la bascule. Au relevé,
le mode PostgreSQL n'est pas activé dans la configuration propre du service.
Les clés de connexion `LISTEN`, de déclenchement et d'identité de purge sont à
examiner pour les seules capacités retenues en PROD. [Configuration et bascule E87](../docs/exploitation/batchs/planifier-et-superviser-batchs.md#bascule-groupée-vers-postgresql)

## Preuves et décisions

E73 reste terminée. Les décisions de clôture de la préparation PROD du
5 décembre s'appliquent aux paliers déjà revus. E87 est livré partiellement
et garde son statut **À faire**. Les versions embarquées des guides Animation
et Commerçant correspondent aux PDF canoniques. Les preuves et les réserves
des parcours de tirage et Live sont consignées dans les dossiers locaux.

Sur la cible, vérifier le registre et la santé du Backend avant les interfaces.
Recetter un résultat en attente de validation, ses canaux, le badge, puis un
lien de gain qui ouvre **Mes lots** après ajout. En cas d'échec, relever l'étape
et son état avant reprise. [Contrôles et reprise](../docs/exploitation/deploiement/deployer-localeo-github-actions.md#reprise-et-restauration)
