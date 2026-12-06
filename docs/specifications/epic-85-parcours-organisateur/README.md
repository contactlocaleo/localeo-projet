# EPIC 85 — Piloter une animation de sa création à sa fin

Spécification du 25 novembre 2026. **État produit : En cours.** Le gestionnaire doit pouvoir repérer l’édition qui demande son intervention, agir dans le bon dossier et retrouver ses autres animations. Sur une tombola clôturée, cela signifie passer directement de « Préparer le tirage » aux personnes éligibles et aux lots, puis du résultat confirmé au premier gain à traiter.

| Pour travailler sur… | Document de référence |
| --- | --- |
| Le périmètre et les critères d’acceptation | [Cadrage et critères d’acceptation](../../roadmap/en-cours/epic-85-parcours-organisateur-backlog.md) |
| Les règles et les écrans propres à chaque jeu | [Parcours détaillés des six modèles implémentés et des trois modèles en projet](modeles.md) |
| Lire les résultats et présenter le bilan de l’édition | [Page Bilan et rapport PDF](bilan-diffusion.md) |
| Les recommandations, les droits, les refus et la reprise d’une opération | [Architecture et compatibilité](architecture.md) |
| Valider, remplacer et informer une personne tirée au sort | [Validation individuelle et suivi des envois](../epic-73-animation-et-ou-coffrets/validation-gagnants.md) |
| Les scénarios à exécuter et la revue avec des gestionnaires | [Matrice de recette et lots](recette.md) |
| Les comportements implémentés et les vérifications locales | [Bilan par critère](verification-livraison.md) |
| Manipuler les écrans | [Maquettes du parcours en six étapes](../../../livrables/design/animation/epic-85-parcours-organisateur/parcours-six-etapes/index.html) · [Parcours de création par modèle](../../../livrables/design/animation/epic-85-parcours-organisateur/creation-cloture/index.html) · [Planches par modèle](../../../livrables/design/animation/epic-85-parcours-organisateur/creation-cloture/planches/index.html) |

## Commencer sa journée

Le tableau de bord répond à « Quelle édition demande mon attention ? ». Chaque entrée d’intervention identifie l’édition et la commune, l’étape métier, le motif vérifié et le geste accessible. Une attente d’accord commerçant précise qui peut agir dès que cette information est connue. Un incident renvoie à son dossier quand la source l’identifie. Une date échue invite à contrôler la clôture selon les capacités reçues. Les archives se consultent depuis « Mes archives ».

La liste des animations répond à « Où est mon édition ? ». Elle s’ouvre sur les éditions accessibles et propose **Préparations** à côté de **Mes archives**. Préparations ouvre les travaux enregistrés avant la création définitive d’un brouillon. Depuis une liste filtrée, le nom ouvre la fiche et son action ouvre directement la destination annoncée. Le responsable qui peut publier arrive à la même revue depuis la ligne, le tableau de bord ou l’en-tête. Un lecteur peut consulter les faits autorisés. Une édition sans intervention connue reste trouvable dans sa liste, avec sa situation réelle.

**Exemple de reprise.** La gestionnaire filtre les éditions de sa commune, ouvre une publication en attente et retrouve l’invitation concernée. Après sa relance, le contrôle continue d’indiquer l’attente d’un accord. De retour dans sa liste, elle examine un incident sur une seconde édition, puis prépare le tirage d’une troisième. Chaque retour retrouve les critères, la page et l’entrée d’origine. Si une action fait sortir une ligne du filtre, le retour l’explique et replace le focus dans les résultats restants.

## Lire et utiliser la fiche

Sur ordinateur, le nom, la commune et la période identifient l’édition. La frise en lecture seule présente les étapes confirmées par le serveur. Elle indique en toutes lettres l’étape actuelle et distingue les étapes franchies et à venir. Le statut métier reste visible même si la frise est indisponible. Sur téléphone, le statut et le sélecteur de rubriques restent distincts. Le titre de la zone de travail désigne la **rubrique consultée**. Une gestionnaire peut ainsi lire « En cours » tout en examinant « Validations ».

**Vue d’ensemble** présente le prochain geste permis pour l’édition. Quand la destination est déjà ouverte, la zone de travail porte l’action précise au point de décision, à côté de ses effets. Une même commande apparaît une seule fois dans cette vue. Les verbes annoncent le geste réel. « Voir les participants », « Vérifier la clôture » et « Préparer le tirage » ouvrent une lecture. « Publier l’animation », « Confirmer la clôture » et « Confirmer le tirage » engagent l’opération présentée.

