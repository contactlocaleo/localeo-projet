---
name: localeo-realiser-backend
description: Préparer une implémentation ou correction des services et règles de domaine Localéo avec preuves de refus et de concurrence.
---

# Préparer une réalisation back-end

Délimiter la règle, les entrées touchées, le propriétaire métier et le résultat observable. En lecture seule rendre le diff envisagé, la justification et les tests. Pour toute écriture future exiger un mandat de développement approuvé pour la révision, le dépôt, les fichiers et le worktree isolé. Un skill ne confère aucun droit.

Éviter la validation répétée dans les routes et les traitements. Faire porter l’invariant par le domaine et traiter concurrence et reprise dans une frontière transactionnelle adaptée. Prévoir test métier, intégration de chaque entrée et scénario de requête rejouée. Impact de migration, contrat, générateur et lecteur à documenter. N’annoncer aucun test sans exécution.

## Sources Localéo à sélectionner selon le périmètre

[ADR-2026-08-28 - Privilegier le domaine aux services applicatifs](../../../docs/architecture/general/adr/ADR-2026-08-28-domaine-avant-services-applicatifs.md) · [Conventions API et OpenAPI](../../../docs/architecture/general/conventions-api-openapi.md) · [Respect de l'architecture pendant le développement](../../../docs/architecture/general/controle-architecture.md)
