# Préparation DEMO et PROD du 6 décembre 2026

Le lot reprend les sources publiées sur `main` de Backend, Marketplace et Live,
Animation et Pro. Pro entre dans le palier PROD. En DEMO, son site sert déjà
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
  Le palier PROD reprend en plus la récupération groupée, le retrait des
  participations supprimées et la lecture des modalités de remise à jour.
  [Parcours habitant](../docs/specifications/epic-73-animation-et-ou-coffrets/localeo-live-entree-unique.md)
- **Pro.** Le palier PROD met à jour les contrats embarqués. La remise d'un bon
  en commerce suit le parcours décrit dans le guide. [Guide Commerçant](../docs/produit/formation/commercant/guide-quotidien-commercant.md#4--remettre-un-lot-à-un-gagnant)

## DEMO

| Application | Version servie au relevé | Candidat de livraison |
| --- | --- | --- |
| Backend | `dc061bdcd71a62657f933dec5a46c6a47e99d2cd` | `b658bbb0f6f8462017cb639a91926cd09e67d5db` |
| Marketplace et Live | `ea13d5753cf14b7e6df375b6c5acb4d7a1e88e45` | `14f814edbcff823fa93b8897cce97c6fcfee071b` |
| Animation | `fac297560885baf357a425f31abff4d499da2abf` | `0725205a0cddbe808413df2ee8e55d4c6d88ea91` |
| Pro, déjà servi | `b46ca13942be65a8530ac0af9842e327e64f60f2` | Même arbre que `main` |

Le registre DEMO contient 254 migrations jusqu'à **v357**. La livraison attend
**v358 et v359**. Avant le lancement, suspendre les nouveaux tirages et leurs
traitements, puis laisser terminer les transactions actives. Le worker
de tirage était activé au relevé. Le dossier passe en revue avant la
confirmation de cette fenêtre. Après les migrations et le déploiement des
trois services, reprendre avec les workers compatibles et vérifier la reprise
des opérations déjà préparées. [Bascule des tirages](../docs/exploitation/exploitation/gerer-tirages-libres-animation.md#bascule-vers-la-validation-individuelle)

La comparaison des sources ne relève aucune nouvelle clé de configuration
sur ces trois services en DEMO. Conserver les valeurs de la cible, notamment
le mode actuel de l'ordonnanceur. Le workflow fournit la révision du bundle
documentaire au Backend.

## PROD par paliers

| Application | Version servie au relevé | Source `main` de l'état final |
| --- | --- | --- |
| Backend | `ce72a9b668cbfdd6f7d59ba5f7aec97697780fd2` | `f654ec4d232975202a29754caed393b1d3762d3f` |
| Marketplace et Live | `c2796eff1b89290db3d54956306ac25388f25e1a` | `96000837780486bd6115c156b59b66a0148aae26` |
| Animation | `4511f98b835171423e832b73405496a6831c2ec8` | `50f2095a57520d3e2def1a08920e361b1152a486` |
| Pro | `dd0584331915f5d1e5f1a6309cf90ed573cf9482` | `2d4f9f507a19a62aee3a1eb00a2ceb8aeac9531d` |

1. Revoir l'isolation PROD et publier par le canal Git habilité. Livrer d'abord
   le lecteur Live déjà préparé sur `prod` à `33b10413f6a7e963d14948f993c3539d650c1a2a`.
2. Livrer le Backend v354 `c25ed357586d239d363fd70df3cb2e25f601b2e0`, Animation
   `5474f93ceed4f53f67c861c8a33146363308fc86` et Pro
   `001c0cb2d5ae0e50f060b1a5350555d158f4c1db`. Le registre relevé compte
   243 entrées jusqu'à **v346**. Le palier applique **v347 à v354**.
3. Servir le Backend compatible avec le retrait du limiteur sur le schéma v354,
   drainer les anciens écrivains puis appliquer **v355** par l'opération
   spécifique. Relire le registre avant toute préparation du dernier palier.
4. Fixer les branches et le dossier finaux après cette transition. Prévoir
   **v356 à v359** selon le registre alors observé, avec la même pause des
   tirages qu'en DEMO avant v358–v359. Pro aura reçu son arbre final au palier v354.

Le plan des paliers précédents est détaillé dans la [préparation PROD du 5 décembre](2026-12-05-prod-v354-v356.md).
Le [retrait du limiteur](../docs/exploitation/deploiement/deployer-localeo-github-actions.md#retrait-du-limiteur-de-lectures-live)
fixe l'ordre de v355 et ses preuves. Les phases finales seront épinglées à la
tête de `prod` obtenue après les paliers précédents.

Pour PROD, vérifier la politique de l'ordonnanceur E87 au palier v354. Au relevé,
le mode PostgreSQL n'est pas activé dans la configuration propre du service.
Les clés de connexion `LISTEN`, de déclenchement et d'identité de purge sont à
examiner pour les seules capacités retenues en PROD. [Configuration et bascule E87](../docs/exploitation/technique/planifier-et-superviser-batchs.md#bascule-groupée-vers-postgresql)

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
