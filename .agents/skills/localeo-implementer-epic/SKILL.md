---
name: localeo-implementer-epic
description: Implémenter une epic Localeo à partir de sa spécification canonique, relier les critères d'acceptation aux tests et traiter les impacts entre dépôts. Ne pas déclencher pour une demande de plan seul, de cadrage ou une simple retouche rédactionnelle.
---

# Implémenter une epic Localeo

Lire le [guide transverse](../../../AGENTS.md), la spécification ciblée et la section « Implémenter et vérifier » du [cycle d'epic](../../../docs/organisation/cycle-epic.md). Lire les instructions des applications touchées et leur statut Git avant d'éditer.

Pour un lot suivi par une fiche d'epic, contrôler le passage avec `python scripts/quality.py check-epic --lot <fiche> --phase implementation`. Avant de proposer la mise sur TEST, utiliser la phase `test` sur les preuves du lot candidat. Signaler les blocages et poursuivre le travail indépendant autorisé. [Mode opératoire de la fiche du lot](../../../docs/organisation/utiliser-workflows-codex.md#tenir-et-vérifier-la-fiche-du-lot)

1. Vérifier les critères de préparation et les décisions du périmètre demandé. Compléter une omission technique évidente et autorisée ; conserver explicitement les décisions métier non tranchées, sans développer leur branche dépendante. Ne pas recadrer toute l'epic pour une livraison partielle demandée.
2. Relier les critères de cette livraison aux tests existants ou à créer. Pour un bug, reproduire le comportement fautif par une preuve ciblée lorsque possible. Réutiliser [localeo-invariants](../localeo-invariants/SKILL.md) pour choisir le propriétaire et les scénarios significatifs.
3. Passer l’epic d’« À faire » à « En cours » dès le début de la réalisation autorisée selon les [règles de classement](../../../docs/organisation/cycle-epic.md#actualiser-le-classement-dans-la-roadmap). Implémenter par incréments et vérifier ensemble producteurs, schémas et consommateurs modifiés. Respecter les guides locaux et leurs lanceurs de recette. Des travaux parallèles utilisent des fichiers ou worktrees distincts et des ressources d'exécution attribuées (build, port, base et rapports) ; préserver tous les changements qui ne relèvent pas de la tâche.
4. Examiner la matrice des impacts de la spécification : documentation fonctionnelle, exploitation, migrations, contrats, fixtures et générateur de démonstration. Mettre à jour les sources canoniques et les consommateurs concernés dans la même livraison logique. Justifier les éléments sans objet.
5. Exécuter les tests proportionnés puis les contrôles requis. Ne pas remplacer un test métier par un build, masquer un échec par un skip ou annoncer une régression préexistante sans preuve. Distinguer réussite, échec, non-exécution et dette étayée ; un test ignoré n'est pas une réussite.
6. Pour une règle ou un contrat transverse sensible, faire relire indépendamment le diff et les tests avec le profil adapté. Intégrer les constats, vérifier les corrections et remplir le bilan d'acceptation du cycle. Une revue ne remplace pas les tests.
7. Vérifier le classement courant de l’epic dans la roadmap. Rapporter le comportement livré, les dépôts et fichiers modifiés, les résultats et limites. Appliquer les critères de fin du cycle au périmètre réellement livré ; ne pas clôturer l'epic entière si une partie reste ouverte. Commit, push et déploiement suivent la demande courante et ne sont pas déduits de ce skill.

Pour plusieurs lots, tenir la [note de reprise](../../../docs/organisation/cycle-epic.md#reprendre-une-tâche-longue)
aux passages spécification, réalisation, vérification et commit lorsqu'il est
demandé. Poursuivre les lots autorisés sans demander une nouvelle permission à
chaque phase ; un lot bloqué n'empêche pas les lots indépendants. Garder les
rapports de chaque tentative et relier une reprise, sans additionner les succès
d'une ancienne version comme s'ils provenaient d'un passage final unique.

À chaque évolution, vérifier les guides utilisateur **Commerçant** et **Animation**. Mettre à jour ceux qui sont affectés dans la même livraison : source, captures, PDF rendu et relu, copie embarquée et lien applicatif. Appliquer la [maintenance des guides](../../../docs/organisation/maintenance-guides-utilisateurs.md) ; justifier l’absence d’impact pour les autres.

Lorsqu’un modèle est ajouté ou que son parcours dans Localeo Animation change,
rattacher ses vues et ses actions aux étapes et destinations du
[parcours commun E85](../../../docs/specifications/epic-85-parcours-organisateur/README.md#retrouver-les-rubriques-actuelles).
S’appuyer sur l’inventaire canonique pour vérifier l’accès aux contenus et aux
commandes applicables, y compris par lien direct et en lecture seule. Prouver
le retour au contexte de travail et les cas propres au modèle dans les étapes
touchées, avec les capacités renvoyées par le serveur.

Pour une évolution UI significative, le profil `localeo-ux-reviewer` peut relire
les parcours et leurs captures. Lorsqu'un libellé accessible change, rechercher
ses consommateurs de test, vérifier le nom réellement exposé et rejouer les
parcours concernés ; ne pas remplacer les assertions par des sélecteurs permissifs.
