# Release DEMO du 4 décembre 2026

La livraison comprend le Backend, Marketplace et Live, Animation et Commerçant. Les trois interfaces servent déjà les versions candidates. Le Backend apporte le delta fonctionnel et nécessite une fenêtre de transition avant le lancement de la livraison intégrale.

| Application | Version candidate sur `demo` | Version servie au relevé |
| --- | --- | --- |
| Backend | `bb05c55067976a44c98c2b58c270fa0d9c516d8f` | `557370753f6e12bf9bd13eaa01e835e19ea4da04` |
| Marketplace et Live | `fec982cabc55c318974b3c33271f4c43c7b2aeb2` | Même version |
| Animation | `9bad25878ed5bdde99e2c5d6d59973e1c8ac3063` | Même version |
| Commerçant | `b46ca13942be65a8530ac0af9842e327e64f60f2` | Même version |

Les quatre branches `demo` intègrent les `main` publiés avec les mêmes contenus. Le correctif Atelier `945c4c94` reste local au dépôt Backend. Les trois interfaces sont incluses pour la relivraison demandée.

## Changements livrés

- **Retrait dans Live.** Quand l’organisateur retire un participant, Live affiche le retrait et réconcilie le suivi de la participation liée. Le contrat et le guide Animation accompagnent ce comportement. [Critères de retrait](../docs/specifications/epic-73-animation-et-ou-coffrets/localeo-live-entree-unique.md)
- **Carnet Live.** Les lectures espacent les écritures de dernière activité. La récupération groupée et le rafraîchissement après confirmation font partie de la recette conjointe de Live et du Backend. Le limiteur PostgreSQL dédié aux lectures est retiré après la transition. [Exploitation du moteur](../docs/specifications/epic-55-moteur-animation/exploitation-moteur.md#e55-retrait-limiteur-live-20261204)
- **Animations et opérations.** Le détail participant rend consultables les réponses enregistrées et le nombre d’éligibles. Le lot fiabilise aussi la suppression au début de la clôture, la reprise des batchs et leur supervision dans Localeo Ops.
- **Diffusion et planification.** Les actualités Live sont diffusées à heure pleine. L’onboarding est préparé toutes les dix minutes et les notifications Tâches sont traitées à l’heure. Ces cadences concernent le mode CRON actif en DEMO.

## Configuration et migrations

Le relevé initial de DEMO comptait 243 migrations enregistrées jusqu’à v346. Les migrations v347 à v354 préparent l’ordonnancement et ses contrôles. v355 retire les deux tables du limiteur Live, utilisées par le Backend initial. La fenêtre dédiée fait servir un Backend compatible sur v354, draine les anciens écrivains puis applique v355. Le manifeste de lancement se prépare à partir du registre relu après cette fenêtre. [Procédure v355](../docs/exploitation/deploiement/deployer-localeo-github-actions.md#retrait-du-limiteur-de-lectures-live)

Le job `backup` crée et vérifie l’export PostgreSQL au lancement du workflow intégral, avant la configuration et les migrations. La fenêtre v355 couvre ses propres écritures, qui précèdent ce lancement. [Sauvegarde et reprise](../docs/exploitation/deploiement/deployer-localeo-github-actions.md#5-sauvegarder-postgresql-et-préparer-la-reprise)

| Clé Backend | Valeur cible |
| --- | --- |
| `LOCALEO_DOCUMENTATION_REVISION` | SHA Projet publié avec cette note et injecté par l’exécuteur |
| `LOCALEO_SCHEDULER_ENABLED` | `true` pour le Backend final. La configuration de transition utilise `false` pendant la fenêtre. |
| `LOCALEO_SCHEDULER_CRON_LOCALEO_LIVE_EDITORIAL_DIFFUSER` | `0 * * * *` |
| `LOCALEO_SCHEDULER_CRON_ONBOARDING_PREPARATION` | `*/10 * * * *` |

La cadence horaire des notifications Tâches utilise la valeur par défaut du Backend candidat. Trois clés introduites dans le code sont absentes de DEMO. `LOCALEO_BATCH_POSTGRESQL_ENABLED` utilise sa valeur par défaut `false`, `LOCALEO_BATCH_POSTGRESQL_LISTEN_URL` sert lors d’une bascule PostgreSQL et `LOCALEO_BATCH_TRIGGERS_JSON` permet de surcharger les profils. Le mode CRON livré utilise ses profils par défaut et les surcharges de cadence du tableau. Les trois interfaces conservent leurs paramètres Render. Les fichiers TARGET de la livraison sont préparés dans le stockage privé.

## Vérifications et état des epics

Les vérifications ciblées du retrait dans Live, la concordance des PDF canoniques et embarqués d’Animation et de Commerçant et les parcours d’accès aux guides disposent de preuves locales sur les arbres candidats. La recette DEMO après la fenêtre couvre l’état du registre, la santé du Backend, le quota d’entrée, la reprise du CRON, la récupération groupée et le retrait d’une participation liée. [Maintenance des guides](../docs/organisation/maintenance-guides-utilisateurs.md)

Les verdicts de la revue précédente restent applicables au lot cumulé. E55, E71, E77, E78 et E85 restent en cours. E87 reste à faire dans la roadmap malgré les éléments livrés, avec la bascule PostgreSQL et ses contrôles encore à qualifier. Le retrait Live relève d’E73 avec les contrats E41/E42. [Roadmap commune](../docs/roadmap/README.md)
