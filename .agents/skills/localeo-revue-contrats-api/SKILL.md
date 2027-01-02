---
name: localeo-revue-contrats-api
description: Vérifier la compatibilité d’un contrat API Localéo entre backend, documentation canonique, clients générés et interfaces.
---

# Vérifier la compatibilité des contrats API

Identifier opération, version et producteur. Comparer types, champs requis, nullabilité, valeurs, pagination, erreurs et garanties d’ordre. Identifier tous les consommateurs, y compris versions installées ou anciennes, et distinguer le schéma canonique des copies embarquées.

Pour chaque lecteur, documenter comportement avant et après, exemple fictif minimal et test de contrat à jouer. En cas de rupture, proposer la séquence de coexistence et les conditions du retrait. Relever les générateurs à réexécuter et les preuves manquantes. Aucune publication ou modification directe de l’API.

## Sources Localéo à sélectionner selon le périmètre

[Conventions API et OpenAPI](../../../docs/architecture/general/conventions-api-openapi.md) · [Respect de l'architecture pendant le développement](../../../docs/architecture/general/controle-architecture.md)
