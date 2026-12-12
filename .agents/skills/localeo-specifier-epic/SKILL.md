---
name: localeo-specifier-epic
description: Rédiger la spécification fonctionnelle ou la conception technique d'une epic Localeo cadrée. Utiliser pour définir les comportements, contrats et preuves attendues avant le code.
---

# Spécifier une epic Localeo

Lire le [guide transverse](../../../AGENTS.md), le backlog ciblé, son dossier dans l'[index des spécifications](../../../docs/specifications/INDEX.md) et les guides des dépôts affectés. Conserver les deux phases dans le dossier canonique et suivre les règles de nommage et de liaison du [cycle d'epic](../../../docs/organisation/cycle-epic.md#spécifier).

## Choisir la phase demandée

- **Spécification fonctionnelle.** Décrire le besoin et les critères observables, puis s'arrêter pour la validation lorsqu'elle est prévue. Une demande limitée au fonctionnel s'arrête à cette spécification.
- **Conception détaillée.** Partir du périmètre fonctionnel approuvé. Si le parcours prévoit un accord distinct, relever la décision et la version ou le chemin validé avant la conception dépendante. Une demande qui autorise les deux phases avance sur les décisions acquises sans confirmation routinière. Un arbitrage ouvert bloque seulement la partie qui en dépend.

## Spécification fonctionnelle

Examiner l'existant et l'état produit courant. Décrire les acteurs, préconditions, actions, résultats observables, refus et effets à préserver. Garder les identifiants des critères d'acceptation et distinguer les règles confirmées, hypothèses et décisions attendues. Identifier les passages des guides **Commerçant** et **Animation** à actualiser lors de la livraison. [Maintenance des guides utilisateur](../../../docs/organisation/maintenance-guides-utilisateurs.md)

## Conception détaillée

1. Partir des critères et décisions du lot. Identifier les règles et leur propriétaire, puis les points d'entrée et consommateurs réels. Décrire les contrats, transitions, permissions, effets secondaires, concurrence et reprise selon les risques. [Invariants et contrats](../localeo-invariants/SKILL.md) · [Modèle d'architecture](../../../docs/architecture/templates/epic-architecture-template.md)
2. Identifier le schéma de départ, les données héritées et les couples code–schéma qui doivent fonctionner pendant la bascule. Préciser l'ordre, la reprise et les preuves prévues pour les migrations, le générateur et les consommateurs affectés. Définir les budgets concernés et les mesures de coût unitaire, de volumétrie ou de charge à produire. [Conception et preuves](../../../docs/organisation/cycle-epic.md#conception-détaillée)
3. Sélectionner les profils utiles selon les risques. Pour chaque délégation, préciser l'autorisation, la question, les chemins ou le diff et la révision. Attendre les sources effectivement lues, la nature des preuves et les limites. Intégrer les constats et tracer les suites dans le bilan existant. [Contrôles selon le risque](../../../docs/organisation/cycle-epic.md#choisir-les-contrôles-et-la-revue-selon-le-risque)

Relier les critères aux preuves prévues et aux impacts dans la [matrice du cycle](../../../docs/organisation/cycle-epic.md#matrice-de-traçabilité). Indiquer les décisions, questions ouvertes et contrôles à produire. Vérifier les liens et, pour les sources exportées modifiées, `python scripts/sync_documentation.py --check-sources`.

Pour plusieurs lots, préciser leurs critères, dépendances et points d'arrêt. Enchaîner la phase suivante lorsqu'elle est demandée et prête. [Reprise par lot](../../../docs/organisation/cycle-epic.md#reprendre-une-tâche-longue)
