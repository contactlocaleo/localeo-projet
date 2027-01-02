# Organisation agentique Localéo

**Dossier de conception v4 · 44 profils exercés en lecture · Pilote personnel**

La direction conserve `localeo-projet` comme référence pour les rôles, les compétences, les instructions et les décisions. Elle retient `localeo-ai` pour la console locale et l’exécution personnelle supervisée sur le mini-PC. Le forfait ChatGPT actuel reste le cadre de consommation. Le registre décrit les affectations. Seuls une habilitation, un mandat et les preuves correspondantes autorisent l’usage d’une capacité.

| Pour… | Consulter |
|---|---|
| Trouver un agent par son nom et son rôle | [Répartition des responsabilités](roles.md) · [Registre JSON](agents.json) |
| Lire le bilan du pilote, les limites et les 21 scénarios | [Recette des 44 profils et de la console](recette-44.md) |
| Confier une évolution à l’équipe et vérifier son dernier acte autorisé | [Mandat de développement · LOT-06](mandat-developpement.md) |
| Vérifier le périmètre de la livraison | [Bilan des 44 profils et recette hors ligne](installation-44.md) |
| Retrouver l’organisation validée | [Agents, compétences et preuves par profil](plan-agents.md) · [Calendrier sur quinze jours](backlog.md#calendrier-indicatif-sur-quinze-jours) |
| Consulter le résultat du LOT-01 | [Inventaire et matrice de couverture des 44 rôles](../../comptes-rendus/audits/codex/lot-01-agents-skills-2027-01-01.md) |
| Consulter les responsabilités, les autorisations et les arrêts | [Gouvernance · LOT-02](gouvernance.md) |
| Trouver une source et traiter les contradictions | [Référentiels de connaissances · LOT-03](connaissances.md) |
| Examiner les essais de la console locale | [Recette · LOT-11](recette-lot-11.md) |
| Vérifier le lancement personnel avec Codex CLI | [Matrice, essai réel et reprise · LOT-12](recette-lot-12.md) |
| Examiner une réunion simulée avec Léo | [Tours, invitations et avis CLI · LOT-13](recette-lot-13.md) |
| Passer d’une demande au bon point d’arrêt | [Routage des 21 cas · LOT-04](routage.md) et [essais de reprise](recette-lot-04.md) |
| Tester la conduite d’une demande produit | [Équipe Produit et Innovation · LOT-05](equipe-produit.md) et [atelier de fidélisation](../../../ateliers/ateliers-metier/retour-familles/2027-01-01/synthese.md) |
| Choisir les interlocuteurs et répartir les responsabilités | [Catalogue des 44 agents et de leurs profils distincts](roles.md) |
| Déterminer ce que l’équipe peut lire, produire et transmettre | [Conception fonctionnelle et technique](conception.md) |
| Formuler une mission et en vérifier le résultat | [Parcours et scénarios de recette](missions.md) |
| Piloter une discussion, une réunion ou le portefeuille | [Console et fonctionnement de Léo](pilotage.md) |
| Distinguer démonstration et pilotage des profils qualifiés | [Démarrage de localeo-ai](demarrage-localeo-ai.md) |
| Planifier les travaux, retrouver les critères et les dépendances | [Backlog des quinze lots](backlog.md) |

## Périmètre et décisions

| Décision | Conséquence pour Localéo |
|---|---|
| D01 · Séparer référence et exécution | Les connaissances restent auprès de leurs propriétaires. Les applications conservent leurs dépôts et leurs historiques. `localeo-ai` est un projet voisin indépendant, sans duplication des règles métier. |
| D02 · Séparer exploration et réalisation | Une discussion peut s’achever sans trace dans Git. Seule une demande de formalisation ouvre un travail documentaire. |
| D03 · Conserver les cycles de réalisation | Le besoin retenu rejoint le [cycle d’épique](../cycle-epic.md) ou le [cycle de correctif](../cycle-correctif.md). Ce programme ne renumérote aucune épique. |
| D04 · Utiliser le forfait existant | Aucun achat, clé API OpenAI, bascule payante ou abonnement additionnel dans le socle. Si une capacité manque, signaler la limite et préserver les travaux indépendants. |
| D05 · Séparer les responsabilités | L’auteur explique son travail. Un autre intervenant contrôle les preuves. La direction tranche les choix de valeur, de périmètre et de risque. |
| D06 · Limiter les données et les actions | La consultation opérationnelle commence en lecture seule. La production, les communications externes et les actions contractuelles ont des autorisations distinctes. |
| D07 · Commande personnelle | Seule la direction accède au portail et commande les missions. L’équipe, dont Delphine, peut transmettre un brief et recevoir une sélection validée. |
| D08 · Pilotage local | Console en vue mixte, portefeuille et SQLite dans le projet dédié. Le mini-PC vise une disponibilité 24 h/24 et 7 j/7, sous réserve des capacités réelles. |
| D09 · Mandat explicite | Conversation, formulaire et modèle convergent vers un mandat révisable. L’entretien dissocie validation du besoin et autorisation d’exécuter. |
| D10 · Réunions | Léo anime, donne la parole et invite de sa propre initiative les expertises pertinentes. La direction peut interrompre ou interpeller à tout instant. |
| D11 · Identité et mémoire | Toujours indiquer nom et rôle. Capitaliser via les sources et les retours d’expérience. La direction valide chaque modification de skill ou d’instruction. Sa [délégation exceptionnelle du 2 janvier 2027](installation-44.md#mandat-et-limites) vaut uniquement pour cette mission, avec revue et bilan. |
| D12 · Autonomie de réalisation | Décisions techniques courantes déléguées à Archéo. Branche dédiée, commits et push autorisés dans le mandat. Fusion sur main réservée à la direction. TEST depuis main uniquement. |
| D13 · Disponibilité de la direction | E-mail lisible sur téléphone pour action hors Factory, pull request pour le développement et les correctifs, briefing quotidien et relances paramétrables. |
| D14 · Proactivité | Les améliorations vont au vivier d’idées. La direction choisit les suites. Les travaux autorisés indépendants peuvent être réaffectés. |
| D15 · Créer l’équipe en premier | Définir les agents et leurs skills dans `localeo-projet`, les valider et les exercer directement avec Codex CLI. L’intégration à `localeo-ai` suit leur qualification. |
| D16 · Identité de Léo | Conserver AG-01 et distinguer les contextes et les habilitations de l’assistant public et du directeur des opérations IA. |
| D17 · Option B validée | Un fichier de profil par agent. Les 44 agents se partagent les skills et les sources utiles. L’indépendance d’une revue exige aussi des intervenants distincts et des avis recueillis séparément. |

## Identité de Léo

**AG-01 · Léo — Directeur des opérations IA** relève directement de la direction générale. Il anime les échanges et coordonne les 43 autres responsabilités. Le nom et le repère visuel de Léo sont communs avec Localéo Animation. Les données, instructions, sessions, outils et autorisations restent propres à chaque contexte. Aucun droit de la console interne n’est transféré à l’assistant destiné aux clients.

La direction a validé cette identité, les six directions et les 44 responsabilités. Les rapports et les mandats enregistrés avant le renommage peuvent encore porter le nom Orkéo. Leur identifiant AG-01 reste inchangé.

## Architecture d’ensemble

```mermaid
flowchart TD
  Direction["Direction Localéo"] -->|Premiers usages directs| CLI["Codex CLI supervisé"]
  REF["localeo-projet · Profils, skills et sources"] --> CLI
  CLI --> O["Léo · Directeur des opérations IA"]
  Direction -->|Après qualification| UI["localeo-ai · Console personnelle"]
  UI -->|Mandat validé| CLI
  UI <--> DB["SQLite locale"]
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
  D["Équipe Localéo"] -->|Brief| Direction
  Direction -->|Livrables validés| D
```

Les flèches représentent des responsabilités et des remises de dossiers, sans connexion technique implicite. La gouvernance intervient dans les cinq autres directions.

## Existant et cible

L’état de référence est celui du [guide Codex](../codex.md) à la révision `aa10416d7166`. Six profils y sont documentés, dont un développeur et cinq relecteurs. Les méthodes de cadrage, spécification, implémentation, évolution, correction, vérification et clôture existent déjà. Le [guide d’usage](../utiliser-workflows-codex.md) reste le point d’entrée des commandes actuelles.

**2 janvier 2027 · Pilote de la direction** — La [recette des 44 profils](recette-44.md) trace les consultations Codex CLI, le passage de Léo à Métio et Méméo puis la restitution. Les avis sont disponibles pour des cas fictifs sur le forfait existant. Sept profils ont une réserve prioritaire et sept un contrôle complémentaire. Les revues métier, les essais de groupe et la décision d’élargir les capacités restent distincts de cette vérification.

Le [plan de création](plan-agents.md) répartit les 44 profils entre 39 créations et cinq réutilisations. Les essais de la première équipe doivent montrer qu’un échange libre peut devenir, sur demande, un besoin vérifiable.

**2 janvier 2027 · Mandat de développement** — Une autorisation initiale couvre la réalisation jusqu’au niveau choisi. La direction conserve les arbitrages structurants. Le [procès-verbal](mandat-developpement.md) distingue les deux essais Codex réels sur dépôts fictifs, les commits locaux et les publications simulées. Les applications n’ont pas été modifiées.

## Périmètre de cette livraison

L’audit du LOT-01 sert de base au cadre de gouvernance, à l’index des connaissances, à la première console de démonstration et au routage hors ligne. Le [backlog](backlog.md) fait foi pour le statut et les contrôles restant à effectuer.

Le code, les bases SQLite locales et les migrations de démonstration se trouvent exclusivement dans `localeo-ai`. Les quatre applications, leurs contrats, guides, migrations et générateurs restent inchangés. Les recettes initiales des LOT-12 et LOT-13 portent respectivement sur une commande fixe en lecture seule et sur des réunions au clavier avec animation simulée et avis CLI facultatifs. Les preuves ultérieures se lisent par révision dans le [backlog](backlog.md).
