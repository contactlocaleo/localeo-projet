# Specification frontend PWA - Localeo Live

Correction du **11 novembre 2026 — messages organisateur et catégorie Animations** :
le réglage Animations couvre les nouvelles et les messages des organisateurs
des participations personnellement liées. Le détail d’une animation ne demande
plus d’accord particulier. L’entrée **Messages de l’organisation** ouvre la liste
des messages filtrée sur l’animation, avec retour à la participation ; elle ne
propose pas d’activation des notifications. Le choix commun se fait dans
Réglages et n’active pas les alertes navigateur : un abonnement
sur cet appareil est nécessaire en plus pour recevoir un Web Push.
La liaison d’une participation conserve la preuve personnelle et le secret
d’installation ; le retrait du bloc d’accord ne doit pas supprimer cette liaison.
Les catégories refusées restent refusées, la consultation ne modifie aucun
réglage ni ne demande la permission du navigateur. Les messages historiques
restent lisibles sans réactiver une catégorie. Si la liaison personnelle reçoit
un refus d'installation 401 confirmé, une seule rotation automatique est
permise pour la consultation en cours. Cette nouvelle identité conserve ses
catégories désactivées jusqu'au choix dans Réglages, puisque les anciennes
préférences ne sont plus lisibles ; la création initiale conserve ses défauts
existants. Voir les [critères MA-01 à MA-06](../epic-73-animation-et-ou-coffrets/modules-souscriptions-import-communication.md#7-messages-organisateur-live-et-web-push).

Correctif du **11 novembre 2026 — abonnement Push sur mobile** : le clic
d’activation demande la permission navigateur, puis attend un service worker
actif avant de créer l’abonnement. Le premier enregistrement d’un worker ne
prouve pas son activation. L’attente est bornée à 15 secondes ; en cas d’échec,
une nouvelle tentative réenregistre le worker. Une mise à jour en attente
reste soumise au consentement existant, sans rechargement automatique.
L’état « Notifications actives » attend la confirmation de l’API. Les limites
du transport et la recette mobile sont dans la
[procédure d’exploitation](../../exploitation/batchs/reprendre-notifications-sortantes.md#localeo-live-installé-sur-un-téléphone).

Complément du même jour — annonces de nouvelles animations : l’activation
explicite des notifications doit aussi enregistrer les communes sélectionnées
et les catégories confirmées avec l’API de préférences de l’installation.
Le POST d’abonnement ne modifie pas les préférences d’une installation existante.
Attendre leur lecture avant de permettre l’activation évite de remplacer un
refus de catégorie par les valeurs initiales de l’interface. La permission
navigateur reste demandée à partir du clic. Une simple ouverture des réglages,
un réenregistrement technique d’abonnement ou un suivi local de commune ne
modifie pas implicitement ces préférences. Un échec d’enregistrement reste
visible et ne confirme pas une activation réussie.
Pour un appareil déjà abonné, un écart confirmé entre communes locales et
préférences serveur propose « Appliquer mes communes aux alertes ». Cette action
explicite réutilise la sauvegarde de préférences, conserve les catégories et
n’exige pas de désactiver le Push ; aucune synchronisation à la seule lecture.

Correctif du **21 novembre 2026 — annonces sans Push** : un écart confirmé entre
communes locales et préférences serveur propose aussi
« Appliquer mes communes aux messages », même sans abonnement Push ou lorsque
le navigateur refuse les alertes. Sur un appareil déjà abonné, le libellé reste
« Appliquer mes communes aux alertes ». Cette action explicite réutilise la
sauvegarde de préférences, conserve les catégories refusées et ne demande aucune
permission navigateur ; aucune synchronisation à la seule lecture. Les annonces
des prochaines publications, dont les tombolas publiques, peuvent alors rejoindre
les messages de Live selon la catégorie Animations. Les annonces passées ne sont
pas recréées et les alertes du téléphone gardent leur activation distincte.

Complément du **21 novembre 2026 — réception Push dans une page ouverte** : le
service worker signale la réception aux fenêtres Live de la même origine, sans
transmettre le contenu du message. La page visible actualise discrètement ses
messages et son compteur, en conservant filtres et focus. Recevoir le Push ne
marque aucun message comme lu et ne navigue pas ; seul le clic sur l’alerte
conserve son parcours d’ouverture existant. Une fenêtre fermée ou inaccessible
ne bloque pas la demande d’affichage de l’alerte au navigateur. L’acceptation du
transport ne prouve toujours pas l’affichage effectif par Android ou iOS.
Ce correctif de présentation n’ajoute ni contrat API, ni migration, ni règle de
ciblage ; le générateur de démonstration est sans impact.

Les [principes directeurs UX de Localeo Live](../../produit/design/marketplace/live/principes-ux.md)
guident les évolutions frontend. Pour la navigation et le carnet actuels, lire
[E73-EVO-LIVE-CARNET-BORD et E73-EVO-LIVE-TAMPONS](../epic-73-animation-et-ou-coffrets/localeo-live-entree-unique.md) :
ils remplacent les compositions historiques décrites ci-dessous.

Évolution du 30 octobre 2026 : la surface Animation affiche désormais Accueil,
Mes participations, Mes lots et Mes communes. L'accueil personnel et les rappels
facultatifs sont spécifiés dans
[E73-EVO-LIVE-ACCUEIL-RAPPELS](../epic-73-animation-et-ou-coffrets/localeo-live-entree-unique.md#évolution-du-30-octobre-2026--e73-evo-live-accueil-rappels).
Cette évolution remplace les attentes de navigation ci-dessous pour cette
surface ; elle conserve le carnet Coffrets et ses accès historiques.

Le complément du **3 novembre 2026**, [E73-EVO-LIVE-CONTINUITE](../epic-73-animation-et-ou-coffrets/localeo-live-entree-unique.md#évolution-du-3-novembre-2026--continuité-habitant-e73-evo-live-continuite),
prime également sur la thèse éditoriale historique : Live accompagne l'habitant
dans un jeu local, avec action suivante, progression réelle, résultat personnel
et messages utiles. Les célébrations ne créent pas de score ni de gain.

La typographie Live est harmonisée le **3 novembre 2026** : titres en DM Sans
semi-gras (600), avec une échelle commune en unités relatives : 24–28 px pour
les titres de page, 20–22 px pour les sections et 18–20 px pour les cartes, à
la taille de texte standard du navigateur. Le texte courant et les actions
principales gardent une base de 16 px. Les indications secondaires restent
plus compactes. Les compteurs de progression et de gains conservent leur
emphase visuelle ; les zones tactiles restent d'au moins 44 px. Cette échelle
s'applique aussi aux fiches et parcours de participation, aux lots, aux
communes et aux notifications. Le zoom et l'agrandissement du texte restent
possibles. L'identité du logo et la typographie de la marketplace Coffrets
hors Live ne changent pas.

Repères pour l'habitant :

- **Accueil** : reprendre un défi prioritaire, retrouver un nouveau lot ou un
  résultat confirmé, lire les messages, puis découvrir le programme. La recherche
  et les filtres concernent les animations chargées ; **Afficher la suite** étend
  cet aperçu. **Pour plus tard** mémorise un choix public sur l'appareil sans
  inscription. **Partager** transmet uniquement la fiche publique.
- **Mes participations** : ouvrir un accès existant. **Déjà inscrit ?** explique
  comment reprendre le lien personnel reçu par e-mail, retrouver une animation
  pour demander ce lien, ou restaurer une sauvegarde depuis Réglages. Changer
  d'appareil ne crée pas un nouveau compte ni une nouvelle inscription.
- **Sur place** : utiliser le scan ou une photo du QR ; la lecture se fait sur
  l'appareil. L'itinéraire concerne un lieu déjà accessible dans le parcours.
  Le QR du lieu ne remplace jamais la validation du commerçant. Une validation
  non confirmée conserve son parcours de vérification existant.
- **Mes lots** : coffrets, bons numériques et lots libres gagnés, avec priorité
  aux lots restant à utiliser ou retirer. Le badge Nouveau est propre à cet
  appareil. Les prochains tirages concernent les qualifications confirmées.
- **Notifications** : ouvrir la cloche ne marque pas les messages comme lus.
  Filtrer les non-lus ou une animation, réessayer en cas d'erreur et retrouver
  son accord organisateur depuis le message. Les nouvelles dans Live, les
  notifications du téléphone et l'accord organisateur restent trois choix
  distincts. Refuser le Push n'empêche pas de régler les nouvelles dans Live.

Les coordonnées d'un organisateur ne sont jamais inventées ; à défaut d'un
contact disponible dans les consignes, l'aide renvoie au support de l'animation
ou à l'e-mail d'inscription. Les dates annoncées sont indicatives : annoncer
un rendez-vous ne lance pas automatiquement un tirage.

> Document consolidé depuis les spécifications `localeo-marketplace` et
> `localeo-backend`. La refonte du carnet de septembre remplace la navigation initiale
> à quatre destinations et la confirmation systématique ; les exigences backend
> de suivi, d'actualités Animation, de protection QR et de carnet partagé sont conservées.
> Leur présence dans la spécification ne vaut pas constat d'implémentation ni de recette.

## Historique d'implementation au 19 aout 2026 — origine Marketplace

Un premier frontend navigable est implemente dans `localeo-marketplace` sous `/live/*`. Il couvre le shell PWA, la navigation, les vues principales, l'entree depuis la marketplace, le retour vers `/accueil`, le manifeste, l'icone et le service worker isole. L'ajout d'un coffret depuis sa vue detaillee est implemente avec transfert ephemere, verification backend, confirmation, IndexedDB, detection des doublons et suppression locale. Le feed, les communes, les passeports sauvegardes, les animations, les inscriptions, les participations, l'installation opaque, les preferences et l'inbox sont raccordes aux endpoints presents dans le contrat consommé à cette date (ancien chemin Marketplace retiré ; consulter le [contrat documentaire Live actuel](openapi.json)). L'abonnement WebPush navigateur peut etre active ou revoque depuis les reglages, avec preferences par categorie et ouverture securisee des deep links. Il reste conditionne par `webpush_enabled` et la presence d'une cle VAPID dans la configuration publique.

Ce bilan historique annonçait encore des travaux de raccordement API Live, IndexedDB, installation multi-navigateurs, WebPush, états réseau, protection finale des QR et recette F8. Il ne constitue pas un état de livraison actuel : certains raccordements sont déjà annoncés dans le paragraphe précédent, sans preuve suffisante pour clore l'ensemble de ces travaux. Le statut detaille de chaque lot est maintenu dans [@localeo-marketplace/docs/roadmap/epic-42-localeo-live-grand-public-backlog.md](../../roadmap/terminees/epic-42-localeo-live-grand-public-backlog.md).

## 1. Positionnement

Localeo Live est avant tout le carnet digital du client : il permet de sauvegarder facilement ses coffrets et participations, de les retrouver et de presenter leur QR chez un commercant. La decouverte locale reste secondaire.

### These visuelle

Une application chaleureuse et editoriale, inspiree du carnet de voyage local : photographie en situation, typographie nette, matiere papier discrete et un accent Localeo unique pour les actions et progressions.

### Plan de contenu

1. marketplace : mise en avant plein cadre, benefice, apercu reel et CTA `Installer Localeo Live` ;
2. accueil Live : mon carnet, avec deux rubriques stables « Mes coffrets » et « Mes animations » ;
3. coffrets : QR et prestations restantes, puis detail des prestations ;
4. animations : QR, progression et resultat, avec decouverte accessible separement ;
5. centre de notifications et preferences ;
6. reglages locaux, consentements, aide et installation.

### These d'interaction

- entree courte du fil avec apparition progressive des actualites ;
- progression du passeport animee uniquement lors d'une nouvelle validation ;
- transition partagee entre une animation du fil et sa fiche ;
- toutes les animations respectent `prefers-reduced-motion`.

## 2. Installation depuis la marketplace

La marketplace constitue le point d'acquisition principal :

- hero mobile et desktop dedie avec marque `Localeo Live`, promesse courte et visuel de l'application ;
- CTA d'installation prioritaire lorsque `beforeinstallprompt` est disponible ;
- instructions adaptees a iOS lorsque l'installation automatique n'est pas disponible ;
- CTA `Ouvrir` si l'application est deja installee ou lancee en mode standalone ;
- QR d'installation sur desktop et deep link sur mobile ;
- aucune interruption agressive avant une premiere interaction utile ;
- mesure des impressions, clics, installations acceptees/refusees et ouvertures, sans identifiant publicitaire.

Le manifeste definit nom, nom court, couleurs, icones maskable, screenshots, raccourcis `Mes coffrets` et `Animations`, ainsi qu'un `id` stable. Le service worker ne met jamais en cache durablement un QR ou un token sensible.

## 3. Navigation

Navigation principale mobile a deux destinations :

- `Mon carnet` : deux rubriques distinctes, `Mes coffrets` et `Mes animations` ;
- `Decouvrir` : animations locales et actualites par commune.

Les reglages et le centre de notifications sont accessibles depuis l'en-tete. Les liens personnels ouvrent la ressource concernee. L'ajout se fait apres une action explicite du client, sans demander une seconde confirmation lorsque cette action vient deja d'etre effectuee.

La categorie canonique des preferences editoriales est `ACTUALITE_EDITORIALE`. Le frontend n'emet jamais `EDITORIAL` et convertit cet ancien libelle lorsqu'il est relu depuis une installation creee par une version anterieure.

## 4. Ecrans et comportements

### En direct

- ordre chronologique avec filtres `Tout`, `Coffrets`, `Commercants`, `Animations`, `News` ;
- commune selectionnee manuellement, explicite et modifiable ; aucune demande de geolocalisation au MVP ;
- chaque publication indique source, date, commune et action utile ;
- les actualites `ACTUALITE_ANIMATION` sont rangees sous le filtre `Animations`, affichent le nom de l'animation et ouvrent sa fiche via un deep link ;
- rafraichissement manuel et incremental, sans flux WebSocket requis au MVP ;
- etats vide, erreur, hors ligne et contenu perime clairement differencies.

### Passeports coffrets

- couverture du coffret dominante, beneficiaire et date d'expiration ;
- parcours graphique en etapes reliant les prestations disponibles et consommees ;
- QR accessible par une action volontaire et masque dans les apercus systeme ;
- prochaine action mise en avant : choisir, reserver, presenter le QR ou demander de l'aide ;
- vues `En cours`, `Termines`, `Expires` ;
- accessibilite : la progression reste comprehensible sans couleur ni animation.

#### Ajouter un coffret depuis sa vue detaillee

- la vue detaillee securisee existante affiche `Ajouter a mes coffrets Localeo Live` ; si l'identifiant est deja present dans IndexedDB, le libelle devient `Ouvrir dans Localeo Live` ;
- le clic depose temporairement `coffret_instance_id` et `consultation_token` dans `sessionStorage`, puis ouvre `/live/coffrets/ajouter` sur la meme origine ;
- Localeo Live lit et supprime immediatement le transfert temporaire et verifie le token avec la projection passeport backend ; une intention d'ajout explicite transmise depuis la fiche permet l'enregistrement sans seconde confirmation ; un lien externe sans cette intention conserve un apercu et un bouton d'ajout ;
- si `sessionStorage` ne peut pas etre partage, le fallback ouvre `/live/coffrets/ajouter/{coffret_instance_id}#token=...` ; le fragment est lu puis retire avec `history.replaceState` avant tout appel tiers ;
- le CTA direct de l'email doit utiliser `https://{marketplace}/live/coffrets/ajouter/{coffret_instance_id}#token={consultation_token}` ; un lien contenant uniquement l'identifiant de l'instance est incomplet et doit etre refuse ;
- le token n'est transmis ni aux logs, ni aux analytics, ni au service worker et ne figure jamais dans un parametre de requete du nouveau parcours ;
- l'action explicite `Ajouter a mes coffrets`, effectuée sur la fiche ou dans l'aperçu du lien externe, enregistre la ressource dans la bibliotheque IndexedDB après vérification ;
- depuis E42-UX-01 (26 septembre 2026), les options du coffret ne proposent plus l'action `Me prévenir des prochaines étapes` ni ses messages d'activation ; l'ajout local ne déclenche pas de suivi distant de remplacement ;
- l'email de confirmation conserve son lien de consultation ; lorsqu'un CTA direct `Ajouter a Localeo Live` est présent, il utilise le meme contrat d'entree. Son caractère systématique ou facultatif reste une divergence documentaire, détaillée ci-dessous.

### Refonte du carnet — septembre 2026, origine Marketplace

- `/live/` ouvre la dernière rubrique du carnet consultée ; par défaut, « Mes coffrets ».
- Deux rubriques stables : « Mes coffrets » (`/live/passeports`) et « Mes animations » (`/live/animations`). Le terme passeport reste interne aux anciennes URL compatibles.
- Le catalogue des animations se trouve sur `/live/decouvrir` et les actualités sur `/live/actualites` ; les deux destinations principales et les accès d'en-tête sont définis en section 3.
- Les cartes personnelles présentent un état principal et un accès volontaire au QR. Le détail et le retrait restent accessibles sans encombrer l’action principale ; les notifications générales se gèrent dans Réglages.
- « Actualiser mon coffret » recharge les données depuis la liste ou le détail, sans recharger la page. Le bouton indique le chargement puis la réussite ; en cas d’erreur, les dernières informations restent visibles et l’action peut être relancée. La dernière réponse actualisée est conservée dans le carnet local si le stockage est disponible.
- Aucune bienvenue modale ne précède l’ajout. La confirmation d’enregistrement propose facultativement l’installation sur l’écran d’accueil.
- L'intention explicite « Ajouter à mon carnet » est transmise dans l'état de navigation ; le parcours de confirmation est celui défini ci-dessus. Cette évolution Marketplace remplace la confirmation systématique de la version initiale.
- Le formulaire public « M’inscrire et enregistrer » conduit à la vérification puis à l’enregistrement de la participation. Un échec du stockage local propose de reprendre cet enregistrement sans refaire l’inscription.
- Le suivi distant d’une participation est indépendant de la réussite de son stockage local. Une animation simplement suivie est remplacée par sa participation au moment de l’enregistrement ; les participations distinctes d’une famille sont conservées.
- Les règles et le règlement restent consultables avant l’inscription. Dans la vue personnelle, les validations précèdent les informations secondaires regroupées sous « À propos de l’animation ».
- Le stockage reste local au navigateur ; aucun compte ni synchronisation entre appareils n’est ajouté par cette refonte.

### Animations

- liste des animations ouvertes/en cours autour de la commune choisie ;
- fiche avec periode, regles, commercants, lots, accessibilite et statut d'inscription ;
- inscription courte, consentements separes et confirmation explicite ;
- apres confirmation, rattachement idempotent de la participation a l'installation Live avec le token recu, puis rafraichissement du catalogue personnalise ;
- le catalogue et la fiche affichent l'etat retourne par l'API d'installation : `est_inscrit` represente l'inscription verifiee, tandis que `dans_carnet` represente seulement sa presence sur cet appareil ;
- espace `Mes participations` avec QR, etapes, progression, qualification et gains ;
- partage par Web Share API avec repli copie de lien ;
- les actualites rattachees a une animation peuvent aussi apparaitre dans sa fiche ou sa timeline, sans dupliquer leur contenu dans le frontend ;
- la confirmation d’inscription présente **Ajouter à mon carnet Live** avant les détails. Son lien, avec l’accès personnel dans le fragment, enregistre et ouvre la participation dans Live. [Parcours depuis l’e-mail](../epic-73-animation-et-ou-coffrets/localeo-live-entree-unique.md#e73-evo-live-ajout-depuis-email).

### Protection locale des QR personnels

L'affichage d'un QR de passeport/coffret ou de participation Animation est protege localement sur chaque appareil, sans compte client ni nouvelle session d'authentification cote serveur :

- l'action explicite `Afficher le QR code` declenche WebAuthn avec un authentificateur de plateforme et `userVerification=required` ;
- le systeme d'exploitation choisit le moyen de verification configure : empreinte, reconnaissance faciale, code de deverrouillage, Windows Hello ou equivalent ; Localeo n'accede jamais aux donnees biometriques ;
- au premier usage sur un appareil, la PWA explique la protection puis enregistre un credential local dedie ; chaque appareil realise son propre enrolement ;
- la verification doit etre declenchee par une action utilisateur et l'application doit etre servie en HTTPS, avec `localhost` accepte pour le developpement ;
- le QR n'est charge depuis son endpoint qu'apres une verification reussie ; aucun prechargement, cache du service worker ou stockage IndexedDB n'est autorise ;
- la reponse QR conserve une politique `Cache-Control: no-store` et son contenu n'est pas transmis aux analytics ou aux journaux frontend ;
- le QR est retire du DOM et de la memoire applicative lorsque la PWA passe en arriere-plan, lorsque l'utilisateur quitte l'ecran ou a l'expiration de la duree d'affichage ;
- toute nouvelle demande d'affichage impose une nouvelle verification, sans periode de grace partagee entre plusieurs QR ;
- si WebAuthn ou l'authentificateur de plateforme n'est pas disponible ou si aucun verrouillage securise n'est configure, le QR reste masque et un ecran d'aide indique comment activer une protection compatible ;
- aucun repli autorisant un affichage non protege n'est propose.

Cette protection vise l'utilisation normale de la PWA sur un appareil temporairement accessible a un tiers. Elle ne remplace pas les controles d'autorisation existants des endpoints QR et ne permet pas d'empecher une capture d'ecran apres affichage.

### Notifications

- inbox persistante meme si le WebPush est refuse ;
- consentement WebPush demande apres une action explicite et contextualisee ;
- preferences par categorie et commune ;
- suivi transactionnel d'un coffret ou d'une participation active explicitement apres validation de son token ;
- deep link vers la ressource concernee ;
- option silencieuse pour les actualites editoriales, notifications transactionnelles non desactivables uniquement si leur base legale le permet ;
- les actualites d'animation respectent la categorie configurable `ANIMATION`; une preference desactivee interdit la creation de notification et l'envoi WebPush pour ce type de publication.

#### Annonce d'une nouvelle animation — formulation du 14 novembre 2026

La notification de publication utilise une phrase naturelle et incitative :
« Association des commerces de la commune de Saint-Aubin vient de publier une
nouvelle animation “Noël en ville”. Inscrivez-vous pour y participer ! »
Les noms réels de l'organisation, de la commune et de l'animation remplacent
ceux de l'exemple, sans préfixe en liste « Organisateur / Commune / Animation ».
Un nom absent est omis ; une organisation inconnue n'est pas inventée.

Cette présentation est commune au centre de notifications, aux lectures
historiques et aux nouveaux envois WebPush. Elle conserve la destination,
l'état lu et les préférences existantes. Elle ne réécrit pas les messages
archivés et ne renvoie aucune notification déjà remise au téléphone.
Les messages rédigés par l'organisateur et les autres événements conservent
leur texte propre.

Un clic sur l’alerte Web Push ouvre directement la fiche de l’animation dans
Live. Une fiche déjà ouverte reprend le focus. Sinon Live réutilise une
fenêtre ouverte lorsque le navigateur peut la rediriger. Si la recherche de
fenêtre, la redirection ou le retour au premier plan échoue, Live tente une
ouverture directe vers la même fiche. La fiche indique si l’inscription est
ouverte et applique les conditions habituelles. Le clic utilise une
destination autorisée du même site et conserve la lecture des destinations
historiques.

#### Lot libre gagné

Le traitement d’un gain libre confirmé dépose une notification personnelle
par attribution et par installation suivant cette participation avec un
accès valide. Le dépôt dans Live respecte la catégorie **Animations**. Le
transport Web Push exige aussi un abonnement actif et relit la liaison, la
préférence et l’attribution avant l’envoi. L’e-mail et le Web Push ont chacun
leur traitement d’envoi.

Le clic ouvre les consignes du lot dans **Mon carnet** si l’accès personnel
est toujours disponible sur l’installation. La notification et son lien ne
contiennent aucun token, code de retrait ou QR. La confirmation par e-mail
utilise séparément le lien personnel reçu par le gagnant. Si le suivi ou sa
preuve expire, la notification personnelle disparaît des lectures du carnet.

La recette PostgreSQL vérifie le passage du tirage confirmé à l’acceptation
par un fournisseur simulé, la déduplication des intentions et le retrait
d’une preuve avant transport. La lecture privée est aussi contrôlée après
révocation. [Tirage et transport](../../../../localeo-backend/tests/security/test_tirages_libres_postgres.py)
· [Messages personnels](../../../../localeo-backend/tests/security/test_rappels_lots_live_postgres.py)

### Bibliotheque locale et confiance

- ajout d'un coffret avec son token de consultation depuis la vue detaillee ou le raccourci de l'email, et ajout automatique d'une participation apres inscription ;
- sauvegarde locale explicite des liens, suppression unitaire et effacement global ;
- aucun compte, aucune synchronisation multi-appareils et aucune recuperation serveur au MVP ;
- commune choisie manuellement ; aucune geolocalisation au MVP ;
- gestion des consentements et acces aux politiques ;
- support contextualise et version de l'application.

L'evolution post-MVP de persistance, partage entre appareils et recuperation du carnet est decrite separement dans [la specification du carnet partage](carnet-partage-frontend.md). Elle conserve le mode local historique jusqu'a une activation explicite ; les arbitrages associés restent à valider.

## 5. Etats applicatifs

| Etat | Comportement |
| --- | --- |
| Visiteur | Feed, catalogue et animations publiques ; inscription/token ponctuels possibles. |
| Bibliotheque locale | Coffrets et participations sauvegardes sur cet appareil, chacun restant resolu par son token. |
| QR personnel verrouille | Verification locale WebAuthn obligatoire avant chargement et affichage ; retour a l'ecran verrouille apres masquage. |
| Hors ligne | Consultation des derniers contenus non sensibles synchronises ; actions bloquees avec reprise explicite. |
| Token invalide ou expire | Entree locale signalee, contenu masque et suppression proposee. |
| Push refuse | Inbox disponible et aide non intrusive pour modifier le choix systeme. |

## 6. Exigences PWA

- responsive a partir de 320 px et zones tactiles d'au moins 44 px ;
- WCAG 2.2 AA, navigation clavier, lecteurs d'ecran et contraste controle ;
- shell applicatif chargeable hors ligne, mise a jour du service worker explicite ;
- strategie `network-first` pour donnees personnelles, `stale-while-revalidate` pour contenus publics versionnes ;
- bibliotheque locale effacable depuis les reglages ; tokens exclus du cache du service worker et des analytics ;
- Core Web Vitals cibles : LCP <= 2,5 s, INP <= 200 ms, CLS <= 0,1 au 75e percentile ;
- installation testee sur Chrome/Edge Android, Safari iOS et navigateurs desktop supportes ;
- aucune dependance frontend ou stack nouvelle n'est actee dans ce document.
- module autonome sous `/live` dans `localeo-marketplace`, avec bundle, manifeste et service worker dedies ;
- service worker limite au scope `/live/` et cache versionne distinct de la marketplace ;
- sur une première visite, installation automatique du service worker après le premier affichage du shell. L’activation volontaire du Push peut préparer immédiatement le service worker ;
- précache construit à partir des dépendances de l’entrée HTML et des modules Live, jeu inclus. Les vues réservées à la Marketplace restent hors du précache Live. Si le module de jeu manque à l’ouverture d’une participation, l’écran garde une action de retour et propose de recharger ;
- les accès directs à **Découvrir** et **Mon carnet** lancent le téléchargement
  de la vue demandée en parallèle de la coque Live. La coque porte l’en-tête,
  les badges et la navigation. Les modules des fiches, des notifications et
  de la récupération du carnet sont demandés à l’ouverture de leur écran.
  En cas d’échec de chargement, l’écran présente l’actualisation dans la coque.
  Le précache inclut les dépendances statiques des vues différées pour leur
  première ouverture après installation, y compris hors ligne ;
- lors d’une mise à jour, les fichiers de compilation à nom versionné sont
  repris par URL exacte dans le cache de la version précédente s’ils sont
  toujours utilisables. Le téléchargement d’un fichier versionné peut aussi
  utiliser le cache HTTP. Les fichiers à adresse fixe sont relus sur le réseau.
  Le worker demande une priorité basse et prépare jusqu’à six ressources en
  parallèle. La version candidate attend la totalité du précache avant de
  pouvoir être activée. Un échec interrompt les téléchargements de la
  candidate et retire son cache incomplet.
- IndexedDB versionnee pour la bibliotheque, l'installation, son secret et l'acquittement de l'aide iOS ;
- support des deux dernieres versions majeures de Chrome, Edge et Firefox, de Safari iOS 16.4+ pour WebPush, avec fonctionnement sans Push ailleurs ;
- aide iOS affichee uniquement apres action sur `Installer` ;
- passeport lineaire avec etats disponible, consomme, indisponible et expire, prochaine action et alternative textuelle ;
- detection de WebAuthn et de l'authentificateur de plateforme avant l'enrolement ; l'absence de capacite produit un etat explique et maintient les QR masques ;
- aucun QR personnel dans IndexedDB, Cache Storage, les caches HTTP applicatifs ou les apercus persistants ; masquage immediat sur `visibilitychange` lorsque le document n'est plus visible.

## 7. Mesure produit

Evenements minimaux : exposition/clic du CTA marketplace, resultat d'installation, ouverture standalone, opt-in push, consultation/rattachement coffret, consultation/inscription animation, ouverture de notification et erreur de parcours. Les mesures sont agregees, documentees et soumises au consentement applicable.

## 8. Criteres de recette MVP

- installation en trois actions maximum depuis la marketplace sur un navigateur compatible ;
- feed d'activite locale exploitable sans authentification ;
- coffrets sauvegardes par token affiches sous forme de passeports accessibles ;
- ajout d'un coffret possible depuis sa vue detaillee en deux actions maximum, sans token persistant dans l'URL et sans activation implicite du Push ;
- inscription et suivi d'une animation de bout en bout ;
- preferences WebPush modifiables et inbox disponible sans Push ;
- deep links fonctionnels apres installation, sans compte ;
- verification locale par biometrie ou code systeme avant chaque affichage d'un QR de coffret ou de participation, avec QR masque sur refus, echec, annulation ou incompatibilite ;
- QR charge uniquement apres verification, non cache et masque lorsque la PWA devient inactive ;
- aucune donnee d'un autre client accessible par modification d'identifiant ;
- mode hors ligne et mise a jour de version testes.


## 9. Écarts documentaires à confirmer

| Sujet | Origine backend | Origine Marketplace | Traitement de la consolidation |
| --- | --- | --- | --- |
| CTA dans les emails coffrets | Pied Localeo Live commun ; lien profond avec token valide, sinon `LOCALEO_FRONT_LIVE_URL` ; la confirmation propose un CTA direct. | La confirmation « peut proposer » un second CTA direct. | Contrat technique conservé, portée systématique/facultative non arbitrée. Le lien profond n'est jamais fabriqué sans token. |
| Protection QR | `LIVE-ARB-40` indiqué validé : WebAuthn obligatoire, aucune solution de repli non protégée. | Absent du descriptif, « protection finale » encore citée dans le bilan historique. | Exigence validée conservée ; couverture de l'implémentation et de la recette à vérifier, sans abaisser la règle. |
| Avancement MVP | Le socle API et les lots backend initiaux sont annoncés terminés. | Le bilan du 19 août annonce à la fois des raccordements réalisés et à terminer. | Chaque bilan garde sa portée et sa date ; aucune clôture des lots frontend n'est déduite de la fusion. |

La bibliothèque conserve les participations distinctes d'une famille selon la
refonte Marketplace. Les règles détaillées d'inscription et de reprise sont
référencées dans [Inscriptions multiples et récupération](inscriptions-multiples.md).

## 10. E42-UX-01 — retrait du suivi facultatif des coffrets, 26 septembre 2026

À la demande produit, supprimer « Me prévenir des prochaines étapes » dans
les options des coffrets du carnet. Cette évolution remplace l'action de suivi
distincte décrite précédemment lors de l'ajout d'un coffret ; elle ne change pas
la séparation entre ajout local et consentement WebPush de LIVE-ARB-38.

- **E42-UX-01-A** : aucun bouton d'activation, message « Suivi des prochaines
  étapes activé » ou erreur de cette ancienne action n'est présenté, y compris
  pour une entrée historique contenant `followId` ou `followStatus`.
- **E42-UX-01-B** : supprimer le gestionnaire d'activation depuis les coffrets,
  sans créer de suivi automatique à l'ajout, à l'ouverture ou à l'actualisation.
- **E42-UX-01-C** : préserver l'ajout et la consultation des coffrets, leur
  actualisation, le QR et le retrait du carnet. Les notifications générales,
  l'inbox et le suivi des participations Animation restent inchangés. Les
  suivis déjà enregistrés ne sont pas révoqués automatiquement ; la gestion
  existante du retrait du carnet reste applicable.

Impact : interface Marketplace/Live et documentation centrale seulement.
Le contrat des suivis reste consommé par les participations Animation ; aucun
endpoint, droit ou règle backend n'est supprimé. Aucune migration ni modification
des données, du générateur de démonstration ou de sa configuration n'est requise.
La livraison porte uniquement sur le bundle Marketplace. Les preuves ciblées
et leur résultat figurent dans le backlog de l'epic, dont la clôture historique
est conservée.

## 11. Correctif du 26 septembre 2026 — détail et installation Live invalide

Signalement test : `GET /public/localeo-live/installations/{installation_id}/animations/{animation_id}`
refusé en 401 `SessionInvalide`, corrélation
`LOC-ac5e1260-8d0c-4d1c-858a-6528835b495e`. L'authentification de l'installation
précède la lecture de l'animation. Le backend refuse une installation absente,
inactive, sans secret ou dont le secret ne correspond plus ; cette trace ne
permet pas de départager ces causes. La publication d'une animation ne renouvelle
pas l'identité de l'appareil.

Le détail Live utilisait directement l'installation locale, sans la reprise
déjà disponible dans `withLiveInstallation`. Il utilise désormais ce helper :
après le seul refus explicite 401 « Installation Localeo Live invalide », relire
l'identité sous le verrou partagé, renouveler l'installation refusée si nécessaire,
puis refaire une seule lecture avec le nouveau secret. Un second refus est
affiché avec « Réessayer » ; un autre 401, une indisponibilité ou une erreur
réseau ne déclenche pas de remplacement automatique. Aucun suivi, inscription
ou accès participant n'est recréé par cette consultation.

L'authentification de la projection personnalisée reste obligatoire. Le carnet
local et ses accès sont conservés ; renouveler une installation ne restaure
pas implicitement ses anciens rattachements serveur et ne confirme pas une
inscription. Les liens personnels du carnet restent distincts de cette identité.

Preuves sur Marketplace `298373f` avec correctif local :

- Le scénario navigateur reproduit avant correction l'écran « Animation
  indisponible / Installation Localeo Live invalide » au lieu du détail.
- `tests/visual/live-detail-installation.spec.cjs` : **10 scénarios réussis**
  à 390/1280 px, identité valide, renouvellement, second refus, 401 sans rapport,
  503, secret envoyé, nombre de créations et conservation d'un accès du carnet.
- `tests/security/live-installation.test.cjs` et `library-backup.test.cjs` :
  **10 tests réussis**, dont concurrence entre onglets, reprise du stockage et
  absence de boucle de renouvellement.
- Build isolé Vite et lint de `src` et du nouveau test réussis. Le lint global
  `eslint .` est bloqué par `EPERM` sur le dossier de sortie local
  `output/demo-generation/pytest-bum-registry` ; aucun contrôle n'est désactivé.
- Le port habituel 8173 était occupé : recette sur serveur temporaire isolé
  8174, sans configuration opérateur ni API distante. Captures relues.

Périmètre : Marketplace/Live et documentation centrale. Aucun changement de
contrat ou de backend, migration, données de démonstration ou adaptation des
applications Animation et Commerçant. Les protections serveur restent
inchangées. Livrer le bundle Marketplace ; la version réellement déployée et
la cause exacte d'invalidation de cet appareil ne sont pas connues. Aucun
commit, push, déploiement ou effacement du carnet effectué pour ce correctif.
## Invitation à préparer Localeo Live — 23 novembre 2026

**E42-EVO-LIVE-INVITATION.** L’installation et les alertes étaient accessibles
depuis le menu et les réglages. Live propose désormais les actions utiles
directement à l’entrée dans les écrans principaux.

| Critère | Comportement attendu |
| --- | --- |
| E42-INV-01 | Mon carnet et Découvrir peuvent présenter une invitation, y compris après la redirection de l’accueil. Les liens directs d’ajout et de participation, les fiches et les confirmations restent accessibles sans cette invitation. Si l’habitant commence à utiliser l’écran avant la fin de la vérification, la réponse tardive ne lui prend pas le focus. |
| E42-INV-02 | Le bloc d’installation est présent si le mode application ou la confirmation d’installation du navigateur n’est pas détecté. Le bouton utilise l’invite native ou l’aide existante. Sur iPhone et iPad, l’aide explique l’ajout depuis Safari et l’ouverture par l’icône. |
| E42-INV-03 | Le bloc notifications distingue l’autorisation du navigateur de la présence d’un abonnement Web Push. Il oriente vers « Alertes sur mon téléphone » quand les notifications sont inactives ou que l’abonnement utilise une ancienne clé VAPID connue, et explique le déblocage si elles sont refusées. Sur iPhone et iPad hors mode application, il indique de passer d’abord par l’écran d’accueil si le service est configuré. Un état inconnu, un service désactivé ou un navigateur incompatible ne déclenche aucune demande d’activation. La vérification est en lecture seule. L’activation reste un clic explicite dans Réglages. |
| E42-INV-04 | « Plus tard », la fermeture et Échap reportent l’invitation de sept jours dans ce navigateur. Sans stockage local, la fermeture est mémorisée pour la page en cours. L’aide et l’invitation se succèdent dans une seule fenêtre à la fois, avec navigation au clavier et restitution du focus. |

La décision d’affichage appartient au frontend Marketplace/Live. Elle réutilise
la configuration publique et les réglages Web Push existants. Le report contient
uniquement une date locale au navigateur. Les guides Commerçant et Animation
décrivent les parcours professionnels et l’envoi de messages, qui gardent les
mêmes gestes et conditions. Les contrats API, l’exploitation, les migrations et
le générateur de démonstration sont hors périmètre de cette évolution d’interface.

Les critères E42-INV-01 à E42-INV-04 sont couverts par
`tests/visual/live-setup-prompt.spec.cjs` dans Marketplace, avec les suites
d’installation et de notifications existantes en régression. La recette native
reste à confirmer sur iPhone ou iPad et sur un navigateur compatible avec
l’installation directe. Appliquer LIVE-UX-05, LIVE-UX-07 et LIVE-UX-08 pour les
actions, la lisibilité mobile et la continuité du parcours.