L’ouverture ordinaire d’une édition mène à **Vue d’ensemble**. Un lien explicite vers une rubrique ou un dossier autorisé ouvre directement cette destination. Le repère d’étape reste visible pendant les consultations secondaires. [Entrées et compatibilité](architecture.md#recommandations-et-liens-existants)

## De la création à l’archive

| Situation | Informations et geste du gestionnaire | Résultat observable et suite |
| --- | --- | --- |
| Choix du modèle | Depuis le catalogue de la commune, lire la mécanique et le mode d’accès. Choisir une création autonome ou transmettre la demande accompagnée prévue pour ce modèle. | La création confirmée identifie l’édition et ouvre sa préparation. La demande transmise affiche son reçu et sa suite connue. Le lien vers l’édition devient disponible lorsqu’elle existe et que son accès est permis. |
| Préparation | Reprendre le travail à l’élément utile. Voir les prérequis satisfaits, les points en attente, l’acteur concerné et le lien vers la correction. Distinguer préparation terrain, invitations et conditions de publication. | Après modification, la revue relit le contrôle concerné. Les informations déjà saisies sont conservées. Les préparatifs facultatifs restent accessibles. |
| Revue et publication | Lire la présentation destinée au public, la période, les contrôles et leurs motifs. Le responsable peut corriger un blocage puis revenir au même contrôle. « Publier l’animation » engage la publication lorsque le serveur l’autorise. | Le reçu affiche la mise en ligne, la période et l’état des inscriptions. Il mène aux supports et au suivi autorisé. Lors d’un refus, le motif actualisé reste associé au contrôle concerné. |
| Déroulement | Lire l’activité et les faits propres au jeu. Un indicateur ouvre la population qu’il mesure. Depuis la liste, ouvrir un participant, une validation ou un incident. Voir la preuve disponible, l’état et le geste permis. | Après un geste, relire le dossier et les agrégats affectés. Un gestionnaire peut revenir à sa recherche ou retrouver la prochaine intervention. Les dossiers sensibles conservent leurs restrictions de visibilité. |
| Revue de clôture | Voir ce que la fermeture interrompt, la règle d’éligibilité, les décomptes disponibles et les cas à examiner. Ouvrir un dossier, revenir, puis annuler ou choisir « Confirmer la clôture ». Une clôture anticipée, lorsqu’elle est autorisée, reste secondaire et annonce sa conséquence. | La clôture confirmée ferme les participations et validations selon le modèle et fige la population. Le reçu distingue ce qui est figé de ce qui reste à traiter. Selon les capacités, il propose le tirage, un résultat existant ou la fin. |
| Tirage applicable | « Préparer le tirage » ouvre la revue dans l’édition clôturée. Présenter la population figée, les lots ou exemplaires mobilisables, les conditions de dotation et le nombre d’attributions possibles lorsqu’il est établi. Un manque de financement, une population vide ou une opération en cours reçoit son état explicite. | « Lancer le tirage » produit le classement. La liste présente les résultats à valider ou à remplacer, avec « Informer le gagnant » pour valider chaque attribution. Si la réponse tarde, relire l’opération ou le dossier dans la même vue. |
| Gains et remises | Depuis les attributions, ouvrir un dossier. Le gestionnaire voit le lot, la situation de l’envoi, de la remise ou du retrait, la prochaine action autorisée et son acteur lorsqu’il est établi. Les données du bénéficiaire suivent les droits du lecteur. | Le retour retrouve les dossiers à résoudre et leurs statuts relus. Une notification envoyée et une remise enregistrée ont des libellés distincts. Un dossier déjà résolu reste consultable dans l’historique. |
| Fin, bilan et archive | Ouvrir les contrôles de fin. Chaque blocage mène au dossier concerné, y compris une unité sans gagnant à justifier. Lorsque la capacité est ouverte, « Terminer l’animation » fige la gestion selon E73. « Archiver l’animation » est une décision ultérieure explicite. | Le bilan final et l’historique sont consultables selon les droits. L’archive disparaît du tableau de bord opérationnel et reste accessible dans « Mes archives ». Les gains acquis et les justificatifs conservent leurs règles d’accès. |

La date, la consultation d’une rubrique et le succès d’un envoi ne font pas avancer à eux seuls l’édition. Le tirage et les remises sont des tâches de la phase de clôture. Une édition annulée affiche son état propre et les lectures autorisées. [Cycle et règles de fin E73](../epic-73-animation-et-ou-coffrets/fin-animation-archives.md)

### Préparer un brouillon et sa dotation

Le modèle peut être corrigé tant que seul son choix a été fait. La première modification métier fixe le choix pour la préparation en cours. Une préparation enregistrée se reprend avec son modèle. **Retour aux animations** permet de retrouver le catalogue avec la protection de saisie habituelle. **Précédent** reste un geste local au formulaire.

L’étape **Commerçants** utilise le même sélecteur pour tous les modèles qui sollicitent des commerces. Il propose la recherche par début du nom, le filtre communal, la fiche du commerce et, selon les droits, la gestion du réseau. Les choix sont conservés au filtrage et à la reprise. La Chasse affiche aussi l’adresse des commerces sélectionnés et une jauge mensuelle construite comme celle des communications. La jauge présente le nombre de générations disponibles ainsi que les générations utilisées et réservées. La Tombola publique poursuit directement vers la dotation.

Une fois le nom renseigné, **Enregistrer la préparation** conserve le formulaire et **Autres actions → Enregistrer et quitter** le conserve avant de revenir à la liste. Ces actions sont disponibles pour les créations directes et la préparation guidée de la Chasse. **Animations → Préparations** permet de reprendre le travail. La demande de génération et la création du brouillon restent des confirmations distinctes. [Contrat de sauvegarde et de reprise](../epic-73-animation-et-ou-coffrets/perimetres-parcours-saas.md#11-wa-b1--préparation-manuelle-durable-wa-02--wa-03)

Dans la création, **Comprendre les étapes** ouvre l’aide depuis le bouton « ? ». L’aide présente les accords seulement pour les modèles qui sollicitent les commerçants. La confirmation **Créer le brouillon** précise que la création n’envoie aucune invitation et ne publie rien.

Dans la création et la configuration d’un lot libre remis hors Localeo, **Lot à gagner** regroupe le libellé et la quantité initiale de 1. **Remise au gagnant** rassemble le responsable et les consignes de retrait. L’aperçu aide à vérifier l’ordre d’attribution. Une validation refusée préserve la saisie et le retour à la liste des lots restaure le focus.

#### Saisir les lots libres à la création

Une fois **Lots libres** et **Gestion hors Localeo** choisis, le premier lot s’ouvre avec une quantité de 1. **Nom du lot**, **Quantité**, **Qui remet le lot ?** et **Comment le récupérer ?** décrivent les quatre informations attendues. Un exemple indique le niveau de détail attendu pour le retrait.

**Ajouter un autre lot** ouvre sa saisie et place le focus sur le nom. Les autres lots se replient en lignes modifiables. L’aperçu indique les positions par exemplaire et suit les modifications de quantité et d’ordre. **Pour continuer** précise le premier lot incomplet et les champs attendus. Le retour à l’étape **Dotation** et la reprise d’une préparation enregistrée retrouvent les lots saisis.

Le formulaire commun couvre les six modèles disponibles, dont la Chasse au trésor avec Léo et la réutilisation d’un parcours. Il utilise les règles de dotation et les formats de préparation existants. [Maquette validée](../../../livrables/design/animation/epic-85-parcours-organisateur/creation-cloture/lot-libre.html) · [Recette E85-CA-16](recette.md#critères-et-preuves-à-produire) · [Guide Animation](../../produit/formation/animation/guide-quotidien-animation.md#5--créer-un-brouillon-danimation)

## Retrouver les rubriques actuelles

La navigation présente **Vue d’ensemble**, la **rubrique de travail**, puis **Dossier** dans cet ordre. Vue d’ensemble rappelle la situation de l’édition, le prochain geste autorisé et jusqu’à trois faits utiles pour agir. Les deux autres onglets ouvrent un panneau latéral et une vue de travail. La rubrique du milieu évolue avec la situation ou la tâche ouverte et propose au plus trois groupes. Dossier réunit **Informations**, **Communication** et **Historique et documents**, selon les droits. Les six étapes de la frise relèvent des faits confirmés par le serveur. [Évolution E85-EVO-PANNEAU-LATERAL](../../roadmap/en-cours/epic-85-parcours-organisateur-backlog.md#e85-evo-panneau-lateral--1er-décembre-2026) · [Navigation de la fiche](../../../../localeo-animation/src/app/components/AnimationDetailNavigation.tsx)

| Étape | Rubrique de travail et sous-sections | Accès depuis Vue d’ensemble |
| --- | --- | --- |
| **Préparation** · Brouillon, configurée ou prête à publier | **Préparation → Configuration / Commerces et terrain / Lots** selon le jeu. Les contrôles mènent à la correction ou à l’accord précis. | Reprendre le préparatif indiqué ou ouvrir la revue de publication. |
| **Publication** · Revue puis mise en ligne | **Publication → Revue de publication** avant confirmation, puis **État de publication** avec le reçu, le début prévu du jeu et l’accès aux inscriptions. **Visuel et supports** regroupe l’illustration, le flyer, les liens et les QR de diffusion. **Dossier → Informations → Dates, inscriptions et capacité** précise l’ouverture des inscriptions et la capacité. | Vérifier la revue, accéder aux supports ou consulter les inscriptions autorisées avant le début du jeu. La revue d’un brouillon conserve le repère Préparation dans la frise. |
| **Déroulement** · En cours | **Participation → Participants / Suivi du jeu / Bilan provisoire**. Les données, filtres, preuves et incidents suivent le modèle. | Consulter les participants ou atteindre directement le dossier signalé. En tombola publique avec inscription sur place, lire le code du jour avec le droit de lecture. |
| **Clôture** · Attendue, en cours ou confirmée | **Dossier → Informations → Clôture des participations** ouvre la revue, la confirmation, l’avancement du gel et le résultat. Après confirmation, **Clôture → Tirage / Gains et fin** mène aux tâches applicables. | Vérifier la clôture dans le dossier ou ouvrir la prochaine tâche autorisée. **Suivi de l’édition** donne accès aux participants, validations, événements et au bilan provisoire applicables. |
| **Fin** · Gestion terminée | **Bilan → Rapport / Résultats / Dossiers de gains** selon les données et droits. Le bilan devient définitif. Les dossiers consultables donnent accès au résultat du tirage et aux preuves. | Ouvrir le bilan ou, si autorisé, archiver après une confirmation dédiée. |
| **Archivage** · Archivée | **Bilan** conserve les accès de fin. **Dossier → Historique et documents** rend les traces et pièces autorisées accessibles. | Consulter le bilan. L’édition se retrouve dans **Animations → Mes archives** et peut servir à préparer une nouvelle édition selon ses capacités. |

Une échéance atteinte peut orienter vers la revue de clôture. La frise passe à Clôture quand la fermeture est confirmée. Pour une édition annulée, le résumé de l’annulation et l’historique autorisé restent accessibles. Les capacités et réponses serveur déterminent les commandes offertes et leurs résultats. [Fin et archives](../epic-73-animation-et-ou-coffrets/fin-animation-archives.md) · [Règles par modèle](modeles.md)

Une Tombola publique standard accède à **Configuration** et **Lots** dès la préparation. Un Passeport commerçant ouvre aussi **Commerces et terrain** pour reprendre un accord ou un préparatif. Les informations propres au jeu restent dans la sous-section de la tâche correspondante. [Parcours par modèle](modeles.md)

### Inventaire des accès de la fiche

Les destinations historiques `onglet` et `tab` atteignent la vue autorisée avec leurs paramètres de section, de population, de dossier et de retour. Les vues existantes conservent leurs données, formulaires, exports et actions dans les sous-sections correspondantes. [Résolution des liens](../../../../localeo-animation/src/app/lib/organizerNavigation.ts)

| Liens existants | Vue et contenus à retrouver | Destination dans le parcours |
| --- | --- | --- |
| `assistant`, `configuration` | Contrôles de préparation et corrections ciblées, période, règles, règlement, mécanique du jeu et éléments de configuration selon le modèle. | **Préparation → Configuration**. Après publication, **Dossier → Informations → Configuration publiée → Information / Règles / Lots**. Les vues propres au modèle ont leur entrée dans le panneau. Les liens vers un champ de dotation, un commerce ou un objet gardent leur cible. |
| `participations`, `preparation` | Invitations, état des e-mails, accords et demandes de retrait, kit, déclarations, contrôles et QR de lieux applicables. | **Préparation → Commerces et terrain**, puis **Dossier → Informations → Accords des commerces** ou **Suivi terrain**. |
| `configuration` sur la dotation, `bilan-objectifs` en brouillon | Lots, financement, quantités, consignes de remises et saisie des objectifs selon les droits. | **Préparation → Lots** pour la dotation et **Préparation → Configuration** pour les objectifs. |
| `publication`, `workflow` | Contrôles, aperçu public, confirmation et reçu. La destination générique `workflow` tient compte de l’état et de la recommandation relus. | **Publication → Revue de publication ou État de publication**, puis **Dossier → Historique et documents → Publication et reçu**. Le lien générique peut aussi mener à la revue de clôture, au bilan ou au résumé d’annulation. |
| `visuel`, `flyer`, `diffusion` | Illustration courante, choix ou import autorisés, aperçu et téléchargement du flyer (version disponible), création, copie et suivi des liens par canal, téléchargement des QR. | **Publication → Visuel et supports**, puis **Dossier → Historique et documents → Visuel, flyer et liens QR**, à la vue demandée. [Visuel de l’animation](visuel-animation.md) |
| `exploitation`, ancien paramètre d’exploitation de `live`, `contact-public`, `annonce-tirage` | Périodes, inscriptions et capacité, contact d’aide dans Live, date de tirage communiquée aux qualifiés. Les actions suivent la phase et les droits. | **Dossier → Informations** ouvre **Dates, inscriptions et capacité**, **Contact public** ou **Date annoncée du tirage**. Après clôture, **Date annoncée du tirage** a sa propre entrée sous **Tirage**. |
| `live`, `participants` | Recherche et filtres de qualification et de parcours, dossiers, progression, preuves, [suivi de l’email d’inscription](#e85-evo-email-inscription), suppression selon capacité. | **Publication → État de publication → Consulter les inscriptions** lorsque disponible. Ensuite **Participation → Participants**, **Vue d’ensemble → Suivi de l’édition** pendant la clôture ou **Bilan → Résultats** après la fin. **Dossier → Informations → Suivi des participations** rend ces lectures joignables. |
| `validations`, `evenements` | Preuves et résultats filtrables, correction autorisée ou signalement après gel selon le jeu, export dans **Détail des validations**, événements récents avec date, type, libellé et résultat. | **Participation → Suivi du jeu** puis **Vue d’ensemble → Suivi de l’édition** pendant la clôture, selon le modèle. Après la fin, **Bilan → Résultats → Validations** ouvre la lecture autorisée. Le journal d’audit reste une vue distincte. |
| `communication`, `messages-habitants`, `actualites` | Campagnes avec crédits, ciblage, brouillons, envoi ou programmation et rapport de diffusion. Fils habitants avec détail et réponse autorisée. Actualités avec brouillon, programmation, publication ou historique selon la phase et les droits. | **Dossier → Communication** ouvre directement le flux demandé. Les fils d’assistance restent accessibles après fin et archivage selon les droits et la conservation. [Messages habitants](../epic-73-animation-et-ou-coffrets/messages-habitants.md) |
| `cloture`, `tirage` | Revue de fermeture, gel et reçu. Population figée, date annoncée, dotation, traitement du tirage, possibilité de reprise et résultat. | **Dossier → Informations → Clôture des participations** et, après le gel confirmé, **Clôture → Tirage**. Avant clôture effective, un ancien lien Tirage explique le prérequis et mène à la revue du dossier selon les capacités. Après la fin, **Bilan → Dossiers de gains** ouvre le résultat consultable. |
| `gains`, `fin` | Situation des envois et remises, preuves par nature de lot, historique des gains, contrôles et blocages de fin, décisions motivées et lots sans gagnant à justifier. | **Clôture → Gains et fin**, au gain ou au dossier ciblé, puis **Bilan → Dossiers de gains**. **Vue d’ensemble** présente l’archivage lorsqu’il est autorisé. [Résolution des dossiers](../epic-73-animation-et-ou-coffrets/fin-animation-archives.md) |
| `bilan`, `bilan-objectifs`, `bilan-sources`, `bilan-commentaires`, `bilan-comparaison` | Période, fraîcheur, indicateurs, progression, satisfaction, commerçants et consommation Coffrets si applicable. Objectifs, origines des inscriptions, commentaires, comparaison et exports PDF de partage, PDF avec annexes internes et CSV. | **Participation → Bilan provisoire**, puis **Vue d’ensemble → Suivi de l’édition → Bilan provisoire** pendant la clôture. En fin et archive, **Bilan → Rapport / Résultats**. [Bilan et exports](bilan-diffusion.md) |
| `audit`, `annulation` | Historique des actions avec filtre par type, graphe horaire, acteur, heure, détail et pagination. Pour une annulation, motif et date selon les faits disponibles. | **Dossier → Historique et documents → Historique des actions** et résumé de l’annulation. Les pièces mènent aux vues qui les produisent. |

Les horaires s’affichent en heure de Paris. Une fin fixée à minuit fait de la veille le dernier jour de l’animation. Les supports se préparent en brouillon selon les droits. L’accès public par un lien ou un QR de diffusion suit la visibilité de l’édition publiée. Les QR de terrain restent auprès des préparatifs du jeu. Après l’ajout ou le retrait confirmé du visuel, la revue relit le contrôle facultatif. [Choisir le visuel](visuel-animation.md)

<a id="e85-evo-email-inscription"></a>

### Évolution du 1er décembre 2026 — Suivre et renvoyer l’email d’inscription

Depuis **Voir le participant**, l’organisateur consulte l’état du dernier
email d’inscription ou de vérification d’adresse. Quand aucun email n’est
retrouvé, la fiche indique que l’historique est indisponible.

| Critère | Résultat observable | Preuve attendue |
| --- | --- | --- |
| E85-EI-01 | Avec le droit de lecture, la fiche affiche le statut et la nature du dernier email. La qualification et la vérification d’adresse gardent leurs propres états. | Lecture du détail, contrôles d’accès, rendu sur téléphone et ordinateur. |
| E85-EI-02 | Avec le droit de modification, **Renvoyer l’email** remet en file un nouveau lien individuel vers l’inscription ou le lien de vérification encore requis. Les bornes de validité et de fréquence existantes s’appliquent. Un email en file, en cours ou en échec temporaire reste pris en charge automatiquement. Les éditions terminées et archivées restent en lecture seule. | Tests PostgreSQL de l’outbox et des liens, cas de refus et résultat affiché. |
| E85-EI-03 | Un clic répété, une requête rejouée ou une vue obsolète ne crée pas de doublon. Le résultat confirme la mise en file. La fiche peut être relue avec le contexte de la liste préservé. | Rejeu, conflit et relecture dans le parcours de gestion. |

Le backend étend le détail protégé et ajoute sa commande de renvoi dans le
[contrat E41](../epic-41-api/openapi.json), synchronisé avec Animation.
Le participant porte l’éligibilité au lien. Le domaine de la tombola porte
la vérification. La lecture cible un participant via les index existants de
l’outbox. Le lien reçu ouvre la participation, y compris pour le Jeu des
vitrines. Le [guide Animation](../../produit/formation/animation/guide-quotidien-animation.md)
décrit le parcours. La réception dans Live et les gestes du guide Commerçant
gardent leur parcours. Aucune migration ni donnée de démonstration nouvelle
n’est requise. L’exploitation utilise le suivi et les traitements de l’outbox
existants.

#### Vérifications locales du 2 décembre 2026

Sur la base Backend `e4e340ab` avec l’évolution locale, PostgreSQL 18 et le
lanceur isolé ont vérifié le détail, les permissions, le rejeu, la fiche en
lecture seule et la création du bon lien pour une tombola en attente.
[Scénarios backend](../../../../localeo-backend/tests/security/test_renvois_email_animation_postgres.py).

Sur la base Animation `a3e9ed5` avec l’évolution locale, Chromium a vérifié
le renvoi et le retour du focus à 390, 1 024 et 1 280 px. Le PDF de 34 pages
a été rendu et relu, ses 33 destinations du sommaire contrôlées et sa copie
servie depuis le build PWA vérifiée à 390 et 1 024 px.
[Recette et captures](../../produit/formation/animation/illustrations/guide-quotidien/README.md#suivi-et-renvoi-des-emails-le-1er-décembre-2026).

### Passer d’une vue à l’autre dans une rubrique

Sur ordinateur, le panneau est ouvert par défaut. Les groupes et leurs liens sont visibles ensemble. Sélectionner une entrée affiche sa vue à droite et conserve le repère actif dans le panneau. Le premier accès à un onglet ouvre son premier détail autorisé. Par exemple, **Dossier** ouvre **Gestion des dates** en cours si les droits le permettent. Depuis ce panneau, **Messages habitants** ouvre directement les conversations. Changer d’onglet puis revenir reprend la dernière vue encore accessible de cette fiche. Les anciens liens de groupe ouvrent leur premier détail autorisé.

Toute vue secondaire de la fiche a une entrée dans le panneau commun. Les retraits et les traits relient les entrées à leur groupe. L’en-tête du contenu reprend le libellé de la vue active, précédé de son chemin. Les sections du bilan, le détail de la configuration et les vues de la Chasse au trésor suivent ce repère. Les filtres, commandes et détails métier restent dans la vue où ils s’appliquent.

**Replier le panneau** affiche les icônes de groupe. Une icône donne accès aux liens du groupe ou ouvre son unique vue. Sur téléphone, **Rubriques du dossier** ou le choix de rubriques de l’onglet ouvre la même liste à la demande. Fermer ce choix au clavier rend le focus à son bouton. Replier ou déplier laisse la vue de travail montée. Les liens directs et le retour navigateur conservent le contexte de la vue. [Panneau de navigation](../../../../localeo-animation/src/app/components/AnimationDetailPanel.tsx)

Une lecture locale préserve focus, filtre, pagination et saisie. **Actualiser** relit la vue concernée. **Actions → Actualiser l’avancement** relit la fiche et le cycle de vie. Un lien devenu indisponible explique la raison et propose un accès autorisé dans la même édition.

Une recommandation de Vue d’ensemble et le raccourci placé auprès d’un blocage rejoignent la même revue. La confirmation se trouve dans le formulaire qui explique ses conséquences. La fiche distingue un tirage sans objet et une applicabilité encore inconnue. Pour les lots libres, lorsque le serveur le permet avec zéro éligible, la commande s’intitule **Enregistrer un tirage sans gagnant**. **Gains et fin** présente ce résultat et ouvre le dossier de justification des unités sans gagnant. [Variantes de dotation et de tirage](modeles.md#de-la-clôture-au-dernier-gain)

Dans **Gains et remises**, le détail d’un lot externe attribué dont la remise
reste à déclarer présente **Déclarer la remise du lot** en premier lorsque
l’action est autorisée. La remise effective est enregistrée après
**Confirmer la remise**, avec un motif et une date passée facultative.
**Ajouter un suivi** ouvre une saisie secondaire pour consigner un événement.
Les deux formulaires s’ouvrent sur demande, chacun à son tour. Leur annulation
ramène aux actions du gain avec le focus sur la commande utilisée.
Les bons numériques se remettent par QR ou PIN. La remise forcée reste
attachée au dossier lorsqu’elle est autorisée, y compris après archivage
pour un lot externe dont le dossier a été clôturé. [Retrait exceptionnel](../epic-73-animation-et-ou-coffrets/fin-animation-archives.md#correctif-du-14-novembre-2026--retrait-dun-lot-externe-après-clôture-du-dossier)

### Retrouver une animation dans la liste

La barre au-dessus des résultats réunit recherche, choix de vue et filtres. Les critères appliqués peuvent être retirés individuellement. Une vue enregistrée s’applique depuis le sélecteur. **Enregistrer les filtres actuels** ouvre la création. **Gérer les vues** présente les vues privées et partagées et les actions autorisées pour chacune. Le remplacement des filtres d’une vue est explicite. **Cloner** s’affiche sous le nom des éditions éligibles dans Animations et Archives. La prochaine action reste dédiée au travail sur l’édition en cours. La sélection des brouillons fait apparaître les actions groupées. Le retour d’une consultation ou du clonage retrouve les critères, la page et la ligne concernée. Sur les jeux de recette, deux éditions complètes doivent être visibles à 1280 × 800 et la première avec sa prochaine action à 390 × 800.

### Repérer les interventions du jour

Le tableau de bord de la commune ouvre sur **À traiter aujourd’hui**, avant le choix de la période et les mesures d’activité. Il présente jusqu’à trois recommandations dans l’ordre du serveur. Chaque intervention nomme l’édition, le motif connu et le geste disponible. Une lecture confirmée sans intervention affiche « Aucune intervention à traiter aujourd’hui ». La première action reste visible à 390 × 800 et à 1280 × 800.

La liste et le bandeau partagent le libellé du statut métier. Le gestionnaire peut consulter une autre rubrique tout en repérant l’étape actuelle. Pour une clôture attendue, la date de fin prévue accompagne l’accès à la revue. Une recommandation liée à un seul dossier ouvre celui-ci. Si plusieurs dossiers restent à traiter, elle ouvre la liste filtrée de l’édition. Revenir à la liste ou au tableau de bord restitue le point de départ.

Les contrôles de fin distinguent les lots encore attribuables des lots définitivement sans gagnant. Seuls les seconds peuvent faire l’objet d’une justification lorsqu’elle est autorisée. Le reçu de publication présente la date effective si elle est connue et un accès au suivi autorisé. La ligne d’un participant donne accès à son détail et aux commandes permises. Le bilan précise si le tirage est à venir, en cours ou confirmé. Il garde un zéro confirmé et signale explicitement une lecture indisponible.

### Modifier les dates, les inscriptions et la capacité

**E85-EVO-DATES-DOSSIER · 5 décembre 2026 · E85-CA-19.** Dans **Dossier →
Informations → Dates, inscriptions et capacité**, modifier directement les
champs autorisés, renseigner **Commentaire de justification** et choisir
**Enregistrer les paramètres**. Le serveur enregistre le commentaire avec les
valeurs modifiées et contrôle dates, permissions et conditions d’exploitation.
La lecture seule et la saisie en heure de Paris suivent les règles en vigueur.

Le formulaire indique le champ à corriger pour une saisie invalide. Un refus
serveur explique la contrainte et conserve les valeurs et le commentaire.
Si la nouvelle échéance rouvre les inscriptions, le premier envoi est refusé
et le bouton **Enregistrer et rouvrir les inscriptions** permet de le confirmer.
Une modification de période enregistrée signale les supports à régénérer.
[Règles et contrat T6-QA02](../epic-55-moteur-animation/conception-technique.md#précisions-de-recette-transversale-t6) ·
[Recette E85-CA-19](recette.md)

### Supprimer une inscription et clôturer depuis le dossier

Sur les six modèles, **Dossier → Informations → Suivi des participations →
Participants → Voir le participant** permet de contrôler l’identité et
la référence. Le détail propose **Supprimer le participant** si le serveur
autorise ce geste. La confirmation efface l’inscription et ses dépendances.
La liste et les compteurs concernés sont relus en gardant les critères
actifs. La permission dédiée et le gel sont revérifiés dans la transaction.
L’entête du gel protège toutes les inscriptions dès son enregistrement,
y compris celles que le gel par lots doit encore traiter. Les populations
historiques et les gains bénéficient de la protection individuelle existante.
[Contrat de suppression](../epic-41-api/conventions-contrats.md#anim-003---validations-et-population-de-tirage)

**Dossier → Informations → Clôture des participations** affiche la revue
dès la publication. Si la date de fin prévue reste à venir et que la
capacité serveur l’autorise, la revue indique que la participation prendra
fin dès la confirmation. Le résultat ou l’avancement paraît dans la même
vue. Les anciens liens et les recommandations ouvrent cette entrée du
dossier. Après confirmation serveur, la rubrique de travail **Clôture**
donne accès au tirage, aux gains et aux interventions de fin applicables.
[Recette de navigation et contrôles](recette.md)

## Contenu commun des écrans de gestion

| Composant | Règle de présentation et d’usage |
| --- | --- |
| Pictogrammes | Reprendre les pictogrammes de gestion du portail pour identifier les mesures, les états et les actions dans les onglets. Associer chaque pictogramme à un libellé visible et conserver le même sens sur téléphone. Les icônes d’accompagnement sont ignorées par les lecteurs d’écran. |
| Métriques | Placer les valeurs liées à la tâche avant la liste concernée. Nommer l’unité, la période ou la population. Distinguer « inscrits », « qualifiés » et « gains remis ». Un zéro confirmé s’affiche comme zéro. Une lecture indisponible affiche son état. Le lien de détail reprend exactement le périmètre annoncé. |
| Recherche et filtres | Conserver le même ordre de lecture, un libellé visible par champ, les critères actifs et un moyen de les effacer. À la modification d’un filtre, revenir à la première page des résultats. Une requête ancienne arrivée en retard ne remplace jamais les résultats de la recherche courante. |
| Tableau | Donner à chaque colonne un en-tête. Mettre l’identité du dossier en premier, puis les preuves ou valeurs comparables, l’état en texte et son action. Un lien identifiable ouvre le dossier au clavier. Les colonnes métier varient avec le modèle, leur ordre d’usage reste stable. |
| Pagination | Sur une liste paginée de gestion, présenter plage affichée, total filtré, page et commandes disponibles. Une dernière page disparue après une action ramène à la dernière page valide. Une lecture à curseur sans total conserve des commandes adaptées à son contrat. L’écart éventuel au CA-06 doit être résolu pour toute liste incluse dans sa recette. [Contrats et périmètre des totaux](architecture.md) |
| Retour et fraîcheur | Conserver édition, recherche, filtres, page et point de focus entre liste et dossier. Afficher la date d’observation si elle est fournie et utile à la décision. Une action réussie relit les seuls résultats affectés. |
| Lecture partielle ou en erreur | À la première lecture, signaler le chargement. Après une erreur, conserver la saisie et identifier les dernières données affichées le cas échéant. Distinguer « aucune participation », « aucun résultat pour ces filtres », accès refusé et incident de lecture. Un seul réessai pour la zone affectée, tel que « Réessayer le chargement des participants ». Une relecture ne rejoue aucune écriture. |

Appliquer les [conventions de gestion communes](../../architecture/transverse/conventions-backoffice.md) aux participants, validations, invitations, gains, historique et listes transversales touchées. Les photos, références confidentielles et justificatifs ne sont affichés que dans les dossiers et phases qui les autorisent.

## Téléphone, clavier et arbitrage d’usage

Sur téléphone, l’identité de l’édition, le statut, le titre consulté et le geste principal restent repérables. **Voir les étapes** déplie la frise. Le bouton **Rubriques du dossier**, ou son équivalent dans la rubrique de travail, ouvre la liste des vues à la demande. Fermer la liste rend le focus à son bouton. Sur ordinateur, le panneau peut se replier pour élargir une vue de travail, par exemple un tableau.

À 320 et 390 px et avec texte agrandi à 200 %, les lignes se replient en couples libellé–valeur si la comparaison en colonnes ne tient plus. Chaque action garde le contexte de sa ligne. Le repère se compacte en une étape nommée et sa position. Le focus reste visible, l’ordre de tabulation suit la tâche, la sélection se lit indépendamment de la couleur et les retours de commande sont annoncés. Après annulation, le focus revient au déclencheur. Après confirmation, il atteint le reçu ou son titre.

En recette d’usage, retrouver les messages habitants, reprendre un gain et revenir à une liste filtrée. Relever détours, hésitations, erreurs d’édition et compréhension de l’effet avant confirmation. [Recette comparative](recette.md#épreuve-comparative-du-pilotage-quotidien)
