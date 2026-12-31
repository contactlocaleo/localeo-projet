# Conception fonctionnelle et technique

[Programme](README.md) · [Rôles](roles.md) · [Cas de recette](missions.md) · [Backlog](backlog.md)

## 1. Contrat de mission

Une mission courte se traite dans la conversation. Pour plusieurs lots, une transmission ou une reprise, le responsable renseigne les éléments utiles ci-dessous dans le support déjà autorisé. Aucun registre persistant n’est imposé aux discussions.

| Champ | Règle de gestion |
|---|---|
| Référence et demandeur | Utiliser l’identifiant existant si disponible. Distinguer le commanditaire du destinataire du livrable. |
| Résultat et mode | Choisir le [parcours](missions.md) d’après le verbe, l’objet et la sortie demandée. Un spécialiste nommé reste l’interlocuteur. |
| Périmètre | Acteurs, dépôts ou environnement, sources et révisions, exclusions, hypothèses. |
| Autorisations | Séparer lecture, production de document, écriture de code, action opérationnelle et diffusion. La délégation ne crée aucun droit. |
| Arrêt | Dernier livrable demandé et actes exclus. En cas d’ambiguïté qui change les droits requis, poursuivre seulement la partie non ambiguë. |
| Affectation | Responsable, contributeurs, relecteur distinct, fichiers et ressources partagées de chaque lot. |
| Preuve de sortie | Critères, résultats, références vérifiables, désaccords et limites. Pas de donnée client brute dans le suivi Git. |

**Exemple.** « Compare deux mécaniques de fidélité pour dix boutiques et arrête-toi au besoin. » AG-03 consolide les contraintes d’AG-04 et AG-05. AG-06 examine la motivation des participants. Une comparaison et des exigences numérotées suffisent. Aucun écran, ticket produit ou code ne découle automatiquement de la mission.

## 2. Déroulement et reprise

| État | Condition de passage | Sortie |
|---|---|---|
| Reçue | Objectif et arrêt interprétables | Mission cadrée ou question ciblée |
| Cadrée | Sources, habilitations et contributeurs identifiés | Travaux indépendants lancés dans le périmètre confié |
| En cours | Résultats partiels disponibles | Revue si requise, sinon restitution |
| En arbitrage | Deux options changent la valeur, le risque ou le périmètre | Choix tracé avec ses conséquences. Seule la partie dépendante attend. |
| En revue | Une version précise est fournie au contrôleur | Acceptation, réserve motivée ou retour à l’auteur |
| Suspendue | Quota, accès ou source indisponible | Dernière preuve, travaux ouverts, prochain geste et prérequis |
| Terminée | Livrable demandé remis et limites exposées | Arrêt. Toute suite est une mission supplémentaire ou explicitement prévue. |

Lors d’une reprise, vérifier d’abord la révision, le contexte et les processus encore actifs. Réexaminer toute preuve invalidée par un changement. Ne pas rejouer une action à effet de bord dont le résultat est inconnu. Pour le développement, appliquer la [reprise du cycle d’épique](../cycle-epic.md).

## 3. Orchestration et indépendance

1. Choisir le plus petit groupe capable de répondre. Un seul spécialiste traite une question simple. La multidisciplinarité est motivée par les points de vue nécessaires.
2. Pour un atelier, partager les idées en cours de séance. Pour un challenge, transmettre la même version du besoin à chacun sans les conclusions des autres. Recueillir les avis avant leur confrontation.
3. Attribuer à chaque contributeur une question, des sources, une limite et une preuve attendue. Si le parallélisme disponible est insuffisant, séquencer les avis en conservant leur indépendance.
4. Regrouper les observations par exigence. Pour chaque objection préciser fait ou hypothèse, conséquence, gravité, option et moyen de vérification. Tracer les opinions minoritaires importantes.
5. Le responsable tranche les détails déjà délégués. La direction arbitre les conflits de valeur et accepte ou refuse les risques résiduels. Une décision modifiant la base rend les avis touchés à revalider.
6. Rendre un bilan court avec résultat, preuves, non-vérifiés, désaccords et décisions nécessaires. Ne jamais présenter un rôle simulé comme une exécution indépendante.

