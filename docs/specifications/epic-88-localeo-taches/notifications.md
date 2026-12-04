# EPIC 88 — Affectations, rappels et remise

[Parcours](README.md#choisir-et-ouvrir-les-alertes) · [Contrat privé](architecture-contrats.md#api-proposée)

Le domaine Tâches produit les événements avec leur destinataire et leur révision. Le backend les persiste avec la transition de tâche et utilise les transports WebPush et e-mail existants. L’identité du destinataire et les données d’éligibilité sont relues avant remise.

## Quand prévenir

| Événement | Déclencheur et échéance de l’événement |
| --- | --- |
| `AFFECTATION` | Création ou changement effectif de responsable vers un collègue. L’instant d’éligibilité est celui de la transaction métier. Une modification de texte, de priorité, de date ou de pièce est silencieuse pour l’affectation. L’auto-affectation ne crée pas cet événement. |
| `RAPPEL` | Tâche ouverte qui reçoit, change ou conserve une échéance lors d’une affectation. Convertir veille civile à 09:00 `Europe/Paris` en instant UTC. Créer une intention si cet instant est strictement futur à la création ou au changement effectif d’échéance ou de responsable. Une tâche sans date reste visible dans la liste complète. |

La tâche versionne indépendamment l’affectation et le rappel. La réattribution rend les deux révisions précédentes caduques, le report change celle du rappel, et la clôture termine l’éligibilité. L’activation encore en vigueur à la revendication doit dater au plus tard de l’instant d’éligibilité. Une personne qui active un canal après la création de la tâche peut ainsi recevoir le rappel si le canal est actif à son créneau. Une activation ou réactivation après le créneau s’applique aux événements suivants. Après une panne, la reprise accepte l’affectation pendant les 24 heures qui suivent son instant d’éligibilité et le rappel jusqu’au début du jour de l’échéance à Paris. Les événements expirés sont marqués et la tâche reste dans ses listes habituelles.

Identité et accès expose la révision du droit Tâches pour le compte. Elle change quand le compte gagne ou perd son accès effectif, dont activation et désactivation. Enregistrer cette révision avec l’événement. La garde vérifie le compte actif, le droit et la révision, ce qui écarte un ancien événement après retrait puis réattribution du droit. Les modifications d’autorisations étrangères à Tâches laissent la révision Tâches identique.

## Préférences et abonnements

- **E-mail.** Désactivé initialement. Le compte peut l’activer uniquement avec la preuve de vérification E69 de la version d’adresse courante. Conserver l’activation, l’instant et la version d’adresse correspondante. Un changement d’adresse suspend la remise e-mail jusqu’à vérification de la nouvelle adresse et nouvelle activation. La préférence ne porte que sur le compte courant. [Vérification d’adresse interne](../epic-71-crm-prospection/architecture-contrats.md#rappels-différés-et-concurrence)
- **WebPush.** L’utilisateur active chaque appareil depuis la PWA Tâches après une action volontaire. L’inscription appartient à son service worker et à son compte courant. Enregistrer le point de remise, les clés, l’instant d’activation, la version et la référence de session E69 à l’origine de l’inscription. Réutiliser le contrôle de destination WebPush et neutraliser l’appareil après déconnexion ou révocation explicite de cette session, changement de version de sécurité ou retour définitif d’expiration. Un abonnement valide peut recevoir un push alors que l’application est fermée. Le lien vérifie une session encore ouverte ou demande la connexion.
- `GET /preferences` renvoie `version`, `email_actif`, `email_disponible`, `webpush_disponible`, la clé VAPID publique quand disponible et les métadonnées d’appareils actifs de ce compte (ID et date d’activation). `PATCH /preferences` modifie le canal e-mail avec contrôle de version. Le dépôt Push reçoit `endpoint` et `keys { p256dh, auth }`, crée ou actualise l’abonnement et renvoie son ID et sa version. La suppression révoque un abonnement du compte courant. Aligner les validations d’entrée et les bornes sur les abonnements internes CRM, avec un plafond de 20 appareils actifs par personne et un propriétaire unique par endpoint actif pour Tâches. [Contrat API CRM existant](../../../../localeo-backend/app/api/prospection_rappels_api.py)
- Un appui dans la notification ouvre `/internal/taches/fiche/{id}`. Le service worker Tâches utilise un identifiant valide et une destination locale fermée. L’e-mail utilise la même route sur l’origine HTTPS configurée. Afficher par exemple « Une tâche vous a été attribuée » ou « Une tâche arrive à échéance ». Les notifications renvoient à la fiche qui contient les détails et les documents. [Charte e-mail](../../architecture/transverse/charte-emails-localeo.md)

## Préparation et remise

Le journal d’événements sert de file durable. L’unicité `(tache_id, type, revision)` protège l’émission. Une remise est unique par événement, canal et cible, avec la cible compte pour l’e-mail et abonnement pour le WebPush. La préparation borne le lot et matérialise des remises à partir des événements dus et des préférences éligibles. Les index partiels ordonnent les événements et remises en attente par date de disponibilité et ID. Les baux échus ont leur accès borné. Une demande de transport ne contient que le contenu générique et la destination nécessaire à la remise.

| Étape | Frontière et reprise |
| --- | --- |
| Préparer | Relire la tâche ouverte, la révision, le responsable, le droit, l’expiration et les préférences. Créer les remises et marquer la préparation dans une même transaction courte. L’unicité protège une relance de passage. |
| Revendiquer | Rejouer la règle d’éligibilité sur les faits courants, y compris l’adresse ou l’abonnement et leur version. L’application verrouille compte, tâche puis lignes de préférence et de remise. Si les faits ont changé, qualifier l’envoi comme caduc. Sinon enregistrer un bail de 60 secondes et confirmer avant le réseau. |
| Remettre | Appeler le transport du canal hors transaction. Limiter l’appel à un délai inférieur au bail. Une remise engagée peut aboutir après un changement métier. Le lien de l’alerte reste contrôlé à son ouverture. |
| Confirmer ou reprendre | La confirmation doit présenter le jeton du bail courant. Un refus temporaire certain autorise jusqu’à trois tentatives au total. Les reprises deviennent éligibles au bout de cinq puis dix minutes et sont examinées au prochain passage dans la fenêtre d’éligibilité. Une issue réseau incertaine ou un bail de transport expiré exige un rapprochement avant tout renvoi. |

Réutiliser les composants de rendu et de transport du CRM. Les e-mails E88 portent une source `TACHE_INTERNE` liée à la remise. Préserver le contrôle métier propre à E88 en excluant cette source du circuit de remise e-mail générique, comme pour les rappels CRM. Le suivi peut distinguer accepté par le fournisseur, échec certain, expiré, caduc et incertain. Les preuves de remise et les logs d’exploitation utilisent les identifiants d’événement et de tentative, avec des motifs masqués. [Composition des rappels CRM](../../../../localeo-backend/app/infrastructure/communication/rappels_crm.py) · [Reprise des notifications sortantes](../../exploitation/technique/reprendre-notifications-sortantes.md)

## Passage périodique

**Évolution du 4 décembre 2026 — E88-EVO-CADENCE.** Le traitement passe de
chaque minute à **chaque heure pleine**, avec un seuil de retard de 70 minutes.
Une affectation apparaît dans Tâches dès son enregistrement. L’alerte par
e-mail ou WebPush attend le prochain passage, dans sa fenêtre de validité.
Le rappel de la veille à 9 h de Paris coïncide avec un passage. La cadence
relève de Localeo Ops et des guides d’exploitation du backend.

L’ordonnanceur déclenche `taches.notifications.traiter` au moyen d’un POST
sous `/internal/exploitation/taches/notifications/traiter` avec le scope batch
interne. Le cas d’usage traite au plus 100 événements et 100 remises par lot
et admet de nouveaux lots pendant 50 secondes par passage. Deux exécuteurs
au plus prennent des unités. Les transactions métier sont terminées avant
l’appel réseau. Les remises déjà dues sont servies en début de passage, puis
le traitement alterne préparation et remise.

En mode E87, le profil est un **intervalle**. Son horloge relit la file PostgreSQL après redémarrage et respecte la fenêtre de validité de chaque intention. Configurer une seule source de déclenchement par environnement. L’unité dans Ops est la remise E88, reliée à l’événement et à la révision de tâche. Suivre le plus ancien élément dû, la préparation, les refus, les expirations, les reprises et les issues incertaines. [Configuration du passage horaire](../../exploitation/technique/planifier-et-superviser-batchs.md#notifications-de-localeo-tâches-à-heure-pleine) · [Visibilité Ops](../epic-87-ordonnancement-postgresql-supervision-batchs/migration-par-batch.md#intervalles)
