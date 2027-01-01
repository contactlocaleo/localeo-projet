# Pilotage de Localéo AI

[Décisions](README.md) · [Rôles](roles.md) · [Contrat de mission](conception.md) · [Recette](missions.md) · [Lots](backlog.md)

## 1. Deux points d’entrée

**Échanger avec Orkéo** ouvre une discussion individuelle ou collective. La direction peut poser une question, explorer une piste, demander une contradiction, obtenir une synthèse ou s’arrêter. Aucune inscription dans le portefeuille par défaut. Une reprise proposée à la direction conserve le contexte utile selon la politique de conservation retenue.

**Commander une mission** ouvre un brouillon. Les trois parcours partagent les mêmes champs et la même confirmation finale.

| Entrée | Comportement |
|---|---|
| Conversation | Orkéo — Directeur des opérations IA écoute l’idée, demande une précision utile à la fois et évite de redemander les éléments déjà connus. Avant de proposer une équipe, il reformule le besoin et sollicite sa validation. |
| Formulaire | La direction renseigne objectif, résultat, priorité, échéance éventuelle, pilote, contributeurs, sources, autonomie et point d’arrêt. Les éléments manquants sont signalés. |
| Modèle | Préremplir un brainstorming, une expression de besoin, une campagne, une revue de code, un diagnostic, une évolution, une étude UX/UI ou une exploration. Afficher les changements avant de remplacer le brouillon. |

La direction peut corriger une transcription, différer une réponse, approfondir un risque, changer de mode et revenir au brouillon. La reformulation distingue faits, hypothèses, public visé, résultat observable, contraintes et questions ouvertes. « En rester là » termine la discussion sans commande.

Après validation du besoin, Orkéo propose une mission et justifie chaque contribution. Le récapitulatif indique toujours le nom et le rôle du pilote, des contributeurs et des relecteurs, le livrable, les exclusions et le dernier acte permis. La direction peut modifier l’équipe. Seule la confirmation du mandat affiché autorise sa mise en file. Une correction de fond invalide l’accord sur la version antérieure. La discussion et la commande ont des références distinctes.

### Niveaux proposés pour la console

| Niveau | Résultat et arrêt |
|---|---|
| N0 · Discussion | Échange et conclusion orale ou écrite dans le fil. Aucune tâche d’exécution. |
| N1 · Analyse | Lecture des sources autorisées et restitution des constats. Aucun changement métier. |
| N2 · Livrable | Expression de besoin, spécification, conception ou brouillon explicitement demandé. Arrêt avant réalisation ou diffusion. |
| N3 · Réalisation | Travail sur branche, tests et revues jusqu’au jalon autorisé, éventuellement la PR. Confirmation explicite du périmètre d’écriture. |

Ces niveaux facilitent la lecture du mandat. Ils ne confèrent jamais une habilitation. Publication, envoi externe, acte sur un contrat, fusion et déploiement restent distincts.

## 2. Conduite des réunions

| Format | Rôle d’Orkéo |
|---|---|
| Entretien individuel | Donner la parole au spécialiste choisi et faciliter la clarification. |
| Table ronde | Organiser les tours, protéger le temps de parole et permettre à la direction d’intervenir à tout moment. |
| Réunion déléguée | Animer dans le périmètre confié, rendre le fil consultable et restituer les arbitrages même en l’absence de la direction. |

En atelier, les experts rebondissent sur les propositions. En revue indépendante, chacun examine d’abord la même version sans lire les autres conclusions. Orkéo organise ensuite la confrontation. Un invité ayant participé à la conception ne devient pas son relecteur indépendant.