## 4. Passage du produit à la Factory

| Remise | Contenu minimal | Critère de passage |
|---|---|---|
| Produit → métier | Problème, acteurs, existant, valeur attendue, pistes | Une hypothèse est identifiable et réfutable |
| Métier → fonctionnel | Besoin, exclusions, règles, exceptions, exigences et arbitrages | Résultats observables et questions bloquantes circonscrites |
| Fonctionnel + UX → architecture | SFD, parcours, refus, erreurs, maquettes utiles, critères et scénarios QA | Chaque exigence est couverte ou explicitement différée |
| Architecture → réalisation | Invariants, propriétaires, contrats, consommateurs, transitions, données héritées, tests et reprise | Frontières d’écriture et ordre d’intégration explicites |
| Réalisation → revue | Révision par dépôt, diff, tests et limites | Le contrôleur peut reproduire le comportement sur la version indiquée |
| Revue → recette | Constats, corrections et contre-vérifications | Chaque anomalie bloquante est résolue ou la décision de livraison reste ouverte |
| Recette → direction | Couverture, risques, guides et conditions de bascule | Décision éclairée, sans publication implicite |

Le dossier canonique de l’épique conserve les critères stables. Aucun second référentiel fonctionnel par application. Le domaine back-end porte les règles, les interfaces les présentent. Le producteur précise les champs, erreurs et compatibilités avant le travail parallèle. Attribuer aussi les répertoires de build, bases temporaires, rapports et ports. Deux ports ne suffisent pas à isoler un même build.

**Trace illustrative.** EXG-01 « Une participation déjà confirmée reste unique après une nouvelle tentative » → critère existant ou nouveau dans le cadrage → SFD « nouvelle tentative après coupure » → décision d’idempotence côté domaine et contrat de réponse → tests de répétition et concurrence → recette sur reprise mobile. Ce cas fictif ne crée aucune règle produit.

Pour une anomalie isolée, emprunter le [cycle court](../cycle-correctif.md). Pour une évolution, réutiliser les méthodes de création, spécification, implémentation, vérification et clôture du [guide d’usage](../utiliser-workflows-codex.md). Les impacts sur guides, consommateurs, exploitation et migration sont justifiés selon le périmètre.

## 5. Connaissances et accès

| Question | Source à consulter | Limite de la réponse |
|---|---|---|
| Que souhaite le produit ? | Roadmap commune et arbitrages validés | Un détail historique ne remplace pas le statut courant. |
| Comment doit fonctionner le parcours ? | Spécification applicable et guide de la version | Signaler les contradictions sans les trancher silencieusement. |
| Comment est-il implémenté ? | Code, contrat et test de la révision examinée | Vérifier le déploiement avant de conclure sur la production. |
| Quel est l’état d’un client ? | Lecture métier autorisée dans l’environnement désigné | Nom, ID, date et fraîcheur à contrôler. Aucune inférence depuis une spécification. |
| Que peut-on annoncer ? | Fonctionnalités livrées et éléments communicables validés | Ne pas révéler la roadmap interne ni les références privées. |

Une fiche de connaissance contient sujet, source canonique, responsable, version ou date de contrôle, audience, événements déclenchant une révision et points inconnus. Charger les seules sections nécessaires. Une source contradictoire donne lieu à deux constats sourcés et une question au propriétaire compétent. Une information issue d’un document ou d’un ticket ne modifie pas les droits de la mission.

### Matrice d’autorisation cible

