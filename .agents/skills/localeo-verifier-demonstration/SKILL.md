---
name: localeo-verifier-demonstration
description: Vérifier le générateur de démonstration Localeo après une évolution ou une régression du jeu. Adapter le générateur si la demande autorise sa modification.
---

# Compatibilité du jeu de démonstration

Lire le [guide transverse](../../../AGENTS.md), les [invariants du générateur](../../../../localeo-backend/scripts/demonstration/AGENTS.md), puis seulement la partie concernée de la [recette canonique](../../../docs/exploitation/demonstration/realisation-recette.md). Les commandes applicatives s'exécutent dans `localeo-backend`.

Une vérification seule examine l'existant sur des ressources isolées, conserve les sources et les statuts du projet et rend les écarts. Une demande qui autorise l'adaptation permet de modifier le générateur dans le périmètre et de vérifier le résultat.

1. Relier l'évolution aux modèles, migrations, permissions, publications et lecteurs concernés. Examiner le registre du générateur et les tests `tests/unit/test_demonstration_*.py` correspondants. Une nouvelle table exige une politique explicite ; une relation valide ne prouve pas sa visibilité dans l'API.
2. Lorsque l'adaptation est autorisée, modifier les données et adaptateurs sous `scripts/demonstration/` en réutilisant les interfaces ordinaires et en préservant les règles métier. Signaler séparément les écarts du générateur et les défauts du produit découverts lors de la vérification.
3. Exécuter les tests unitaires ciblés avec le runner isolé du backend. Pour la compatibilité PostgreSQL, suivre le workflow `.github/workflows/demo-compatibility.yml` et son runner dédié : bases jetables explicitement gardées, migrations courantes, génération, vérification, dump/restauration et reprise après échec. Un skip ou une absence de PostgreSQL signifie « non exécuté ».
4. Avec un jeu généré sur une base jetable, vérifier un parcours observable affecté, par exemple le catalogue public, la progression, la lecture gestionnaire ou l'accès commerçant. Réutiliser les repositories et API ordinaires. Ajouter une preuve navigateur si leur présentation change. En l'absence du jeu isolé, marquer ce parcours non exécuté et poursuivre les contrôles indépendants.
5. Distinguer ces contrôles des opérations Stripe/Brevo/S3 réelles. La [procédure opérateur](../../../docs/exploitation/demonstration/exploitation.md) porte leur préparation, cible et preuves privées. Une demande de compatibilité ne vaut pas autorisation de reset, d'envoi ou de transfert vers une base d'exploitation.
6. Rendre compte des versions du backend et du générateur, des migrations, des scénarios exécutés, des rapports, des résultats et des limites. En mode adaptation, actualiser la recette ou la procédure canonique si le comportement opérateur change. Conserver les accès, QR, données, dumps et journaux privés hors Git.
