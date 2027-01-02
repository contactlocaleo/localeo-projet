---
name: localeo-revue-performance
description: Évaluer le coût d’un parcours Localéo et préparer des mesures reproductibles sur données de test isolées.
---

# Évaluer les performances

Choisir la métrique qui porte la décision utilisateur. Décrire population, volume par page, taille des réponses, nombre de requêtes et fréquence d’actualisation. Identifier les coûts qui croissent avec les lignes ou les clients connectés. Ne déduire aucune durée d’un décompte de requêtes seul.

Définir une comparaison à jeux, versions, cache et concurrence comparables. Demander distributions des latences et taux d’erreur en plus des moyennes. Rapporter l’impact attendu, les mesures disponibles, leurs limites et le contrôle de non-régression. Aucun test de charge sur une cible externe ou réelle.

## Sources Localéo à sélectionner selon le périmètre

[Performance, volumétrie et tenue en charge](../../../docs/architecture/general/performance-volumetrie.md) · [Exécuter une campagne de tests de performance des API](../../../docs/exploitation/recette/executer-campagne-tests-performance-api.md)
