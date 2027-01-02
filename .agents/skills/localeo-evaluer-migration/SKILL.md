---
name: localeo-evaluer-migration
description: Étudier une évolution de schéma Localéo avec compatibilité progressive, intégrité, reprise et preuve sur copie jetable.
---

# Évaluer une migration de données

Inventorier le schéma initial, les contraintes, volumes, versions qui cohabitent, traitements concurrents et consommateurs. Définir l’état cible et le comportement pendant l’intervalle entre migration et livraison du code. Étudier une extension compatible avant toute suppression.

Prévoir reprise des données par lots, contrôles des valeurs manquantes, doublons et références, mesures du verrouillage et arrêt en cas d’écart. Séparer retour à l’ancien code, retour de schéma et restauration de données. Donner un protocole sur copie éphémère avec comparaison avant et après. Aucun accès à une base réelle.

## Sources Localéo à sélectionner selon le périmètre

[Déployer et vérifier le schéma de base de données](../../../docs/exploitation/deploiement/deployer-et-verifier-schema.md) · [Respect de l'architecture pendant le développement](../../../docs/architecture/general/controle-architecture.md) · [Performance, volumétrie et tenue en charge](../../../docs/architecture/general/performance-volumetrie.md)
