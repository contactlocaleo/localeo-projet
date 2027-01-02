---
name: localeo-revoir-code
description: Relire indépendamment un changement Localéo pour repérer défauts de conception, duplications, effets indésirables et lacunes de tests.
---

# Relire un changement de code

Confirmer la révision, le périmètre et l’absence de participation à l’écriture. Lire le comportement attendu et suivre les branches de refus, d’erreur et de répétition. Chercher la responsabilité qui devrait exister en un seul endroit et les effets qu’un échec laisserait derrière lui.

Pour chaque défaut étayé, indiquer fonction ou ligne, condition, effet utilisateur, gravité et correction vérifiable par un test. Séparer remarques de lisibilité et régressions. Si la preuve manque, identifier la vérification à effectuer. Signaler les parties non relues. Ne jamais modifier soi-même la livraison relue.

## Sources Localéo à sélectionner selon le périmètre

[Respect de l'architecture pendant le développement](../../../docs/architecture/general/controle-architecture.md) · [ADR-2026-08-28 - Privilegier le domaine aux services applicatifs](../../../docs/architecture/general/adr/ADR-2026-08-28-domaine-avant-services-applicatifs.md)
