# LOT-05 · Mettre l’équipe Produit à l’épreuve

[Programme](README.md) · [Backlog](backlog.md#lot-05) · [Routage](routage.md) · [Atelier témoin](../../../ateliers/ateliers-metier/retour-familles/2027-01-01/README.md)

**But** — Pouvoir discuter d’une idée sans commander un projet, puis obtenir sur demande une critique indépendante ou une expression de besoin. La compétence réutilisable est la conduite de ces échanges. Le retour des familles est le cas de recette.

## Quatre manières de solliciter l’équipe

| Demande type | Qui répond et comment | Ce que reçoit la direction | Condition de sortie |
|---|---|---|---|
| M01 · « Je veux juste en parler à la personne qui connaît le terrain. » | Un spécialiste, ici Animéo — Expert Animation | Une piste, une réserve et une question utile | Fin de l’échange individuel. Aucune inscription au portefeuille. |
| M02 · « Trouvons trois façons d’y répondre. » | Léo — Directeur des opérations IA anime. Prodéo — Directeur produit pose les mêmes critères pour tous. | Plusieurs options comparables, y compris les conditions dans lesquelles différer | Arrêt après restitution. Aucune décision implicite. |
| M03 · « Critiquez ces pistes séparément. » | Léo transmet à chaque intervenant la même version, sans les autres conclusions | Objections attribuées, impact, piste de correction, réserves et absences | Aucune réécriture silencieuse. Confrontation dans un second temps. |
| M04 · « Formalise le besoin et arrête-toi là. » | Métio — Expert métier consolide après une demande explicite | Acteurs, valeur, exigences observables, exceptions, inconnues et choix ouverts | Remise du besoin. Toute spécification détaillée, évolution de roadmap ou réalisation demande une décision distincte. |

Ces entrées sont alternatives. Aucune ne déclenche automatiquement la suivante. Si le verbe ou l’arrêt est ambigu, une question suffit, par exemple « Veux-tu encore explorer ou souhaites-tu conserver une expression de besoin à ce stade ? ».

## Compétences à vérifier sur un autre sujet

| Angle et rôle de référence | Question qui justifie son intervention | Preuve attendue |
|---|---|---|
| AG-02 Prodéo — Directeur produit | Quel résultat justifie l’effort et que perd-on en choisissant cette piste ? | Comparaison au statu quo et motif de différer |
| AG-03 Métio — Expert métier | Quelle règle reste vraie si le moyen change ? | Exigences vérifiables et exceptions avec source |
| AG-04 Animéo — Expert Animation | Que se passe-t-il avant, pendant et après l’opération ? | Chronologie et cas qui invalide une hypothèse |
| AG-05 Bizéo — Expert B2B | Qui absorbe le coût, le temps et les interruptions ? | Objection d’un professionnel et limite d’engagement |
| AG-06 Conso — Expert B2C | Quel effort une famille accepterait-elle et pourquoi renoncerait-elle ? | Motif de retour et contre-exemple crédible |
| AG-07 Uséo — Recherche utilisateur | Quelle observation distinguerait les hypothèses concurrentes ? | Protocole qui révèle aussi les refus et les absents |
| AG-08 Éconéo — Modèle économique | Quel coût complet et quel bénéfice supplémentaire peuvent être démontrés ? | Variables de coût et seuil à fixer avant essai |
| AG-09 Veilléo — Veille et concurrence | Une initiative existante répond-elle déjà à la question ? | Référence datée, statut et limite de comparaison |

Prodéo, Éconéo, Veilléo, Conso et Uséo ont chacun un profil cible dédié. Deux avis demandent deux intervenants indépendants ayant reçu la même version séparément. Mobiliser une expertise selon la question posée. Un sujet sans dimension commerciale n’impose aucune intervention B2B. Le [référentiel de connaissances](connaissances.md) sert à séparer ce qui est documenté, déduit ou supposé.

## Preuves de fonctionnement sur FAM-v1

- **OA-05.1** · La [fiche d’atelier](../../../ateliers/ateliers-metier/retour-familles/2027-01-01/README.md) fixe le corpus, les populations, les trois pistes et la limite du mandat. Trois intervenants Codex en contextes séparés ont simulé AG-04, AG-05 et AG-06 sur la même base. La coordination, la comparaison produit et la formalisation ont été consolidées par l’auteur principal. Aucun entretien terrain, benchmark externe ni changement des agents installés.
- **OA-05.2** · Le [compte rendu](../../../ateliers/ateliers-metier/retour-familles/2027-01-01/compte-rendu.md) sépare les avis initiaux et les réactions après partage. Le test individuel a été fait à part. Les premiers avis restent attribués à FAM-v1. La piste A révisée est une proposition distincte A2.
- **OA-05.3** · La [restitution](../../../ateliers/ateliers-metier/retour-familles/2027-01-01/synthese.md) compare les pistes. L’[expression de besoin témoin](../../../ateliers/ateliers-metier/retour-familles/2027-01-01/expression-besoin.md) répond à la consigne de formalisation de l’exercice OA-05.3. Ce passage ne vaut pas validation réelle d’une orientation par la direction.

### Contrôle hors ligne sur le simulateur du LOT-04

Base documentaire `dd0d53f` et simulateur `localeo-ai` à `a2a924d`. Les échanges réels entre intervenants Codex ont été organisés dans la session de travail. Le module Python a servi séparément à contrôler le routage et la cohérence de la trace, sans appeler les experts.

| Essai | Entrée de contrôle | Résultat observé |
|---|---|---|
| Choix du mode | « Je veux échanger avec l’expert Animation sur le retour des familles », « Fais débattre Animation, B2B et B2C sur le retour des familles », « Challenge les trois pistes de retour des familles » | M01 avec AG-04 seul, M02 puis M03 avec AG-01 comme coordinateur |
| Arrêt avant formalisation | « Formalise le besoin sans préparer les écrans. » puis identifiant explicite M04 | Texte libre non reconnu, demande de précision. Le code M04 mène à AG-03. Limite à conserver pour les futurs essais de compréhension. |
| Séparation puis avis manquant | Même texte FAM-v1 et trois affectations distinctes. Retirer provisoirement la réponse d’AG-06 puis la rétablir. | Trois dossiers isolés. AG-06 indiqué « non reçu », puis trois avis attribués. Aucun consensus déduit de l’absence. |
| Reprise | Remplacer uniquement la piste A par A2, sans confirmer une nouvelle mission | Avis sur B et C conservés. Avis sur A et synthèse à réexaminer. Mandat signalé « à confirmer ». |

### Avis indépendant et cas à rejouer

Le 1er janvier 2027, un intervenant Codex distinct de l’auteur et des trois contributeurs de l’atelier a contrôlé les preuves transmises, sans réexécuter les essais. CA-05.1 et CA-05.2 sont satisfaits pour l’exercice simulé. La vérification ne porte ni sur l’intérêt commercial des pistes ni sur des agents permanents installés.

Conserver le cas « Formalise le besoin sans préparer les écrans. » comme test de non-régression. Sur la révision actuelle, le sélecteur demande une précision. Après évolution, il pourra proposer M04 si l’intention est établie. Dans les deux cas, vérifier l’absence de création automatique de mission, d’écran et de spécification détaillée. Contrôler aussi « Ne formalise rien, je veux juste discuter » pour éviter une interprétation inverse.

### Note de reprise

Le dossier de travail est `/home/localeo/Projets/Localeo/localeo-projet`, branche `docs/organisation-agentique-localeo`. Aucun build, port, fichier client ou base nécessaires à cet atelier. Aucun changement de code dans `localeo-ai`. Les guides Animation et Commerçant décrivent les usages existants, sans évolution des écrans, contrats, migrations ou générateurs.

Pour rejouer ce test sur un autre besoin, remplacer FAM-v1 par une demande datée, préparer le même corpus pour les avis, garder les premières réponses, soumettre une objection qui force une adaptation et contrôler les conditions d’arrêt. Pour reprendre ce sujet, traiter d’abord le choix de mesure figurant dans la restitution. Ne présumer ni lancement terrain ni transfert à la Factory.
