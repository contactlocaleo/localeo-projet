# DEMO du 5 décembre 2026 — Backend et Animation

La livraison réunit la reprise du suivi des e-mails Brevo, l’entretien de l’historique des batchs dans Localeo Ops et la modification des dates, inscriptions et capacités dans Animation. [Livraison DEMO précédente](2026-12-04-demo-lots-externes-e73.md)

| Application | Version servie au relevé | `main` inclus | Candidat publié sur `demo` |
| --- | --- | --- | --- |
| Backend | `9db009ac73563fbb06fb42f87a0898c44750c5fc` | `4df85ef75d152fee1c02d0b34d2aadc8ab8f41a4` | `e98083fd02edd71adb0f0b4bc977670d4de8f1ba` |
| Animation | `463715b2cb9b6b4287b4e4708d777a7cfa7ac0dd` | `a05edcf8bc4b688275dc872776d5287d2461c64d` | `fac297560885baf357a425f31abff4d499da2abf` |

Les arbres candidats correspondent aux arbres des deux `main` indiqués. La livraison couvre une partie des deux epics. **E85** est En cours et **E87** est À faire dans la roadmap commune. [Roadmap](../docs/roadmap/README.md)

## Changements livrés

- Dans **Animation → Dossier → Informations → Dates, inscriptions et capacité**, le gestionnaire justifie ses modifications dans un commentaire unique. Le serveur vérifie les changements et décide si l’organisateur doit confirmer la réouverture des inscriptions. Le guide embarqué présente ce formulaire et les écrans de résultats sur Live. [E85-CA-19](../docs/specifications/epic-85-parcours-organisateur/README.md#modifier-les-dates-les-inscriptions-et-la-capacité) · [Guide Animation](../docs/produit/formation/animation/guide-quotidien-localeo-animation.pdf)
- Dans **Ops → Planifications → Entretien de l’historique**, un administrateur peut simuler une purge puis la lancer par lots. Ops retente le même lot après un refus transitoire de verrou. Les règles de conservation protègent les preuves liées et les passages nécessaires à la supervision. [E87-CA-14](../docs/specifications/epic-87-ordonnancement-postgresql-supervision-batchs/README.md#recette-impacts-et-preuves) · [Procédure Ops](../docs/exploitation/operations-metier/localeo-ops.md#entretenir-lhistorique-des-exécutions-de-batchs)
- Le suivi des e-mails respecte le délai de reprise Brevo après un HTTP 429 et conserve les statuts déjà établis. Un même message est consulté au plus toutes les cinq minutes. Les messages jamais consultés passent en premier. [Reprise du suivi des e-mails](../docs/exploitation/batchs/reprendre-notifications-sortantes.md#quota-de-lecture-des-statuts-e-mails-brevo)

Le lot Backend contient aussi le script de préparation de participants destiné à la recette des tombolas sur TEST. Le guide Commerçant couvre les gestes Pro de participation et de validation, en dehors du formulaire organisateur et des opérations internes de ce lot. [Guide Commerçant](../docs/produit/formation/commercant/guide-quotidien-localeo-commercant.pdf)

## Configuration et migration

Le registre PostgreSQL DEMO observé le 5 décembre contient 253 entrées jusqu’à v356. La seule migration attendue est **v357**, qui crée le registre technique de purge et son index d’unicité pour la purge active. Elle s’applique sur la version Backend servie. Le générateur classe ce nouveau registre parmi les tables techniques.

Les paramètres `LOCALEO_BATCH_PURGE_DB_HOST` et `LOCALEO_BATCH_PURGE_DB_NAME` associent la commande de purge à la base DEMO. Le fichier privé Backend contient les valeurs issues du rattachement vérifié. Animation utilise sa configuration DEMO actuelle. L’exécuteur injecte le SHA documentaire du dossier dans la configuration du Backend. [Paramètres Backend](../docs/exploitation/environnements/reference-configuration-environnement.md#entretien-de-lhistorique-des-batchs)

Le workflow vérifie les cibles, sauvegarde PostgreSQL, applique les paramètres Backend, exécute v357 puis déploie et vérifie le Backend avant Animation. [Ordre des opérations et reprise](../docs/exploitation/deploiement/deployer-localeo-github-actions.md#7-migrer-et-déployer-les-sha-approuvés)

## Vérifications et recette DEMO

Sur les arbres publiés, 138 tests isolés Backend, 22 tests sur PostgreSQL 18 jetable avec application des migrations et 5 tests ciblés Animation ont réussi. Les 262 tests de l’exécuteur sont passés. Les PDF canoniques et embarqués correspondent. Les contrôles Render ont confirmé le déclenchement manuel, les domaines HTTPS et le rattachement PostgreSQL. [Preuves de recette Animation](../docs/specifications/epic-85-parcours-organisateur/verification-livraison.md#e85-evo-dates-dossier--5-décembre-2026)

La consultation GitHub Actions a retourné une liste vide pour les deux SHA de promotion au moment du relevé.

1. Vérifier le registre v357 et les versions servies sur les domaines DEMO après le passage des jobs.
2. Dans Ops, simuler la purge et vérifier l’environnement, la coupure UTC et les compteurs. Sur le suivi Brevo, contrôler la progression de la dernière vérification des messages en cours.
3. Dans Animation, modifier les paramètres d’une animation de recette avec un commentaire et vérifier l’enregistrement puis l’accès au guide depuis le compte.
