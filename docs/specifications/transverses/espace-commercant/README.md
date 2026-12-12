# Espace commerçant — spécification fonctionnelle et technique

Évolution du 29 septembre 2026 : [installation et mise à jour PWA](../installation-mise-a-jour-pwa.md), avec accès depuis le header Commerçant, aide iOS/Android et mise à jour après accord. Les notifications WebPush et la session conservent leurs règles.

Voir également l’[adresse postale du commerce](adresse-postale.md), règle commune aux profils, à Onboard et aux animations (20 septembre 2026).

## 1. Objet

Les [règles de correction de l'audit](../securisation-production/corrections-commercant-2026-09-05.md) complètent cette spécification et prévalent pour les comportements corrigés.

Révision de référence : remédiation PRO-001 à PRO-012 du 7 septembre 2026.

> **Écart historique d'authentification.** Cette description du 7 septembre
> mentionne encore une connexion de secours par carte QR. La
> [roadmap de l'EPIC 5](../../../roadmap/abandonnees/epic-5-session-commercant-securisee-par-qr-code-backlog.md)
> abandonne le mécanisme `qr_commercant` au profit de l'EPIC 10. Les mentions
> de carte conservées ci-dessous décrivent la révision source et ne réouvrent
> pas cette décision produit. La consolidation documentaire ne tranche pas
> l'écart entre cette description et la décision, et ne constitue pas une
> nouvelle vérification du comportement déployé. Le QR client/coffret utilisé
> pour valider une prestation reste distinct de l'authentification commerçant.

Ce document décrit la version de référence de l'application `localeo-commercant` documentée le 7 septembre 2026 ; il ne constitue pas une vérification supplémentaire du déploiement actuel.

Il couvre :
- le périmètre fonctionnel réellement disponible dans le front
- les flux utilisateur
- les dépendances API
- les règles de gestion visibles dans l'interface
- les principaux choix techniques d'implémentation

## 2. Contexte produit

L'application est une PWA destinée aux commerçants Localeo.

Elle permet actuellement :
- la connexion par login/mot de passe et la connexion de secours par carte QR
- l'ouverture et la validation d'une session commerçant
- l'accès à un menu d'actions sécurisé par session
- la validation de prestations à partir d'un QR code de pack
- l'annulation directe d'une prestation récemment validée
- la consultation et la modification du contenu de ses prestations
- la consultation de ses reversements
- l'activation des notifications WebPush de live tracking achats

## 3. Parcours fonctionnels disponibles

## 3.1 Identification commerçant

### Objectif
Permettre au commerçant de se connecter par login/mot de passe ou par sa carte QR. Le serveur authentifie les deux parcours.

### Entrée utilisateur
- login et mot de passe (parcours principal)
- carte QR commerçant, scannée ou saisie, comme autre mode de connexion

### Comportement
- l'application ouvre une session après authentification du login ou du QR côté serveur
- en cas de succès, elle conserve les informations de session
- en cas d'échec, elle affiche un message d'erreur et permet de recommencer

### Résultat attendu
- succès : accès au menu principal
- échec : retour à l'étape d'identification avec message

### Données utilisées
- `session_token`
- `expires_at`
- `scopes`
- `commercant`
- `session_id` si retourné par l'API de validation de session

## 3.2 Contrôle de session

### Objectif
Garantir qu'aucune action métier n'est accessible si la session commerçant n'est plus valide.

### Règles appliquées
- la session est validée avant l'affichage du menu
- la session est revalidée au clic sur une action du menu
- une session expirée ou refusée renvoie vers l'écran d'identification
- la déconnexion efface immédiatement la session locale et le contexte de validation, puis demande la révocation backend avec un délai borné
- l'expiration est contrôlée aussi sans navigation, par temporisation et retour du focus

### Persistance locale
- la session est stockée dans `sessionStorage`
- la session est restaurée au rechargement tant qu'elle n'est pas expirée

## 3.3 Menu principal

### Actions affichées
- `Valider une prestation`
- `Consulter mes reversements`
- `Animer / modifier le contenu de mes prestations`
- `Contacter Localeo`

### Informations visibles
- nom du commerçant
- statut du commerçant
- statut de la carte commerçant
- date de fin de session au format local
- bouton discret de copie de l'identifiant commerçant
- heure locale dans la barre haute

## 3.4 Validation d'une prestation

### Objectif
Permettre au commerçant de valider la ou les prestations d'un pack après scan du QR code pack.

### Étapes
1. Le commerçant clique sur `Valider une prestation`
2. L'application demande le scan du QR code pack ou sa saisie manuelle
3. L'application ouvre une transaction de validation
4. Elle récupère l'instance de pack et les prestations associées
5. Elle affiche le résumé du pack et la liste des prestations
6. Le commerçant peut valider uniquement ses prestations non encore validées

### Règles d'affichage
- les prestations déjà validées affichent leur date de validation
- les prestations du commerçant connecté affichent un bouton `Valider la prestation`
- l'API de prestations filtre les résultats sur le commerçant connecté ; leur nombre ne représente pas le total du coffret
- le champ `Statut des prestations dans votre commerce` porte uniquement sur les prestations du commerçant connecté : `EN COURS` s'il en reste à valider, `TERMINÉ` si toutes sont validées, `Aucune prestation` si aucune ne lui est attribuée ; il ne décrit pas le statut global du coffret
- le statut de l'instance est relu après validation, annulation et actualisation ; un échec de relecture affiche `À actualiser`
- après une validation confirmée, un écran dédié affiche `Validation confirmée`, le statut actualisé des prestations dans le commerce, les prestations du commerçant et `Scanner un autre QR`, sans historique horodaté ni message technique de reprise
- si l'actualisation échoue sur cet écran, la confirmation reste affichée, mais le résumé obsolète est masqué jusqu'à une relecture réussie

### Données pack affichées
- nom du pack
- date d'expiration
- statut
- progression de validation chez le commerçant connecté, libellée `Prestations consommées chez vous`

### Règles d'identification métier
- le nom des prestations est résolu à partir du détail du pack
- le nom du commerçant porteur est résolu via l'API commerçant

### Annulation directe d'une validation récente
Quand une prestation du commerçant connecté a déjà été validée, l'interface peut proposer une action `Annuler la validation`.

Cette action est disponible uniquement si :
- la prestation appartient au commerçant connecté
- l'API retourne un identifiant de validation exploitable
- la validation date de moins de la fenêtre autorisée

La fenêtre d'annulation est configurable côté front par `LOCALEO_VALIDATION_PRESTATION_API_ANNULATION_MAX_HOURS`.
La valeur par défaut est `24` heures.

L'annulation demande :
- un motif obligatoire d'au moins 10 caractères
- un commentaire optionnel
- une confirmation explicite avant envoi

Après succès, la liste des prestations du pack est rechargée afin d'afficher l'état backend à jour.
Les cas hors délai, sans identifiant de validation, ou refusés par le backend restent traités hors parcours direct, par exemple via le support ou le back-office Localeo.

## 3.5 Consultation / modification des prestations

### Objectif
Permettre au commerçant de consulter ses prestations et de modifier uniquement le contenu autorisé.

### Liste
L'application charge la liste des prestations du commerçant connecté et affiche pour chaque prestation :
- nom
- pack associé
- statut
- montant reversé

### Détail / édition
Le panneau d'édition affiche :
- nom de la prestation
- description
- pack associé
- statut
- montant reversé au commerçant en lecture seule

### Champs modifiables
- `libelle`
- `description`

### Champs non modifiables
- `montant_reversement`
- `statut`
- rattachements techniques

### Règles d'éditabilité
L'édition est disponible uniquement si `LOCALEO_FEATURE_MERCHANT_PRESTATION_EDIT_ENABLED=true` est défini dans l'environnement de compilation. Sans cette variable, ou avec toute autre valeur, la liste et le détail restent consultables en lecture seule : aucun formulaire d'édition ni envoi de modification depuis le client.

Comme les autres flags publics Vite, un changement de valeur nécessite une nouvelle compilation et un déploiement. Ce flag pilote l'application commerçant ; les autorisations de l'API restent gérées par le backend.

Seules les prestations dans les statuts suivants sont modifiables :
- `ACTIVE`
- `BROUILLON`
- `REFERENCE`

Toute prestation dans un autre statut est consultable mais non modifiable.

### Sauvegarde
- le bouton `Enregistrer` n'est actif que s'il y a des changements
- en cas de succès, la liste est rechargée
- un message de confirmation est affiché

## 3.6 Consultation des reversements

### Objectif
Permettre au commerçant de consulter les montants à reverser et l'historique des reversements effectués.

### Bloc 1 - Mouvements à reverser
L'application affiche un tableau synthétique des mouvements à reverser avec :
- prestation
- montant
- statut
- date du mouvement

### Calcul total
Le total à reverser est calculé côté front par somme des montants de mouvements retournés par l'API.

### Bloc 2 - Historique
L'application affiche l'historique des reversements sur les 12 derniers mois avec :
- identifiant du reversement
- montant total
- statut
- nombre de mouvements
- date de création
- date d'exécution
- référence de paiement si disponible

### Limitation actuelle
Le bloc de détail prestation dans la vue reversements a été retiré de cette version.

## 3.7 Contacter Localeo

### État de la fonctionnalité
Le parcours est implémenté : choix d'un motif fourni par l'API, saisie d'un message et envoi au support avec contexte commerçant authentifié. La confirmation n'est affichée qu'après succès serveur.

## 3.8 Notifications du téléphone / WebPush et alertes d’achat

### Concept Localeo
Le WebPush permet de recevoir les alertes du commerce sur un appareil, même si
Localeo Pro n’est pas ouvert au premier plan. Il couvre notamment les demandes
et relances de participation aux animations ainsi que les achats de coffrets,
selon les droits et préférences du compte. Ce canal repose sur l’autorisation
du navigateur et sur un abonnement propre à chaque appareil.

### Accès et activation sur l’appareil
La page **Réglages** (`/reglages`) est accessible dans le menu principal, dans
**Plus** sur mobile et dans le menu du compte. La section Notifications du
profil conserve un lien vers cette page. L’accès concerne les comptes
principaux autorisés à gérer leur compte, y compris ceux disposant uniquement
du produit Animation et les accès en préparation ; les salariés n’y accèdent pas.

L’accueil propose d’activer les notifications lorsqu’elles ne sont pas actives
sur l’appareil courant. Cette invitation ouvre les réglages : elle ne demande
aucune autorisation et ne crée aucun abonnement automatiquement. Lorsque les
notifications sont bloquées, indisponibles ou que leur état est inconnu,
l’accueil propose plutôt d’ouvrir les réglages pour consulter l’aide.

Le bouton **Activer les notifications** demande explicitement l’autorisation au
navigateur puis enregistre l’abonnement auprès du serveur authentifié. L’état
« Activées sur cet appareil » exige une autorisation accordée, un abonnement
navigateur et l’abonnement serveur correspondant actif. Une erreur ne produit
pas de confirmation et ne déclenche aucun renvoi automatique de commande ;
**Actualiser l’état** permet de vérifier le résultat avant de réessayer.

En cas de refus, la page indique de modifier les autorisations du navigateur
ou du téléphone puis de revenir actualiser l’état. Sur iPhone ou iPad non
installé, elle indique d’ajouter Localeo Pro à l’écran d’accueil depuis Safari
et d’ouvrir l’application installée. Un navigateur incompatible affiche une
aide sans bouton d’activation impossible. L’état est aussi revérifié au retour
sur l’application.

**Désactiver sur cet appareil** retire uniquement cet abonnement. Cette action
ne désactive ni les autres appareils ni la préférence d’achat du compte.
Plusieurs appareils peuvent être abonnés séparément. La réception effective
dépend également du navigateur et des réglages du système.

### Alertes d’achat de coffrets
La préférence **Recevoir les alertes d’achat de coffrets** reste distincte de
l’abonnement de l’appareil. Elle est proposée aux comptes disposant du produit
Coffrets, y compris pendant leur préparation. Sa modification est enregistrée
sur le compte et s’applique à ses appareils abonnés ; elle ne demande pas
l’autorisation du téléphone et ne crée aucun abonnement. Son absence ne bloque
pas l’activation des notifications d’animations.

### Sécurité et données envoyées
La notification WebPush ne doit pas contenir de données personnelles client ni d'identifiants métier directs comme `achat_id` ou `coffret_id`.
Le payload transporte uniquement un message lisible et un deeplink opaque.

Au clic sur la notification :
- l'application commerçant est ouverte ou ramenée au premier plan
- aucune session n'est créée automatiquement
- le deeplink est résolu uniquement après authentification avec une session commerçant valide

## 3.9 Demandes de participation aux animations

Les demandes de participation sont séparées des animations déjà acceptées. Depuis `Mes animations`, le commerçant accède à une liste dédiée présentant les demandes qui nécessitent une réponse et l'historique de ses décisions.

Le détail d'une demande restitue la version présentée par le backend : organisateur, commune, dates, description, règlement et sa version, mission du commerçant, consignes, contraintes pratiques, contact et date limite de réponse.

L’invitation, la fiche de l’animation et l’étape **Ma mission** présentent la
mission en deux blocs. **L’animation et votre mission** rappelle le rôle du
commerçant sous les informations de l’animation. **Explication détaillée**
regroupe la description, les consignes et les préparatifs, avec une occurrence
par texte identique. Pour le Juste Prix Local, l’explication indique que
l’organisateur approuve le produit avant publication. Pour une chasse, le choix
se fait dans le rappel. Les préparatifs, l’aperçu joueur et l’accord sont dans
l’explication. Dans le parcours dédié, **Explication détaillée** est fermée
par défaut. Pour le Jeu des vitrines, la mission se consulte dans **Mission,
règlement et contact**.
Le volet **Règlement de l’animation** donne accès au texte et à sa version avant
la réponse. Sur les écrans qui affichent la mission et le kit, le volet **Voir
le guide de préparation** donne accès aux consignes propres aux supports.

Le commerçant peut :

- accepter directement avec un engagement explicite visible, sans écran de confirmation supplémentaire ; pour une chasse, confirmer globalement les préparatifs affichés de la mission choisie (accord non précoché) ;
- refuser après une confirmation explicite, avec un motif facultatif limité à 1 000 caractères ;
- retirer une acceptation, directement avant publication ou sous forme de demande traitée par le partenaire après publication.

Une échéance dépassée désactive les décisions et explique que le partenaire doit prolonger la date limite. Les commandes portent une clé d'idempotence. Les liens reçus par notification ouvrent directement la demande, mais la route reste protégée par la session commerçant.

Après acceptation et publication, le détail de l'animation affiche la mission et le règlement courants. Un bloc « Flyer de l’animation » figure dans cette vue ainsi que dans le détail d’une participation acceptée. Lorsque le backend confirme sa disponibilité, le commerçant peut télécharger le PDF ou l’ouvrir pour impression. Pendant le chargement ou en cas de réponse `404`, le bouton de téléchargement reste désactivé et un message explique l’indisponibilité. « Actualiser le flyer » permet de vérifier à nouveau sa disponibilité sans quitter la fiche. Le document reste inaccessible avant publication.

L’évolution [E56-UX-01](../../epic-56-validation-participation-commercants-animation/README.md#e56-ux-01--préparation-commerçant-simplifiée-26-septembre-2026)
donne priorité à la mission et aux deux gestes de préparation : télécharger le
kit, puis déclarer le commerce prêt lorsque le serveur l’autorise. Règlement,
guide complet et flyer séparé se consultent à la demande. L’accord de participation
et la déclaration de préparation restent deux décisions distinctes.

Depuis le 22 novembre 2026, **Préparation des animations** affiche par défaut
**En cours et à venir**, y compris les participations acceptées avant publication,
repérées **À préparer**. **Historique** donne accès aux animations clôturées,
terminées, archivées ou annulées. Le cycle de vie serveur prévaut : dépasser la
date de fin ne clôture pas une animation et ne modifie pas les droits de commande.
Chaque ligne présente séparément avancement de préparation et déclaration
facultative à l’organisateur, avec prochaine tâche et acteur. Liste et détail
partagent la projection courante ; les règles et contrats sont canoniques dans
[E56-EVO-ETATS-PREPARATION](../../epic-56-validation-participation-commercants-animation/README.md#e56-evo-etats-preparation--préparation-et-déclaration-distinctes-22-novembre-2026).
Les demandes courantes acceptées (y compris acceptées avant une annulation de
l’animation) sont filtrées côté serveur avant pagination et
calcul du total, sans requête de détail par animation. Les dates actuelles de
préparation restent distinctes de l’instantané historique de l’invitation.

Le détail rapproche identité, états et prochaine action, puis présente
**Avancement de la préparation**. Quatre étapes guident Vitrines et trois
guident les autres jeux, de **Ma mission** à **Déclaration**.
L’étape consultée se distingue de l’étape
métier à traiter ou en attente ; changer d’étape ne sauvegarde pas et conserve
les brouillons. Produit approuvé, installation contrôlée et déclaration de
préparation restent des faits distincts. La disponibilité du support d’une
chasse ne prouve pas son installation ; consulter une consigne ou télécharger
un kit ne confirme aucun préparatif. **Suivi de préparation non activé** est
indiqué lorsque le suivi facultatif est absent. Le Juste Prix est terminé après
approbation du produit. Pour un passeport, une tombola ou une chasse, l’étape 2
propose une confirmation explicite lorsqu’un préparatif est requis. Dans le
cas contraire, **Non requise** laisse la fiche consultable dans la liste sans
ajouter d’action de préparation à l’accueil. Les alertes d’accueil
distinguent actions du commerçant, attentes organisateur et déclarations
manquantes si le suivi est actif. Vitrines distingue l’approbation du contenu,
l’installation attestée et le contrôle sur place. L’aide, les exemples et
l’accès au règlement sont repliés par défaut. Voir les [critères PL-01 à
PL-04](../../epic-78-jeu-des-vitrines/parcours-regles.md#évolution-du-26-novembre-2026--lisibilité-de-la-préparation-pro).

Le filtre et la pagination sont conservés dans l’URL ; le retour restaure
position et focus. Une actualisation ne reconstruit que les résultats, en
conservant navigation, filtres et saisies. Les erreurs, refus et lectures
incertaines restent explicites, sans confirmer de préparation ni rejouer une
commande. Les chargements et confirmations de toute l’application partagent
une présentation harmonisée à leurs emplacements existants, sans nouvelle
fenêtre bloquante et sans changement des règles de validation.

Depuis E55-UX-12, le kit d’une chasse contient aussi `qr-lieu.pdf`, QR opaque
`LQL1` du lieu à scanner dans Localeo Live. Ce document est distinct de
`flyer-joueurs.pdf`, dont le QR URL ouvre le support explicitement autorisé
(`supportAccessibleParQr: true`) ou l’inscription. Les consignes et le guide
privés ne sont pas rendus publics par cette évolution.

Le backend prépare le QR commerce dans la transaction d’acceptation. Pour les
accords historiques, **Télécharger mon kit** appelle la commande de préparation
avant de lire le ZIP, sans demander une confirmation supplémentaire. Les GET
du kit restent sans écriture. L’interface verrouille le téléchargement pendant
la commande ; un refus ou un résultat incertain reste visible et ne déclenche
aucun renvoi automatique. **Je suis prêt** conserve sa commande indépendante.
Le gestionnaire prépare uniquement les supports des POI ; son bloc disparaît
si le parcours ne comporte aucun lieu public.

## 4. APIs utilisées

## 4.1 Authentification / session
- `POST /protected/identite-acces/commercants/auth/login`
- `POST /protected/identite-acces/commercants/auth/mot-de-passe-oublie`
- `POST /protected/identite-acces/commercants/auth/initialiser-mot-de-passe`
- `POST /protected/identite-acces/commercants/auth/reinitialiser-mot-de-passe`
- `GET /protected/identite-acces/commercants/session/valider`
- `POST /protected/identite-acces/commercants/session/{session_id}/invalider`

## 4.2 Validation de prestation
- `POST /protected/exploitation/validation/ouvrir-transaction`
- `GET /protected/gestion-achats/achats/{achat_id}/coffrets-instances/{coffret_instance_id}`
- `GET /protected/gestion-achats/achats/{achat_id}/coffrets-instances/{coffret_instance_id}/prestations`
- `GET /public/coffrets/{coffret_id}`
- `GET /protected/referencement/commercants/{commercant_id}`
- `POST /protected/exploitation/validation/valider-prestation`
- `POST /protected/exploitation/validation/validations/{validation_prestation_id}/annuler`

## 4.3 Prestations commerçant
- `GET /protected/commercialisation/commercants/{commercant_id}/prestations`
- `GET /protected/commercialisation/commercants/{commercant_id}/prestations/{prestation_id}`
- `PATCH /protected/commercants/me/prestations/{prestation_id}`

## 4.4 Reversements
- `GET /protected/gestion-reversement/commercants/{commercant_id}/reversements/mouvements/a-reverser`
- `GET /protected/gestion-reversement/commercants/{commercant_id}/reversements/mois/{nb_mois}`

## 4.5 Contact Localeo
- `GET /public/contacts/motifs?cible=COMMERCANT`
- `POST /protected/commercants/{commercant_id}/messages`
- `GET /protected/commercants/{commercant_id}/messages`
- `GET /protected/commercants/{commercant_id}/messages/{thread_id}`
- `POST /protected/commercants/{commercant_id}/messages/{thread_id}/reponses`

## 4.6 Notifications WebPush
- `GET /protected/commercants/me/notifications/preferences`
- `PATCH /protected/commercants/me/notifications/preferences`
- `GET /protected/commercants/me/webpush/abonnements`
- `POST /protected/commercants/me/webpush/abonnements`
- `DELETE /protected/commercants/me/webpush/abonnements/{abonnement_id}`
- `POST /protected/commercants/me/webpush/deeplinks/resoudre`

## 4.7 Participation aux animations

- `GET /protected/animation-locale/commercants/me/demandes-participation`
- `GET /protected/animation-locale/commercants/me/demandes-participation/{id}`
- `GET /protected/animation-locale/commercants/me/preparations`
- `GET /protected/animation-locale/commercants/me/preparations/{demandeId}`
- `POST /protected/animation-locale/commercants/me/demandes-participation/{id}/accepter`
- `POST /protected/animation-locale/commercants/me/demandes-participation/{id}/refuser`
- `POST /protected/animation-locale/commercants/me/demandes-participation/{id}/retirer`
- `GET /protected/animation-locale/commercants/me/animations/{id}/flyer`
- `GET /protected/animation-locale/commercants/me/animations/{id}/flyer/download`
- `GET /protected/animation-locale/commercants/me/notifications`
- `POST /protected/animation-locale/commercants/me/notifications/{id}/lire`
- `POST /protected/animation-locale/commercants/me/notifications/lire-tout`
- `DELETE /protected/animation-locale/commercants/me/notifications/{id}`

L'accueil expose en permanence un accès aux invitations Animation et met en avant les demandes en attente dans la zone « À traiter ». L'espace Animation possède une navigation commune entre invitations, animations acceptées et notifications. Une date limite fournie sans heure reste valide jusqu'à la fin de la journée locale concernée. Les notifications Animation peuvent être supprimées individuellement afin de maîtriser leur accumulation.

L’état de lecture vient du champ serveur `lue_at` : une date renseignée signifie
« Lue », `null` signifie « À lire ». Cet état est relu après actualisation et
reste applicable aux filtres et compteurs, pour une lecture individuelle comme
pour « Tout marquer comme lu ». Le booléen historique `lue` reste accepté par le
client uniquement si `lue_at` est absent de la réponse.

La liste `/animations/invitations` affiche la commune, l'organisateur, les dates de l'animation, la date de réception (« Reçue le », issue de `premier_envoi_at`) et la date limite de réponse, y compris dans l'historique. Une relance ne remplace pas la date de réception initiale. La réponse paginée fournit un résumé `animation` (`id`, `nom`, `commune`, `date_debut`, `date_fin`) et `organisateur`, sans charger le détail de chaque invitation. Le nom, les dates et l'organisateur proviennent du contenu présenté lors de l'envoi ; les communes sont chargées en lot côté serveur. Le contenu complet reste réservé au détail autorisé.

Les lectures dédiées de préparation sont réservées au compte principal et
composent les faits des domaines existants, sans élargir les commandes autorisées.
La liste reçoit `vue=actives|historique`, `page` et `page_size` (50 par défaut,
100 au maximum), puis renvoie les demandes courantes acceptées, ou acceptées
avant une annulation de l’animation, et leur résumé
de préparation sans contenu privé. Liste et détail partagent cette projection ;
les propositions, installations et supports nécessaires sont chargés en lot.
Le détail garde les contrôles d’accès et de confidentialité propres à chaque
contenu. Les anciens points d’entrée d’invitation et de commande sont conservés.

## 5. Architecture technique front

## 5.1 Stack
- React
- Vite
- PWA via manifeste web
- Service worker pour la réception WebPush
- CSS natif sans framework UI

## 5.2 Organisation actuelle

Le front est actuellement concentré principalement dans :
- `src/App.jsx`
- `src/styles.css`

### Workspaces d'action implémentés
- `ValidationActionWorkspace`
- `PrestationsActionWorkspace`
- `ReversementsActionWorkspace`
- pages Animation modulaires : liste et détail des animations acceptées, notifications, liste et détail des demandes de participation

## 5.3 Gestion des états

### État global
`App.jsx` gère notamment :
- la session commerçant authentifiée
- la vue courante
- l'action sélectionnée
- le contrôle périodique d'heure locale affichée
- les préférences et abonnements WebPush du commerçant

### États locaux par workspace
Chaque écran métier gère ses propres états :
- chargement
- erreur
- sélection
- formulaire
- confirmation

## 5.4 Persistance

La session commerçant est persistée dans :
- `window.sessionStorage`

Clé utilisée :
- `localeo-merchant-session` : Bearer, expiration et identité de session
- `localeo-validation-recovery` : identifiants de transaction/coffret, propriétaire de session et expiration, sans QR ni Bearer ; relecture serveur obligatoire à la reprise

## 5.5 Sécurité d'accès

Les appels sécurisés utilisent :
- `Authorization: Bearer <session_token>`

Le front ne se repose pas uniquement sur la date d'expiration locale.
Il appelle également l'API de validation de session avant les parcours sensibles.

## 5.6 Proxy API en développement

Le projet utilise un proxy Vite en développement pour appeler les APIs locales sans problème de CORS.

Principe :
- le front appelle `/api/...`
- Vite proxifie vers la cible backend locale configurée

## 6. Règles de gestion visibles

## 6.1 Session
- une session non valide bloque l'accès au menu et aux actions
- une session expirée renvoie vers l'écran d'identification

## 6.2 Prestations
- seules `ACTIVE`, `BROUILLON`, `REFERENCE` sont modifiables
- seul le nom et la description sont modifiables
- le montant reversé est informatif

## 6.3 Validation pack
- un commerçant ne peut valider que ses propres prestations
- un pack avec toutes ses prestations validées est présenté comme terminé
- une validation récente peut être annulée depuis l'interface si le délai configuré n'est pas dépassé
- l'annulation directe reste soumise aux contrôles backend

## 6.4 Reversements
- la somme totale à reverser est calculée à partir des mouvements à reverser
- l'historique affiché porte sur 12 mois

## 6.5 WebPush
- l'activation est volontaire et se fait par compte commerçant puis par appareil
- un navigateur qui ne supporte pas WebPush ou qui refuse les notifications ne peut pas recevoir d'alerte
- les notifications ne contiennent pas de données personnelles ni d'identifiants métier directs
- la navigation depuis une notification nécessite une session commerçant valide

## 7. Limites connues de cette version

- Le code front reste largement centralisé dans `src/App.jsx`
- La vue reversements n'affiche plus de bloc de détail prestation dans sa version actuelle
- Certaines pages secondaires utilisent encore un point d'entrée générique

## 8. Références du projet

- Contrat API attendu dans le dépôt commerçant : `api/localeo-openapi.json`. Son absence au 18 septembre 2026 et les consommateurs affectés sont décrits dans [la source des contrats](contrats-api.md#source-des-contrats--pro-012).
- [Contrats API consommés](contrats-api.md).
- [EPIC édition des prestations](../../../roadmap/terminees/epic-animation-edition-prestations.md).
- [Parcours canonique de validation des prestations](../validation-prestations/README.md).
- [Ancien parcours de validation à deux scans](../../archives/validation-prestation-deux-scans.md), conservé comme archive et non comme contrat d'implémentation.


## 9. Règles de remédiation préproduction

- Un HTTP 409 ou un statut ANOMALIE ne confirme jamais une validation. VALIDEE est obligatoire.
- Les commandes ont un délai de 15 secondes sans retry automatique. Une confirmation POST reste distincte de la lecture suivante ; une lecture échouée bloque les actions coffret jusqu'à réconciliation.
- Une transaction coffret consommée impose un nouveau scan pour une autre prestation. Un rechargement ne rejoue aucune commande.
- Les QR sont envoyés en JSON aux endpoints de scan, jamais dans leurs URLs techniques. Les jetons de mot de passe quittent l'URL par remplacement d'historique et restent seulement en mémoire.
- Les listes Animation parcourent toutes les pages annoncées ; une réponse partielle ou répétée n'est pas présentée comme complète.
- Une action interdite par le serveur ne peut pas être réactivée localement. Un timestamp à minuit demeure un instant ; seul YYYY-MM-DD est une date civile.
- Les décisions d'invitation conservent une clé par commande incertaine et bloquent les doubles clics. Un conflit impose relecture et nouveau choix.
- Finance suit le contrat de l'Epic 50 ; ses quatre options sont désactivées dans la configuration de production jusqu'à recette et décision produit.
- La CI utilise Node 22.19 ou ultérieur, npm ci, tests, build, scénarios Playwright/axe et Lighthouse local sans publication des rapports.

Voir le [registre de remédiation](../../../comptes-rendus/audits/commercant/remediation-preproduction-2026-09-06.md), le [guide de formation](../../../produit/formation/commercant/guide-commercant.md) et le [guide de mise en production](../../../exploitation/deploiement/commercant/mise-en-production.md).

[Retour à l’index des spécifications](../../INDEX.md)

## Guide quotidien consultable depuis l’application (29 septembre 2026)

Dans **Aide et contact**, un encart **Guide commerçant** précède les demandes au support. **Consulter le guide commerçant** ouvre le PDF dans un nouvel onglet, explicitement annoncé au lecteur. L’accès est également disponible sur mobile via **Plus > Aide et contact**. Un échec de chargement des motifs ou des messages ne masque pas ce lien.

Le livrable est public, illustré uniquement avec des données d’exemple et sans identifiants d’accès. Il est embarqué à `/guides/guide-quotidien-localeo-commercant.pdf` dans l’artefact frontend. Il ne requiert aucun appel à une API métier, aucun jeton dans son URL, aucune migration ni configuration supplémentaire. Le navigateur permet sa consultation, son téléchargement et son impression. L’accès réseau au PDF ne crée aucune garantie de consultation hors ligne dans la PWA.

La [source éditable](../../../produit/formation/commercant/guide-quotidien-commercant.md) et le [PDF canonique](../../../produit/formation/commercant/guide-quotidien-localeo-commercant.pdf) restent dans le dépôt Projet. La copie embarquée est synchronisée et comparée à cette source selon la [procédure de livraison](../../../exploitation/deploiement/commercant/mise-en-production.md). Les libellés d’installation/mise à jour, la reprise de validation et les options conditionnelles de facturation y reflètent les fonctionnalités présentes.

L’édition du **21 novembre 2026** actualise les captures et les parcours
récents : accueil et tâches, scanner commun animations/lots/coffrets,
préparation des animations, remise des lots, notifications et accès d’équipe.
L’accès au PDF reste indépendant de la disponibilité de la messagerie
d’assistance. La [maintenance des deux guides utilisateur](../../../organisation/maintenance-guides-utilisateurs.md)
fait partie des évolutions et correctifs affectant les parcours décrits.

## Produit proposé pour le Juste Prix Local

Après acceptation de sa participation, le commerçant principal renseigne « Votre produit et son juste prix » : nom, description, unité/format, prix TTC en euros et visuel fourni facultatif sans prix visible. Enregistrer conserve le brouillon ; « Proposer à l’organisateur » soumet la version enregistrée. Une correction est motivée, une modification annule l’approbation ; après publication, produit et prix sont figés. Les salariés n’ont pas accès à cette préparation. Le jeu réutilise leur validation de passage selon les droits existants lorsqu’elle est requise.

Le modèle reste inactif avant qualification de livraison. [Parcours et preuves E77](../../epic-77-juste-prix-local/README.md).

## Préparation du jeu des vitrines — E78

Depuis le 17 novembre 2026, **Préparation des animations** possède son entrée
dans le menu Pro et la rubrique **Préparation** dans l’espace Animation. Depuis
le 22 novembre, la liste paginée filtre côté serveur les participations courantes
acceptées entre **En cours et à venir** et **Historique**, et présente état,
prochaine tâche et acteur. Elle donne accès au parcours propre à chaque
animation, à son kit et aux invitations. Les anciens liens restent valides.
Le jeu des vitrines guide en quatre étapes : prévoir
l’intrus et l’installation, préparer la question, relire/enregistrer/proposer,
puis installer et faire contrôler. La revue distingue le futur contenu public
de la solution et des consignes privées. L’approbation du contenu, l’attestation
d’installation et le contrôle de cette révision restent distincts : seul le fait
serveur `materiel.pret` confirme une vitrine prête. Les autres animations suivent
trois étapes, en conservant leurs kits, missions et produit Juste Prix. Le guidage
ne transforme ni une consultation ni un téléchargement en préparation confirmée.
Voir [PU-01 à PU-08](../../epic-78-jeu-des-vitrines/parcours-regles.md#évolution-du-17-novembre-2026--préparation-guidée).

Après acceptation de la participation, le compte principal retrouve la préparation
dans l’invitation et la fiche de l’animation. Il renseigne consigne, emplacement,
intrus et installation, puis deux à six choix distincts dont une bonne réponse
privée. Enregistrer conserve un brouillon incomplet ; proposer soumet la version
enregistrée. Les salariés ne disposent pas de ces actions de contenu.

Une fois le contenu approuvé, attester l’installation réelle de cette version.
L’organisateur effectue ensuite son propre contrôle sur place. Le kit distingue
guide privé et support public : le QR public cible la vitrine, sans solution ni
accès personnel. Après publication la préparation est figée ; signaler une anomalie
à l’organisateur. Un reçu de commande ancien est suivi d’une lecture courante avant
de réactiver les actions. [Parcours et preuves E78](../../epic-78-jeu-des-vitrines/README.md).

## Navigation et lisibilité des animations — 21 novembre 2026

Les pages de liste de l’espace Animation regroupent leurs destinations
**Invitations**, **Préparation**, **Mes animations** et **Notifications** dans
l’en-tête. Sur mobile, elles sont accessibles par **Rubriques**, replié par
défaut. Les catégories **En cours**, **À venir** et **Terminées** restent sur une
ligne distincte ; un raccourci compact signale les invitations en attente sans
repousser les animations sous un grand bandeau.

La fiche d’une animation rapproche le scanner et l’accès à la préparation et
présente la mission avant le kit sur mobile. Dans une préparation individuelle,
le retour aux préparations et les étapes du parcours remplacent la navigation
générale répétée. Les URL, filtres de catégorie, droits et commandes métier
restent inchangés. Voir la [recette ergonomique](../../../comptes-rendus/audits/ergonomie-gestion-pro-animation-2026-11-01.md#lisibilité-des-pages-animation-dans-pro--21-novembre-2026).