1. **Prendre la parole.** Une intervention de la direction suspend immédiatement la lecture et le tour. Garder la référence de l’intervention, le locuteur et le sujet. La direction peut interpeller un expert par son nom ou le sélectionner.
2. **Faire réagir.** Lier la réponse au propos choisi, même ancien. Distinguer citation, question et réponse. Orkéo rend ensuite la parole au locuteur interrompu ou résume le point déjà résolu.
3. **Demander la parole.** Un agent indique une objection, un risque, une précision ou une alternative et le propos visé. Il attend. Orkéo explique l’ordre retenu, peut différer, regrouper ou marquer une demande déjà traitée. L’ordre d’arrivée seul ne décide pas.
4. **Inviter.** Orkéo peut solliciter spontanément une expertise manquante sans accord préalable. Il annonce nom, rôle, motif et question transmise. L’invitation ne coupe pas le locuteur et n’accorde pas immédiatement la parole. Réutiliser un participant déjà présent. Un échec ou un manque de capacité laisse l’avis en attente.
5. **Conclure.** À tout moment, restituer les accords, les désaccords attribués, les faits et hypothèses, les risques, la recommandation d’Orkéo et les décisions réservées à la direction. Lister les invités, leurs apports et les points non traités. Permettre de rouvrir un point précis. Clore ne crée ni mission ni décision tacite.

**Exemple fictif.** Bizéo — Expert B2B propose de reconnaître les familles par une adresse e-mail. Orkéo — Directeur des opérations IA invite Privéo — Protection des données pour examiner une alternative. Il transmet la question minimisée, sans dossier client. Si la double remise d’un lot apparaît ensuite, il peut inviter Sécuréo — Expert sécurité. Ces invitations internes n’ouvrent aucun accès supplémentaire et n’impliquent aucune dépense.

### Voix et texte

La cible est une conversation orale avec interruption, transcription corrigeable et reprise au clavier. Montrer les états du micro et le locuteur actif. Proposer des voix distinctes lorsque disponibles. Une ambiguïté sur le destinataire fait l’objet d’une clarification. Une parole retranscrite ne déclenche pas d’action sensible à elle seule. La maquette a simulé ces échanges. La disponibilité d’une conversation audio complète reste à éprouver dans le cadre D04.

Pour la mémoire de conversation, il est proposé de conserver sur demande dans SQLite le texte utile, les résumés successifs, les décisions et les liens vers les missions. Ne pas conserver d’audio brut par défaut. Durée de conservation, effacement et choix des composants vocaux restent à instruire.

## 3. Portefeuille et vigilance

La vue mixte associe les missions et les agents mobilisés. Distinguer les travaux actifs, en file, suspendus, en revue et ceux qui attendent la direction. Chaque fiche permet de comprendre le résultat attendu, le dernier fait vérifié, les dépendances, le prochain geste, les livrables et les preuves. Une décision expose les options, l’impact d’une attente et la recommandation. Les filtres et la sélection sont conservés au retour.

| Événement | Traitement |
|---|---|
| Action de la direction hors développement | E-mail court lisible sur téléphone, avec référence, décision attendue, conséquences, échéance éventuelle et accès personnel à la fiche. Écarter les données sensibles. |
| Développement ou correctif | Centraliser échanges et validations dans la PR. Avant ouverture, garder la décision dans la console. Éviter les notifications en double. |
| Briefing quotidien | Faits marquants, travaux terminés, prochains jalons, blocages, arbitrages et propositions. Heure et fuseau réglables. |
| Relance | Relance automatique paramétrable sur la même référence. Annuler les rappels dès réponse ou clôture. Les incidents critiques suivent les procédures d’exploitation. |
| Quota, accès ou poste indisponible | Afficher la cause et le dernier contrôle daté. Réaffecter seulement les ressources compatibles avec les missions déjà autorisées. Vérifier les effets inconnus avant reprise. |

## 4. Propositions et apprentissage

Le vivier contient le constat sourcé, le bénéfice attendu, le risque et l’effort estimé. La direction peut refuser, reporter ou demander une étude. Une idée retenue ouvre un brouillon et passe par la confirmation du mandat.

Méméo — Responsable des connaissances prépare les retours d’expérience avec la source, la date de validité et le propriétaire. Qualéo — Responsable qualité évalue les changements sur les cas de référence. Au démarrage, toute modification de skill ou d’instruction est présentée en comparaison avant/après, avec impact, essais et retour arrière. La direction doit valider chaque version avant application. Le modèle d’IA sous-jacent reste inchangé.
