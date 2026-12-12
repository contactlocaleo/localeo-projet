---
name: localeo-cloturer-epic
description: Clôturer une epic Localeo, y compris sur demande explicite de clôture forcée, ou en préparer le bilan. Examiner les preuves, actualiser la roadmap en cas de clôture et préparer le commit et la configuration de livraison.
---

# Clôturer une epic Localeo

Lire le [guide transverse](../../../AGENTS.md), le backlog canonique, sa spécification et son bilan existant, puis les seules instructions applicatives affectées. Le [cycle, section Clôturer](../../../docs/organisation/cycle-epic.md#clôturer) porte les conditions de passage.

## Périmètre et preuves

Retrouver l’identifiant et l’état dans la [roadmap](../../../docs/roadmap/README.md). Examiner branches, HEAD, index, diff et fichiers nouveaux pour distinguer l’epic des travaux étrangers. Conserver les critères et arbitrages acceptés. Une epic déjà terminée se vérifie sans nouveau déplacement. Une évolution ouverte garde ses propres preuves.

Compléter le bilan existant avec le [noyau des preuves](../../../docs/organisation/cycle-epic.md#documenter-les-preuves-et-préparer-la-livraison) et sa [matrice](../../../docs/organisation/cycle-epic.md#matrice-de-traçabilité) : spécification, code réel, consommateurs, résultats et écarts par critère. Corriger les incohérences documentaires établies sans convertir un défaut en cible produit. Pour les documents publiés concernés, vérifier aussi alias d’export, liens réécrits, lecteur, bundle et révision de livraison : une source Git n’est pas une publication ERP.

Pour une clôture ordinaire, renouveler les preuves affectées ou manquantes et exécuter les contrôles requis. Depuis Projet, ajouter `python scripts/check_guidance.py --changed --all-markdown` au contrôle des guides pour les Markdown modifiés et les liens entrants après déplacement. Les exports et les lecteurs suivent le noyau commun.

Vérifier l’état des [guides utilisateur](../../../docs/organisation/maintenance-guides-utilisateurs.md) **Commerçant** et **Animation**, y compris les sources, PDF relus, copies embarquées et accès applicatifs. Traiter les écarts des guides affectés avant une clôture ordinaire et justifier l’absence d’impact pour les autres guides.

## Décider et appliquer

La confirmation ordinaire de l’utilisateur pendant la [préparation complète d’un dossier DEMO ou PROD](../localeo-preparer-deploiement/SKILL.md#relever-les-versions-examiner-les-epics-et-promouvoir-les-branches) vaut demande de clôture pour les epics qu’il désigne. Une demande d’audit ou de diagnostic en mode plan conserve le statut.

La clôture ordinaire exige que tous les critères soient vérifiés, que les contrôles requis réussissent et que la documentation et les contrats soient cohérents. Exécuter la recette sur la cible si les critères l’exigent. Consigner les dettes prouvées sans impact. Si un critère est partiel, non satisfait ou non vérifiable, conserver le statut et le chemin, documenter les actions nécessaires et poursuivre les travaux indépendants.

Si l’utilisateur demande explicitement de **forcer la clôture**, passer les epics désignées en « Terminée » même si la livraison est partielle ou si des critères, contrôles ou recettes restent en écart ou sans preuve. Dans le bilan existant, dater la décision et citer la demande. Consigner les critères non satisfaits ou non vérifiés, les résultats réels des contrôles et les actions restantes.

Appliquer les mises à jour suivantes dès que la clôture est décidée.

1. Dater le bilan et le statut « Terminée » avec versions, preuves, limites et référence de la demande.
2. Déplacer l’unique backlog vers `docs/roadmap/terminees/`, nom et IDs conservés. Vérifier source, destination et absence de collision avant déplacement.
3. Actualiser index d’état, compteurs, `product-roadmap.md`, `suivi-backlog.md`, index des spécifications et liens entrants ; adapter les liens relatifs et préserver les bilans historiques.
4. Vérifier les liens et `git diff --check` des dépôts modifiés avant d’annoncer la clôture.

Les configurations futures restent des prérequis de livraison. Elles bloquent la clôture ordinaire si les critères exigent leur recette sur la cible.

## Préparer le commit et la configuration

Préparer par dépôt les fichiers/hunks de l’epic, les contrôles et un message proposé, déplacement et liens compris. Isoler les fichiers mixtes, préserver les travaux étrangers et exclure secrets, sorties privées et bundles. Une clôture bloquée produit un lot de bilan/correctif. La préparation ne modifie pas l’index ni ne crée de commit ; réaliser les opérations déjà explicitement autorisées sans redemander. Ne pas inventer de SHA pour un arbre local.

Compléter le bilan de livraison avec une synthèse dérivée des sources effectives :

| Composant / environnement | Action et ordre | Valeur ou défaut sans secret | Source / contrôle |
| --- | --- | --- | --- |
| Application touchée | Variable, migration, permission, tâche, URL ou révision documentaire | Obligatoire/optionnel ; valeur vérifiée ou à renseigner | Chemin, commande ou recette |

Inclure les impacts réels : noms/emplacements des secrets à provisionner, flags, fournisseurs, jobs, migrations, redémarrages, contrats et bundle documentaire. Si la cible est inconnue, fournir les exigences communes et les valeurs restant à renseigner. Préciser la révision à publier après commit, l’ordre entre dépôts, les contrôles santé/métier et la reprise prouvée. Utiliser la [préparation de livraison](../../../docs/exploitation/deploiement/preparer-livraison.md) si un manifeste est demandé.

Restituer le verdict avec la mention « clôture forcée » le cas échéant, les dépôts et chemins, les preuves exécutées ou réutilisées, le lot de commit et la synthèse de configuration. Préciser le statut produit et l’état des opérations Git et de déploiement demandées.
