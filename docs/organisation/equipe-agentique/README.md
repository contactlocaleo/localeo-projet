# Organisation agentique Localéo

**Dossier de conception v1 · Programme interne · Mise en œuvre non engagée**

La direction a retenu `localeo-projet` comme point d’entrée et le forfait ChatGPT actuel comme cadre de consommation. Le présent dossier décrit une cible. Il ne rend aucun profil disponible, ne confère aucun droit et ne vaut pas ordre d’exécution des lots.

| Pour… | Consulter |
|---|---|
| Choisir les interlocuteurs et répartir les responsabilités | [Catalogue des 44 rôles et des 24 profils proposés](roles.md) |
| Déterminer ce que l’équipe peut lire, produire et transmettre | [Conception fonctionnelle et technique](conception.md) |
| Formuler une mission et en vérifier le résultat | [Parcours et scénarios de recette](missions.md) |
| Planifier les travaux, retrouver les critères et les dépendances | [Backlog des dix lots](backlog.md) |

## Périmètre et décisions

| Décision | Conséquence pour Localéo |
|---|---|
| D01 · Conserver un dépôt de référence | Les connaissances restent auprès de leurs propriétaires. Les applications conservent leurs dépôts et leurs historiques. Aucun dépôt supplémentaire. |
| D02 · Séparer exploration et réalisation | Une discussion peut s’achever sans trace dans Git. Seule une demande de formalisation ouvre un travail documentaire. |
| D03 · Conserver les cycles de réalisation | Le besoin retenu rejoint le [cycle d’épique](../cycle-epic.md) ou le [cycle de correctif](../cycle-correctif.md). Ce programme ne renumérote aucune épique. |
| D04 · Utiliser le forfait existant | Aucun achat, clé API OpenAI, bascule payante ou abonnement additionnel dans le socle. Si une capacité manque, signaler la limite et préserver les travaux indépendants. |
| D05 · Séparer les responsabilités | L’auteur explique son travail. Un autre intervenant contrôle les preuves. La direction tranche les choix de valeur, de périmètre et de risque. |
| D06 · Limiter les données et les actions | La consultation opérationnelle commence en lecture seule. La production, les communications externes et les actions contractuelles ont des autorisations distinctes. |
| D07 · Donner un accès adapté à Delphine | Prévoir une voie autonome sous son identité et une voie de commande avec remise de livrables par la direction. Le compte personnel reste individuel. |

## Architecture d’ensemble

```mermaid
flowchart TD
  Direction["Direction Localéo"] --> O["Orchestration de la mission"]
  O --> P["Produit et innovation"]
  O --> F["Factory"]
  O --> B["Back-office"]
  O --> S["Exploitation"]
  O --> C["Communication"]
  O --> G["Gouvernance et qualité"]
  P -->|Besoin retenu| F
  B -->|Anomalie qualifiée| S
  S -->|Correctif demandé| F
  F -->|Fonctionnalités livrées et vérifiées| C
  G -.->|Sources et critères de revue| O
  D["Delphine"] -->|Espace communication autorisé| C
```

Les flèches représentent des responsabilités et des remises de dossiers, sans connexion technique implicite. La gouvernance intervient dans les cinq autres directions.

## Existant et cible

L’état de référence est celui du [guide Codex](../codex.md) à la révision `aa10416d7166`. Six profils y sont documentés, dont un développeur et cinq relecteurs. Les méthodes de cadrage, spécification, implémentation, évolution, correction, vérification et clôture existent déjà. Le [guide d’usage](../utiliser-workflows-codex.md) reste le point d’entrée des commandes actuelles.

Les 44 rôles décrivent des responsabilités. Leur regroupement en 24 profils est une hypothèse de conception à évaluer par des cas réels. Il n’implique ni 24 nouveaux fichiers ni 24 exécutions simultanées. Le premier essai produit devra montrer qu’un échange libre peut devenir, sur demande, un besoin vérifiable.

## Périmètre de cette livraison

Seuls ce dossier et son référencement dans le [sommaire Organisation](../README.md) sont concernés. Aucun changement de comportement des applications, des guides utilisateurs Animation et Commerçant, de contrat API, de migration, de générateur, de configuration, d’agent ou d’automatisation. Les comptes, quotas, connecteurs et accès de production n’ont pas été qualifiés.

Une éventuelle application dédiée serait réétudiée si la gestion multi-utilisateur, la persistance des missions ou la disponibilité requise dépassent les outils existants. La décision devrait alors couvrir coût, responsabilités, protection des données et mode d’authentification.
