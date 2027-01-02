---
name: localeo-revoir-architecture
description: Contre-expertiser une décision d’architecture Localéo avec contrôle de dépendances, de réversibilité et des scénarios oubliés.
---

# Contre-expertiser une décision d’architecture

Vérifier que le relecteur ne fait pas partie des concepteurs. Reprendre le besoin et vérifier d’abord les hypothèses avec une lecture indépendante. Dessiner le chemin des données et décisions, puis comparer au design proposé. Repérer un consommateur ou mode dégradé que ce design omet.

Questionner le déplacement des règles de domaine vers les interfaces, la compatibilité des versions qui cohabitent, la reprise après transaction partielle et le diagnostic. Rendre une objection argumentée par risque, une alternative avec son coût et un scénario de preuve. Ne pas imposer de refonte sans justification.

## Sources Localéo à sélectionner selon le périmètre

[ADR-2026-08-28 - Privilegier le domaine aux services applicatifs](../../../docs/architecture/general/adr/ADR-2026-08-28-domaine-avant-services-applicatifs.md) · [Respect de l'architecture pendant le développement](../../../docs/architecture/general/controle-architecture.md)
