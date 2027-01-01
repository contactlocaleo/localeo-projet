# Console locale · Démonstration et pilotage des agents

[Programme](README.md) · [LOT-11](backlog.md#lot-11) · [Pilotage](pilotage.md) · [Recette](missions.md)

**État** — Première démonstration disponible dans le dépôt local voisin. Voir la [recette du LOT-11](recette-lot-11.md) et le README de `localeo-ai` pour ouvrir la console.

**Ordre de reprise** — Les sections suivantes décrivent le périmètre initial de démonstration. La suite exige la qualification des agents et des skills dans `localeo-projet` au [LOT-10](backlog.md#lot-10). Voir le [pilotage des agents qualifiés](#pilotage-des-agents-qualifiés).

## Frontières et prérequis

- `localeo-projet` reste propriétaire des décisions, rôles, règles de délégation, futures instructions et compétences versionnées. Référencer une version du catalogue par identifiant et révision. Signaler une référence absente.
- `localeo-ai` est un dépôt indépendant voisin sous Ubuntu, sur le mini-PC Ryzen 5000 avec 32 Go de RAM et SSD de 512 Go. Suivre la [convention WSL](../sources-wsl.md). Aucun second clone Windows. Le workspace référence le dossier voisin.
- Le serveur local héberge l’interface et contrôle les actions de la direction. Le navigateur n’accède ni aux fichiers de session ni à un interpréteur de commandes. Rester local au démarrage. L’accès distant sécurisé et les canaux sortants seront qualifiés séparément.
- Les jeux fictifs de la démonstration ont été préparés en parallèle des LOT-02 et LOT-03 à partir du LOT-01. Les comptes réels, la collecte audio, le CLI, GitHub, les e-mails et les services métier sont hors du premier lot.

## Découpage proposé

| Étape | Travail | Vérification de sortie |
|---|---|---|
| OA-11.1 | Définir la frontière interface/service local, le mode démonstration visible et l’accès personnel. | Une seconde identité ne peut ni consulter ni commander. Les actions simulées ne sortent pas du poste. |
| OA-11.2 | Préparer le schéma SQLite versionné, les contraintes d’unicité, le journal et une sauvegarde restaurable. | Deux confirmations de la même commande produisent une seule mission. Un redémarrage conserve le mandat et le dernier état. |
| OA-11.3 | Livrer tableau de bord mixte, portefeuille, brouillon partagé entre les trois entrées, fiche de mission, arbitrage et synthèse fictive. | Rejouer M13, M14 et M17 sur ordinateur et petit écran. Distinguer action simulée, réussite, blocage et capacité indisponible. |

## Persistance proposée

Un fichier SQLite local dans un répertoire privé de `localeo-ai`, par exemple `var/localeo-ai.sqlite3`. Exclure de Git la base, ses fichiers auxiliaires, sauvegardes, journaux d’exécution, secrets et livrables privés. Versionner le schéma et ses migrations. Les groupes ci-dessous décrivent les données logiques. La démonstration utilise la bibliothèque standard Python et SQLite. Les réunions, invitations, exécutions réelles et propositions ci-dessous restent des cibles pour les lots suivants.

| Ensemble | Données et invariant |
|---|---|
| Conversation et réunion | Identifiant, format, sujet, politique de conservation et synthèse. Une conversation peut n’avoir aucune mission. |
| Participants et interventions | Référence AG, nom et rôle à la date de séance, ordre, citation référencée, demande de parole et issue. Une seule présence par expert et par réunion. |
| Invitations | Motif, initiateur, question minimale, statut et retour. Ne jamais copier les droits de l’organisateur. |
| Brouillon et mandat | Origine, révision, objectif, livrable, arrêt, équipe et exclusions. Toute autorisation référence la version effectivement relue. |
| Mission et lots | Référence stable, version confirmée, statut, priorité, échéance éventuelle, dépendances, affectations et dernière preuve. Une commande confirmée une fois au plus. |
| Événements et décisions | Horodatage, acteur, ancien et nouvel état, justification, options et décision. Lier rappels et réponse à la même référence. |
| Exécutions et livrables | Tentative, état, dernière activité, ressources réservées, révisions et liens vers preuves. Isoler les données fictives des futures données réelles. |
| Propositions et connaissances | Source, version, statut, avis de la direction et lien éventuel au mandat. Une suggestion ne vaut pas autorisation. |

### Confirmation, incident et restauration

1. Vérifier l’identité, la révision du brouillon et le périmètre présenté. Une version modifiée exige une nouvelle confirmation.
2. En une transaction, enregistrer l’autorisation, la mission en file et son premier événement. Une clé de commande déjà consommée restitue la même référence. En cas d’échec, ne rien mettre en file.
3. Au redémarrage, vérifier la version du schéma et relire le journal. Signaler une interruption sans prétendre au succès. Ne jamais rejouer une action externe à l’issue inconnue.
4. Restaurer une sauvegarde sur une copie de test. Contrôler les versions, les liens, l’unicité et les décisions. Prévoir un retour à la dernière sauvegarde vérifiée avant migration.

**Critère de démonstration** — Une idée est discutée puis abandonnée sans créer de mission. Une seconde est corrigée, confirmée une seule fois, suspendue, retrouvée après réouverture et reprise sur données fictives. Présenter le journal et l’état du portefeuille. Une démonstration réussie ne valide pas les intégrations réelles.

## Passage aux lots suivants

Le [LOT-12 initial](recette-lot-12.md) a vérifié une commande fixe en lecture seule. Le [LOT-13 initial](recette-lot-13.md) a combiné une animation simulée et trois avis ponctuels du CLI. Ces essais ne démontrent ni le chargement de Léo ni l’exécution des profils spécialisés. Le prototype vocal du LOT-14 reste en pause pendant la constitution de l’équipe.

## Pilotage des agents qualifiés

La console personnelle du dépôt `localeo-ai` permettra à la direction de commander, suivre, interrompre et reprendre les missions des experts du [plan de création](plan-agents.md). Le comportement attendu pour une capacité réelle suit les étapes ci-dessous.

1. **LOT-11 · Sélection.** Lire dans `localeo-projet` la liste approuvée au LOT-10. Présenter nom, rôle, profil, skills, révision, limites et disponibilité. Distinguer une fiche documentaire d’un expert utilisable. Conserver les trois modes d’entrée, la vue mixte et le portefeuille. Isoler la démonstration.
2. **LOT-11 · Mandat.** Permettre l’échange sans mission. Sur demande, montrer objectif, équipe, contexte transmis, accès, livrable et arrêt prévu. Après confirmation personnelle unique, enregistrer dans SQLite le mandat et sa révision, les références approuvées et les transitions. Les instructions et les skills restent dans leur dépôt de référence.
3. **LOT-12 · Exécution supervisée.** Avant chaque départ, vérifier session, répertoire WSL, limites du forfait, habilitations, versions et disponibilité du profil et de ses compétences. Une référence absente, modifiée ou invérifiable suspend la capacité concernée. Revalider après changement. Vérifier le chargement effectif dans Codex CLI, y compris si le mode actuel isole la configuration ou empêche la délégation. Conserver les protections du lanceur. Aucun remplacement par un texte générique ou une API payante.
4. **LOT-12 · Suivi.** Relier chaque prise en charge à sa preuve minimale, son état et son résultat. Autoriser arrêt, contrôle du dernier acte et reprise sans doublon. Comparer à l’essai direct sur le même besoin et sous les mêmes limites. La session personnelle reste sous le contrôle de la direction.
5. **LOT-13 · Réunion.** Confier l’animation à Léo. L’invitation d’un expert qualifié dans le périmètre autorisé ne requiert pas de nouvel accord. Conserver la parole de la direction, les avis initiaux séparés, les objections et la conclusion. Une invitation n’étend ni les droits ni le mandat.
6. **LOT-14 et LOT-15 · Voix et continuité.** Reprendre la voix sur le même fil après recette des réunions. Vérifier démarrage, reprise après incident, alertes hors IA, restauration et disponibilité réelle avant le service continu. Mesurer les capacités du mini-PC et vérifier l’alimentation avant de fixer le parallélisme. Si le fonctionnement sans présence demeure indisponible, préserver la file et le déclenchement supervisé.