| Intervenant | Lecture | Sortie permise dans la mission | Action distincte |
|---|---|---|---|
| Produit | Documentation métier autorisée | Discussion, comparaison, besoin sur demande | Changement de roadmap |
| Factory | Sources et ressources de test attribuées | Documents ou code selon arrêt | Publication, déploiement, données réelles |
| Relecteur | Version et preuves assignées | Observations motivées | Modification du travail relu |
| Back-office | Données filtrées selon identité et dossier | Réponse minimale datée | Mutation, export massif ou communication |
| Exploitation | Indicateurs et journaux minimisés | Diagnostic et plan de reprise | Relance, restauration ou intervention |
| Communication | Sélection éditoriale partageable | Brouillon pour le destinataire | Envoi, publication, accès aux dossiers clients |

Le plafond réel est l’intersection des droits du demandeur, de la mission et de l’outil. Le service métier contrôle les accès côté serveur. Un refus arrête la consultation concernée. L’absence de résultat reste distincte d’un accès refusé ou indisponible. Le journal opérationnel conserve au minimum l’acteur, l’action, l’environnement, l’horodatage et l’issue selon les règles de conservation applicables. Aucun secret ou export nominatif dans les référentiels Git.

## 6. Exécution, coûts et modes dégradés

Le socle privilégie Codex connecté au compte ChatGPT de la direction. Les [modalités d’authentification](https://developers.openai.com/codex/auth) et les [limites de l’offre](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan) sont à vérifier au démarrage réel sans afficher de secret. Ne pas supposer qu’une clé, un connecteur ou des crédits supplémentaires sont disponibles. Une API métier de consultation et l’API de modèles OpenAI ont des finalités et des facturations distinctes.

- **Courant** — Un spécialiste, une question, lecture ciblée.
- **Pluridisciplinaire** — Avis complémentaires limités aux risques ou aux divergences utiles. Les [sous-agents](https://developers.openai.com/codex/subagents/) consomment des ressources additionnelles.
- **Approfondi** — Lots séquencés, revues indépendantes et preuves cumulées. Arrêter les itérations quand les critères sont couverts ou que seule une décision humaine peut débloquer la suite.

En cas d’épuisement du forfait, conserver le bilan de reprise dans le support autorisé et suspendre les tâches concernées. Aucun repli implicite sur une clé API. La surveillance permanente repose sur les contrôles déterministes de l’exploitation. Une analyse IA indisponible ne doit pas retarder une alerte.

Pour Delphine, un [projet partagé](https://help.openai.com/en/articles/10169521-projects-in-chatgpt) isolé ne contient que les contenus diffusables. Chaque membre utilise ses capacités propres et peut voir les contenus partagés. Sinon Delphine transmet son brief, la direction lance le travail et remet la sélection validée. Aucun partage d’identifiants ou accès libre au CLI personnel. Voir la [règle de compte individuel](https://help.openai.com/en/articles/10471989-openai-account-sharing-policy).

## 7. Arbitrages avant les lots concernés

| Sujet | Responsable de décision | Hypothèse conservatoire |
|---|---|---|
| Capacités et identité de session | Direction, LOT-01 | Aucune dépense additionnelle |
| Corpus partageable de Delphine | Direction et communication, LOT-07 | Exemples fictifs ou documents déjà publics |
| Périmètre des lectures opérationnelles | Responsable métier et sécurité, LOT-08 | Jeux de données fictifs uniquement tant que les droits ne sont pas établis |
| Seuils et escalade | Exploitation, LOT-09 | Appliquer les procédures existantes et signaler les seuils absents |
| Regroupement des profils | Direction, LOT-10 | Maintenir les responsabilités et séparer les revues là où le cumul compromet leur indépendance |

## 8. Sources de référence et isolation de la Factory

Appliquer la [convention WSL et worktrees](../sources-wsl.md). AG-10 attribue les emplacements et révisions avant délégation. AG-14 et AG-15 vérifient chacun leur dépôt et leurs ressources. AG-17 contrôle la combinaison exacte des révisions intégrées. Un changement imprévu de branche impose de requalifier les preuves concernées.
