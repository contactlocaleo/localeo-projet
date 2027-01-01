# Première livraison locale de la console

[Programme](README.md) · [LOT-11](backlog.md#lot-11) · [Pilotage](pilotage.md) · [Recette](missions.md)

**État** — Première démonstration disponible dans le dépôt local voisin. Voir la [recette du LOT-11](recette-lot-11.md) et le README de `localeo-ai` pour ouvrir la console.

## Frontières et prérequis

- `localeo-projet` reste propriétaire des décisions, rôles, règles de délégation, futures instructions et compétences versionnées. Référencer une version du catalogue par identifiant et révision. Signaler une référence absente.
- `localeo-ai` est un dépôt indépendant voisin sous Ubuntu, sur le mini-PC Ryzen 5000 avec 32 Go de RAM et SSD de 512 Go. Suivre la [convention WSL](../sources-wsl.md). Aucun second clone Windows. Le workspace référence le dossier voisin.
- Le serveur local héberge l’interface et contrôle les actions de la direction. Le navigateur n’accède ni aux fichiers de session ni à un interpréteur de commandes. Rester local au démarrage. L’accès distant sécurisé et les canaux sortants seront qualifiés séparément.
- Exploiter les résultats de LOT-01. Préparer les jeux fictifs de recette en parallèle de LOT-02 et LOT-03. Les comptes réels, la collecte audio, le CLI, GitHub, les e-mails et les services métier sont hors du premier lot.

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

## Passage aux lots suivants

LOT-12 qualifiera le lancement personnel de Codex CLI sur commande explicite, dans un répertoire de travail vérifié, avec un périmètre limité et des sorties attribuées. Vérifier l’identité de session, les possibilités d’automatisation et les limites du forfait avant tout raccordement. Si l’exécution sans présence n’est pas disponible, maintenir le pilotage local, la file et le déclenchement supervisé. Aucun recours automatique à une API payante.

LOT-13 ajoutera les réunions dynamiques et LOT-14 la voix après qualification. LOT-15 visera le service continu avec démarrage après redémarrage, état de santé daté, prise en charge exclusive d’un lot, surveillance hors IA et restauration testée. Mesurer la capacité du poste avant de fixer le parallélisme. Vérifier les réglages de veille et d’alimentation sur le mini-PC sans les modifier pendant la conception.

**Critère de démonstration** — Une idée est discutée puis abandonnée sans créer de mission. Une seconde est corrigée, confirmée une seule fois, suspendue, retrouvée après réouverture et reprise sur données fictives. Présenter le journal et l’état du portefeuille. Une démonstration réussie ne valide pas les intégrations réelles.
