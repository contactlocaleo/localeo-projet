# DEMO du 5 décembre 2026 — File de traitement et reprise des cadences

| Backend | SHA |
| --- | --- |
| Version servie au relevé | `e98083fd02edd71adb0f0b4bc977670d4de8f1ba` |
| `main` inclus | `0742ebbc26082ecef9a430d49025339aeb16c1f8` |
| Candidat publié sur `demo` | `dc061bdcd71a62657f933dec5a46c6a47e99d2cd` |

L’arbre du candidat correspond à celui du `main` indiqué. La livraison porte
sur le Backend et sa documentation. Elle couvre une partie de l’**EPIC 87**
qui garde le statut **À faire**. [Critères de l’EPIC 87](../docs/roadmap/a-faire/epic-87-ordonnancement-postgresql-supervision-batchs-backlog.md#critères-dacceptation)

## Parcours livré

- **File de traitement** affiche les horodatages en heure de Paris, y compris
  la date de coupure de la purge.
- Dans **Planifications**, **Exécuter…** ouvre le formulaire manuel avec les
  paramètres du profil actif sélectionné. Les fenêtres Stripe à 14 et 90 jours
  sont distinctes.
- Le **Contrôle de cohérence** indique si les profils chargés concordent avec
  le registre PostgreSQL. Il présente les valeurs enregistrées et chargées par
  profil en cas d’écart. **Appliquer les cadences chargées** permet à un
  administrateur de confirmer les changements de période et de phase
  d’intervalles avec un coordinateur compatible, après les traitements engagés.
  [Guide de recette Ops](../docs/exploitation/operations-metier/localeo-ops.md#lire-le-contrôle-de-cohérence)

## Configuration et schéma

Render sert le Backend sur la branche `demo` avec déclenchement manuel.
Le registre PostgreSQL DEMO compte 254 migrations appliquées jusqu’à **v357**.
Le delta SQL est vide sur le candidat. Le workflow sauvegarde la base et
contrôle le registre. Il injecte la révision documentaire publiée dans la
configuration du Backend.

Le TARGET privé Backend conserve les réglages Render existants. Au relevé,
l’ordonnanceur PostgreSQL est en génération 2 et son dernier balayage date du
5 décembre à 22 h 09, heure de Paris. La cadence e-mail enregistrée est de
2 minutes, tandis que le Backend a chargé une cadence de 30 minutes. Après le
déploiement, vérifier les deux valeurs dans Ops avant toute décision
d’application. Une confirmation redonne la main au coordinateur, qui vérifie
le registre et peut rattraper les échéances déjà dues.

## Preuves et réserve

- Les 869 contrôles d’architecture et de l’API Ops et les 49 tests ciblés du
  parcours de lancement manuel et de l’API Ops ont réussi.
- La recette Chromium a vérifié la lecture et la confirmation sur ordinateur,
  à 390 et 320 px et avec texte agrandi. Le changement de révision invalide la
  confirmation et conserve le motif saisi.
- Sur PostgreSQL jetable, les scénarios de cohérence et de reprise passent.
  La suite E87 compte 20 réussites et un échec préexistant sur le contrôle du
  trigger de protection de la table `purges_executions_batch`.

## Recette DEMO et reprise

1. Vérifier `/sante`, le SHA du Backend, la fin de la sauvegarde et le registre
   v357 dans les preuves du workflow.
2. Ouvrir **Localeo Ops → File de traitement → Planifications**. Vérifier le
   fuseau, le contrôle de cohérence et les deux colonnes du profil e-mail.
3. Si la cadence chargée est approuvée pour DEMO et que le bouton est
   disponible, confirmer **Appliquer les cadences chargées** avec un motif.
   Vérifier **Conforme**, un dernier balayage plus récent et l’historique des
   prochains passages automatiques.
4. Ouvrir le formulaire d’un profil manuel et vérifier ses paramètres. Un
   éventuel passage de recette se fait sur DEMO avec une simulation proposée
   par le batch.

En cas d’échec du workflow, relever le point d’arrêt et la preuve d’exécution
avant toute relance. La révision Backend précédente est
`e98083fd02edd71adb0f0b4bc977670d4de8f1ba`. En cas de retour à cette révision,
contrôler le registre et les cadences réellement chargées avant de vérifier la
reprise des batchs. [Procédure de reprise](../docs/exploitation/deploiement/deployer-localeo-github-actions.md#reprise-et-restauration)
