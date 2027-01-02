---
name: localeo-concevoir-architecture
description: Concevoir les responsabilités techniques d’une évolution Localéo et soumettre les décisions structurantes.
---

# Décider de l’architecture d’une évolution

Tracer un cas nominal et un refus depuis l’acteur vers les entrées API, ERP, batch ou événement. Pour chaque règle, identifier le domaine propriétaire, les données persistées, les consommateurs et le dernier effet réversible. L’application orchestre les opérations. Les interfaces rendent les résultats.

Comparer la modification minimale à une alternative sur compatibilité, concurrence, droits, observabilité, coûts de maintenance et reprise. Préciser le plan de transition, les tests de contrat et les risques résiduels. Présenter les choix structurants à la direction avec conséquences d’un report. Ne jamais considérer un schéma comme une preuve d’exécution.

## Sources Localéo à sélectionner selon le périmètre

[ADR-2026-08-28 - Privilegier le domaine aux services applicatifs](../../../docs/architecture/general/adr/ADR-2026-08-28-domaine-avant-services-applicatifs.md) · [Domaines fonctionnels](../../../docs/architecture/backend/domaines-fonctionnels.md) · [Respect de l'architecture pendant le développement](../../../docs/architecture/general/controle-architecture.md)
