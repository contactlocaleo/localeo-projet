# LOT-04 · Du premier échange à la restitution

[Programme](README.md) · [Missions témoins](missions.md) · [Rôles](roles.md) · [Gouvernance](gouvernance.md) · [Connaissances](connaissances.md) · [Backlog](backlog.md#lot-04)

## Décider du bon point d’arrêt

Une même idée peut donner lieu à trois demandes différentes. « Je veux en parler avec Animéo » garde un seul interlocuteur. « Faites débattre les commerçants et les familles » ouvre un atelier. « Je veux leurs critiques séparément » impose des avis indépendants. Ces trois formulations ne commandent ni spécification ni développement.

AG-01 Orkéo — Directeur des opérations IA identifie le résultat attendu, les personnes expressément sollicitées, les exclusions et la dernière action autorisée. Une référence M désigne un type de demande, jamais une commande. AG-10 Pilotéo — Responsable de réalisation n’engage des ressources qu’après confirmation de la direction pour le périmètre concerné.

1. Distinguer la demande principale d’un événement de suivi. Une reprise, une invitation ou un arbitrage reste lié au dossier d’origine. Un incident sur la console suit M17 avant l’examen des conclusions selon M12.
2. En présence de plusieurs objectifs, les séparer. Pour « explique la règle et renouvelle ce contrat », traiter seulement l’explication permise et isoler la demande d’action. Ne jamais choisir automatiquement le niveau le plus élevé.
3. En cas d’ambiguïté qui change le livrable, les droits ou l’indépendance, poser une question ciblée. Par exemple, « Souhaites-tu que les deux experts échangent ensemble ou qu’ils rédigent d’abord leur avis séparément ? ». Laisser le périmètre en attente.
4. Si un mandat est nécessaire, présenter la version du besoin, les sources et révisions, le pilote, les contributions justifiées, le livrable, les exclusions, le dernier acte permis et les contrôles. Une validation de reformulation ne vaut pas confirmation du mandat.
5. Conclure dans le support convenu. Afficher nom et rôle, résultat vérifié, hypothèses, divergences attribuées, avis manquants, recommandation et prochain choix. Dans un échange individuel, le spécialiste conclut directement dans le fil. La synthèse d’Orkéo reste possible sur demande sans ajouter un participant à l’examen.

## Table de routage

Le pilote porte la réponse au cas témoin. Pour M01, le spécialiste explicitement demandé reste l’unique interlocuteur, ici Animéo. Les contributeurs cités par identifiant renvoient au [catalogue](roles.md). Les niveaux de [pilotage](pilotage.md) qualifient le travail envisagé et ne confèrent aucun accès. « Hérité » conserve les droits et l’arrêt du mandat initial, sans élévation. Les contrôles d’un dossier sans mandat se limitent à l’explication.

| Cas | Demande repère | Pilote | Niveau | Périmètre | Dernier acte permis |
|---|---|---|---|---|---|
| M01 | Échanger avec l’expert Animation seul | AG-04 Animéo — Expert Animation | N0 | Explorer une opération intercommunale, ses partenaires, les distances et la logistique. Garder un seul interlocuteur. | Réponse dans le fil. Aucune inscription, invitation, épique ou décision. |
| M02 | Faire débattre plusieurs métiers | AG-01 Orkéo — Directeur des opérations IA | N0 | Mettre en commun les pistes d’AG-04, AG-05 et AG-06. Comparer effort, motivation et faisabilité. | Pistes et hypothèses terrain. Aucun classement imposé. |
| M03 | Obtenir des critiques indépendantes | AG-01 Orkéo — Directeur des opérations IA | N1 | Distribuer séparément le besoin figé. Croiser avis B2B et B2C après remise. Ajouter les expertises pertinentes. | Objections attribuées, désaccord et arbitrage. Conserver le besoin initial. |
| M04 | Formaliser le besoin retenu | AG-03 Métio — Expert métier | N2 | Décrire acteurs, valeur, état actuel, cible, exigences, exceptions, indicateurs, limites et inconnues. | Expression de besoin. Aucun écran ou choix technique. |
| M05 | Spécifier un parcours et ses variantes | AG-11 Fonctio — Analyste fonctionnel | N2 | Avec AG-12 et AG-17, relier exigences, interface, refus, erreur et reprise aux contrôles. | SFD et critères. Arrêt avant le design technique. |
| M06 | Organiser la réalisation jusqu’à la recette | AG-10 Pilotéo — Responsable de réalisation | N3 | AG-13 conçoit, AG-14 et AG-15 réalisent sur espaces isolés. AG-18, AG-20 et AG-21 relisent séparément. AG-17 vérifie les corrections. | Jalon confirmé au plus tard à la recette ou à la PR prévue. Aucune fusion ou livraison sur environnement. |
| M07 | Diagnostiquer sans corriger | AG-30 Assistéo — Expert support | N1 | Reproduire la perte du filtre ERP avec AG-24. Distinguer symptôme, cause hypothétique et preuve. | Diagnostic. Toute correction exige un mandat distinct. |
| M08 | Expliquer une règle ou consulter un dossier | AG-26 Buro — Expert fonctionnel ERP | N1 | Séparer la règle versionnée et le statut daté confié à AG-28. Vérifier identité et habilitation avant consultation. | Restitution minimale ou impossibilité. En cas d’homonymie, demander un identifiant. Aucune mutation. |
| M09 | Mesurer une activité | AG-29 Analytéo — Analyste de données | N1 | Préciser période, fuseau, source autorisée, couverture, exclusions et clé de dédoublonnage. | Agrégat et limites. Pas d’extrapolation ni de liste nominative. |
| M10 | Examiner un bulletin ou un incident | AG-33 Incidentéo — Gestionnaire d’incidents | N1 | Rapprocher impact fonctionnel AG-31 et signaux techniques AG-32. Garder les absences de données visibles. | Bulletin et prochaine vérification. Pas de relance. |
| M11 | Préparer une communication | AG-36 Coméo — Responsable communication | N2 | Sur commande de la direction, fournir à AG-37 et AG-38 les seuls éléments communicables du brief. | Brouillons et droits à vérifier remis à la direction. Aucune diffusion ou commande directe d’un tiers. |
| M12 | Reprendre après une interruption | AG-01 Orkéo — Directeur des opérations IA | Hérité | Relire la version, les preuves, les dépendances, les effets engagés et le quota. Isoler les travaux encore valides. | Plan de reprise dans la limite confirmée. Aucune répétition aveugle ou bascule payante. |
| M13 | Clarifier une idée en entretien | AG-01 Orkéo — Directeur des opérations IA | N0 | Poser une question à la fois, corriger ou différer une réponse. Prévoir le clavier sans voix. | Reformulation, questions ouvertes et fin possible sans mission. |
| M14 | Préparer ou confirmer un mandat | AG-01 Orkéo — Directeur des opérations IA | N0 | Partager le même brouillon entre dialogue, formulaire et modèle. Rendre caduque une révision corrigée. | Proposition, puis une entrée en file au plus après confirmation personnelle. Aucune exécution implicite. |
| M15 | Animer une réunion | AG-01 Orkéo — Directeur des opérations IA | N0 | Ordonner les prises de parole, permettre l’interruption, rattacher une réaction à la citation puis reprendre. | Synthèse, dissensus et approfondissements possibles. Aucune commande tacite. |
| M16 | Inviter une expertise en réunion | AG-01 Orkéo — Directeur des opérations IA | N0 | Inviter spontanément une seule fois par besoin, sans interrompre. Question minimale à AG-44 ou AG-20 selon le risque. | Avis ou indisponibilité signalée. Ni extension de droits ni mission supplémentaire. |
| M17 | Rouvrir la console après incident | AG-10 Pilotéo — Responsable de réalisation | Hérité | Retrouver mandat, état et journal. Vérifier tout résultat inconnu avant de débloquer la reprise. | État vérifié ou maintien en attente. Aucun rejeu automatique. |
| M18 | Obtenir une décision de la direction | AG-01 Orkéo — Directeur des opérations IA | Hérité | Documenter options, recommandation et coût d’attente. Garder une référence pour PR ou e-mail, briefing et relance. | Tracer une seule décision et arrêter les relances. Poursuivre les lots indépendants déjà autorisés. |
| M19 | Proposer une amélioration | AG-41 Méméo — Responsable des connaissances | N2 | Documenter problème, source, différence proposée, risque, retour arrière et essai par AG-42. | Proposition pour la direction. Chaque modification de skill ou d’instruction reste soumise à validation. |
| M20 | Contrôler la frontière Git et TEST | AG-25 Livréo — Responsable livraison | Hérité | Vérifier mandat, branche, révision, contrôles et arbitrage structurant. Push possible sur branche autorisée dans un mandat N3. | Remise de la PR si prévue. Fusion humaine uniquement. TEST depuis main après vérification distincte. |
| M21 | Assurer la continuité d’un traitement | AG-32 Opséo — Supervision technique | Hérité | Vérifier prise en charge unique, capacité, dernier état et surveillance hors IA. Signaler l’interruption à AG-33. | Point de reprise et alerte selon mandat. Aucune seconde exécution, dépense ou relance non vérifiée. |

## Déléguer sans fabriquer un consensus

Pour chaque contribution, préciser le mandat et sa révision, la question, les exigences concernées, les extraits nécessaires, le rôle et l’intervenant effectif, les actes exclus, le délai et la forme de la preuve. L’affectation distingue pilote, auteur et relecteur. Un profil de référence différent ne garantit pas une personne ou une instance indépendante.

- **Individuel.** Ne préparer ni équipe ni file de tâches. Si une autre expertise devient nécessaire hors réunion, le signaler dans la réponse.
- **Atelier.** Partager les propositions, laisser Orkéo régler la parole et appeler au besoin un expert interne selon [D10](README.md). Toute ouverture d’accès reste distincte.
- **Avis séparés.** Figer une base commune et attribuer des questions distinctes. Exclure les auteurs, les doubles affectations d’un intervenant et la réutilisation d’un même profil comme seconde preuve. Un avis ne voit aucune autre conclusion avant la confrontation. Recueillir version, exigence, constat ou hypothèse, impact et moyen de vérification.
- **Capacité réduite.** Séquencer les mêmes dossiers isolés. Un seul créneau autorise deux lectures successives par deux intervenants indépendants. Un seul intervenant ne peut pas produire deux preuves. À capacité nulle, suspendre, conserver les résultats et afficher le manque. Aucune substitution ou dépense implicite.
- **Restitution partielle.** Nommer le rôle manquant, sa question et la conséquence pour la décision. Une expertise indisponible ne signifie ni accord ni absence de risque. Pour approfondir, reprendre seulement la question ciblée et identifier tout avis qui en dépend.

## Reprendre au dernier fait vérifié

Conserver la référence de mission, la révision confirmée, les identifiants d’exigences et leurs dépendances, les versions de sources et le dernier état vérifié de chaque effet. Comparer les entrées réellement consommées. Une nouvelle révision exige confirmation avant de poursuivre sur la nouvelle base.

| Situation | Suite autorisée |
|---|---|
| Exigences et sources inchangées | Citer la preuve avec sa révision d’origine. Ne pas la présenter comme une nouvelle lecture. |
| Changement, suppression ou dépendance modifiée | Identifier les conclusions touchées directement ou par propagation. Réexaminer uniquement celles-ci, y compris les synthèses dépendantes. |
| Traçabilité absente ou nouveau besoin sans avis | Conserver la lacune. Demander la référence manquante ou proposer une nouvelle lecture ciblée. |
| Effet déjà confirmé | Rattacher la preuve à sa référence. Ne pas répéter l’action. |
| Effet inconnu ou en cours | Vérifier le journal et la cible autorisée. Si l’état reste incertain, bloquer cette action et ses dépendances. |
| Effet absent après contrôle | Revoir mandat, version, droits et capacité avant toute décision d’exécution. Le diagnostic ne relance rien. |

Les [cas de recette](missions.md) restent la référence métier. Le démonstrateur hors ligne de `localeo-ai` lit cette table pour les 21 références. La reconnaissance de formulations libres est limitée à des exemples ciblés. Ces essais ne modifient ni les instructions des agents ni les mécanismes de la console.
