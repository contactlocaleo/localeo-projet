# E73 — Localeo Live, entrée unique des animations

## Évolution du 9 décembre 2026 — le programme du jour et l’activité de la commune

### E73-EVO-LIVE-DIMENSION-LIVE

Le book **Localeo Live – Retour 1 – Maquettes Dimension Live** précise le rendu
mobile du programme, du carnet, des lots et des fiches de découverte. Les repères
du jour s’appuient sur les horaires et les événements publiés. Le relevé agrégé
utilise les journées complètes de Paris qui précèdent aujourd’hui.

| Critère | Comportement observable |
| --- | --- |
| **DL-01** | Avec une commune et le programme sans filtre, **Aujourd’hui à {commune}** ouvre sur la première animation en cours. Si l’inscription en ligne est ouverte, **Participer** mène à sa fiche. Pour une inscription existante, la reprise personnelle garde la priorité. L’heure de fermeture des inscriptions apparaît si elle est renseignée et à venir aujourd’hui. La condition d’achat et l’effort renseigné restent lisibles. Quand aucune animation n’est en cours, **Prochain rendez-vous** amène à la prochaine animation annoncée, suivi des accès aux commerces et aux communes. Les animations en attente de clôture restent identifiables. Les trois onglets utilisent la même police condensée et se réorganisent avec l’agrandissement du texte. |
| **DL-02** | **Nouveautés** présente jusqu’à deux publications publiques datées, dans la commune, aujourd’hui et hier. Une ligne mène au coffret disponible ou à l’animation encore publique. Une annonce de résultats peut apparaître quand elle est publiée dans les actualités de l’animation. En cours de lecture, la publication d’un nouvel élément déclenche une proposition d’actualisation qui préserve la sélection et la position. |
| **DL-03** | Sous les onglets, **L’activité à {commune} · 7 jours** ouvre un volet pour une commune à la fois. Il indique les dates du relevé et son actualisation, ainsi que les inscriptions confirmées, les visites d’animation validées et les expériences de coffrets utilisées. Chaque mesure ouvre son catalogue dans le même territoire. Les inscriptions sont rattachées à la commune pilote de l’animation. Les validations sont rattachées à la commune du commerce. Le relevé des fiches couvre sept jours pour le commerce et trente pour le coffret. Seuls les nombres à partir de dix sont publiés. Les actions restent accessibles si une mesure est masquée ou si la lecture échoue. |
| **DL-04** | **Mon carnet** peut mettre en avant une visite de passeport validée aujourd’hui, avec l’heure de la preuve et l’accès à l’étape exacte. Les vignettes du carnet mixte ont un cadre commun. Les états de tirage réutilisent les résultats personnels. Un lot confirmé ouvre le lot exact si la lecture autorisée identifie un seul lot. **Mes lots** hiérarchise l’action disponible, le résultat et l’historique à partir des états et échéances connus. |
| **DL-05** | Les cartes commerces donnent accès à la fiche et à un itinéraire lorsque l’adresse publiée le permet. La fiche donne accès aux animations et offres publiques connues, ainsi qu’au site s’il est renseigné. Un numéro privé ne sert jamais de destination. Les coffrets présentent le prix, la durée, la promesse garantie et un aperçu de deux expériences au plus sur la carte, sous la qualification contractuelle du catalogue. Le détail donne leurs commerces lorsqu’ils sont publics et l’action de découverte ou d’achat autorisée. |

Le Backend applique les droits des lectures existantes et détermine les
publications disponibles. Le front Marketplace rend les écrans habitant de
Localeo Live. Les confirmations, dates, annulations et autorisations restent
sous le contrôle de leurs producteurs actuels. Les
[contrats de lecture](../epic-42-localeo-live/backend-api.md#programme-du-jour-et-activité-locale)
précisent les champs et seuils. [Échéances et preuves horodatées](../../architecture/general/affichage-dates.md#programme-du-jour-et-activité--9-décembre-2026).

[Recette de la dimension Live](verification-livraison.md#e73-evo-live-dimension-live).

## Évolution du 8 décembre 2026 — intégrer le book de conception Live V2

### E73-EVO-LIVE-UX-V2

Le [book validé pour intégration](../../../ateliers/ux-workshops/localeo-live/2026-12-08/Book-UX-Localeo-Live-V2.pdf)
et la [note de revue](../../../ateliers/ux-workshops/localeo-live/2026-12-08/Note-revue-UX-V2-Localeo-Live.docx)
décrivent les parcours habitant. Les planches 01 à 25 sont la cible.
Les repères actifs de Mon carnet, Mes lots et Découvrir restent distincts.
La simplification donne la priorité à l’échéance et à l’action utiles,
préserve la commune, le contexte de la campagne et de la participation,
et fait correspondre chaque confirmation à une lecture ou un reçu confirmé.

Les proportions des planches sont le repère à largeur mobile. Découvrir
présente le titre et la commune sur la même rangée, trois onglets illustrés
puis la première photo en largeur. Dans **Animations**, **Filtrer** donne
accès à la recherche, aux critères et à **Actualiser** sur mobile. Le formulaire
du Passeport ouvre le règlement depuis le texte d’acceptation. Le reçu place
le titre au-dessus du panneau de confirmation et réserve le bouton plein à
**Ouvrir mon passeport**. Le QR de visite s’ouvre sur un écran dédié dans la
coque de Live. Les visuels, les champs et les confirmations suivent les
données de la campagne et de l’accès courant.

Dans **Mon carnet**, la planche 05 structure la carte du passeport actif
avec la photo publiée, l’identité, le ruban de tampons et la limite de
visite, puis **Voir les commerces participants**. Le nom donne accès au
détail de cette même participation. La date de tirage se lit sous l’action
lorsqu’elle est connue. Le pictogramme identifie le passeport lorsque la
photo manque et reprend son cadre en cas d’échec de chargement.
Le lien de récupération suit la liste. Pour un seul passeport
actif visible après une lecture complète, l’actualisation se trouve en
pied de page. Dans les autres cas, elle accompagne le titre. Les filtres,
les coffrets et l’historique s’affichent selon le contenu du carnet.

| Critère | Cible et comportement à préserver | Preuve prévue |
| --- | --- | --- |
| **E73-UXV2-01** · Planches 01 et repères communs | Bandeau compact avec blason, Notifications et Menu. Une seule destination basse active. Découvrir présente le nom de la commune, les trois rubriques, une recherche et un filtre compacts. Mettre la première animation en valeur. La carte et la reprise d’une participation gardent leurs destinations respectives. Restituer sélection, position, focus et filtres. | Rendu à 320 et 390 px, clavier, commune longue, liste filtrée et retour, carte en cours et déjà inscrite. |
| **E73-UXV2-02** · 02 à 04 | Fiche publique avec visuel, échéance de visite, effort et lot. L’ouverture et les règles de la campagne conditionnent les actions. L’inscription garde les champs, les consentements et la reprise actuelle. La confirmation suit l’inscription enregistrée, avec l’accès exact et le prochain geste. | Entrée flyer et liste, avant/après inscription, erreur de champ et réponse incertaine sans seconde inscription. |
| **E73-UXV2-03** · 05 à 10 | Dans le carnet et la fiche, repérer la progression, la limite de validation et l’accès direct aux commerces. Conserver **Mon suivi**, **Mes coffrets**, les filtres et l’historique selon leur contexte. Raccourci **Mes échanges** avec la participation sélectionnée. L’itinéraire concerne le bon commerce. Le QR de visite, le QR de lieu et le PIN suivent les droits et modes existants. Une relecture échouée garde l’état connu. Visite et qualification disposent chacune d’un retour confirmé. | Reprendre le bon carnet, vérifier les confirmations 0/1/2, le mode de validation, le refus, la reprise après coupure et l’absence de double comptage. Rejouer le suivi des six moteurs et la validation commerçante si un composant commun évolue. |
| **E73-UXV2-04** · 11 à 15 | **Mes lots** présente les retraits disponibles avant les tirages, puis l’historique. Une participation à compléter montre le prochain geste et son échéance. Chaque résultat publié suit la participation exacte, y compris sans gain. Le bon, ses droits, le PIN éventuel et les alternatives de remise restent distincts. L’historique change sur confirmation. | Coexistence en cours, qualifiée, gagnante et sans gain. Bon QR lisible, échec de relecture, retrait confirmé et accès direct à un lot retiré ou expiré. |
| **E73-UXV2-05** · 16 et 17 | La fiche commerce relie adresse, itinéraire, animations et coffrets publiés. Le coffret montre les expériences et leurs commerces, puis le prix, la durée de validité et l’action Marketplace lorsque l’achat est autorisé. La destination et le nouvel onglet sont annoncés. Le contenu garanti et le contexte d’une dotation restent distincts. | Retour depuis le commerce, coffret achetable, consultation en dotation et absence d’offre confirmée. |
| **E73-UXV2-06** · 18 à 22 | **Notifications** garde filtres, lecture sur les entrées affichées et éligibles, badges et actions vers la cible exacte. Le menu de carte porte la suppression autorisée. **Mes échanges** garde le contexte d’animation et de participation, y compris pour deux accès à une animation. L’état vide invite à écrire si autorisé. L’envoi et la réponse suivent les droits du fil, avec reprise du brouillon et retour aux filtres. | Lecture et suppression, ouverture depuis notification, bascule de contexte, liste vide et filtrée, échec puis reprise d’envoi, fil en lecture seule. |
| **E73-UXV2-07** · 23 à 25 | La récupération explique l’e-mail conditionnel, le délai de renvoi et l’ouverture du lien sur le navigateur choisi. Conserver la confirmation à usage unique et la sélection explicite. Annoncer les accès réellement ajoutés, y compris en résultat partiel. Garder les accès aux éléments masqués et aux coffrets via leurs parcours. | Deux navigateurs simulés, lien expiré, liste vide, sélection partielle, ajout et accès aux lots associés. |

| Impacts de l’évolution | Périmètre |
| --- | --- |
| Produit et droits | Le Backend reste propriétaire de l’inscription, du passage comptabilisé, de la qualification, du résultat et des droits de remise et d’échange. Live orchestre les parcours et présente ces faits. La composition V2 remplace la hiérarchie visuelle précédente sur les écrans concernés. Les critères E73-LM-07/08, E73-LR-03, MC et les modes de retrait continuent de s’appliquer. |
| Contrats et volumes | Utiliser les lectures de catalogue et de participation, de résultat, de bon, de conversation et de récupération déjà autorisées. Conserver leurs bornes, le contexte de retour et les reprises. Le résultat sans gain nécessite un état confirmé par la participation. Aucune migration prévue. |
| Guides et exploitation | Examiner les gestes de validation Pro, les remises et les messages Animation. Les changements de présentation habitant conservent le geste attendu de leurs interlocuteurs. Les mêmes liens d’entrée, de récupération et de reprise s’appliquent. |
| Démonstration | Les règles et données du générateur restent celles des campagnes. Couvrir les variantes de rendu avec les fixtures, sans données ni QR de démonstration codés dans l’interface. |

[Preuves locales du book V2](verification-livraison.md#e73-evo-live-ux-v2).

## Évolution du 6 décembre 2026 — retrouver mes coffrets

### E73-EVO-LIVE-MES-COFFRETS

Le coffret enregistré se mêle aux participations dans **Mon carnet** et rejoint
l’historique commun dès sa consommation complète. La variante B des maquettes
donne accès à l’écran personnel **Mes coffrets** depuis le haut du carnet.
Le lien **Coffrets utilisés** ouvre directement la vue correspondante.

Le parcours part du résultat **Mon tirage** ou du lien personnel du coffret.
Depuis un gain accessible, **Ajouter ce coffret au carnet** enregistre l’accès
sur l’appareil. Le lien du coffret permet le même enregistrement quand la
participation manque. **Mes lots** reste le suivi des gains des participations
accessibles. Le coffret, ses prestations et son historique restent consultables
avec un lien personnel valide, selon les droits déjà appliqués par le Backend.

| Critère | Comportement observable | Preuve prévue |
| --- | --- | --- |
| **E73-MC-01** | **Mon carnet** place **Mes coffrets** avant **En cours** lorsque des coffrets sont visibles sur l’appareil. La ligne **Coffrets utilisés** compte uniquement les coffrets visibles dont le dernier état connu est utilisé, y compris au-delà de la page courante. Elle ouvre directement **Utilisés**. Les coffrets et animations restent aussi dans leur liste commune et l’historique général. | Carnet avec une participation, plusieurs coffrets et un seul coffret utilisé. Retour après la dernière prestation et masquage du dernier utilisé. |
| **E73-MC-02** | **Mes coffrets** distingue **À utiliser**, **Utilisés** et **Expirés**. Les accès en attente, refusés et les autres états indisponibles restent retrouvables dans une section distincte. Un échec transitoire conserve le dernier état connu. Le retour depuis un détail retrouve le filtre, la carte si elle est encore présente, le défilement et le focus. | Recherche directe de la vue utilisée, navigation au clavier, retour depuis la fiche, lecture indisponible et sortie de la liste des éléments masqués. |
| **E73-MC-03** | Le texte **Coffret d’animation**, son pictogramme et un accent visuel distinguent un gain identifié par le passeport. Le nom de l’animation s’affiche lorsqu’un gain connu correspond à la même attribution et à la même instance. Un coffret ouvert par son seul lien affiche le libellé générique si le nom manque. Un coffret partiel indique **En cours** avec le nombre de prestations restantes connu. | Gain issu de Mes lots, ajout par lien seul, deux instances homonymes, vignette et fiche à 320 et 390 px. |
| **E73-MC-04** | La fermeture du QR relit le passeport. Les faits relus déterminent le nombre restant et le classement. Après la validation confirmée de la dernière prestation, le coffret passe dans **Utilisés**. Sa fiche ouvre les prestations utilisées avec leurs dates disponibles et affiche la date de dernière utilisation lorsqu’elle est connue. | Deux prestations, fermeture du QR avant validation, validation partielle puis finale et réouverture depuis **Coffrets utilisés**. |
| **E73-MC-05** | Le Backend continue de décider de l’état du coffret et des droits de consultation et d’utilisation. Le QR et le PIN passent par les actions autorisées et restent absents d’une fiche utilisée ou expirée. Le masquage continue de relier le gain et l’instance exacte, dans le carnet, **Mes coffrets** et **Mes lots**. | Régression du QR, du PIN, du refus de lecture et du masquage, avec un coffret homonyme distinct. |

La composition mobile reprend la couverture carrée, la date utile, le libellé
d’origine et l’action de la vignette. Les états connus viennent du passeport et
de la progression confirmée par le Backend. Une entrée ancienne utilise les
prestations effectivement renseignées. Le nom associé à un gain passe de la vue
autorisée à la fiche ou à l’ajout et reste facultatif. La relecture du passeport
vérifie l’identité du gain et de l’instance avant de conserver ce nom.

Cette évolution complète HNC-06 à HNC-08 et LCN-02. Le carnet utilise ses
projections locales pour afficher les raccourcis. Les lectures existantes de
la liste des coffrets et du détail s’appliquent aux vues filtrées. Après une
présentation du QR, la relecture porte seulement sur le coffret ouvert. Si
l’habitant revient au carnet avant la réponse, la relecture se termine et
actualise cette seule entrée. Une réponse antérieure à une lecture déjà
enregistrée ou associée à un accès remplacé laisse le dernier état connu en place.

| Impacts communs aux critères | Décision |
| --- | --- |
| Contrats et données | Les champs existants du passeport et des récompenses suffisent. Le stockage local accepte une provenance facultative. Les migrations, API, droits de remise et déploiement Backend sont sans objet. |
| Guides et exploitation | Les gestes Animation de suivi et les gestes Commerçant de validation restent ceux décrits dans les deux guides. Le changement de présentation concerne la consultation habitant dans Live. La lecture et les liens de récupération existants permettent la reprise. |
| Démonstration | Les dotations et états présents sont réutilisables. La recette simulée fournit les usages partiel, complet et expiré. Le générateur utilise les mêmes données et règles. |

[Recette de cette évolution](verification-livraison.md#e73-evo-live-mes-coffrets).

## Évolution du 6 décembre 2026 — annoncer après une clôture anticipée

### E73-EVO-TIRAGE-CLOTURE-ANTICIPEE

La fin prévue servait de borne à toute annonce, y compris après une clôture
anticipée. Un gestionnaire autorisé peut désormais annoncer un tirage futur
dès que l’animation est `CLOTUREE`, même si le rendez-vous précède la fin prévue.
Avant la clôture confirmée, la borne reste la date de fin configurée avec les
surcharges d’exploitation. Une clôture dont le calcul est en cours suit encore
cette règle. La date de tirage doit toujours être strictement future.

Le domaine valide l’annonce à partir de l’état relu sous verrou. Le statut
`CLOTUREE` atteste la fin des participations, y compris pour les éditions
historiques dont l’instant de clôture est absent. La commande conserve les
habilitations, la version attendue, l’idempotence et l’audit. Elle refuse une
animation sans tirage, annulée, terminée ou archivée, ainsi qu’un tirage réalisé,
confirmé ou annulé. Live affiche le rendez-vous enregistré. L’annonce et
l’exécution du tirage restent des actions distinctes.

| Critère | Preuve attendue | Contrat et documentation | Données et exploitation |
| --- | --- | --- | --- |
| LC12 | Refuser un horaire futur avant la fin prévue tant que l’animation est ouverte. Accepter le même horaire une fois la clôture confirmée, y compris dans un dossier historique. Refuser un horaire passé ou égal à l’instant courant après la clôture. Vérifier la relecture, les versions et le rejeu, ainsi que l’annonce dans Animation et l’ERP. | Le [contrat des annonces](../epic-42-localeo-live/backend-api.md) conserve ses champs et ses codes d’erreur. Le [guide Animation](../../produit/formation/animation/guide-quotidien-animation.md#17-ter--annoncer-la-date-du-tirage) couvre les deux situations. Le guide Commerçant traite les actions du commerçant. | L’état et la date d’annonce utilisent les données existantes. La génération et la restauration de démonstration continuent de transporter ces faits avec le même schéma. Les réglages de déploiement et les actions de clôture s’appliquent comme pour les annonces existantes. |

Les contrôles ciblés passent sur la base Backend `f654ec4d` avec l’évolution
locale. Les 35 tests isolés couvrent le domaine, le contrat et les récompenses
Live. Sur PostgreSQL jetable, les deux variantes de clôture de
`test_annonce_date_avant_fin_apres_cloture_anticipee` passent après avoir
reproduit le refus initial. La sélection de cinq tests vérifie aussi le rejeu,
le retrait, la concurrence et les preuves de clôture historiques.

La recette `animation-guide.mjs` sur la base Animation `50f2095` montre la même
date refusée avant la clôture et enregistrée après, à 390 et 1024 px avec une
API fictive. `tirage-annonce-erp.cjs` passe à quatre formats. Les 17 tests
du carnet et de l’agenda Live passent. La sélection Backend élargie compte
921 succès et un échec du test de synthèse des rappels personnels, reproduit
sur `f654ec4d` avec le même décalage entre participants et éléments simulés.

## Correctif du 6 décembre 2026 — retrouver un gain reçu par e-mail

Le lien personnel d’un lot externe ou d’un bon numérique ouvre le gain
qu’il désigne. Après vérification du lien, **Ajouter à mes lots** garde
l’accès à ce gain dans le carnet du navigateur et ouvre **Mes lots** avec
le focus sur sa carte. Une simple consultation convient aussi sur un
appareil partagé. Un échec de stockage laisse le gain ouvert et permet
de réessayer l’ajout.

La liste réunit les gains enregistrés sur l’appareil et ceux des
participations accessibles. Elle affiche une seule carte par attribution
externe ou par bon. Quand les deux accès existent, l’état issu de la
participation fait foi pour la liste. Une carte issue du navigateur indique
le dernier état connu. Le détail relit l’accès courant avant de présenter un
numéro de retrait ou un QR. Un lien expiré ou révoqué retire l’accès local
correspondant. Le masquage reste propre au gain et se gère depuis
**Retrouver mon carnet**.

Le carnet et ses sauvegardes gardent la preuve limitée au gain, sa référence
et les champs de la carte. Les consignes et les preuves de retrait sont lues
à l’ouverture du détail. Les sauvegardes v1 gardent les entrées reconnues par
les anciens lecteurs et ajoutent les lots externes dans un champ facultatif.
Le ticket reste accessible par **Ajouter à mon carnet Live** dans le premier
e-mail, ou par la récupération vérifiée avec l’adresse d’inscription.

La recette utilise deux participations d’une même animation, un lien de
gain sans ticket associé à l’installation, un refus d’enregistrement suivi
d’un réessai, la réouverture après actualisation et la révocation d’un lien.
Les API de consultation et les gestes de remise présentés dans les guides
Animation et Commerçant s’appliquent à ces gains.

## Évolution du 5 décembre 2026 — détail d’animation et chargement stable

### E73-EVO-LIVE-FICHE-COMMUNE

La fiche personnelle compacte était réservée aux parcours jouables et la
fiche publique présentait l’état dans une autre composition. La relecture
personnelle remplaçait aussi temporairement le verdict par **Vérification
du tirage…**. Le modèle **Qualification à venir** donne maintenant la
hiérarchie commune aux deux fiches.

| Critère | Comportement observable | Preuve attendue |
| --- | --- | --- |
| **E73-FC-01** | **Retour** et **Actualiser** précèdent l’identité, le visuel, la carte d’état et son action. **Mon suivi** suit la carte personnelle. Le règlement publié a un accès nommé. Sur mobile, **Options** regroupe les autres actions autorisées. Les informations pratiques suivent. La présentation dépend de la largeur. | Comparer les fiches publiques et personnelles aux états déterminants à 320, 393 et 1280 px, avec le texte à 200 % et au clavier. |
| **E73-FC-02** | **Mon tirage** rend les faits personnels confirmés. **État de l’animation** rend les faits publics et le prochain geste disponible. Depuis une fiche publique, l’ouverture personnelle est volontaire et le choix reste explicite si plusieurs accès existent. Une ancienne animation suivie ouvre la fiche publique et retrouve sa ligne au retour. | Vérifier les entrées Découvrir, carnet, notifications, lots et e-mail. Vérifier les droits, la remontée des gains, le règlement et les retours avec plusieurs participations. |
| **E73-FC-03** | La première lecture affiche une ossature neutre. L’état et l’action deviennent visibles ensemble à la réception des informations nécessaires. Le visuel garde son cadre en cours de chargement et après échec. Les lectures secondaires alimentent leurs propres sections. | Retarder séparément la projection, la résolution de l’accès et l’image. Vérifier l’absence du panneau de vérification transitoire et la position des commandes déjà affichées. |
| **E73-FC-04** | L’actualisation garde le dernier rendu confirmé. Les actions exigeant une confirmation récente sont suspendues à leur emplacement. Le nouveau rendu apparaît en une fois. En cas d’échec, le dernier état connu est signalé et la reprise reste accessible. Un refus retire les données concernées. | Retarder la relecture, mesurer la position du titre, de la carte et de son action. Couvrir résultat identique, changement d’état, erreur, refus et réponse devenue obsolète. |
| **E73-FC-05** | Qualification, clôture, droits de lecture, validation, retrait et choix de participation suivent les faits du serveur. L’évolution réutilise les lectures existantes et la navigation conserve son contexte. | Vérifier les six moteurs, les étapes de Passeport, Chasse, Vitrines et Juste Prix et la correction conditionnelle de la Tombola publique. Contrôler les requêtes des fiches et les refus. |

Cette évolution complète **MA-02**, **RT-04**, **FD-02**, **FD-10** et
**FD-12**. Le Backend fournit les états et les capacités, Marketplace
les présente. Les lectures et réponses existantes couvrent le besoin,
avec des données simulées pour la recette. Les guides utilisateur sont
relus autour de l’accès au suivi et aux consignes de retrait.

## Évolution du 5 décembre 2026 — actions et états sur mobile

### E73-EVO-LIVE-ACTIONS-MOBILE

Les quatre maquettes rapprochent le prochain geste de l’état qui l’explique
dans la fiche personnelle, Mon carnet, Découvrir et Mes lots. La composition
mobile s’applique jusqu’à 600 px et laisse le texte s’agrandir et se répartir
sur plusieurs lignes.

| Critère | Comportement observable | Preuve attendue |
| --- | --- | --- |
| **E73-MA-01** | À 320 px et à taille de texte standard, le nom **Localeo Live** tient sur une ligne. Les commandes restent accessibles avec des cibles de 44 px. La fiche place le retour contextualisé et l’actualisation sur la même rangée. | Comparer les rendus à 320 et 390 px, les cibles et le texte à 200 %. |
| **E73-MA-02** | Dans la fiche personnelle jouable, **Participation à compléter** rapproche la progression confirmée de **Continuer mon parcours**. Le Passeport affiche une seule fois les visites validées sur le total requis. La frise suit ce bloc. **Conditions et règlement** reste un lien nommé lorsqu’il existe. **Options** regroupe les raccourcis autorisés, avec leurs libellés, les repères non lus et le retour du focus. Les étapes, le PIN, le partage et le résultat personnel restent conditionnés par les droits et la lecture. | Vérifier le Passeport à 320 px, les six moteurs et les retours du règlement, des échanges et des notifications. Vérifier le partage de l’adresse publique et les fiches en lecture. |
| **E73-MA-03** | Sur mobile, une carte du carnet qui ouvre la participation affiche **Voir ma participation** sous l’état confirmé ou sous l’état à vérifier. Les options de la carte regroupent **Notifications** et **Masquer** selon leur disponibilité. Le repère confirmé des notifications non lues reste visible. | Vérifier les cartes du Passeport et de la Tombola, les accès manquants, le retour au carnet et la confirmation de masquage. |
| **E73-MA-04** | Dans Découvrir, une recherche d’animations complète et vide affiche les filtres appliqués, **Aucune animation ne correspond** et **Effacer les filtres**. L’effacement recharge le programme de la commune active. L’état vide territorial conserve **Modifier mes communes**. Les données partielles, en cours de chargement ou en échec conservent leurs actions adaptées. | Simuler recherche complète, recherche paginée, échec et absence d’animations dans la commune. |
| **E73-MA-05** | Sur mobile, **Mes tirages à venir** passe avant l’état vide des lots lorsque la liste confirme l’absence de lot disponible. Chaque tirage qualifié connu affiche la date prévue ou **Date du tirage à annoncer**, un accès à la participation et l’ajout à l’agenda si la date est exploitable. Un lot disponible reste prioritaire. L’historique suit. | Vérifier les vues avec retrait, tirages seuls, date annoncée ou inconnue, lecture partielle et lots masqués. |

Cette composition précise **E73-AF-03**, **E73-HNC-01 à 03**, **E73-LR-04**
et **E73-RT-05** pour les écrans concernés. Marketplace exploite les règles,
les droits, les faits de progression et les projections déjà lus. Les
contrats, les autres consommateurs, les migrations et le générateur
conservent leurs entrées et leurs sorties.

La [recette Localeo Live](verification-livraison.md#e73-evo-live-actions-mobile)
regroupe les vérifications de cette composition.

## Évolution du 5 décembre 2026 — résultats personnels de tirage

### E73-EVO-LIVE-RESULTATS-TIRAGE

La fiche mettait la frise et le libellé générique **Résultat publié** avant
le résultat personnel. Les maquettes du 5 décembre placent **Mon tirage**
sous l’identité de l’animation, avant la frise et les accès secondaires.
Le titre, le pictogramme et la couleur distinguent les états. La fiche
personnelle conserve les accès aux étapes, au règlement, aux actualités et
aux échanges selon les droits existants.

| Critère | Comportement observable | Preuve attendue |
| --- | --- | --- |
| **E73-RT-01** | **Hors tirage** après réalisation, **Qualifié pour le tirage** pendant l’attente, **Vous n’avez pas été tiré au sort** et **Vous avez gagné !** ont chacun un titre et un pictogramme. La qualification refusée avant le tirage est **Non qualifié pour le tirage**. La date de tirage est affichée si elle est connue, sans heure. | Comparer les rendus et assertions de `live-animation-workflow` aux quatre maquettes. |
| **E73-RT-02** | **Participation à compléter** indique le geste encore possible. **Qualification à venir** indique qu’une réponse de tombola est enregistrée et que la qualification sera connue après la clôture. **Tirage annulé** garde l’accès aux nouvelles. Une attribution remplacée ou une animation sans tirage a son propre titre. Les motifs et compteurs utilisent uniquement les validations et la correction autorisées par la projection. Une date ou un compteur ne décide jamais de l’issue du tirage. | Vérifier les projections des six moteurs, la tombola à question et les parcours à compléter, bloqués ou en attente de clôture. |
| **E73-RT-03** | Le gagnant voit le nom du lot s’il est disponible et ouvre **Voir mon lot** ou les lots de sa participation, selon la destination confirmée. Pour un résultat sans gain, **Merci d’avoir joué ! On rejoue à la prochaine animation ?** précède **Découvrir d’autres animations**. Ce lien ouvre le programme sur action volontaire, avec un retour contextualisé lorsque la participation est conservée au carnet. | Vérifier le gain ciblé et le repli filtré, l’ouverture du programme, le retour et le focus dans `live-animation-workflow` et `live-result-suggestions`. |
| **E73-RT-04** | En cas de relecture échouée, **Résultat à vérifier** distingue le dernier état connu et propose **Actualiser le résultat**. La relecture garde le contexte et l’accès au lot attend la lecture confirmée. Un refus retire le résultat et les données de la fiche. L’ouverture du résultat ne charge aucun catalogue de suggestions et ne change pas les communes suivies. | Simuler délai, panne, reprise et refus. Vérifier les requêtes et l’état des communes suivies. |
| **E73-RT-05** | La fiche garde une frise unique et les étapes consultables. La qualification et la clôture préservent les restrictions de mutation. Le bloc reste lisible sur mobile, au clavier, en couleurs forcées et avec le texte à 200 %. | `live-common-participation-tracking`, recettes de la fiche et du parcours aux largeurs 320, 390 et 1280 px. |

Cette composition précise **E73-LR-04** et **E73-AF-02**. Le domaine reste
propriétaire de `resultat_personnel_tirage`, de la qualification et de
l’attribution. Marketplace affiche `resultat_tirage`, `qualification_question`,
la progression et le gain déjà lus sur la fiche privée. Le lien vers le gain
réutilise la vérification de destination de **Mes lots**. Le cas sans gain
repose sur une participation incluse dans un tirage confirmé. Depuis un
accès temporaire, **Découvrir** s’ouvre dans un onglet séparé pour garder la
fiche accessible dans l’onglet initial.
[Contrat Live](../epic-42-localeo-live/backend-api.md#récompenses-personnelles-et-tirages-qualifiés--3-novembre-2026)

Le guide Animation précise comment orienter le participant et le gagnant.
Les gestes de validation et de remise du guide Commerçant gardent les mêmes
libellés et droits. Les scénarios de recette utilisent des réponses simulées.
Les projections, permissions, migrations, données de démonstration et
procédures d’exploitation en service couvrent le périmètre.

La [recette de l’évolution](verification-livraison.md#e73-evo-live-resultats-tirage)
consigne les vérifications de cette composition.

## Évolution du 3 décembre 2026 — ouvrir ma participation depuis l’e-mail

### E73-EVO-LIVE-AJOUT-DEPUIS-EMAIL

Le lien personnel de confirmation est actuellement présenté après les détails
ou comme un lien de texte. L’écran d’ajout de Live attend une nouvelle action
lorsque le lien arrive sans intention de navigation interne. Le clic sur le
bouton d’ajout dans l’e-mail suffit désormais pour ouvrir la participation dans
ce navigateur, suivant [LIVE-UX-02, 05, 07 et 08](../../produit/design/marketplace/live/principes-ux.md#live-ux-02--les-objets-personnels-restent-faciles-à-retrouver).

| Critère | Comportement observable |
| --- | --- |
| **E73-AM-01** | Chaque confirmation d’inscription, y compris Tombola publique, place **Ajouter à mon carnet Live** juste après la confirmation. Le bouton principal s’affiche avant les détails ou le QR. La version texte propose le même lien au même endroit. Les liens de consultation et de copie du QR restent utilisables. |
| **E73-AM-02** | L’ouverture de `/live/animations/ajouter/{participation_id}#token=…` vérifie l’accès personnel, enregistre l’entrée dans le carnet de cette origine, puis ouvre sa fiche personnelle avec un retour à **Mon carnet**. Le fragment est retiré avant la lecture. Une seconde ouverture retrouve la même participation sans doublon. Une autre participation de la même animation garde son accès propre. |
| **E73-AM-03** | Un lien incomplet, discordant ou refusé propose de retrouver l’accès. Une indisponibilité permet de relancer la vérification. Si l’enregistrement échoue après vérification, Live propose de réessayer l’enregistrement ou d’ouvrir la participation temporairement dans cet onglet. Un départ pendant la vérification annule la lecture et empêche un ajout tardif. |
| **E73-AM-04** | Les liens personnels déjà envoyés avec le fragment `#token` utilisent ce parcours. L’ancien template avec `{animation_id}` est résolu vers la participation confirmée de cette animation. La consultation historique avec le token dans le chemin conserve son aperçu. L’ancien e-mail Tombola `/confirmation-email#secret=…` conserve son parcours de confirmation d’inscription. |

La consigne de sortie d’inscription de la Tombola publique (**E73-LA-02**) et
la voie par e-mail de **E73-CN-12** indiquent le bouton à toucher dans l’e-mail.
Le domaine Animation vérifie les droits et l’état d’inscription. Le Backend
prépare le bouton à partir du template configuré. Live lit la participation
avec son accès vérifié, utilise la clé de stockage de la participation et
reprend le rattachement facultatif à l’installation. La fiche de participation
applique ses contrôles habituels pour l’affichage du QR et le masquage local.

La route personnelle et le template de déploiement conservent leur format.
Pour le lien par identifiant de participation, Live vérifie par en-tête
Bearer et revalide à l’ouverture du détail. Le chemin historique par identifiant
d’animation réutilise la résolution de token. Live peut être livré avant le
Backend afin que le nouveau bouton mène déjà au parcours complet. La livraison
réutilise le schéma, les exports API et les jeux de démonstration existants.
[Recette de l’évolution](verification-livraison.md#e73-evo-live-ajout-depuis-email)

## Évolution du 29 novembre 2026 — accès de la fiche animation

### E73-EVO-LIVE-ACCES-FICHE

La maquette validée simplifie les fiches publique et personnelle. La frise
et l’action principale donnent accès à un parcours dédié. Les volets
d’information et les accès secondaires suivent les critères ci-dessous.

| Critère | Comportement observable |
| --- | --- |
| **E73-AF-01** | La fiche présente les seuls volets **Comment jouer**, **À gagner** et **Où jouer** selon l’animation. Elle garde **Achat requis** près de l’identité quand la règle est publiée, le partage dans l’état jouable et l’actualisation en tête. |
| **E73-AF-02** | Dans la fiche personnelle, **Continuer mon parcours** mène aux étapes de la participation exacte. **Consulter mes étapes** mène aux étapes accessibles en lecture. La frise et le résultat restent visibles sur la fiche. La validation par PIN n’apparaît que dans le parcours autorisé. |
| **E73-AF-03** | Les raccourcis nommés et utilisables au clavier ouvrent le règlement complet sur une page, les notifications filtrées sur l’animation et les fenêtres **Besoin d’aide** et **Mon inscription**. Les liens de règlement antérieurs, les filtres, le retour et le focus sont conservés. |
| **E73-AF-04** | **Mes échanges** présente les fils de la participation avec l’état **En attente de réponse** ou **Réponse reçue**, le motif et le non-lu confirmé. Les filtres de motif et d’état s’appliquent avant pagination. Le retour du fil retrouve les filtres et le focus. L’envoi et l’acquittement restent conditionnés à l’état de la fiche et au droit du fil. Les anciens liens d’avis ouvrent le fil exact. |

Le service de conversations applique les filtres facultatifs du GET
personnel avant pagination. Le repère non lu reste global à la participation.
Les contrats d’accès, de qualification, de notification, d’écriture et de
reçu continuent de gouverner les gestes. Les guides des interfaces Animation
et Commerçant gardent les mêmes gestes et libellés de gestion. Les données de
démonstration existantes couvrent les deux états de réponse. Les paramètres
de liste réutilisent les champs persistés. Livrer le Backend avec les filtres
avant la Marketplace. [Échanges privés](messages-habitants.md#habitant) ·
[Recette de l’évolution](verification-livraison.md#e73-evo-live-acces-fiche)

## Évolution du 29 novembre 2026 — en-têtes, notifications et parcours coffret

### E73-EVO-LIVE-EN-TETES-NOTIFICATIONS-COFFRETS

L’habitant retrouve le même en-tête dans les onglets de Live et accède plus
vite à la lecture recherchée. La fiche coffret personnelle regroupe le QR,
la validité et la progression. Les maquettes d’en-têtes, de notifications et
du parcours coffret sont validées.

| Critère | Comportement observable attendu |
| --- | --- |
| **E73-HNC-01** | **Mon carnet**, **Mes lots** et les trois rubriques de **Découvrir** alignent titre et actualisation à droite, 14 px sous le bandeau Live à taille de texte standard. Les fiches placent leur retour et la même commande d’actualisation en tête. Cette commande a une cible de 44 px, une icône seule et un nom accessible qui indique son périmètre. **Retour** nomme la destination et restitue la sélection, le focus et la position lorsque le contexte a été conservé. |
| **E73-HNC-02** | Dans **Mon carnet**, le filtre **Statuts** se trouve à droite d’**En cours**. Il propose **Tous les statuts**, **Parcours en cours**, **Qualifié**, **Gagnant**, **Non gagnant**, **Hors tirage** et **Sans tirage**. Une sélection affiche les animations correspondantes parmi les objets chargés et laisse accessibles l’historique, la pagination et la récupération du carnet. Les bandes d’état sous les vignettes associent icône et texte lisible, avec un fond distinct pour le gain et les autres résultats. |
| **E73-HNC-03** | **Découvrir → Animations** nomme **En ce moment**. Animations et Coffrets reprennent le volet **Rechercher et filtrer** des Commerçants, avec le champ de nom, les filtres propres à la rubrique et le territoire actif. La recherche et la pagination restent dans ce territoire. Le retour depuis une fiche restaure les critères appliqués et la vignette d’origine. |
| **E73-HNC-04** | **Messages** ouvre **Notifications** avec retour contextualisé et actualisation en tête. **Toutes / Non lues** et **Filtrer par animation** condensent les contrôles. La liste distingue le jour courant et les précédentes, expose les repères disponibles et met en évidence **Non lue** par le texte et la couleur. Les réglages, la pagination, les messages prioritaires et les actions conditionnelles restent accessibles. |
| **E73-HNC-05** | Ouvrir une notification mène à sa cible exacte. L’actualisation et le retour conservent le filtre sélectionné. **Marquer les messages affichés comme lus** porte sur les notifications éligibles affichées. L’acquittement d’une réponse privée suit les droits du fil, y compris le maintien de la lecture seule après qualification ou clôture. |
| **E73-HNC-06** | Dans le coffret personnel, le titre, la couverture carrée et l’échéance précèdent la progression confirmée et l’unique **Présenter mon QR** de la fiche. Les prestations disponibles ouvrent chacune leur détail, avec la description et le commerçant. Les prestations utilisées se retrouvent dans **Historique**, avec leur date connue. Le parcours autorise le choix entre les prestations disponibles. |
| **E73-HNC-07** | Le QR personnel apparaît sur action volontaire après lecture autorisée. Le détail d’une prestation disponible propose **Autre moyen de validation**, replié, lorsque le droit de présenter la demande PIN est disponible. L’ouverture du QR et la préparation du PIN ne valident aucune prestation. La confirmation du serveur fournit le reçu et la relecture détermine la progression. **Utilisé** et **Expiré** restent consultatifs. |
| **E73-HNC-08** | Un lien personnel vérifié permet **Ajouter à mon carnet**, puis l’habitant ouvre le coffret enregistré. Un accès manquant permet la récupération volontaire. La fiche de découverte montre la présentation, le prix et la durée connus avant de poursuivre l’achat sur la Marketplace. Les droits de consultation, d’achat et d’utilisation suivent les contrats en vigueur. |

Le sélecteur de commune suit le titre de **Découvrir**. La liste ouverte
occupe la largeur du contenu. À forte taille de texte, le titre peut prendre
sa propre ligne. Le volet **Filtrer** accueille **Actualiser** pour les
animations sur mobile selon la composition V2.

Dans **Mon carnet**, une pastille bleue numérotée à la suite du titre indique
les notifications non lues de l’animation. Elle suit le dernier mot du titre,
même lorsqu’il occupe plusieurs lignes. Son activation ouvre **Notifications**
avec cette animation déjà sélectionnée. Après la lecture de la dernière
notification, le retour sur mobile place le focus sur l’accès à la fiche de
cette animation.

Le filtre du carnet sélectionne les projections confirmées déjà disponibles
dans la page, y compris leur dernier état connu lorsqu’une actualisation est
partielle. Le résultat de tirage du participant prime sur son état de
qualification. **Hors tirage** suppose un tirage réalisé. L’absence d’un gain
dans la page ne décide jamais du résultat personnel. Dans **Découvrir →
Coffrets**, la recherche parcourt les pages publiques du catalogue de la
commune. La liste indique une recherche partielle si la borne de collecte
est atteinte. Les parcours de
notification et d’utilisation du coffret conservent les règles du Backend,
les liens personnels et les gestes commerçants existants.

[Principes UX](../../produit/design/marketplace/live/principes-ux.md#navigation-notifications-et-coffrets--29-novembre-2026) ·
[Vérification de cette évolution](verification-livraison.md#e73-evo-live-en-tetes-notifications-coffrets)

## Évolution du 29 novembre 2026 — fiches en lecture et réponses vérifiées

### E73-EVO-LIVE-LECTURE-ET-REPONSES

La maquette validée `localeo-live-fiches-et-reponses.html` précise le prochain
geste de [VM-03](#e73-evo-live-vignettes-mobiles) et les repères du suivi commun.
La fiche accompagne le jeu jusqu’à la qualification ou la clôture confirmée.
Elle devient ensuite un espace de consultation et d’actualisation. Le Juste
Prix et le Jeu des vitrines demandent une vérification de la réponse avant
sa confirmation explicite. Les quatre vignettes mobiles reprennent l’arrondi
de la maquette.

| Critère | Comportement observable attendu |
| --- | --- |
| **E73-LR-01** | Les fiches d’animation publique et personnelle présentent **Retour** et **Actualiser** en tête. **Partager** est proposé uniquement dans l’état **En cours** et utilise l’adresse publique. Le retour retrouve la liste ou l’étape d’origine, avec ses filtres, sa position et son focus. |
| **E73-LR-02** | Dans la fiche personnelle jouable, **Mon parcours** présente la mission, l’avancement réel et la frise unique **Inscrit → Qualifié → Tirage → Résultat**. Le prochain geste autorisé se lit près de l’identité. Sur le passeport, **Présenter mon QR** suit la capacité publiée. **Autre moyen de validation** est replié dans le détail de l’étape. Il permet de faire valider par PIN lorsque la projection privée l’autorise pour cette étape. |
| **E73-LR-03** | Après qualification ou clôture confirmée, la fiche donne accès aux étapes consultables, aux lots, au règlement et aux échanges existants. Elle permet **Actualiser** et le retour. Une arrivée directe ou une confirmation restée ouverte conserve uniquement les lectures. La fiche retire le partage, le QR de participation, le PIN, les scans, la saisie d’une réponse, l’envoi et l’acquittement des échanges ainsi que le formulaire d’avis. Les bons de remise restent accessibles dans **Mes lots** selon leurs propres droits. |
| **E73-LR-04** | La fiche qualifiée annonce **Participation qualifiée** et la date du tirage si elle est publiée. La fiche clôturée présente la clôture et le résultat personnel selon les faits disponibles. Une date de fin prévue dépassée conserve le repère **En attente de clôture** lorsque l’animation reste ouverte. L’actualisation relit les données de la fiche, annonce si elle a abouti et préserve contexte et focus. Les états incertains et les refus d’accès suivent les mécanismes existants. |
| **E73-LR-05** | Dans une étape jouable du **Juste Prix**, la saisie en euros accepte la virgule ou le point et au plus deux décimales. **Vérifier mon estimation** affiche le montant local dans un récapitulatif. **Modifier mon estimation** restitue la saisie. **Confirmer mon estimation** envoie la commande. Après confirmation du serveur, le reçu affiche l’estimation enregistrée et le résultat prévu par la projection. |
| **E73-LR-06** | Dans une étape jouable du **Jeu des vitrines**, les intrus proposés forment un groupe de choix unique. **Vérifier mon choix** devient disponible après sélection et affiche le choix retenu. **Modifier mon choix** conserve la sélection. La confirmation explicite transmet la réponse et le reçu confirme celle que le serveur a enregistrée. |
| **E73-LR-07** | Les deux jeux affichent les réponses restantes projetées et expliquent leur consommation dans le récapitulatif. Le dernier essai est annoncé quand la projection l’indique. Vérifier ou modifier reste local. En cas de retour incertain, la relecture du reçu et la reprise idempotente existantes s’appliquent. Après enregistrement, le reçu et la nouvelle projection déterminent le résultat, la possibilité de rejouer et le stock d’essais. **Passage en boutique** reste un volet distinct, avec les gestes permis par l’état courant et la preuve attendue. |
| **E73-LR-08** | Jusqu’à 600 px, les vignettes d’animation, de commerce, de coffret et de lot ont des angles arrondis de 12 px. Elles gardent la lecture compacte et le visuel carré à droite fixés par VM-01 à VM-07. Les nouveaux écrans restent utilisables au clavier et avec le texte à 200 %. |

Le Backend décide de la qualification et des permissions. La fiche s’appuie
sur `jeu.progression.eligible` et les états du tirage personnel qui attestent
la qualification. `animation.statut` ou `animation.statut_public` indiquent
une clôture ou une annulation confirmée avec `CLOTUREE`, `TERMINEE`, `ARCHIVEE`
ou `ANNULEE`. La frise et les résultats suivent le tirage personnel projeté.
`jeu.statut` décrit la capacité du moteur. La date de fin prévue, la date du
tirage et une réponse en cours d’envoi restent des repères de suivi.

Cette restriction s’applique à la présentation et aux commandes émises par
la fiche personnelle Live et ses sous-vues. Le moteur continue de gouverner
les gestes autorisés dans les autres parcours et pour les rôles commerçant
et organisateur. Des étapes facultatives peuvent rester autorisées par le
moteur au-delà du seuil de qualification. Live les propose à la consultation
dans la limite du détail déjà accessible. Les projections privées gardent
leurs contrôles d’accès et les prix et solutions suivent la révélation
confirmée du Backend. Les contrats et les règles de preuve et de tirage
existants couvrent ces cas. [Moteur](../epic-55-moteur-animation/conception-technique.md) ·
[Contrat Live](../epic-42-localeo-live/openapi.json) ·
[Critères de recette et impacts](verification-livraison.md#e73-evo-live-lecture-et-reponses)

Pour le suivi prévu par la story E73-LA-09, la fiche en consultation affiche
la date et le résultat du tirage. Le bouton d’ajout à l’agenda se trouve dans
**Mes lots** et les prochaines animations se retrouvent dans **Découvrir**.
Ce périmètre de présentation s’applique aussi à l’avis après clôture
(E73-LA-13, CA-60) et aux échanges privés (MH-01, MH-06 et MH-09). Le service
conserve ses règles d’accès et les avis déjà enregistrés restent dans le
bilan organisateur. [Échanges privés](messages-habitants.md#habitant) ·
[Recette historique RM-21-04](recette-metier.md)

Les [retours d’audit du 28 novembre](audit-live-20261128.md) précisent l’accès
aux rubriques du programme, le repère après la fin prévue et les parcours qui
mènent à une prochaine action dans Live.

## Correctif du 28 novembre 2026 — présentation de Découvrir sur mobile

Dans Animations, Commerçants et Coffrets, le sélecteur de commune partage la
ligne du titre Découvrir à taille de texte standard. Son panneau ouvert utilise
toute la largeur du bandeau et affiche les noms complets. Le texte agrandi peut
répartir le titre et les commandes sur deux lignes.

À 320 et 390 px, les raccourcis En cours, En attente et À venir tiennent sur
une ligne avec des nombres à deux chiffres. Leurs noms accessibles gardent la
période complète et la portée du compteur.

## Évolution du 28 novembre 2026 — vignettes mobiles et fiches de détail

### E73-EVO-LIVE-VIGNETTES-MOBILES

La maquette validée fixe deux niveaux de lecture. Jusqu’à 600 px, la
vignette présente l’essentiel à gauche et le visuel carré à droite.
L’habitant ouvre la fiche en touchant la vignette. Elle rassemble le
contenu complet et place l’action principale près de l’identité. Au-delà
de 600 px, les listes gardent leur présentation existante.

| Critère | Comportement observable attendu |
| --- | --- |
| **E73-VM-01** | À 320 et 390 px, la vignette présente le titre, les repères essentiels propres à sa rubrique, le visuel carré de 86 px maximum à droite et un chevron de détail. Un visuel absent ou indisponible garde le même emplacement avec le pictogramme approprié. Le lien principal couvre la vignette et possède un nom accessible. Les commandes indépendantes restent ciblables. |
| **E73-VM-02** | Dans **Découvrir → Animations**, le type, le titre, la commune et la date utile accompagnent le visuel. La ligne **Achat requis** apparaît lorsque la condition est publiée. Dans **Mon carnet**, l’avancement ou le résultat personnel tient la même place. Les états critiques de cycle, d’inscription, de récupération et de fraîcheur restent identifiables lorsqu’ils s’appliquent. |
| **E73-VM-03** | L’en-tête de la fiche d’animation mobile place le visuel à droite de l’identité. **Votre défi** présente l’essentiel et les conditions avant **M’inscrire à cette animation**. Le bloc **Mon parcours** présente mission, progression et prochain geste autorisé. Le passeport permet **Présenter mon QR** dès que cet accès est confirmé. À taille de texte standard, le premier geste nominal est visible à 320 × 568 et 390 × 844. Les consignes, lots, lieux, détails, règlement et parcours existants restent consultables. |
| **E73-VM-04** | Dans **Mes lots**, le libellé et la provenance se lisent dans la vignette. L’état **À retirer** et l’échéance publiée, ou le repère historique, se lisent sur la ligne inférieure. La fiche fournit le lieu et les consignes de retrait. **Présenter mon bon** reste lié à l’accès personnel confirmé. L’historique conserve la date et l’heure du retrait lorsqu’elles sont connues. |
| **E73-VM-05** | Dans **Découvrir → Commerçants**, la vignette présente le nom, l’activité disponible et l’adresse courte. La fiche affiche les horaires publiés et **Y aller** avec une adresse exploitable. Les raccourcis des étapes du parcours personnel gardent leur accès propre. |
| **E73-VM-06** | Dans **Découvrir → Coffrets**, la vignette présente le prix confirmé et la durée renseignée. La fiche permet de découvrir les expériences et d’accéder à l’achat lorsque l’offre le permet. Dans **Mon carnet**, le coffret personnel présente son état et son échéance. Le détail donne accès au prochain geste et au QR personnel lorsqu’il est autorisé. |
| **E73-VM-07** | Les retours préservent la commune, les filtres, la position et le focus. La recette couvre le texte à 200 %, les noms accessibles, le clavier, les cibles tactiles et le rendu à 1 280 px. Les lectures, droits et commandes suivent les projections et contrats existants. |

Cette évolution concerne la présentation dans Localeo Live, la projection
publique des commerces et les deux légendes d’aperçu dans Localeo Animation.
Le [format des images et leur
recadrage](../epic-85-parcours-organisateur/visuel-animation.md#couverture-des-cartes-découvrir-dans-live)
réutilisent les visuels et le jeu de démonstration courant. Le guide
Animation décrit les deux cadrages. Le guide Commerçant décrit les gestes
dans Localeo Pro à partir du bon et du QR fournis par Live.
[Preuves et limites](verification-livraison.md#e73-evo-live-vignettes-mobiles)

L’annuaire `GET /public/animation-locale/commercants` et la fiche
`GET /public/animation-locale/commercants/{commercant_id}` renvoient
`type_commercant_libelle`. C’est le libellé du référentiel déjà diffusé
dans la [recherche publique et la page du commerce](../epic-41-api/openapi.json).
Le champ est facultatif et nullable. Live omet la ligne d’activité lorsqu’une
réponse ancienne ou une typologie absente ne la renseigne pas. La jointure
gauche sur la clé primaire de la typologie enrichit les lignes existantes
dans la requête paginée qui applique les critères de visibilité. [Contrat Live](../epic-42-localeo-live/openapi.json)

## Vignettes de Découvrir et Mon carnet — 28 novembre 2026

Cette décision décrit le bandeau historique et la présentation sur grand
écran. La [maquette mobile validée](#e73-evo-live-vignettes-mobiles) remplace
les dispositions de cette section jusqu’à 600 px.

Les cartes d’animation de **Découvrir → Animations** et de **Mon carnet**
reprennent le même bandeau pleine largeur. Ce gabarit succède au format compact
des animations sans visuel de ces deux vues. Le badge du cycle de l’animation
reste en haut à gauche avec son pictogramme et son libellé. Le titre, la
commune, les dates et l’action conservent leurs repères quand la photo est
remplacée par le pictogramme du jeu. [Dimensions et formats E85](../epic-85-parcours-organisateur/visuel-animation.md#couverture-des-cartes-découvrir-dans-live).

Dans Découvrir, **Déjà inscrit** et **Inscriptions fermées** partagent une
ligne sous les dates et peuvent se lire sur plusieurs lignes si nécessaire.
Le bouton conserve sa destination publique ou personnelle selon l’accès
connu. Sur mobile, les raccourcis de périodes et la recherche occupent une
rangée commune quand l’espace le permet. À 600 px de large et 650 px de haut
au maximum, les dates se lisent en texte, le type de jeu et la commune
partagent une ligne s’ils tiennent et l’aperçu du jeu suit le bouton.
L’effort, les conditions et le bénéfice se lisent avant l’action. Les
boutons de Découvrir s’alignent au bas des cartes de leur rangée sur ordinateur.

Dans Mon carnet, le suivi personnel, les tampons et le résultat confirmé se
lisent sous le titre. Un reçu local indique la demande enregistrée et garde
son geste de récupération. Une lecture périmée garde **Dernier état connu**.
Les projections et les accès existants déterminent le libellé et l’action.
La [recette E73-IA-06 et E85-CA-27](verification-livraison.md#vignettes-de-découvrir-et-mon-carnet--28-novembre-2026)
compare les variantes à 320 × 568, 390 × 844 et 1 280 px, au clavier et avec
texte agrandi.

## E73-EVO-LIVE-CARNET-NOTIFICATIONS

**26 novembre 2026.** L’habitant peut faire le tri dans Localeo Live. Il
masque une animation ou un lot et choisit de le réafficher depuis **Retrouver
mon carnet**, sur le même appareil. Dans **Notifications**, il peut supprimer
les entrées lues ou non lues dont il n’a plus besoin.

| Critère | Comportement observable attendu |
| --- | --- |
| **E73-LCN-01** | **Masquer** retire une carte de **Mon carnet**, de l’ancienne liste de participations ou de **Mes lots**, historique compris. Une participation est reconnue par son accès exact, même si une autre concerne la même animation. Le masquage conserve les inscriptions, les brouillons, les liens personnels et les usages autorisés. Les lots d’une participation masquée restent visibles et les favoris de Découvrir suivent leur parcours existant. |
| **E73-LCN-02** | Un lot peut être masqué indépendamment de son animation. Un bon présent dans le navigateur et côté serveur forme un seul lot. Un coffret gagné disparaît à la fois de **Mes lots** et de la liste du carnet pour la même instance, y compris si elle est distribuée après le masquage. Une autre instance du même coffret reste distincte. Le badge **Mes lots** exclut les gains masqués et le réaffichage rend leur repère vu ou non vu. |
| **E73-LCN-03** | **Retrouver mon carnet** propose **Éléments masqués sur cet appareil** et **Réafficher** pour chaque élément. Le geste rend l’élément éligible à l’affichage normal, sous les droits et états courants. Réouverture et actualisation conservent le masque. La preuve par e-mail, le lien personnel et l’import d’une sauvegarde retrouvent des accès indépendamment de leur visibilité locale. |
| **E73-LCN-04** | Dans **Notifications**, **Supprimer** est une action distincte de lire et d’ouvrir. Après confirmation, l’entrée est absente de la liste, y compris avec filtre, et des compteurs du centre, de la cloche et des vignettes. Supprimer un avis de réponse conserve la réponse et le repère de lecture dans son fil personnel. Une réponse ultérieure garde son propre avis. La liste d’une autre installation conserve ses entrées. |
| **E73-LCN-05** | Le retrait est autorisé pour une installation et une entrée précises. Il est confirmé une seule fois, même si la demande est répétée. Les lectures ultérieures et les réponses tardives respectent ce retrait. Avec un backend antérieur, Marketplace présente la boîte avec les actions disponibles. Les erreurs de stockage et de commande restent visibles et permettent une reprise. |

**Carnet.** **Masquer** est accessible depuis la vignette d’animation sur
mobile et ordinateur, y compris après qualification ou clôture. La fiche
personnelle jouable présente aussi la commande en bas de page. Après
qualification ou clôture, la fiche reste en consultation.

La préférence d’affichage appartient au navigateur et à son
origine. IndexedDB conserve les clés typées, la correspondance du gain avec sa
ressource exacte et le libellé utile au réaffichage. Les contrôles d’accès
continuent à lire la bibliothèque. Le passeport personnel du coffret expose
`gain_animation_id` après vérification du lien d’accès. Cette valeur désigne
le gain de l’instance exacte ou vaut `null` pour un coffret sans gain associé.
Le carnet peut ainsi appliquer le choix local dès l’ajout par lien, même si la
liste des lots est encore en cours de lecture. La sauvegarde v1 conserve les accès et
l’effacement global efface aussi les préférences de visibilité. Un état où tous
les éléments sont masqués donne accès à la récupération et laisse atteindre la
suite en cas de lecture partielle. Ce lot complète LS-08, LS-11 et LS-12, ainsi
que CN-10 pour la distinction entre retrouver un accès et réafficher un objet.

**Notifications.** `DELETE /public/localeo-live/installations/{installation_id}/messages/{nature}/{message_id}`
utilise `X-Localeo-Live-Secret`, sans corps. `nature` vaut `NOTIFICATION`,
`ORGANISATEUR` ou `CONVERSATION`. `204` confirme le retrait et sa répétition si
la cible reste autorisée. `401` signale l’installation invalide, `404` une
entrée absente ou hors accès. Le backend conserve une marque par installation
et par source, éliminée lorsqu’une de ces références est purgée. La messagerie
Live applique la visibilité aux lecteurs et compteurs avant pagination, sans
modifier le reçu de lecture, le message source ou les bilans de diffusion. Une
ancienne alerte communale qui ouvre l’entrée retirée affiche l’indisponibilité.
Cette évolution complète LS-10 et le repère d’avis MH-06. Le fil personnel
garde son propre état de lecture.

**Présentation et reprise.** Appliquer LIVE-UX-02, LIVE-UX-05, LIVE-UX-07 et
LIVE-UX-08. Après l’action confirmée, annoncer le résultat et rendre le focus
à l’élément voisin, ou à un repère stable si la liste est vide. Garder la page
et les filtres. Une commande incertaine permet une reprise explicite sur la
même installation. Un refus de l’installation retire immédiatement les données
privées affichées. Sans canal entre onglets, le retour au premier plan relit
la première page avec les filtres courants. La suite est accessible par la
pagination. La suppression confirmée dans l’onglet actif conserve les autres
cartes et pages chargées.

**Livraison.** Migration additive, puis backend, puis Marketplace. Le centre
affiche **Supprimer** lorsque la configuration Live indique
`capacites.suppression_notifications = 1`. La nouvelle table suit les tables
Live dans le registre de démonstration. Aucun jeu de données supplémentaire
n’est requis pour les parcours existants. Les gestes des guides Pro et Animation
restent applicables : la préférence est celle de l’habitant, et les échanges,
la remise des lots et les bilans de message des gestionnaires suivent leurs
règles courantes. [Recette et preuves du lot](verification-livraison.md#carnet-et-notifications-live--26-novembre-2026).

### E73-LCN-06 — Icône Masquer sur les vignettes

**3 décembre 2026.** La première ligne des vignettes de **Mon carnet** et
de **Mes lots** présente le type suivi d’un bouton à œil barré. Cette commande
prend la place du lien textuel de bas de vignette et devient accessible
directement dans la liste des lots sur mobile. Le bouton affiche le
pictogramme commun **Masquer** à 18 px dans une cible de 44 × 44 px. Son nom
accessible identifie l’élément et son infobulle indique **Masquer**.

La première rangée peut s’étendre au-dessus du visuel sur les petits écrans.
Le type et le message d’erreur peuvent se répartir sur plusieurs lignes avec
du texte agrandi. Le bouton exécute le masquage local de LCN-01 et LCN-02
depuis la liste. La vignette donne accès à la fiche et **Retrouver mon carnet**
donne accès au réaffichage de LCN-03. Les commandes textuelles des fiches
suivent les parcours décrits ci-dessus. Appliquer LIVE-UX-05, LIVE-UX-07,
LIVE-UX-08 et LIVE-UX-12.
[Recette de l’icône dans les vignettes](verification-livraison.md#icône-masquer-dans-les-vignettes--3-décembre-2026).

## Évolution du 22 novembre 2026 — essais limités et étapes invalides

Pour Juste Prix et Vitrines, les critères PE de suivi/parcours sont complétés par
les [règles et critères E77/E78-ESSAIS-01 à 08](../epic-77-juste-prix-local/parcours-regles.md#évolution-du-22-novembre-2026--limiter-les-mauvaises-réponses-et-rendre-les-étapes-invalides-visibles).
Le formulaire affiche le solde serveur, la dernière erreur invalide l'étape et
son tampon ; aucun passage supplémentaire n'est proposé pour la rattraper.
Une invalidité locale n'élimine pas la participation si le seuil est atteint
ailleurs. Mon carnet, frise et détail indiquent l'impossibilité globale seulement
si le serveur confirme que le seuil n'est plus atteignable. Anciennes définitions
à un essai conservées ; aucune déduction depuis une page partielle du parcours.

Ce lot remplace la promesse « une seule réponse définitive » des consignes FD
pour les nouvelles configurations dotées d'un budget, tout en conservant la
confirmation explicite de chaque réponse et la seule réponse terminale consultable.
Refus, données incertaines, navigation, focus, brouillons et reçus restent protégés.

## Correctif du 22 novembre 2026 — cohérence des détails Live

Complément aux critères PE, PM, LH et LS existants, sans changement métier.

| Critère | Comportement observable attendu |
| --- | --- |
| **E73-PE-15** | La mission n’apparaît qu’une fois dans le bloc principal personnel. La frise et le parcours n’ajoutent pas un second objectif générique. L’obligation générale de passage reste dans cette mission ; un passage effectivement manquant, une régularisation, une clôture, une suspension ou une lecture incertaine gardent leur explication spécifique. Les six moteurs conservent leur suivi et les quatre parcours leur liste d’étapes. |
| **E73-PM-10** | « Voir ma participation » utilise le bouton principal bleu à texte blanc dans les cartes du carnet, les participations, Découvrir, la fiche publique et les tirages de Mes lots. Cible personnelle, navigation, pagination, retour et focus restent inchangés. |
| **E73-PE-16** | « Les lots à gagner » et « Mes échanges avec l’organisateur » partagent le style de résumé des autres sections, avec icône et indicateur replier/déplier visible et utilisable au clavier. Les échanges restent en dernier et repliés par défaut ; badges, brouillons, envois incertains et acquittement des seuls messages réellement présentés sont préservés. |
| **E73-LH-13** | Les accès commerçants depuis Animation et Découvrir ouvrent la même fiche Live, avec horaires publiés directement lisibles et absence explicite si manquants. Un refus public n’ouvre aucune autre fiche de repli. Aucun statut « ouvert maintenant » n’est déduit du texte. |
| **E73-PE-17** | Dans les quatre parcours et l’aperçu des commerces de la fiche publique, « Y aller » ouvre l’itinéraire d’une adresse connue et autorisée sans ouvrir le détail ni lancer de commande. Le lien reste séparé du bouton d’étape. Les lieux virtuels et futurs de chasse restent exclus ; aucune adresse n’est fabriquée depuis le nom. Vitrines, Juste Prix et l’aperçu public enrichissent uniquement les identifiants affichés, en une lecture publique bornée, sans requête par ligne. La fiche publique de chasse n’enrichit ni ne révèle ses lieux. |
| **E73-PE-18** | Chaque visite non validée du passeport propose à côté de l’itinéraire la présentation du QR personnel et une fenêtre de saisie PIN si l’action serveur l’autorise pour ce commerce. Une visite validée ne propose pas de nouvelle validation. Le QR conserve ses conditions de disponibilité ; sa fermeture relit le serveur sans validation locale anticipée. La fenêtre PIN prépare une seule intention au clic explicite, conserve le commerce, les versions, l’idempotence et la reprise incertaine ; fermer puis rouvrir ne crée pas une seconde demande. Clôture, suspension, refus ou lecture incertaine ne permettent aucune validation interdite. |
| **E73-LS-11** | Dans Mes lots, l’état « À retirer » est remonté près du titre et mis en évidence une seule fois. Les autres états restent distincts ; une information locale ou une lecture non fraîche conserve « Dernier état connu » sans badge de disponibilité actuelle. Retrait, consommation et nouveauté locale restent indépendants. |

Dépôts affectés : Marketplace/Live et Projet. Contrats, règles métier,
stockage, migrations et générateur de démonstration sans impact : seuls la
présentation et l’enrichissement public déjà disponible changent. Aucun
paramètre d’exploitation ni nouvelle procédure de reprise. Guides Commerçant
et Animation examinés, sans impact : leurs écrans et procédures ne changent pas.
La fiche publique Marketplace utilisée par les coffrets reste hors de cette
correction : son catalogue peut contenir des commerces sans animation Live.

## Correctif du 22 novembre 2026 — suivi commun et parcours Juste Prix

Les six types d’animation partagent le même suivi personnel, dès l’inscription.
Le jeu des vitrines sert de référence à la liste des parcours, y compris celle
du Passeport commerçant. Cette correction complète les critères PE-01 à PE-10.

| Critère | Comportement observable attendu |
| --- | --- |
| **E73-PE-11** | Une seule frise « Inscrit → Qualifié → Tirage → Résultat » apparaît dans le bloc principal des deux tombolas, du Passeport, de la Chasse, de Vitrines et du Juste Prix, sans ouvrir une section et même avant qualification. Les états sans tirage, arrêtés ou incertains restent explicites ; aucune date ni aucun pourcentage ne crée un résultat. La prochaine action décrit le jeu réel et ne demande aucune validation interdite. |
| **E73-PE-12** | Les quatre animations à parcours partagent une synthèse de progression et une liste d’étapes dans « Le détail de mon parcours », dépliée par défaut après le suivi principal. Chaque commerce ou lieu autorisé porte un état, un tampon et une ouverture vers son détail. Le tampon plein dépend de la comptabilisation serveur ; une bonne réponse avec passage manquant reste incomplète. Le Passeport applique ces mêmes repères aux visites. Les tombolas ne reçoivent pas de parcours artificiel. |
| **E73-PE-13** | Après inscription Juste Prix, le carnet ouvre la liste des commerces, puis le produit choisi et son estimation. La page de produits retourne `participantId` avec les trois versions, sur une liste paginée comme sur le filtre `stepId`. Identité étrangère et versions incohérentes restent refusées. Confirmation, actualisation et retour conservent la participation, le détail choisi, la page et le focus, sans double commande. |
| **E73-PE-14** | Les composants de suivi et parcours sont communs ; leurs consignes seules s’adaptent aux règles. Une lecture incertaine est annoncée comme dernier état connu. Tester les six moteurs et le Passeport explicitement à 320/390/1280 px, au clavier et avec texte agrandi, ainsi que les étapes futures masquées, réponses définitives incorrectes, passages manquants et clôture. |

Cause du blocage Juste Prix identifiée dans les sources : la lecture des
produits n’exposait pas `participantId`, alors que Live vérifie cette identité
avant d’afficher liste ou détail. Le champ UUID devient obligatoire dans la
projection de lecture, sans enlever ce contrôle ni changer les droits,
commandes, règles métier ou données persistées. Les exports JSON Schema,
manifestes embarqués et vues OpenAPI concernées sont synchronisés depuis le
producteur. Version moteur `1.0` conservée ; aucune migration. Livraison backend
avant Live ou coordonnée, sans contourner une réponse d’ancien backend.

Guides Commerçant et Animation sans impact fonctionnel : leurs écrans et
procédures de validation ne changent pas. Leurs copies de contrat sont uniquement
synchronisées. Le cas distant « TCA » n’est pas une preuve de recette locale ;
aucune donnée ni configuration d’exploitation n’est modifiée.

## Correctif du 21 novembre 2026 — date prévue et clôture effective

La date de fin prévue ne clôture pas une animation. Après son démarrage, une
animation encore **PUBLIEE** ou **EN_COURS** reste accessible aux inscriptions
et au jeu jusqu’à sa clôture effective par l’organisateur ou par un traitement
automatique. Cette décision remplace les anciennes règles qui assimilaient
`date_fin` / `schedule.endsAt` à une fermeture implicite. Elle s’applique aux
passeports, chasses, tombolas, vitrines et juste prix.

Le backend reste propriétaire de l’ouverture : début du jeu, clôture engagée
ou confirmée, annulation, suspension, accès personnel, capacité et fermeture
d’inscription **explicitement** configurée restent contrôlés. Une fermeture
`registration.closesAt` absente ne reprend plus implicitement la fin prévue.
Les inscriptions classiques ouvertes à la publication restent possibles avant
le début du jeu ; les validations et commandes de jeu attendent leur ouverture.
Une inscription future ne produit pas de QR de jeu autorisé prématurément.

Les preuves valides enregistrées après la date prévue comptent dans la
progression et dans la population figée à la clôture. Les mêmes contrôles
s’appliquent aux commandes Live, scans commerçants et validations PIN. La
clôture conserve ses verrous, reçus, confirmations et gel transactionnel ;
aucune réponse à un jeu clôturé ne peut être acceptée par un calcul local.
La conservation des accès et des participations d’une animation encore ouverte
ne doit pas être déclenchée par la seule fin prévue passée.

Le détail personnel expose l’état de l’animation, distinct de l’achèvement du
parcours : **à venir**, **en cours**, **clôturée**, **terminée** ou **annulée**.
Carnet et fiche affichent une information lorsque l’échéance est passée mais
que l’animation reste ouverte : **La date de fin prévue est atteinte.
L’animation reste disponible jusqu’à sa clôture.** Un dernier état en mémoire
reste signalé comme tel ; cette information ne crée aucune permission.

**28 novembre 2026.** Les [critères AL-02 et AL-03](audit-live-20261128.md#évolutions-et-critères-dacceptation)
font apparaître **En attente de clôture** et **Fin prévue le …** pour cette
même situation. La rubrique de Découvrir exploite la lecture paginée quand
la capacité est annoncée. L’avertissement et les actions gardent leur fonction
distincte du repère de calendrier.

La fin d’animation est une borne exclusive : le 20 novembre sélectionné dans
Animation se termine à minuit Paris le 21. L’affichage habitant présente le
dernier jour inclus, donc **20 novembre**, indépendamment du fuseau de
l’appareil. Une date civile reste inchangée. Les dates d’inscription, messages,
tirages, lots et coffrets conservent leur sémantique et leur précision API.

Le contrat de résolution d’inscription accepte `expire_at:null` lorsqu’aucune
expiration réelle n’est connue ; la fin prévue ne doit pas fabriquer une
expiration d’accès. Les schémas documentaires sont générés depuis le backend.
Les preuves propres au correctif sont conservées dans le
[bilan E73](verification-livraison.md), sans modifier la clôture historique.

## Évolution du 21 novembre 2026 — parcours et pages d’étape

Cette évolution complète la lecture du parcours ci-dessous et **remplace les
raccourcis vers des formulaires dans la même page**, la préparation d’une visite
dans la vue d’ensemble et la restriction de la liste de chasse à sa seule étape
courante. Les autres sections de la participation conservent leur agencement.

| Critère | Comportement observable attendu |
| --- | --- |
| **E73-PE-01** | Passeport, chasse, vitrines et juste prix présentent une mission courte dans le bloc principal, puis progression, tampons et étapes autorisées dans « Le détail de mon parcours », dépliée par défaut et reprenant le style des autres sections. L’ensemble distingue étape à découvrir, réponse enregistrée, passage à valider et étape validée. Aucun formulaire d’étape n’est développé dans cette vue. « Votre parcours est à jour » et son texte explicatif sont supprimés. |
| **E73-PE-02** | Chaque étape ouvre son détail dans la participation avec le paramètre `etape`, identifiant non secret. « Retour à mon parcours » apparaît en haut à gauche, avant titre, commerce ou lieu, informations pratiques et consigne. L’ouverture directe, le rechargement et le retour navigateur restent possibles avec l’accès personnel ; le retour restaure pagination, position et focus sur l’étape choisie. |
| **E73-PE-03** | Une étape disponible affiche seulement les actions autorisées par le serveur et conserve les contrôles de réponse, QR et attestation commerçante. Après confirmation, le détail sélectionné reste affiché, même si la chasse ouvre l’étape suivante. Brouillons, clés d’idempotence et reprise explicite d’un résultat incertain restent préservés ; consulter ou revenir ne produit aucune commande. |
| **E73-PE-04** | Une étape réalisée restitue l’action effectuée ou la réponse définitive enregistrée, son résultat et les horodatages de preuve disponibles. Les essais antérieurs restent masqués ; une réponse incorrecte définitive de vitrine ou juste prix reste consultable sans être rejouable. Date et heure des validations sont affichées en Europe/Paris selon l’exception de la convention commune ; aucune heure n’est fabriquée si la preuve ne porte pas d’horodatage. |
| **E73-PE-05** | Les étapes futures de chasse restent cachées ; seules les étapes déjà révélées sont nommées. Étape inexistante ou étrangère, refus d’accès, changement de participation et incohérence de versions ne dévoilent ni contenu privé ni nouvelle action. Après clôture, l’historique autorisé reste consultable, les commandes restent fermées. Aucune solution privée n’est révélée au-delà des règles du moteur. |
| **E73-PE-06** | À 320/390/1280 px, au clavier et avec texte doublé : liste et détail restent lisibles, retour explicite, cibles utilisables et absence de débordement horizontal. Les captures et vérifications fonctionnelles sont des preuves distinctes ; aucune recette distante n’est déduite d’une fixture locale. |

Les lectures backend sont enrichies sans changer les règles métier. Le passeport
réutilise `dateValidation`. Vitrines et juste prix exposent les horodatages
`responseConfirmedAt` et `passageValidatedAt` ; le juste prix accepte aussi le
filtre ciblé `stepId`, déjà disponible pour les vitrines. Les lectures de liste
restent paginées et bornées, sans lecture de résultat par ligne.

La chasse expose `etapes`, résumé des étapes courante et passées déjà révélées
(`id`, titre, lieu autorisé, achèvement, résolution, état courant et conditions
manquantes). La lecture personnelle du résultat d’étape restitue le contenu
consultable, `reponse`, l’achèvement et les horodatages enregistrés de résolution,
confirmation, achèvement, QR et passage, avec l’identité et les versions de la
projection. La réponse restituée est la réponse réussie persistée, pas les essais
précédents ; une résolution avec aide ne fabrique pas de réponse du joueur. Les
anciens textes de chasse peuvent être normalisés tels qu’enregistrés : la saisie
originale et sa casse ne sont pas reconstruites.

Ces données restent propres à la participation et à son accès. Aucun token ou
contenu supplémentaire n’est placé dans l’URL ; la navigation ne transporte que
les repères de retour. Réponses privées, contenu narratif et historique chargés
ne sont copiés ni dans le carnet durable ni dans un cache PWA. Les projections
et lectures de détail restent privées et non mises en cache ; leurs versions et
l’appartenance à la participation sont contrôlées avant affichage.

Dépôts affectés : Backend (producteurs et contrats), Marketplace (lectures,
présentation et contrats embarqués), Projet (sources canoniques), Animation et
Commerçant (synchronisation des seuls contrats et manifestes embarqués). Le
registre Commerçant conserve ses cinq moteurs, sans activer la tombola publique.
Les contrats OpenAPI documentaires restent générés depuis le backend. Aucune migration ni
nouvelle configuration ; le générateur de démonstration conserve ses preuves
existantes, aucun champ de saisie obligatoire n’est ajouté. La date de clôture,
la qualification, les permissions et les règles de révélation restent gouvernées
par le domaine.

Livrer les lectures backend avant le frontend Live qui les consomme. Les ajouts
de contrat restent facultatifs pour les anciens lecteurs ; aucun historique
manquant n’est reconstitué localement. Les repères de retour peuvent conserver
la participation, la version de définition, l’étape, le défilement et une
pagination bornée après rechargement ou détour par un commerce ; ils ne
transportent aucune réponse ni capacité personnelle. Une commande d’estimation
incertaine conserve uniquement son montant entier en centimes, ses versions et
sa clé pour permettre une reprise explicite identique.

Les guides **Commerçant** et **Animation** ont été examinés : sans impact, car
leurs écrans, libellés et procédures ne changent pas ; la séparation concerne
uniquement le détail personnel habitant dans Live. Les scénarios synthétiques
`live-journey-pages.spec.cjs`, les contrôles des horodatages et réponses
`live-step-history.test.cjs`, ainsi que les tests backend des projections et
refus portent les preuves de cette évolution ; leur présence ne préjuge pas de
leur exécution ou du déploiement.

## Correctif du 21 novembre 2026 — passages restant à valider

Complément à PE-01/03 et aux principes LIVE-UX-04/05/06/08 : une réponse réussie
ne doit pas laisser croire qu’une étape exigeant un passage est déjà terminée.

| Critère | Comportement observable attendu |
| --- | --- |
| **E73-PE-07** | Chasse, Vitrines et Juste Prix distinguent jeu résolu et passage restant à faire valider. La ligne affiche « Jeu résolu · Passage à faire valider », avec deux repères visibles et un nom accessible « Faire valider mon passage chez [commerce] ». Seule la comptabilisation serveur donne le tampon complet. La chasse utilise exclusivement les étapes révélées et les conditions manquantes autorisées ; l’absence d’attestation manquante ne prouve pas à elle seule qu’un passage facultatif a été effectué. |
| **E73-PE-08** | Avant la liste, un rappel explique « Votre réponse est enregistrée. Pour compléter cette étape, faites valider votre passage par le commerçant. » et ouvre la première étape concernée. Plusieurs étapes utilisent le pluriel. Un aperçu paginé précise « Sur cette page » ; aucune autre page n’est chargée pour compter les passages. Une consigne générale rappelle les deux conditions lorsque les passages sont requis. Aucun rappel ne prétend remettre en cause une qualification déjà acquise. |
| **E73-PE-09** | Le détail place les repères et la prochaine action près du titre. Quand seul le passage manque : « Jeu résolu ! Il reste à faire valider votre passage chez [commerce]. » et « Présentez votre QR personnel au commerçant pour qu’il valide votre passage. » Le bouton principal est « Présenter mon QR au commerçant » si le serveur le permet ; le PIN autorisé reste disponible. « Vérifier mon passage » et la fermeture du QR relisent le serveur sans créer de commande. Après réponse correcte, le détail reste sélectionné et présente ce prochain geste. |
| **E73-PE-10** | Les autres conditions de chasse restent visibles, sans annoncer que seul le passage manque. Une réponse incorrecte définitive n’est pas présentée comme rattrapable par un passage. Passage déjà confirmé, absence de passage requis, suspension, clôture, indisponibilité QR et lecture incertaine gardent un message adapté, sans commande interdite ni validation anticipée. Navigation, brouillons et reprise explicite des commandes incertaines sont préservés. |

Dépôts affectés : Marketplace/Live (présentation et tests), Projet (cette
spécification et principes UX). Les contrats existants suffisent :
`merchantProofRequired`, `trouve`, `passageValide`, `compte` et conditions
manquantes des étapes de chasse. Aucune règle métier, migration, variable,
notification ou évolution du générateur n’est nécessaire. Backend et miroirs
embarqués inchangés. Les guides Commerçant et Animation ont été examinés :
sans impact, car leurs écrans et procédures de validation restent identiques.
Les scénarios `live-pending-passages.spec.cjs` et `pending-passages.test.cjs`
portent les preuves ciblées ; les résultats exécutés restent distincts de
leur présence et d’un déploiement distant.

## Correctif du 21 novembre 2026 — parcours commerçants d’un coup d’œil

Référence initiale : les dispositions de navigation dans la même page et de
présentation de la chasse ci-dessous sont remplacées par l’évolution
« parcours et pages d’étape » ci-dessus. Les états, bornes et responsabilités
restent applicables.

Les participations à un passeport, une chasse, un jeu des vitrines ou un juste
prix mettent en évidence les commerces et les découvertes du parcours, avant
les détails de chaque défi. La collection de tampons et le compteur restent
fondés sur la progression serveur ; les noms et états écrits rendent chaque
repère compréhensible sans dépendre de sa couleur.

- **Passeport** : liste directement visible à l’entrée, repères compacts reliés
  sur mobile et répartis en colonnes sur ordinateur. Chaque commerce distingue
  **Validée** et **À découvrir**, avec date réelle disponible, adresse, horaires
  et préparation de la visite. Le QR reste avant la liste ; lors d’une visite
  sélectionnée, les autres commerces restent accessibles dans leur panneau.
- **Vitrines et juste prix** : aperçu des commerces de la page autorisée, avec
  raccourcis vers les formulaires existants. **Comptabilisé**, **Passage à
  valider**, **Réponse réussie**, **Réponse enregistrée · non réussie** et
  **À découvrir** restent distincts. Une réponse incorrecte définitive ne
  redevient pas un défi à rejouer. La pagination et le ciblage d’une vitrine
  restent disponibles près de l’aperçu, avant les formulaires ; un aperçu paginé
  annonce **Commerces de cette page**.
- **Chasse** : seule l’étape courante autorisée est nommée. Son état indique
  déplacement, défi ou validation attendue selon la projection. Les étapes
  futures restent un compteur anonyme ; aucun annuaire ne sert à reconstruire
  leur identité, leur position ou les lieux passés.

Le juste prix enrichit les seuls identifiants de commerces présents sur sa page
privée depuis le catalogue public : une lecture groupée de 25 identifiants au
plus, sans collecte des autres pages, sous le budget HTTP partagé et annulée au
changement de contexte. Un nom public absent laisse un repère explicite
par produit. Les noms ne sont ni une preuve de visite ni une nouvelle source
d’état personnel ; aucun ajout au stockage persistant.

Les raccourcis focalisent le défi sans soumettre de réponse, sans démonter son
formulaire ni perdre la saisie. Versions, refus d’accès, commandes, qualification
et résultats gardent leurs propriétaires backend. Tombola et coffrets conservent
leurs représentations propres. Ce correctif applique LIVE-UX-03/04/05/07/08, sans
modifier les contrats, permissions, règles, migrations ou configuration.
Les fixtures de recette sont synthétiques ; le générateur de démonstration
n’exige aucun changement de données. Marketplace et Projet sont seuls affectés.
Voir les [preuves locales](verification-livraison.md#parcours-commerçants-dun-coup-dœil).

**Suites du workshop du 18 novembre 2026 :** la
[spécification E73-WL](workshop-live-20261118.md) complète les comportements
ci-dessous pour le programme, le carnet vide et l'issue QR refusé. Elle porte
les preuves de continuité/lots/reprise et la correction de contraste, sans
nouvelle règle métier. Les limites humaines sont conservées dans son bilan.

## Correctifs du 18 novembre 2026 — carnet, découverte et notification

Suite aux observations du demandeur sur Localeo Live, ces décisions précisent
**E73-EVO-LIVE-MAQUETTES** et remplacent les exigences incompatibles de LM-02,
LM-05, CN-03, LC11 et PM-07. La clôture historique de l’epic reste inchangée.
L’en-tête Localeo, Messages et Menu reste conservé selon l’arbitrage précédent.
Avec cet en-tête et le statut désormais placé au-dessus du titre, à 320 × 568 px
les actions restent dans le flux et peuvent nécessiter un défilement. La recette
vérifie leur accès, leurs cibles et leur dégagement de la navigation basse après
défilement ; l’ancienne contrainte de tout faire tenir au premier écran ne prime
pas sur cette composition acceptée.

| Repère | Comportement attendu | Preuve ciblée |
| --- | --- | --- |
| LIVE-COR-01 | Le carnet relit les participations effectivement affichées, indépendamment de leur classement serveur. Actualiser relit toutes les pages locales déjà ouvertes. Le retour visible, le focus ou la reconnexion déclenche une relecture après au moins 60 secondes, sans lecture concurrente. | Treize accès dans un ordre différent du serveur, clôture déplaçant une participation dans l’historique serveur, deux pages locales, réveils groupés, réponse tardive et remplacement d’installation. |
| LIVE-COR-02 | Le statut de l’animation et son pictogramme figurent en tête de vignette : en cours, publiée, clôturée, terminée, annulée ou état à vérifier. Progression, qualification et résultat personnel restent distincts, sans remplacer ce statut. Aucune clôture déduite d’une date. | Clôturée avec résultat gagnant/non gagnant, animation en cours avec tirage annulé, refus et lecture absente sans fraîcheur inventée. |
| LIVE-COR-03 | Vignettes blanches bordées : titre, commune/période disponibles, pictogramme de type à droite, statut personnel, tampons puis ouverture. Emplacements vides circulaires en pointillés et visites confirmées marquées ; aucune image de flyer recadrée à la place du symbole. Les flyers restent sur les fiches publiques. | Comparaison aux vues 1 et 4 de la planche, 320/390 px, texte 200 %, clavier. |
| LIVE-COR-04 | Découvrir, Mon carnet et Mes lots partagent la ligne verte supérieure. Découvrir affiche « Voir ma participation » pour un accès connu ; avec plusieurs accès, la fiche permet toujours un choix explicite, sans sélection arbitraire. | Même libellé avec un/deux accès, destinations exactes, aucun POST d’inscription. |
| LIVE-COR-05 | Retirer « Garder pour plus tard » et sa mention d’inscription des cartes et fiches. Les anciennes idées restent consultables et supprimables ; leur raccourci est absent s’il n’y en a pas. Le partage conserve seulement le lien public. | Absence d’ajout de favoris, ancien stockage préservé, partage sans token. |
| LIVE-COR-06 | Retirer les filtres internes du carnet. Animations et coffrets restent tous accessibles dans la même liste ; historique et pagination restent disponibles. Les anciens paramètres de filtre ne masquent aucun objet. | Carnet mixte, navigation retour, accès exacts et aucun filtre Tout/Animations/Coffrets. |
| LIVE-COR-07 | La notification de publication ouvre directement `/live/animations/{id}`. Le worker reconnaît aussi l’ancien `/animations/{UUID}` de même origine ; les origines externes et autres chemins restent refusés. | Réception puis clic, fenêtre Live existante et nouvel onglet, anciens/nouveaux liens et refus. |

Le défaut de statut provenait de l’absence de réveil et du désalignement entre
ordre local du carnet et pagination serveur. Le backend projetait déjà le statut
du domaine Animation. La lecture ajoute `participation_ids`, paramètre de requête
répété de **1 à 50 UUID**, facultatif, sur le tableau de bord existant. Le filtre
est appliqué avant la pagination SQL et après les restrictions d’installation,
de suivi et de token personnel valide. Il ne crée aucun droit. La réponse reste
privée et non cachée ; une absence ne prouve ni clôture, ni archivage, ni révocation.
Les curseurs filtrés lient sélection et moteurs par empreinte canonique bornée ;
les anciens curseurs non filtrés restent lisibles. Les schémas canoniques E41/E42
décrivent ce paramètre ; aucun contrat embarqué distinct ne couvre cette route.

Live lit séquentiellement les participations de sa fenêtre locale, par groupes
de 12, sans lecture individuelle par vignette. Une actualisation conserve les
cartes, le défilement et le focus. Les remplacements révélés par un archivage
sont relus dans une borne supplémentaire de 50 accès ; au-delà, leur état reste
explicitement à vérifier. Un ancien serveur qui ignore le filtre ne déclenche
pas une exploration exhaustive ; seuls les identifiants demandés sont fusionnés,
et une réponse partielle ne devient pas un état frais pour les absents.

Impacts : `localeo-marketplace` (lecture, présentation, worker et tests),
`localeo-backend` (projection filtrée et lien de publication), `localeo-projet`
(contrats et documentation). Aucun changement de domaine, de schéma SQL,
de configuration, de consentement, de commande Animation/Pro ou de générateur :
les données existantes suffisent et les tests utilisent des fixtures synthétiques.
Pour livrer, installer le backend puis Live avec le nouveau service worker.
Les notifications déjà affichées par l’ancien worker avec la seule URL `/live`
ont perdu l’identifiant : leur destination ne peut pas être réparée rétroactivement.
Les anciennes notifications encore en file avec l’UUID restent compatibles.

### Vérification locale des correctifs

- Backend : 15 tests ciblés de notification, 56 tests de lecture/contrat dont
  un scénario PostgreSQL réel isolé, et 743 contrôles d’architecture réussis.
  La base PostgreSQL temporaire a été arrêtée. La revue indépendante a fait
  corriger la longueur du curseur ; sa borne est vérifiée avec 50 identifiants
  et les six moteurs Live. Les exports OpenAPI hors ligne E41/E42 ont confirmé
  le schéma canonique du paramètre, sans écraser ses précisions éditoriales.
- Marketplace : 314 tests Node réussis, dont réception/clic Web Push, filtrage
  des liens et sélection des fenêtres du carnet. ESLint du code, des tests et
  des scripts réussi. La recette navigateur utilise le runner canonique isolé,
  des API simulées et le port 18178 ; aucun fichier `.env` opérateur modifié.
  Ses **130 scénarios distincts sont validés**, reprises ciblées comprises :
  119 réussites lors de la passe large et 11 anciens attendus corrigés puis
  vérifiés, sans skip. Les quatre régressions de fraîcheur (ordre serveur,
  deux pages locales, réveil, archivage et réponse tardive) passent.
  Captures inspectées à 320/390 px et texte 200 % ; le carnet utilise les
  tampons ronds et le jeu conserve ses propres tampons.
- Documentation : 99 guides, 1 344 liens locaux et 151 sources exportées
  contrôlés sans erreur. Pas de modification des dépôts Animation ou Pro.

Les rapports navigateur non versionnés restent dans `localeo-marketplace`,
sous `test-results/visual-runs/` : passe large
`2026-11-18T07-39-34-897Z-e54mCa`, reprises
`2026-11-18T07-47-11-283Z-ENJQG1`, `2026-11-18T07-48-30-201Z-D1pTQU`
et `2026-11-18T07-49-03-014Z-5k8jl4`. Chaque reprise conserve son lien
`retryOf`, son empreinte des sources et son build isolé. Le rapprochement par
fichier et intitulé ne laisse aucun scénario en échec. Les attentes retirées
concernaient les filtres/favoris supprimés, la confusion entre tirage et cycle
de l’animation, l’ouverture désormais volontaire du QR et l’ancien premier
écran. Les lectures initiales du badge et de Mes lots sont distinguées du clic
d’actualisation ; une seule lecture supplémentaire reste exigée. À 320 px,
les contrôles de cible, de focus et de dégagement de la navigation sont conservés
après défilement, y compris lorsque les consignes LM-09 précèdent le retrait.

Un test voisin exécuté pendant le diagnostic,
`test_participants_globaux_filtre_page_et_compteurs_identiquement`, reste en
échec sur un double dépourvu de `scalar`. Son fichier et le lecteur global
concerné sont identiques à HEAD ; cette dette préexistante est extérieure au
tableau de bord Live et n’a pas été masquée par un skip ou une assertion moindre.
Les fixtures obsolètes de deux tests d’acquittement Web Push ont, elles, été
adaptées au lecteur réel `scalar`, sans modifier leur comportement attendu.

Aucun déploiement, envoi réel de notification, essai PWA sur appareil physique
ou test de compréhension avec des habitants n’a été exécuté. Le correctif local
ne prouve pas encore l’état des animations du serveur utilisé par le demandeur.

## Évolution du 17 novembre 2026 — maquettes habitant

**E73-EVO-LIVE-MAQUETTES** — évolution demandée après validation de
l’[audit et de ses deux planches](../../comptes-rendus/audits/marketplace/localeo-live-ux-habitant-maquettes-2026-11-17.md).
Les cinq parcours et les huit vues sont dans le périmètre. La clôture historique
de l’EPIC 73 reste inchangée. Cette section précise et remplace les choix
visuels antérieurs incompatibles (navigation sombre flottante, tranche de carnet,
frise avant action, consignes de retrait repliées) ; les règles métier demeurent.

### Comportements et critères LM

| Critère | Avant → comportement attendu | Preuve attendue |
| --- | --- | --- |
| E73-LM-01 | Navigation sombre flottante → fond clair, surfaces blanches bordées, actions vert profond, texte sombre, navigation basse blanche Mon carnet / Mes lots / Découvrir, état actif vert pâle. Rayons modérés, tampons liés aux faits. | Captures des huit vues comparées aux deux planches ; 320/390 px et bureau. |
| E73-LM-02 | Favori et suivi peu explicités → commune consultée identifiée, changement distinct de sa mémorisation ; « Voir l’animation », « Garder pour plus tard », mention permanente « Cela ne vous inscrit pas ». | Découverte sans GPS implicite, aucun POST d’inscription, retour avec commune/filtres/focus. |
| E73-LM-03 | Fiche publique → principe, effort, dates, conditions déterminantes et gain éventuel avant inscription ; règlement et partenaires accessibles. | Passeport/chasse/tombola, inscriptions ouvertes/fermées, à venir/terminée ; aucune promesse de gain. |
| E73-LM-04 | Accès ajouté → confirmation et accès conservé clairement séparés ; titre de l’objet, ouverture directe, carnet et conseil de retour. Une inscription métier n’est jamais déduite du stockage. | Conservation réussie/échouée ; tombola publique toujours retrouvée par lien personnel e-mail. |
| E73-LM-05 | Cartes sans territoire/période → titre, commune et dates disponibles, état personnel, progression puis ouverture ; récupération « Il manque une inscription ? Retrouver mon carnet » dans un carnet rempli. | Deux communes et deux participations à la même animation, pages partielles, accès absent/refusé, aucune donnée fabriquée. |
| E73-LM-06 | Frise avant jeu → pendant le jeu, progression concrète et action prioritaire ; après qualification confirmée/résultat, suite et gain prioritaires. Frise accessible en suivi secondaire. | Ordre DOM et visuel ; compte fiable formulé en visites/étapes ; aucun pourcentage visuel redondant ni qualification déduite du compteur. |
| E73-LM-07 | Visite dispersée → même écran avec commerce consulté, adresse, consigne, QR personnel et vérification. La sélection d’un commerce prépare une visite, elle ne réserve ni ne valide rien. | QR personnel distinct du QR de lieu ; commerce sélectionné conservé lors d’une relecture ; chasse sans lieu futur dévoilé. |
| E73-LM-08 | Relecture échouée après présentation → « Validation à vérifier », dernier état connu et action « Vérifier la validation ». Une preuve commerçante confirmée nomme la visite validée et montre la progression actualisée dans ce même écran. | GET en échec puis preuve positive/négative ; aucune commande commerçante envoyée ; refus retire QR et actions. Les commandes de chasse gardent reçu et clé d’idempotence. |
| E73-LM-09 | Consignes repliées/action générique → état, origine, lieu/consignes/échéance disponibles puis action adaptée : consignes de retrait, bon personnel ou coffret exact. Informations manquantes explicites et aide organisateur. | Trois natures, disponibilité/expiration/remise/annulation/remplacement ; bon utilisable seulement après relecture personnelle. |
| E73-LM-10 | « J’ai vu ce lot » → « Marquer comme vu », secondaire, expliqué comme repère de cet appareil sans remise ni consommation. | Acquittement local, badge, aucun appel métier de retrait. |
| E73-LM-11 | Retours et accessibilité conservés pendant la refonte : clavier, focus, cibles ≥44 px, texte 200 %, mouvement réduit, contenus longs et aucune action masquée par la navigation. | Tests navigateur et captures ; recette physique et compréhension habitant distinctes. |

### Contrats, variantes et impacts

Le domaine Animation backend reste propriétaire de l’inscription, des preuves,
de la qualification, du résultat et des droits des lots. Marketplace consomme
la projection joueur, les reçus et les lectures privées existantes. Aucune route
ni commande nouvelle : l’habitant ne rejoue jamais une attestation commerçante.
Une relecture positive d’un commerce `valide` confirme cette visite ; une hausse
du compteur seule ne permet pas de nommer une visite. L’incertitude ne devient
ni échec métier ni succès. Une confirmation reste visible jusqu’à la prochaine
action ou une nouvelle lecture contradictoire/refusée.

Le tableau de bord fournit déjà `commune` et `date_fin` ; le détail conservé peut
fournir la date de début. Afficher seulement les dates disponibles et lisibles,
sans déduire une période depuis la commune actuellement consultée. Une date de
fin seule est annoncée « Jusqu’au… ». Les bons personnels fournissent commerce,
adresse, consignes et échéance ; les lots externes fournissent responsable et
consignes. Ne pas enrichir chaque carte par une boucle de requêtes individuelles.

Passeport : tampons et visites, choix explicite d’un commerce, présentation du
QR puis relecture. Chasse : étape courante et conditions restantes avant la
frise, progression par étapes, commande incertaine via son reçu existant.
Tombola : ticket sans tampons fictifs, statut personnel et tirage. Bon : détails
pratiques puis présentation du QR vérifié ; lot externe : consignes sans QR ;
coffret : ouverture de l’instance autorisée et prestations existantes.

Une relecture du tableau de bord ne reprend pas une ancienne date de début
qu’elle ne peut pas confirmer : le carnet actualisé montre alors la date de fin
seule. La progression et l’ouverture précèdent les informations de tirage
secondaires dans le carnet ; à 320 px, celles-ci restent accessibles en défilant.
L’ancienne contrainte LS-13 de date de tirage dans le premier écran est donc
remplacée par la priorité LM-05, sans supprimer ni déduire cette date.

| Impact | Traitement |
| --- | --- |
| Critères et documentation | LM-01 à LM-11 complètent les critères E73 ; rapport et principes UX restent les références de conception. Bilan d’exécution ci-dessous. |
| Marketplace | Composants Live, styles communs, projections de présentation, fixtures et tests de parcours. |
| Backend / contrats / consommateurs | Contrats existants suffisants ; aucun schéma, droit ou endpoint modifié. Animation et Commerçant produisent toujours les mêmes attestations/remises. |
| Exploitation / migration | Aucun changement de configuration, cache, consentement ou schéma ; aucun déploiement impliqué. |
| Générateur | Pas de nouvelle donnée métier ; fixtures synthétiques couvrant T1–T6. Génération réelle et essais habitants non exécutés par les tests automatisés. |

### Réalisation et preuves LM

Implémentation locale du **18 novembre 2026**, dans `localeo-marketplace` et
documentation canonique dans `localeo-projet`. Bases : Marketplace `ad5c4d9`,
Projet `8b20cf9`, avec modifications de travail non commitées. Les audits Pro,
les maquettes et les autres changements documentaires déjà présents sont
conservés. Backend, Animation et Commerçant ne sont pas modifiés par ce lot.

| Critères | Réalisation et preuve de comportement |
| --- | --- |
| LM-01 à LM-03 | Navigation blanche et vert pâle, surfaces claires, favori distinct de l’inscription ; dates et conditions avant inscription, accès aux partenaires. `live-iconography-discovery` et `live-discovery-continuity` vérifient les variantes et les retours. |
| LM-04 | « Inscription confirmée » seulement à partir du reçu de création confirmé ; ajout d’un accès conservé distinct. `live-participation-confirmation` couvre succès, stockage indisponible, refus ultérieur et POST incertain sans réinscription. |
| LM-05 | Commune et date de fin de la lecture groupée, progression avant ouverture, récupération dans le carnet rempli. `live-unified-carnet` et `live-carnet-notifications` conservent identité des participations, filtrage, lots et archivage. Test unitaire : aucune ancienne date réutilisée comme donnée fraîche. |
| LM-06 à LM-08 | Suivi du tirage secondaire pendant le jeu ; commerce choisi, QR puis relecture GET, état incertain ou confirmation dans le même écran. `live-maquettes-habitant` vérifie panne, compteur augmenté par une autre visite, preuve du commerce exact, réponse tardive après changement de commerce et refus. `live-game`, `live-animation-workflow` et `live-participation-mobile-flow` conservent les reçus, commandes, états de chasse et tombola. |
| LM-09 et LM-10 | Consignes externes visibles ; détail du bon puis présentation volontaire, relecture à la fermeture du QR ; « Voir mon bon » pour un état ancien ou historique. Repère « Marquer comme vu » exclusivement local. `digital-lot`, `live-iconography-lots`, `live-lots-unified` et `live-maquettes-habitant` contrôlent droits, expiration, remise et absence d’appel métier induit. |
| LM-11 | Parcours clavier, focus de la visite choisie, absence de débordement à 320/390 px et texte 200 %, retours carnet/découverte/lots. `live-return-continuity`, `live-lots-mobile` et les suites précédentes portent ces contrôles. |

Comparaison aux huit vues : découverte et fiche publique dans les captures
`decouvrir-respiration` et `fiche-objectif`, inscription dans `confirmation`,
puis carnet, préparation, incertitude, confirmation et bon dans les captures
numérotées `04` à `08` de `live-maquettes-habitant`. Les contenus de recette
sont synthétiques. Les fonctions transverses existantes (messages, menu,
recherche, filtres et aide) restent accessibles ; leurs blocs secondaires
peuvent allonger la page par rapport à la planche de démonstration. Aucun champ
fictif de la planche n’est ajouté au contrat pour reproduire son texte.

Les détails d’une visite cèdent la priorité au résultat de sa vérification.
La date de tirage secondaire reste accessible en défilant à 320 px (LM-05).
Les noms, tailles de contenus et captures diffèrent des données fictives des
planches ; la comparaison conserve leurs priorités d’information et d’action.

**Arbitrage accepté le 18 novembre 2026** : le demandeur choisit de
« Conserver l’en-tête et ses outils ». L’en-tête Localeo, Messages et Menu
restent donc au-dessus du contenu, avec la hauteur supplémentaire correspondante,
bien qu’ils ne soient pas représentés dans les planches. Cet écart de composition
est explicitement accepté conformément au §2 de l’audit ; aucun déplacement
vers un accès secondaire n’est demandé. La référence de conformité est celle
des planches complétées par cet arbitrage. L’implémentation existante répond
déjà à cette décision, sans changement applicatif ni nouvelle recette.
Les preuves fonctionnelles et les limites de qualification restent celles
consignées ci-dessous.

Le commerce choisi est conservé dans les métadonnées de navigation, y compris
pour le retour navigateur depuis les conditions. Ce repère contient seulement
l’identifiant public du commerce : aucun QR, jeton ni preuve de validation.
La participation est relue au retour. Après une vérification, le contrôle qui
existe encore retrouve le focus ; si le dialogue QR ou l’action confirmée a
disparu, le message d’état reçoit le focus. Un changement de commerce ou un
nouveau focus utilisateur empêche une réponse tardive de déplacer ce focus.

Exécution : `npm run test:security` **303/303**, sans skip ;
`npx eslint src tests scripts '*.cjs' '*.mjs'` réussi. Le raccourci
`npm run lint` rencontre `EPERM scandir` dans les répertoires de travail locaux
`output/bum-politique/pytest-approval-1` puis `tmp/address-architecture` ;
ces dossiers sont conservés, le périmètre source/tests/scripts est contrôlé
explicitement sans modifier la configuration ESLint.

Recettes exécutées avec `node scripts/run-visual-tests.cjs`, build isolé,
port 18176 et deux workers. Rapports, traces, captures, empreintes complètes
et manifeste `run.json` conservés sous
`localeo-marketplace/test-results/visual-runs/` :

| Tentative | Résultat et traitement |
| --- | --- |
| `2026-11-17T23-16-20-734Z-SN5kBK` — source `0bf81a36da67` | 199 réussites / 206, 7 échecs, aucun skip. Attentes à aligner : sélecteur de l’aperçu, singulier du compteur, ancien titre des visites et trois fixtures de tombola ne remplissant pas les champs obligatoires. Les assertions d’ordre, de confidentialité et d’idempotence sont conservées. |
| `2026-11-17T23-29-49-492Z-17xBi5` — source `fbed964e6e2b` | 72 réussites / 75, 3 échecs. Découverte, mesures, confirmation, carnet et retours revérifiés ; deux pertes de focus pendant la désactivation du bouton et l’ancien sélecteur de titre restent à reprendre. |
| `2026-11-17T23-33-59-465Z-DdsCwb` — source `e230631be31f` | 36 réussites / 37, 1 échec. Reprise du jeu, des vues 4–8 et du mobile, y compris résultat avant visites ; défaut de focus encore intermittent à 390 px. Correction : restauration après le rendu React effectif, avec contrôle de la lecture et du commerce encore courants. |
| `2026-11-17T23-35-45-166Z-kE3iVO` — source finale `ec5bb00358fe` | **12/12**, sans skip : les six scénarios `live-maquettes-habitant` répétés deux fois. Focus à 320/390 px, commande absente, état incertain/confirmé, réponse tardive, retour explicite/navigateur vers le commerce, refus et bon relu. `run.json` : `passed`, code de sortie Playwright 0. Empreinte complète égale aux sources de travail après exécution. |

Les résultats de plusieurs révisions ne sont pas additionnés en une recette
unique. Le dernier changement applicatif porte sur la restauration du focus
après vérification d’une visite ; cette portée est rejouée deux fois sur la
version finale. Aucun échec identifié ne reste sans correction et reprise
ciblée. Les captures des vues 5–8 de cette dernière tentative ont été relues,
en complément des vues 1–4 des recettes précédentes. L’arbitrage de composition
ci-dessus est résolu ; le maintien de l’en-tête est un écart accepté aux planches.

Les essais antérieurs sont conservés, dont la tentative
`2026-11-17T23-12-08-758Z-wfubNL`, interrompue pour contention de ressources
entre navigateurs (note `interruption.json`). Elle n’est pas une preuve de
succès. Aucun processus de recette ne reste actif en fin de lot.

Vérifications documentaires : `check_guidance.py` **104 guides, 1 561 liens,
0 erreur, 0 avertissement** ; `sync_documentation.py --check-sources`
**151 documents** ; `git diff --check` réussi dans Projet et Marketplace.
Sur ce poste, Python est exécuté via `py -3.14 -X utf8`.

**Limites** : aucune recette sur téléphone physique, aucun essai habitant et
aucun environnement distant validés par ces tests locaux. Les quatre essais
de compréhension de l’audit restent à organiser. Aucun déploiement,
migration ni génération réelle effectués par ce lot. Le commit et le push
des changements Live ont été demandés après cette recette locale.

## Correctif du 11 novembre 2026 — lots annoncés dans le carnet

**Précision du 21 novembre 2026 — détail de participation sans doublon :**
dans une participation, conserver uniquement **Les lots à gagner**, ouvert à
la demande avec descriptions publiques, quantités, pagination et réessai.
Le résumé **X lots prévus** n’y est plus affiché. Cette décision remplace les
mentions de résumé dans le détail personnel ci-dessous (LDOT-01/04) ; le résumé
de **Mon carnet**, les fiches publiques et les gains personnels de **Mes lots**
conservent leur présentation. Un refus du détail public ne prétend plus qu’un
résumé reste visible dans la participation. API, droits et règles de dotation
inchangés. Voir la [recette ciblée](verification-livraison.md#dotation-unique-dans-la-participation).

Le bloc personnel **Mon bilan de parcours**, redondant avec l'avancement,
est remplacé par **Les lots à gagner** pour tous les types d'animation. Le
résumé de la dotation reste visible sans ouvrir ce bloc : dans chaque vignette
d'inscription de **Mon carnet**, dans la carte principale de la participation
et dans la fiche publique. **Mes lots** conserve les gains personnels acquis.

| Critère | Comportement observable |
| --- | --- |
| LDOT-01 | La carte montre le total exact des unités prévues et au plus trois lignes publiques de noms/quantités. Un total absent reste inconnu, distinct de zéro ; aucune déduction depuis une page ou les gains personnels. |
| LDOT-02 | Le bloc Les lots à gagner ouvre volontairement les descriptions publiques, leurs quantités et la pagination existante ; aucun appel public par carte du carnet ni lecture du détail avant ouverture. |
| LDOT-03 | Le détail personnel et le tableau groupé portent `apercu_dotation` et `nombre_lots_a_gagner`, bornés et limités aux informations publiques. Aucun nom de gagnant, secret, QR ou consigne privée. |
| LDOT-04 | Pendant l'attente ou une erreur, le résumé principal et la participation restent lisibles. Un détail public retiré n'est jamais présenté comme une dotation vide. Réessai explicite, annulation des lectures obsolètes, clavier et mobile conservés. |

Le backend enrichit le tableau groupé par lecture bornée des animations déjà
autorisées ; il ne multiplie pas les requêtes pour chaque participation.
Le contrat optionnel permet d'afficher « Dotation à préciser » pendant la
livraison producteur/consommateur. Livrer le backend et ses contrats avant le
frontend pour disposer des résumés complets. Aucun nouveau droit, migration,
flag, compteur de stock ni notification ; générateur inchangé car les données
publiques de dotation existent déjà. Les fixtures de recette couvrent la nouvelle
projection. Preuves locales et limites dans le [bilan](verification-livraison.md).

La fin explicite et l'archivage font l'objet d'une
[évolution distincte](fin-animation-archives.md) : une inscription `TERMINEE`
reste dans le carnet jusqu'à `ARCHIVEE`, sans retirer les gains de Mes lots.

## Correctif du 11 novembre 2026 — détection de mise à jour de la PWA ouverte

L'utilisateur signale l'absence de proposition dans la PWA installée depuis
`test-live.localeo.city`. Le HTML public et le service worker consultés portent
la même révision ; la version installée et les journaux du mobile ne sont pas
accessibles. Un angle mort reproductible du client est corrigé : après les
contrôles initiaux ou de reprise, une application laissée ouverte ne recontrôlait
pas périodiquement une publication ou un échec réseau temporaire.

Le watcher d'interface relance une vérification toutes les 60 secondes lorsque
la page est visible et connectée, ainsi qu'au retour du focus, avec le même
plafond d'une vérification par minute entre événements. Il retire ses écouteurs
et son intervalle à la sortie. Aucun polling réseau en arrière-plan caché ou
hors ligne. La visibilité d'une publication reste soumise au CDN et au succès
du téléchargement/installation du worker ; 60 secondes est une cadence de
contrôle, pas une garantie d'activation distante.

La nouvelle version reste proposée selon le cycle existant : consentement de
l'utilisateur avant chargement, possibilité de différer, confirmation avant
perte des saisies de l'onglet, réessai après échec. Une activation depuis un
autre onglet ne recharge pas silencieusement les formulaires ouverts.
Principes LIVE-UX-07/08 : conserver les repères et les saisies pendant l'attente.
Le backend, les droits, le carnet IndexedDB, les abonnements Push, le manifeste,
le scope et la politique de cache publique restent inchangés ; aucun contrat,
schéma, migration, générateur ou nouvelle variable à modifier.

Acceptation : une nouvelle publication est recherchée sans navigation depuis
une fenêtre ouverte ; une erreur réseau transitoire est retentée ; les contrôles
cachés/hors ligne sont suspendus ; l'arrêt du watcher supprime l'intervalle ;
une version disponible demeure facultative jusqu'au geste de l'utilisateur.
Preuves et limites dans le [bilan PWA](verification-livraison.md#correctif-du-11-novembre-2026--détection-des-mises-à-jour-pwa).

## Évolution du 11 novembre 2026 — entrée Live par domaine, E73-EVO-LIVE-DOMAINE

Décision utilisateur : conserver **un seul service et un seul build Marketplace**
pour Coffrets et Live. Le domaine `live.localeo.city` ouvre directement
`/live/carnet` ; le domaine Marketplace conserve son accueil. Cette décision
remplace l'obligation de deux services de E73-EVO-DOMAINES pour cette topologie,
sans modifier la clôture historique E73. Précision utilisateur : rien n'étant
en production, aucune migration ni rétrocompatibilité avec les anciens domaines
ou services n'est exigée pour ce périmètre. La valeur globale de surface reste `COFFRETS` dans
le service commun ; les routes `/live/*` continuent de présenter Live.

**Précision Static Site du 11 novembre 2026** : l'hébergement TEST est statique
et doit le rester. L'entrée est donc aussi résolue côté navigateur, sans imposer
Node, un second service ni une nouvelle variable publique. Les critères LD-06/07
complètent la variante HTTP Node facultative LD-01/02. Cette correction ne migre
aucun domaine ni carnet et ne modifie aucune permission. La reproduction et les
preuves finales figurent dans le [bilan Static Site](verification-livraison.md#correctif-du-11-novembre-2026--entrée-live-sur-render-static-site).

### Critères et conception

| Critère | Comportement et propriétaire | Preuve attendue |
| --- | --- | --- |
| LD-01 | Le serveur HTTP Marketplace lit `LOCALEO_LIVE_ENTRY_HOSTS`, liste facultative de noms DNS exacts séparés par virgules. Vide : accueil Marketplace normal. Une configuration invalide est refusée au démarrage. La clé reste serveur, absente de la configuration publique. | Configuration vide/valide/invalide, domaines multiples, comparaison exacte et normalisation DNS. |
| LD-02 | Pour GET/HEAD sur le chemin `/` d'un domaine déclaré, réponse 302 sans cache vers le chemin relatif fixe `/live/carnet`. Aucun hôte ou chemin de destination n'est repris de la requête. Les paramètres de la racine ne sont pas recopiés ; les liens ciblés utilisent leurs chemins existants. | HTTP réel : Host reconnu, autre Host et ressemblant, port, GET/HEAD, query, méthode non concernée, absence de boucle et d'open redirect. |
| LD-03 | Tous les chemins complets restent servis : `/live/carnet`, animations/inscriptions, lots, récupération, assets, manifeste, worker et routes API. Le domaine Marketplace conserve `/` et son accueil. | Tests serveur et parcours navigateur à deux domaines simulés sur le même processus/build, arrivée au carnet, découverte, lot/inscription et origine conservée. |
| LD-04 | Les templates publics frontend/backend ciblent l'origine Live du service commun ; ses domaines sont autorisés en CORS, en conservant les origines des applications utilisées et l'isolation cookie du portail. Pro reconnaît les QR URL Live de production uniquement avec son autorisation runtime exacte ; TEST refusé en production. | Tests de configuration et reconnaissance QR de Pro ; profils et procédure d'exploitation cohérents avec les producteurs existants. |
| LD-05 | Carnet et permissions Push restent propres à chaque origine, sans copie silencieuse ni nouvelle inscription. Identité, scope et entrée de la PWA existante `/live/` restent conservés ; cette évolution concerne l'entrée `/`. Aucun chantier de reprise ou compatibilité historique n'est ajouté. | Absence de modification du stockage/worker/manifeste et périmètre explicite dans le guide de configuration. |
| LD-06 | Sur Static Site, React reconnaît l'origine exacte du template public `LOCALEO_ANIMATION_PUBLIC_URL_TEMPLATE`, HTTPS ou boucle locale de test. Sur cette origine uniquement, le chemin `/` ouvre `/live/carnet` par remplacement dans l'historique, avant de monter la mise en page Marketplace ou ses trackers. Aucune query ni fragment de la racine n'est recopié. Template absent, invalide, avec credentials ou origine différente : entrée Marketplace normale. | Tests de l'origine exacte, des domaines ressemblants, ports, protocole et configuration absente/invalide ; navigateur sur un serveur statique sans redirection HTTP. |
| LD-07 | Les deux domaines utilisent le même build et la même configuration publique `COFFRETS`. Les chemins complets d'inscription, lot, récupération et leurs capacités ne sont pas interceptés par la nouvelle règle. Un retour arrière après l'entrée Live revient à la page précédente sans rebond par `/`. | Recette mobile et ordinateur, absence de chrome Coffrets à l'arrivée Live, rechargement, retour arrière, liens ciblés et accueil Marketplace ; réponses HTTP 200 normales sur Static Site. |
| LD-08 | Depuis la Marketplace, les commandes « Ouvrir Localeo Live » de l'accueil et « Ouvrir mon espace » du pied de page ciblent directement `/live/carnet` sur l'origine Live du template public. Les liens de découverte d'animations ciblent `/live/decouvrir` sur cette même origine. Aucun domaine n'est choisi par un paramètre utilisateur ; le repli local reste disponible sans configuration. | Vérifier les href et le clic vers le carnet du domaine Live depuis le domaine Marketplace, sur mobile et ordinateur. |

En variante Node, la configuration est bornée à 100 noms DNS de 253 caractères maximum ; la
politique est construite une seule fois au démarrage. L'entrée HTTP Live ajoute une
seule réponse de redirection avant le HTML ; les autres chemins n'ajoutent
aucun saut. Les tests contrôlent ces bornes et la chaîne de redirection.

Le routage appartient à l'adaptateur HTTP pour Node et à l'entrée React pour
le Static Site : aucun nouvel état métier, commande,
droit, contrat API ou calcul de participation. La liste est normalisée une fois
à la création du serveur ; vérification constante par requête, aucune requête
SQL, lecture de carnet ou appel réseau pour décider de la redirection. Les
en-têtes de sécurité habituels restent appliqués en variante Node. L'entrée
statique compare l'origine configurée sans accès réseau, SQL ou lecture de carnet,
et dépend de JavaScript ; aucun 302 ni contrôle d'accès n'est déduit de cette navigation.
Les liens personnels ciblés
de la nouvelle origine continuent d'utiliser leurs routes et capacités actuelles.

### Impacts et réalisation

Spécification et implémentation vérifiées localement. Le [bilan de livraison](verification-livraison.md#évolution--e73-evo-live-domaine-11-novembre-2026)
relie les critères aux preuves et précise les contrôles hébergés restant à effectuer.

| Périmètre | Impact / preuve |
| --- | --- |
| Marketplace | Entrée React et tests navigateur statique, serveur HTTP facultatif, profils communs et README ; aucun nouveau flag UI. |
| Backend | Configuration des templates et CORS documentée ; les producteurs acceptent déjà une origine HTTPS configurable, aucun schéma ni code métier à modifier. |
| Pro | Autorisation de l'origine Live de production au build et tests ; liste runtime exacte. |
| Documentation | Cette spécification, backlog E73, bilan et guide d'exploitation mis à jour ; aucune réorganisation. |
| Données / démonstration | Sans migration ni changement du générateur : aucune donnée, forme de jeton ou permission modifiée. Fixtures synthétiques uniquement. |
| Exploitation | Conserver le Static Site, ses domaines et son fallback SPA ; variables publiques au build puis reconstruction. La clé serveur facultative n'agit qu'avec Node. Recette hébergée et DNS restent distincts des preuves locales ; aucune migration d'ancien domaine exigée. |

## Correctif du 11 novembre 2026 — date dans Mon inscription

Le détail personnel d'une animation affiche **Date d’inscription** dans la
section dépliable **Mon inscription**, avec l'e-mail déjà présent. La valeur
provient uniquement de `inscrit_at` du contrat privé existant ; la date d'ajout
au carnet ne la remplace jamais. L'instant est affiché en date et heure de
Paris, avec la mention du fuseau et une balise `time`. Une valeur absente ou
invalide donne **Date non disponible**. Le rafraîchissement et les refus
d'accès gardent leurs protections existantes.

Principes LIVE-UX-02/05/07/08 : information personnelle regroupée, ouverture
volontaire, clavier et lisibilité mobile. Marketplace seul change son rendu ;
aucune règle métier, API, migration, flag, donnée ou générateur à modifier.
Le producteur backend expose déjà la date d'inscription enregistrée.

Preuves locales (base Marketplace `8ad9b12`, correctif **`6c64ff1`**) : absence reproduite avant
correction dans `test-results/visual-runs/2026-11-11T10-44-13-931Z-jsY7Di/`,
puis **4 scénarios réussis** dans `2026-11-11T10-44-51-420Z-2bOer4/` : tombola
publique à 320 px, chasse à 390 px, passeport à 1 280 px, date absente/invalide.
Navigateur réglé sur Los Angeles, heure de Paris vérifiée en hiver (changement
de jour) et en été, ouverture au clavier et date conservée après actualisation.
Les captures finales de la section complète sont inspectées dans
`2026-11-11T10-45-56-758Z-6U1S1R/` (**3 reprises réussies** des mêmes cas de
rendu). Aucun débordement ni commande de jeu implicite. Les **2 tests Node**
du formateur Paris et le lint des fichiers JavaScript touchés réussissent ;
builds isolés, sans API ni donnée réelle. Recette :

```console
node scripts/run-visual-tests.cjs --port 8195 tests/visual/live-participation-mobile-flow.spec.cjs --grep "Date de mon inscription"
node --test tests/security/paris-dates.test.cjs
node node_modules/eslint/bin/eslint.js src/live/LiveAnimationGame.jsx tests/visual/live-participation-mobile-flow.spec.cjs
```

## Correctif du 11 novembre 2026 — résultat sur la vignette du carnet

**Mon carnet** présente les animations personnelles non archivées et les
coffrets conservés ; les cartes de lots et le filtre Lots sont retirés de cette
vue. **Mes lots** conserve tous les gains, leurs détails, l'acquittement
« J’ai vu ce lot » et le compteur de nouveaux gains. Un lot n'est ni supprimé
ni marqué comme vu lors de ce changement de rubrique. Un ancien lien de filtre
Lots ne doit pas réintroduire les lots ni produire un carnet artificiellement vide.

La vignette de chaque participation donne priorité au `resultat_tirage` personnel
du tableau de bord, avant le statut de qualification :

- `GAGNANT` : trophée accompagné de **Gagnant** ; l'accès au détail de la
  participation reste à sa place. Le gain se consulte dans Mes lots.
- `NON_GAGNANT` : pictogramme de résultat sans gain, accompagné de
  **Vous n’avez pas gagné cette fois-ci**.
- `NON_QUALIFIE` après réalisation : **Hors tirage** ; `REMPLACE`, `ANNULE`
  et `SANS_TIRAGE` restent distincts. Une date annoncée, une clôture ou
  l'absence de récompense dans une fenêtre paginée ne prouve aucun résultat.
- Sans résultat confirmé, les états de participation et de qualification
  existants restent utilisés. Une actualisation échouée signale le dernier état
  connu ; un refus d'accès purge la projection personnelle.

Cette précision complète LS-06/08 et remplace les anciennes compositions
mixtes du carnet concernant les lots. Principes LIVE-UX-01/02/04/05/06/07/08 :
un objet à sa place, résultat explicite par texte et icône, lecture mobile et
accès personnels préservés. Le propriétaire du résultat reste
`resultat_personnel_tirage` dans le domaine backend ; le tableau privé expose
déjà les faits nécessaires, pour Coffrets et tirages libres confirmés.
Marketplace seul change sa présentation. Aucun contrat, règle d'attribution,
migration, flag ou format de démonstration modifié ; aucune reprise de données.

### Preuves du correctif

Base Marketplace `35414d5`, correctif **`8ad9b12`**. La reproduction
Node échoue avant correction sur les lots visibles et la qualification qui
masque le résultat, puis réussit. La revue indépendante du consommateur
confirme priorité du résultat personnel, refus prioritaire, exclusion des lots
avant pagination et maintien des accès et de Mes lots.

La recette synthétique `test-results/visual-runs/2026-11-11T10-29-07-051Z-VYTwEe/`
donne **30 scénarios réussis** (notifications et stabilité du chargement), avec
build isolé, sans API réelle ni fichier d'environnement opérateur. Les captures
`carnet-results-{320,390,1280}.png` montrent Gagnant/trophée et le résultat sans
gain/ticket barré ; la première action reste accessible à 320 px. Le badge,
l'acquittement explicite et l'archivage sont également couverts.

La recette adjacente audit/retours/carnet
`test-results/visual-runs/2026-11-11T10-31-09-405Z-iu7qdK/` conserve **34 réussites
et deux échecs d'attentes historiques** : ancien libellé d'annuaire et favori
encore recherché dans le carnet. Les cibles sont adaptées aux parcours actuels,
puis seules ces deux épreuves sont rejouées avec succès dans
`test-results/visual-runs/2026-11-11T10-37-16-430Z-oTZ152/`. Au total, **66
scénarios distincts validés**, sans modification supplémentaire du bundle
applicatif, identique entre les recettes. Les processus sont arrêtés et les
ports 8192/8193/8194 libérés.

Les **27 tests Node ciblés** du carnet, des dates et des accès réussissent,
puis la suite élargie donne **276 réussites, aucun échec**. Cette suite a
d'abord rencontré sept échecs de fixture VM : `live-personal-refresh.test.cjs`
ne fournissait plus `subscribeSeenRewards` au hook `useLiveRewards`. La
comparaison à HEAD confirme le défaut antérieur, sans dépendance aux sources
du carnet modifiées. La fixture exécute désormais le vrai port `liveRewardSeen`
sur stockage simulé durable et événements ; les assertions vérifient aussi
l'acquittement, sa persistance et l'absence de collecte du lot. Aucun hook ni
assertion métier neutralisé. Traces `security-suite-final.log` puis
`security-suite-repaired.log` dans le run ci-dessus. L'ancienne attente
d'historique après résultat est mise en accord avec le maintien jusqu'à
archivage, en vérifiant aussi le résultat affiché.
Commande de la suite Node élargie : `node scripts/run-security-tests.cjs`.

Le lint ciblé `node node_modules/eslint/bin/eslint.js src tests scripts *.cjs
*.mjs` et le contrôle de diff réussissent. `npm run lint` global reste bloqué
par `EPERM` sur le répertoire local d'artefacts
`output/bum-politique/pytest-approval-1`, sans modification de ses droits ni
ajout d'exclusion au correctif.

Le producteur inchangé est vérifié par **55 tests réussis**, sans base réelle :

```console
py -3.14 scripts/validation/test_isolated.py tests/domain/animation_locale/test_resultats_annonces_tirage.py tests/application/animation_locale/test_tableau_de_bord_live.py tests/api/test_localeo_live_tableau_rappels.py -q --tb=short
```

La vérification de l'environnement TEST après livraison reste à réaliser ;
ces preuves locales ne constituent ni un déploiement ni un tirage réel.

## Correctif du 11 novembre 2026 — messages de l'organisation dans le détail

Une entrée unique **Messages de l’organisation** ouvre directement la liste
filtrée sur l’animation consultée. Elle remplace le lien de réglage des alertes
et l’entrée de nouvelles dupliquée. La liaison personnelle de la participation
est vérifiée avant de permettre l’ouverture ; son échec propose un réessai,
sans changer les choix de messages ni demander de permission navigateur.

LS-04 s’applique dès le premier rendu, en pagination, après erreur et au réessai :
aucun message d’une autre animation ne s’affiche automatiquement. Le vide
indique **Aucun message pour cette animation** ; la consultation ne marque rien
comme lu. Les commandes de lecture existantes et le retour à la participation
exacte restent disponibles. La vue filtrée n’affiche aucune gestion d’activation
des notifications ; la catégorie Animations et les alertes de l’appareil se
gèrent depuis Réglages. La messagerie globale conserve son accès aux réglages.

Principes LIVE-UX-02, 05, 07 et 08 : contenu attendu, une seule entrée, clavier,
mobile et retour prévisible. Correction Marketplace uniquement ; API, règles
de lecture, consentements, migration, flags et générateur sans impact : les
contrats et données existants fournissent déjà la liste filtrée. Les preuves
figurent dans le [bilan](verification-livraison.md).

## Correctif du 11 novembre 2026 — avancement homogène des animations

La frise visuelle de la tombola devient le suivi commun des participations :
**Inscrit → Qualifié → Tirage → Résultat**, pour les tombolas locale/publique,
le passeport et la chasse, y compris ses activités de défi. Elle apparaît une
seule fois dans le bloc principal et remplace le bloc « Qualification à
compléter ». Cette précision étend LS-02 sans changer les règles de qualification.

- Les quatre étapes gardent les mêmes pictogrammes, dimensions et repères
  d'étape courante/acquise. Le détail explicite « À compléter », « À vérifier »,
  « Hors tirage », « Annulé » ou « Sans tirage » selon les faits serveur.
- L'aide de qualification cite les visites du passeport ou l'étape de chasse
  autorisée ; un parcours clôturé ne propose pas une validation impossible.
  Régularisation et absence de tirage restent explicites.
- Les visites tamponnées, le QR, les défis et leurs protections restent en
  place. Aucun second jeu de tampons ni progression déduite de la frise.
- La date annoncée, l'agenda, le résultat confirmé et l'accès aux lots restent
  accessibles au même endroit. Pendant la revalidation ou après une panne,
  l'ancien état est signalé et les actions sensibles attendent confirmation.
  Un refus d'accès retire les données personnelles.

Critères de recette : un seul suivi à quatre étapes pour chaque moteur ; aucun
bloc « Qualification à compléter » ; qualification et gain uniquement confirmés
par le serveur, y compris à 100 % ; statuts terminaux/inconnus distincts ; rendus
320/390/1280 px et texte à 200 %, clavier, retours et fraîcheur des actions.
Principes LIVE-UX-02 à 07 appliqués. Marketplace seul change sa présentation ;
aucun contrat API, migration, flag, règle backend ou format de démonstration
modifié. Les données générées gardent leurs états et leurs accès. Preuves dans
le [bilan de livraison](verification-livraison.md).

## Évolution du 11 novembre 2026 — simplicité, E73-EVO-LIVE-SIMPLICITE

Retours directs après les lots PA : symboles d'animation et de confirmation peu
explicites, bloc « À vous de jouer » redondant, détail tombola trop textuel et
rupture de composition entre les onglets Animations et Commerçants. La demande
autorise leur correction et simplification. Les nouvelles restent strictement
limitées à l'animation consultée, selon la précision utilisateur du même jour.
La clôture historique E73 et les réserves de recette hébergée sont conservées.

### Décisions et critères observables

| Critère | Comportement attendu | Preuve prévue |
| --- | --- | --- |
| LS-01 | Ticket ajouré pour la tombola, livret pour le passeport, personne pour la participation, coche cerclée pour une confirmation. Magasin réservé au commerce/visite ; trophée réservé au gain. Icônes accompagnées d'un libellé, mêmes traits et alignements. | Rendu des cartes, découverte et confirmations à 320/390 px ; noms accessibles et cas sans confirmation. |
| LS-02 | Le détail tombola montre un seul workflow Inscrit → Qualifié → Tirage → Résultat. Étape courante et étapes acquises sont distinguées par forme, icône et libellé, pas uniquement par couleur. Le dernier état devient Gagnant ou Non gagnant uniquement sur résultat confirmé. | Projections non qualifiée, qualifiée/en attente, gagnante, non gagnante, hors tirage, annulée et inconnue ; revalidation/refus. |
| LS-03 | Le PIN devient un accès compact et volontaire ; ses explications se déplient. Les préférences de messages deviennent un contrôle secondaire court, avec consentement et retrait explicites. Le détail participation n'affiche plus les alertes de l'appareil, qui restent dans Réglages. | Ouverture/fermeture du PIN, contrôle de fraîcheur, autorisation/retrait/échec de préférence et absence de modification implicite. |
| LS-04 | « Messages de l’organisation » ouvre uniquement les messages de cette animation, dès le premier rendu et lors de la pagination ; retour vers la participation d'origine. Un vide ou un échec ne bascule pas sur les nouvelles globales ni vers la gestion des notifications. | Deux animations ayant des messages, entrée ciblée/retour/pagination et absence de fuite d'un ancien contexte. |
| LS-05 | Découvrir conserve son en-tête, sa sélection communale et ses onglets quand l'habitant passe à Commerçants. Seul le contenu sous les onglets change. Le périmètre réellement recherché reste explicite, y compris en entrée directe et avec plusieurs communes suivies. | Changement d'onglet et retour mobile, commune/périmètre stable, filtres et liens directs, attente/erreur sans disparition du shell. |
| LS-06 | Suppression du bloc autonome « À vous de jouer » / « Ma prochaine action » dans Mon carnet. Chaque objet garde son action à sa place. Dans Mes lots, le titre devient « Lots à utiliser » et les gains restent accessibles. | Carnet rempli et vide, actions des objets/retours/filtre, lots disponibles et aucune action dupliquée en bandeau. |
| LS-07 | Le passeport fusionne progression et visites dans un seul bloc : un compteur confirmé et une seule collection de tampons liés aux commerçants, avec leurs noms, états et dates disponibles. Le QR reste prioritaire et le lien vers les commerçants est intégré au bloc principal, sans section isolée. | Passeport partiel/terminé/inconnu, tampons non dupliqués, ouverture d'une visite, QR et annuaire puis retour. |
| LS-08 | Les animations du carnet sont les inscriptions personnelles aux animations non archivées par l’organisateur. Clôture, annulation, fin de parcours ou tirage terminé ne retirent pas la vignette ; leur état reste explicite et les actions respectent les droits et fenêtres backend. Seul `ARCHIVEE` retire l’animation de cette vue sans supprimer les accès ni les gains. Favoris et simples suivis publics restent dans Découvrir. L'état de participation, les tampons et le cycle de l'animation sont distincts ; aucun archivage n’est déduit d’une date, d’une panne ou d’une projection absente. Précision utilisateur du 11 novembre 2026, remplaçant le filtre antérieur « non clôturées ». | Clôturée avec résultat gagnant/non gagnant, annulée, parcours terminé, archivage confirmé au rafraîchissement et cache local ; ancien serveur/échec sans faux archivage ; favoris exclus, gains et accès conservés après archivage. |
| LS-09 | Chaque lot propose « Voir l’animation », vers la participation exacte lorsqu'elle est connue, avec retour au contexte Mes lots. Consignes et accès au bon restent disponibles. | Plusieurs participants de la même animation, lien public de repli, retours/focus/pagination et absence de capacité dans l'URL de navigation. |
| LS-10 | Chaque vignette d'animation du carnet propose ses nouvelles et un compteur exact des nouvelles non lues lorsqu'il est disponible. L'ouverture ne montre que cette animation. Marquer un message ou les messages affichés comme lus met à jour le compteur après confirmation serveur ; un échec conserve le non-lu et permet de réessayer. Un compteur inconnu n'est pas présenté comme zéro. | Deux animations et deux installations, pagination au-delà de 25, droits révoqués, lecture répétée/échouée et retour au carnet ; budget de requêtes borné par page. |
| LS-11 | Le menu bas Mes lots indique les gains disponibles encore non vus sur cet appareil. « J’ai vu ce lot » acquitte explicitement un gain, décrémente le badge et mémorise ce repère après stockage réussi. Ouvrir la liste, une animation ou les consignes ne vaut pas acquittement. Ce geste n'utilise ni ne remet le lot. | Deux gains puis décrément unitaire, rechargement, nouvel onglet, stockage refusé, nouveau gain ultérieur, pagination et accès refusé ; nombre partiel ou indisponible signalé honnêtement. |
| LS-12 | Le menu secondaire propose le libellé exact « Retrouver mon carnet » et ouvre le parcours de récupération existant ; le retour conserve le point d'entrée. | Menu depuis Carnet, Lots et Découvrir, ouverture et retour mobile/clavier. |
| LS-13 | Une date de tirage annoncée par l'organisateur apparaît directement dans la vignette du carnet, avec repère calendrier et date/heure de Paris. Elle reste visible avant qualification, sans promettre une participation au tirage. Un tirage réalisé ou annulé ne conserve pas une annonce à venir ; une date passée seule ne vaut jamais résultat. L'ajout ne masque pas l'action de la première vignette derrière le menu à 320×568. | Annonce qualifiée/non qualifiée, changement/retrait de date, résultat/annulation, date absente/invalide, état local périmé, rendu mobile et absence de lecture détail par carte. |

Le workflow présente les états existants : `NON_QUALIFIE` après un tirage est
« Hors tirage », jamais « Non gagnant » ; annulation, remplacement et absence de
tirage restent distincts. Une collection complète, un chargement ou un accès
local ne confirme ni qualification ni gain. Les anciennes attentes de bandeau
prioritaire PA/CB et du magasin comme symbole de passeport sont remplacées par
LS-06 et LS-01 ; leurs preuves historiques ne sont pas réécrites.

### Impacts et responsabilité

Marketplace présente les projections backend, conserve les accès,
les refus, l'idempotence et le consentement. Backend ajoute au tableau de bord
privé `statut_animation` (statut du domaine) et `nouvelles_non_lues` (compteur
autorisé par animation). Les champs sont additifs et facultatifs : null ou absent
signifie inconnu. Le compteur est groupé pour la page, jamais une requête par
carte. Les lectures utilisent les reçus existants de la messagerie ; aucune
nouvelle transition de participation ou de remise. Le repère « vu » d'un lot
est un état d'interface local distinct, conservé dans IndexedDB et synchronisé
entre vues/onglets après écriture réussie. Projet porte cette spécification,
la [conception §16](localeo-live-adhesion-conception.md#16-simplicité--e73-evo-live-simplicite),
les principes et le bilan. Pas de migration, flag ou nouvelle donnée de
démonstration : les faits déjà générés alimentent les projections, et les
fixtures de tests couvrent les nouveaux états de lecture. Le contrat OpenAPI
canonique est régénéré depuis le backend. Animation et Pro ne consomment pas
ces champs privés et ne sont pas modifiés. Livrer le backend puis Marketplace ;
l'ancienne API reste lisible avec états et compteurs à vérifier.
Aucun appel métier réel ni activation Analytics. Validation
locale puis recette de l'environnement déployé distincte ; aucun commit,
push ou déploiement implicite. Principes LIVE-UX-01/02/04/05/07/08/10 appliqués.

## Évolution du 10 novembre 2026 — participation, E73-EVO-LIVE-PARTICIPATION

Demande : mettre en œuvre les huit lots du plan accepté après l'audit UX en
conversation (source Marketplace `0a327a2`, parcours locaux avec API simulée).
Cette extension conserve la clôture historique E73, les critères antérieurs et
le suivi des réserves PM-R06/LA-16/LP (PM-R06 corrigé localement au lot 5).
Les résultats propres à chaque lot sont dans le
[bilan](verification-livraison.md#évolution--e73-evo-live-participation-10-novembre-2026),
les choix techniques dans la [conception](localeo-live-adhesion-conception.md#15-participation--e73-evo-live-participation).

Les publics sont l'habitant nouveau, l'habitant revenant avec ses accès et
l'habitant ayant perdu son carnet local. Aucun compte habitant n'est créé.
Téléphone obligatoire pour l'inscription classique, tombola publique par e-mail
seul ; récupération des participations et lots associés par vérification e-mail,
coffrets par les accès et la récupération déjà disponibles.

| Lot / critères | Comportement observable et refus significatifs | Preuves prévues |
| --- | --- | --- |
| 0 — PA-00 | Chaque constat du rapport est relié ci-dessous à une cible, un propriétaire, une preuve et ses impacts ; aucun ancien bilan n'est requalifié | Contrôles documentaires et revue de traçabilité |
| 1 — PA-01 | Carnet, Découvrir, lots, inscription et récupération partagent typographie Pro, sections blanches bordées, action verte, navigation active cohérente ; états d'alerte gardent texte et repère | Captures 320/390/1280, contraste/focus et texte 200 % |
| 1 — PA-02 | Magasin = passeport, parcours = chasse, boussole = Découvrir, épingle = localisation ; noms accessibles incluent « Messages » et « Garder » ; tampons compacts lisibles sans détails parasites | Vérification des moteurs, clavier et noms accessibles |
| 2 — PA-03 | Après ajout confirmé, présenter l'objet exact et l'action « Ouvrir mon passeport », « Commencer mon parcours », « Voir mon ticket » ou « Ouvrir mon coffret », puis « Voir mon carnet » ; installation facultative secondaire | Inscription classique jusqu'au détail personnel et retour carnet ; deux participants d'une même animation |
| 2 — PA-04 | Le retour annonce la destination réelle et conserve le contexte ; anciens liens ciblés et anciennes listes restent servis ; aucune capacité dans les métadonnées de navigation | Liens directs, retour navigateur, détours messages/lots |
| 2 — PA-05 | Tombola : « Inscription enregistrée » confirme la participation ; le prochain geste explique l'accès par le lien e-mail sans présenter un ticket local inexistant | Succès et réouverture, e-mail différé, préférence facultative |
| 3 — PA-06 | Lecture d'accès échouée temporairement : « Réessayer la vérification » réutilise l'accès en mémoire, sans inscription ; refus/expiration n'offrent pas d'action protégée ; erreur de stockage conserve une reprise locale distincte | 503 puis succès, 403, double clic, navigation pendant attente, stockage refusé |
| 3 — PA-07 | `/live/coffrets/ajouter` sans identifiant présente un guide utilisable : lien personnel récent, sauvegarde du carnet, émetteur ; renvoi disponible seulement avec identifiant connu | Entrée générique depuis récupération/lot, lien valide/incomplet, retour ; aucun renvoi inventé par e-mail seul |
| 4 — PA-08 | Première arrivée : invitation brève « Des animations près de chez vous. Un carnet pour suivre vos aventures. », commune/GPS volontaire, recherche et favoris visibles | Arrivée sans commune à 320/390 et bureau, état vide/erreur |
| 4 — PA-09 | Carte : identité, aperçu adapté au moteur, bénéfice réel, date/condition essentielle avant action ; « Voir le parcours », « Découvrir la chasse », « Voir la tombola » ; garder/partager restent secondaires | Trois moteurs, avec/sans flyer, conditions d'achat, inscription fermée ; une carte sur bureau |
| 4 — PA-10 | Catalogue/recherche exposent un aperçu public borné de dotations, compatible avec anciens clients ; aucune identité de gagnant/accès ni requête détail par carte ; absence de nom = repli honnête vers nombre/nature connus | Producteur, contrat, consommateur, refus d'exposition privée et budgets N/10N |
| 5 — PA-11 | Carnet : prochaine action confirmée dominante, objets actifs puis historique ; vide confirmé propose d'abord « Découvrir les animations », puis « Déjà participé ? Retrouver mon carnet » | Vide/rempli/partiel/indisponible, filtres, reprise exacte, mobile |
| 5 — PA-12 | Détail personnel : consulter les étapes déjà autorisées/validées et les informations utiles ; un compteur agrégé ne permet pas d'inventer un commerce ou de dévoiler une étape future | Passeport/chasse, zéro/partiel/terminé/inconnu, clavier et refus |
| 5 — PA-13 | Lots : gain/état/retrait avant détails ; chaque ouverture revient au contexte ; célébration seulement après reçu de validation, jamais au rechargement, compatible mouvement réduit | Bon/coffret/lot libre, détails volontaires et revalidation, confirmation puis rechargement |
| 6 — PA-14 | Mesurer entrée/catalogue/détail/formulaire/inscription confirmée/ajout/étape confirmée/lot ouvert avec taxonomie fermée ; aucun token, e-mail, identifiant métier ou URL personnelle | Tests de politique Analytics et événements de parcours |
| 6 — PA-15 | Première participation observée = visites connues sans accès de participation stocké initialement avec inscription serveur confirmée / visites connues sans accès de participation stocké initialement ayant affiché une entrée Live ; état illisible exclu et suivi séparément. Ce proxy par appareil ne certifie ni validité de tous les anciens accès ni première participation de la personne | Déduplication des succès/reprises, statut initial vide/présent/inconnu, segments programme/vide/sans commune |
| 6 — PA-16 | Identité éphémère par visite ; consentement, retrait et suspension Analytics inchangés ; aucune collecte activée par cette livraison | Tests de transport bloqué et absence de persistance de suivi |
| 7 — PA-17 | Recette intégrée 320×568, 390×844, 1280, clavier/texte 200 %/mouvement réduit : succès, incomplet, lent, erreur, refus, stockage, liens directs et retour | Suites ciblées, revue visuelle et preuves par lot ; corrections des deux sélecteurs obsolètes de choix de commune |
| 7 — PA-18 | Livraison reproductible par dépôt, contrats et migrations identifiés, procédure de retour et scénario humain six personnes préparés ; recette humaine/hébergée non confondue avec tests locaux | Bilan, versions, commandes/résultats et limites d'activation |

### Impacts et invariants de cette extension

Le domaine backend reste propriétaire de la participation, de la validation et
des droits de lots. Ces lots modifient leurs projections et leur présentation,
sans nouvelle transition, attribution ou validation. Les reprises ne relancent
pas les commandes ; les accès sont conservés uniquement dans leur stockage
personnel existant et nettoyés des URL conformément au contrat actuel.

| Périmètre | Responsabilité / impacts |
| --- | --- |
| Marketplace/Live, lots 1–7 | Présentation, contexte de retour, reprise, instrumentation fermée et tests simulés ; aucun nouveau droit ni compte |
| Backend, lot 4 | Projection publique bornée catalogue/recherche, dépôt de lecture groupé et tests isolés ; pas de modification d'inscription ni de schéma métier anticipée |
| Projet, lots 0–7 | Sources présentes, principes UX, contrats générés réellement modifiés, exploitation et bilan |
| Animation / Pro | Contrats embarqués régénérés et tests de consommateurs ; aucun parcours de gestion modifié. La régénération Pro rattrape un instantané ancien ; l'écart historique est décrit au bilan |
| Démonstration | Fixtures de parcours et de dotation publique ; pas de nouveau champ métier requis par le générateur, ni génération sur environnement réel |
| Exploitation | Commits locaux autorisés par lot ; aucune activation Analytics, migration de données ou publication implicite. Capacité hébergée et test humain à réaliser séparément |


**E73-EVO-LIVE-ICONOGRAPHIE — 10 novembre 2026** : spécification puis réalisation
des dix recommandations IA du [rapport iconographie et respiration](../../comptes-rendus/audits/marketplace/localeo-live-iconographie-aeration-mobile-2026-11-10.md).
Critères E73-IA-01 à 10 en fin de document ; preuves propres au bilan, clôture
historique et réserves PM/LA-16/LP conservées.

Le complément **E73-EVO-LIVE-PARCOURS-MOBILE** du 10 novembre 2026 intègre
le rapport participation/lots/découverte et la référence visuelle Localeo Pro.
Les **neuf critères PM-01 à PM-09** en fin de document précisent les parcours
déjà corrigés dans Marketplace `b9fb30d`. Recette déployée, téléphone physique
et axes complémentaires restent suivis séparément dans le bilan.

Le complément **E73-EVO-LIVE-CARNET-BORD** du 9 novembre 2026 applique les neuf
retours de l’audit mobile sur demande d’implémentation complète. Il remplace
CN-D01 par **Mon carnet / Mes lots / Découvrir**. Critères CB01 à CB09 en fin de
document ; preuves propres au bilan, sans rouvrir la clôture historique.

Les [principes directeurs UX de Localeo Live](../../produit/design/marketplace/live/principes-ux.md)
s’appliquent au cadrage, à la conception et à la revue des évolutions de cette
expérience. Ils pérennisent le carnet de bord digital et la collection visuelle
des acquis ; les critères datés ci-dessous portent leurs comportements précis.

Le complément **E73-EVO-LIVE-TAMPONS** du 9 novembre 2026, en fin de document,
ajoute le suivi immersif demandé : carnet de tampons, progression réelle et
prochaine action. Il étend CN-04/05/14 sans changer les règles de validation.

Le complément du 9 novembre **E73-EVO-LIVE-CARNET**, en fin de document,
intègre l’audit PDF sur le carnet personnel unifié. Sa préparation documentaire
est distincte des réalisations LA/LH/FD et conserve la clôture historique E73.

Évolution **E73-EVO-LIVE-UNIQUE**, demandée le **30 octobre 2026**.
L’epic 73 est **Terminée techniquement le 1er novembre 2026**, selon
E73-DEC-CLOTURE-TESTS et le [bilan de clôture](verification-livraison.md).
Les 63 critères initiaux et leurs résultats de recette restent conservés ;
les critères initiaux de cette évolution sont complémentaires et inclus dans cette revue.
Les évolutions datées après la clôture ont leurs propres preuves : notamment
**E73-EVO-LIVE-ADHESION du 7 novembre 2026**, implémentation et vérification locales
suivies dans le [bilan](verification-livraison.md).

## Décision et comportement attendu

En tant qu'habitant, découvrir les animations des communes choisies, s'inscrire
et retrouver ses participations dans un seul espace, Localeo Live, à
`https://animations.localeo.city`. En TEST : `https://test-animations.localeo.city`.
Le portail organisateur reste `gestion-animations.localeo.city`.

Cette décision remplace la surface publique marketplace Animation mise en place
par E73-EVO-DOMAINES et E73-EVO-UX-PUBLIC. Elle conserve le domaine décidé, les
données et les règles métier. Le même dépôt `localeo-marketplace` fournit Live
et Coffrets, sur leurs services respectifs ; aucun nouveau référentiel ni dépôt.
`LOCALEO_PUBLIC_SURFACE=ANIMATION` désigne désormais l'entrée Live. L'ancien
paramètre `surface=animations` ouvre aussi la transition vers Live.

**Arbitrage confirmé par l'utilisateur le 30 octobre : aucun nouveau compte
habitant.** Les communes sont mémorisées sur l'appareil ; leur association à un
compte ne s'applique que si un mécanisme existant la permet. L'installation
anonyme Live n'est pas un compte. Aucune synchronisation de compte n'est ajoutée.
Les contrôles existants des liens personnels, QR, PIN et WebAuthn restent en place.

Hors périmètre initial : refonte Coffrets, changement des règles d'animation,
catalogue ou base de participations distincts et recommandations personnalisées.
Le complément **E73-EVO-LIVE-ACCUEIL-RAPPELS** ci-dessous ajoute l'accueil
personnel et deux rappels facultatifs ; il remplace l'exclusion initiale des
nouvelles notifications pour ces deux seuls usages.

## Parcours et priorité mobile

### Évolution du 3 novembre 2026 — continuité habitant (E73-EVO-LIVE-CONTINUITE)

L'audit produit et sa mise en œuvre sont demandés le 3 novembre 2026. Cette
évolution conserve la clôture historique E73 et le choix sans nouveau compte.
Elle couvre les critères complémentaires suivants ; les preuves exécutées
sont consignées dans le suivi de réalisation, distinctes des tests prévus ici.

| Critère | Comportement attendu | Preuves prévues |
| --- | --- | --- |
| LC01 | Une liste de participations vide propose de retrouver une inscription existante, avec lien personnel ou restauration du carnet ; aucune recherche publique par adresse e-mail ne révèle les inscriptions. | Navigateur : nouvel appareil, lien absent/invalide, récupération et sauvegarde. |
| LC02 | Le scan du lieu possède un décodage de secours indépendant de BarcodeDetector et une alternative utilisable sans caméra ; le QR personnel et le PIN commerçant gardent leurs rôles distincts. | Décodeur, caméra indisponible, photo et QR invalide. |
| LC03 | Le domaine distingue tirage en attente, effectué avec gain, effectué sans gain et annulation ; l'interface ne déduit jamais un résultat de l'absence de lot. | Domaine, API personnelle, affichage de chaque état. |
| LC04 | Le badge reflète les non-lus autorisés, sans acquittement à l'ouverture ; le retour dans Live actualise le compteur. | Pagination, lecture, fermeture sans lecture et retour au premier plan. |
| LC05 | Les choix des nouvelles dans Live restent accessibles sans Push ; autorisation de l'appareil et accord organisateur restent distincts, facultatifs et révocables. | Push refusé/non compatible, réglages et retrait d'accord. |
| LC06 | L'accueil présente une action prioritaire et un résumé compact des nouveaux gains, messages et résultats disponibles, fondés sur les données personnelles autorisées. | États vide/erreur/partiel, absence de compteurs inventés et mobile. |
| LC07 | Les campagnes peuvent guider vers la participation ou les lots du destinataire sans conférer un accès nouveau ; l'absence d'accès utilise la récupération existante. | Destinataires distincts, accès révoqué, liens personnels et refus. |
| LC08 | Le centre propose réessai, filtre des non-lus et sélection d'une animation ; une importance n'est présentée que si elle est explicitement fournie. | Échec initial, filtres/pagination et lectures conservées. |
| LC09 | Les états bloquants proposent une aide contextualisée, avec coordonnées publiques autorisées lorsqu'elles existent et une procédure explicite sinon. | Aucun contact inventé, contexte du lot/animation et mobile. |
| LC10 | Le lieu actuellement accessible propose un itinéraire si son adresse est connue ; aucune étape future cachée n'est révélée. | Parcours chasse/passeport, adresse absente et lien encodé. |
| LC11 | La découverte propose recherche, filtres et sélection « Pour plus tard » sur l'appareil, distincte d'une inscription ; le partage ne contient que l'URL publique. | Recherche bornée, pagination, stockage refusé, partage sans token. |
| LC12 | Une date de tirage planifiée reste informative, ne déclenche pas de tirage et ne confirme pas de gain ; Live la présente seulement si elle existe et permet son ajout volontaire à l'agenda. | Configuration autorisée, date invalide, [clôture anticipée](#e73-evo-tirage-cloture-anticipee), concurrence, API, affichage/repli et agenda sans donnée personnelle. |

Les célébrations reposent uniquement sur une étape réellement validée ou une
qualification confirmée. Elles respectent la réduction des animations et ne
bloquent pas l'action suivante. Les filtres locaux portent explicitement sur
les animations chargées ; une suite disponible reste accessible même si aucun
élément chargé ne correspond. Les favoris enregistrent des références publiques,
sans token ni duplication de participation. Les messages et états personnels
restent hors cache public. La livraison coordonne producteurs backend et Live ;
la saisie de date et les actions organisateur impliquent aussi leur consommateur
de gestion. La revue de contrats et les tests isolés ne valent pas recette de
Push réel, de caméra physique ou étude auprès d'habitants.

L'annonce de tirage est modifiable depuis Animation et le suivi ERP par un
gestionnaire autorisé, avec version attendue et clé d'idempotence. La date doit
être future et suivre la [borne applicable selon la clôture](#e73-evo-tirage-cloture-anticipee).
Le gestionnaire peut retirer l’annonce.
Le domaine interdit la modification après réalisation/confirmation ou annulation
du tirage, ou lorsque l'animation est annulée ou archivée. Le fichier d'agenda contient uniquement
le titre et la date annoncée, sans accès personnel ni alarme imposée. Il ne se
met pas à jour automatiquement : cette limite est indiquée lors du téléchargement.

Navigation basse initiale : **Découvrir**, **Mes participations**, **Mes communes**.
Le complément Accueil/Rappels remplace le premier libellé par **Accueil**, sans
changer son URL `/live/decouvrir` ni supprimer la découverte publique.
Depuis le correctif du **31 octobre 2026**, la navigation comporte quatre entrées,
dans cet ordre : **Accueil**, **Mes participations**, **Mes lots**, **Mes communes**.
**Mes lots** ouvre directement `/live/lots` avec son propre titre de page et
remplace le sous-onglet du carnet. La destination reste active dans le détail
d'un bon ; les URL personnelles et les accès enregistrés sont conservés.
Découvrir présente les animations publiques **En ce moment** et **Prochainement**.
Une fiche montre titre, commune, dates, description, conditions et action autorisée.
Sa présentation sert l'entrée dans le jeu : type d'animation, **Votre défi** et
action de participation précèdent les textes détaillés. Pour un passeport
explicitement identifié, un objectif de validations positif configuré est mis
en chiffres ; tombola et chasse conservent des invitations adaptées à leur type.
Un type inconnu reste générique. Aucun avancement personnel, classement ni gain
n'est déduit de cette fiche publique. Les compteurs de `dynamique` connus sont
accompagnés de pictogrammes, avec une mention de dotation totale pour les lots.
Les récompenses et adresses participantes restent consultables avec leurs liens
existants. Description, conditions et règlement sont accessibles dans des volets
ouvrables, avec raccourcis depuis l'en-tête. Les actions d'inscription, de reprise
et de récupération gardent leurs autorisations et leur contexte de provenance.
Les cartes et l'en-tête de fiche reprennent exclusivement l'image personnalisée
configurée dans **Flyer**, lorsqu'elle existe et que le serveur l'autorise.
Sans image, après retrait ou si elle ne charge pas, le contenu reste lisible
sans illustration de remplacement ni colonne vide. La couverture du jeu et
les illustrations de ses étapes ne servent pas de repli. Voir le
[contrat Flyer](flyers-contextualises.md#règles-de-conception-et-contrats).
L'inscription réutilise le formulaire existant sous `/live/animations/:id/inscription`.
Les participations et lots personnels conservent leurs accès dans le carnet.

Harmonisation du **3 novembre 2026** : la page personnelle ouverte par
**Commencer mon parcours** ou **Reprendre mon parcours** reprend les surfaces
arrondies, pictogrammes et commandes de retour/actualisation de Live. Le titre,
le nombre réel d'étapes terminées et la qualification fournie par le serveur
forment un aperçu commun ; l'étape active et son action précèdent les options.
**Mon inscription** et **Messages de l'organisateur** sont des volets secondaires
accessibles au clavier. Une décision de consentement non confirmée ouvre
automatiquement son volet, y compris après rechargement, sans renvoi implicite.
L'adresse absente reste explicitement indiquée dans le volet d'inscription.
Les thèmes configurés du jeu et des étapes restent prioritaires ; sans couleur
de surface explicite, leur fond sert de repli pour préserver le contraste.
Le scan du lieu, le QR personnel, le PIN, les gains et la satisfaction gardent
leurs composants et autorisations. Aucun score ni illustration fictifs ajoutés.

Complément du même jour : l'actualisation utilise une icône seule, placée sur
la même ligne que le titre (participations, parcours, bon et en-têtes existants).
Sa cible tactile reste de 44 px, avec nom accessible, infobulle, focus visible
et état de chargement. Le titre peut revenir à la ligne sans repousser l'icône
en dessous. Les actions explicites de réessai après erreur gardent leur texte.

Conception mobile d'abord : écran de référence 320–390 px, pas de débordement
horizontal, champs à 16 px, actions tactiles d'au moins 44 px, navigation à portée
du pouce et marge de sécurité PWA. Pas d'accueil marketing avant les tâches.
États de chargement, vide, erreur, stockage refusé et réseau indisponible explicites.
Le clavier, le focus, le texte agrandi à 200 % et la réduction des animations
restent utilisables. Les libellés de navigation peuvent revenir à la ligne.

Précision UX mobile du **31 octobre 2026** : Live privilégie les interactions
et la progression réelle. Sur la fiche publique, l'action principale unique
(inscription ouverte ou accès aux participations existantes) reste accessible
pendant le défilement sur téléphone, au-dessus de la navigation basse. Sa
position suit la hauteur réelle de cette navigation, y compris avec du texte
agrandi ; un espace est réservé pour accéder au bas de la page. Sur un écran
de faible hauteur, l'action reste dans le flux pour préserver la lecture.
Les raccourcis vers lots, adresses et conditions précèdent les informations
détaillées. La récupération est nommée **Retrouver mon inscription**, distincte
de l'inscription ; les accès personnels et le contexte de provenance sont conservés.

L'accueil conserve une priorité dominante et deux suivantes compactes, avec
anneaux, étapes restantes et actions de reprise. Un raccourci **Les défis locaux**
permet de rejoindre le programme sans parcourir ces priorités. Le résumé
**Mes communes** affiche son compteur puis **Choisir une commune** : les liens
individuels et la modification se déplient à la demande, sans repousser le
catalogue derrière dix communes. La sélection initiale, lorsqu'elle est vide,
conserve la recherche et la géolocalisation volontaire.

**Mes lots**, complété à la demande du **3 novembre 2026**, réunit désormais
les **coffrets, bons numériques et lots libres** gagnés via les participations
auxquelles l'installation possède un accès personnel valide. Cette demande
remplace la restriction antérieure aux seuls bons enregistrés sur l'appareil.
Les gains à utiliser, activer ou retirer et les gains en préparation précèdent
l'historique replié **Déjà utilisés ou retirés**, qui contient aussi les lots
expirés, annulés, refusés ou remplacés. L'état provient du serveur : un coffret
envoyé ne vaut pas coffret consommé, une remise libre doit être explicitement
déclarée, une qualification ne vaut pas attribution.

Pictogrammes par nature, compteurs des éléments affichés, cartes de récompense
et actions larges permettent une lecture rapide. **Nouveau** signifie que le
gain n'a pas encore été consulté sur cet appareil ; le clic sur sa consultation
ou l'ouverture de ses consignes mémorise seulement son identifiant localement.
Ce repère ne vaut ni retrait, ni consommation, ni écriture métier. Il reste
indépendant de l'état serveur et n'est pas affiché sur les gains historiques.

Les bons ajoutés localement restent visibles même sans suivi de participation.
Ils portent **Dernier état connu**, vérifié à l'ouverture du bon exact. Une
attribution serveur et un bon local de même identifiant ne sont affichés qu'une
fois, avec l'état serveur prioritaire. La liste ne délivre aucune capacité
personnelle : sans accès au bon enregistré, **Voir mon lot** reprend la
participation personnelle et son parcours existant. Le stockage du carnet
et la récupération par e-mail restent explicites.

**Mes prochains tirages** présente uniquement les participations explicitement
qualifiées par le moteur, dans le périmètre autorisé et encore en attente de
tirage selon la projection serveur. Aucun classement ni chance de gain n'est
inventé. Le modèle actuel ne prévoit pas de date de tirage planifiée :
**Date à annoncer** est affiché, sans utiliser la date de fin de l'animation
comme date de tirage. Les résultats gagnés ne sont jamais déduits d'un parcours
terminé à 100 %.

Gains et tirages possèdent des paginations indépendantes. Les compteurs restent
ceux des éléments affichés, sans promettre un total global. Une page de
tirages filtrée peut être vide tout en offrant une suite. Une panne laisse
les bons enregistrés accessibles et propose un réessai explicite, sans effacer
le carnet. L'actualisation garde son icône dans la ligne du titre.

La recherche ajoute ou retire des communes sans changer les inscriptions. Une
commune partagée par URL constitue un contexte de consultation : son ouverture
ne modifie pas silencieusement les communes suivies. Le suivi exige une action.

**Mes communes** privilégie les repères graphiques : nombre de communes suivies
sur ce navigateur, pictogramme de localisation, nom, code postal disponible et
état de suivi. Chaque commune propose **Voir les animations**, avec un retrait
secondaire nommé explicitement pour les lecteurs d'écran. Recherche et
**Autour de moi** sont regroupés ; les détails d'utilisation de la position
restent accessibles à la demande. Le compteur ne représente ni un nombre
d'animations ni un score : la borne reste de dix communes. Aucune carte, photo
ou statistique territoriale n'est inventée. La même présentation sert la page
dédiée et la sélection initiale intégrée à Découvrir, avec états vide et erreurs.

## Audit d’usage du 1er novembre 2026 — habitant peu familier du numérique

L’audit expert parcourt la découverte, le choix d’une commune, l’inscription,
la reprise d’un accès personnel et les lots sur téléphone. Il conserve le Live
immersif existant : repères visuels et actions de participation avant les
explications secondaires. Il ne constitue pas un essai avec de vrais habitants.

| Situation | Obstacle constaté | Comportement corrigé |
| --- | --- | --- |
| Recherche de commune indisponible | « Réessayez » sans moyen de relancer le même texte | Bouton **Réessayer la recherche**, saisie conservée et aucune sélection automatique |
| Lien communal invalide | **Choisir une commune** efface le contexte sans ouvrir le choix lorsque des communes sont déjà suivies | Accès réel à **Mes communes**, sans modifier la sélection enregistrée |
| Programme vide après sélection | Le bandeau demande encore de choisir une commune | Chargement, vrai vide et indisponibilité distingués ; **Modifier mes communes** sur le vrai vide, réessai sur panne |
| Détail personnel en panne | Le retrait du carnet est l’action proposée dans l’erreur | **Réessayer** reprend le même accès ; conservation locale expliquée, retrait secondaire dans les options |
| Fiche publique ouverte directement | Le retour aux animations mène au carnet personnel | Retour par défaut à la découverte ; provenance et retour contextuel existants prioritaires |
| Navigation avant inscription | **Mes participations** apparaît active sur une fiche publique | Fiche et inscription restent rattachées à **Accueil** ; les accès personnels, ajouts au carnet et lots conservent leur rubrique |
| Retrouver une inscription | Titre « Ajouter une inscription » et nouvelle inscription en concurrence avec la récupération | Titre **Retrouver mon inscription**, e-mail et action principale uniques ; nouvelle inscription sous **Pas encore inscrit ?** |
| Suite de récupération par e-mail | Étape suivante peu explicite | **Vérifiez votre boîte e-mail**, courriers indésirables, ouverture du dernier lien puis ajout au carnet ; réponse conditionnelle conservant la confidentialité |
| Inscription refusée ou non confirmée | Champs requis peu explicites et erreur éloignée du focus ; action identique avant/après réponse incertaine | Quatre champs obligatoires annoncés, notifications **Facultatif**, erreur focalisée, **Réessayer la même inscription** sans nouvelle clé ni modification du corps conservé |

Principes retenus : une tâche et une action principale identifiables, mêmes
termes que la navigation, textes courts donnant une prochaine action réelle,
saisies préservées après erreur et retrait séparé de la reprise. La fermeture
rend le focus au déclencheur ; **Utiliser une autre adresse** revient au champ
e-mail. Mobile, clavier et texte agrandi restent utilisables. Le GPS et
l’installation de l’application restent facultatifs ; aucun compte habitant
ni nouvelle étape de connexion n’est ajouté.

L’interface possède ces corrections de présentation. Règles d’inscription,
participations, consentements, tokens et contrats restent dans leurs producteurs
existants ; aucune donnée ni migration n’est créée. Les preuves locales et les
limites de l’audit figurent dans le [suivi d’implémentation](suivi-implementation.md).

## Audit d’usage du 2 novembre 2026 — continuité et actions

Cette passe suit le parcours d’un habitant : choisir une commune, découvrir
une animation, s’inscrire, reprendre son parcours et consulter un lot. Elle
complète l’audit précédent, sans remplacer les règles de participation. La
lecture des sources est complétée par des parcours navigateur isolés sur mobile
et PC ; il ne s’agit pas d’un essai auprès d’habitants réels.

| Priorité | Obstacle observé | Correction |
| --- | --- | --- |
| Haute | Retour de fiche perdant le filtre communal et la position de lecture | Provenance transmise par les cartes et la vedette ; retour à la commune consultée, restauration de la position et du focus lorsque le résultat est chargé. Le passage par l’inscription conserve cette provenance. |
| Haute | « Voir le détail » cache la reprise du jeu, derrière le QR | Action personnelle principale **Commencer mon parcours**, **Reprendre mon parcours** ou **Voir ma participation**, selon les données disponibles ; présentation du QR conservée séparément. |
| Haute | Détail personnel sans adresse, retour navigateur quittant la liste | Ouverture avec `?participation=` pour l’accès exact ; actualisation et historique du navigateur conservent la destination. Retour à la liste avec position et focus mémorisés temporairement. |
| Moyenne | Actualisation par icône seule ou boutons différents, sans retour visible dans le jeu | Composant commun avec icône et **Actualiser**, libellé accessible contextualisé, état **Actualisation…** et bouton désactivé pendant la lecture. Saisie de jeu conservée ; aucune commande métier rejouée. |
| Moyenne | « Mes animations », « carnet » et « Mes participations » désignent la même destination | **Mes participations** pour la destination ; composant de retour commun aux fiches, parcours et bons. « Carnet » reste utilisé pour expliquer la conservation locale. |
| Moyenne | « Ajouter une autre inscription » ouvre une récupération | **Retrouver une autre inscription**, distinct de l’action de nouvelle inscription. |
| Moyenne | À 200 % de texte, l’actualisation comprime le titre et les actions coupent leurs mots | En-tête et boutons passent sur des lignes distinctes lorsque la largeur manque ; le nombre dans l’anneau reste sur une ligne. |

L’esprit jeu repose sur les défis, les anneaux de progression, les lots et les
indicateurs réellement disponibles. Les appels publics emploient **Découvrir
l’animation** ; les actions personnelles disent ce qui va se passer. Une courte
apparition d’écran, sans déplacement des commandes, accompagne la navigation ;
elle est désactivée lorsque les mouvements sont réduits. Les contrôles conservent
une cible tactile de 44 px et un focus visible.

Les deux compléments de cet audit sont traités :

- La présentation vedette + carte compacte a été remplacée le 3 novembre par
  une seule carte complète par animation, pour libérer le premier écran.
  Le visuel Flyer, le défi et les compteurs restent dans cette carte ; le
  bandeau communal présente uniquement le contexte et l'aperçu des périodes.
- Au retour d’une fiche, les pages supplémentaires déjà consultées sont relues
  depuis l’API, avec ses curseurs courants, avant de restaurer position et focus.
  Le retour explicite, le retour navigateur et le rechargement dans la fiche
  conservent ce parcours. Seuls les repères de navigation (communes/périodes,
  nombre de pages, position et lien) sont mémorisés, pour dix entrées d’historique
  au maximum dans la session du navigateur ; aucune réponse du catalogue ni
  donnée personnelle n’est mise en cache par ce mécanisme.

Une erreur de pagination conserve les pages fraîchement obtenues et propose une
reprise des pages manquantes. Si l’animation a disparu du catalogue courant, le
focus revient au titre du programme. **Actualiser** et le changement de sélection
communale repartent de la première page. Le stockage indisponible conserve le
retour dans la session ouverte ; après rechargement, la provenance transmise
par le lien reste utilisable pour le retour explicite.

Impacts : présentation et navigation Marketplace/Live, documentation E73 ;
aucun contrat API, règle métier, droit, migration, paramètre d’exploitation ou
générateur modifié par ce correctif UX. Les images restent celles configurées,
les données personnelles et les consentements gardent leur traitement existant.
Les résultats et les limites de vérification figurent dans le
[suivi d’implémentation](suivi-implementation.md).

## Contre-audit du 2 novembre 2026 — validation du nouveau parcours

Cette revue expert contrôle l’arbre local Marketplace `bb8b585` complété des
correctifs UX précédents. Elle combine des scénarios navigateur isolés, des
captures et une lecture indépendante des parcours. Les API sont simulées :
elle ne valide ni le site TEST déployé ni l’usage avec de vrais habitants.

**Bilan :** le parcours courant est plus cohérent : quatre destinations stables,
actions de découverte/reprise distinctes, récupération d’inscription explicite,
carte vedette allégée et retour aux pages déjà parcourues. La nouvelle passe ne
remet pas en cause ces acquis. Elle a identifié les huit points ci-dessous.
L’audit initial ne modifiait pas le code ; leur prise en compte a ensuite été
demandée et implémentée dans le correctif décrit après ce tableau.

| Priorité | Constat et nature | Traitement recommandé et preuve attendue |
| --- | --- | --- |
| Haute | **Action masquée au clavier.** Dans Découvrir, Tab peut placer le focus sur un bouton derrière la navigation basse. Reproduit à 390×844 et 568×320 ; la capture montre l’action entièrement recouverte. | Réserver la zone visible lors du défilement vers le focus, en tenant compte des barres haute/basse et des actions fixes. Rejouer la tabulation complète, texte agrandi et écran bas ; le contrôle focalisé doit rester visible. Sources : `live.css`, `live-play-shell.css`, navigation commune. |
| Moyenne | **Animation disparue au retour.** Si l’animation de page 3 n’existe plus dans les réponses fraîches, le titre du programme reçoit le focus mais l’ancien scroll est conservé, loin du titre. Défaut reproduit. | Restaurer l’ancienne position seulement si le lien d’origine existe ; sinon montrer réellement le programme et expliquer son actualisation. Source : `LiveDiscovery.jsx`, effet de restauration. |
| Moyenne | **QR réaffiché par l’historique.** Détail → retour liste → Présenter mon QR → Avancer navigateur → Retour : la fenêtre QR réapparaît sans nouvelle action ni lecture. Défaut reproduit, sans preuve d’accès non autorisé. | Fermer la fenêtre et invalider sa lecture lors du changement de destination personnelle, tout en conservant les pages de la liste. Vérifier Back/Forward et absence de réouverture automatique. Source : état `qr` de `LiveAnimations.jsx`. |
| Moyenne | **Consigne contradictoire sur une fiche déjà enregistrée.** Lorsque l’enrichissement personnel manque, « Dans mon carnet ✓ » et « Ouvrir mes participations » peuvent coexister avec « Ajoutez-la au carnet ». Défaut rédactionnel reproduit. | Donner priorité à la présence locale pour la consigne ; garder une récupération distincte pour une autre inscription. Vérifier les combinaisons inscription connue, accès local et lecture d’enrichissement indisponible. Source : pied de fiche de `LiveAnimationDetail.jsx`. |
| Moyenne | **Panne de Mes lots sans réessai.** L’échec de lecture du carnet affiche une aide e-mail, mais aucune commande pour réessayer sur place. Lacune de récupération observée. | Ajouter une action de réessai à la lecture locale, sans effacer le carnet ; tester refus transitoire puis réussite et refus persistant. Source : `LiveLots.jsx`, lecture initiale. |
| Moyenne | **Portée de Mes lots ambiguë.** La liste contient les bons numériques enregistrés, alors que le vide dit « Retrouvez ici vos lots gagnés ». Les autres gains restent dans la participation ; le renvoi est caché sous l’aide e-mail. Optimisation de compréhension, pas un défaut du contrat de gains. | Préciser simplement « Vos bons enregistrés sur cet appareil » et rendre visible l’accès aux autres récompenses dans Mes participations. Ne pas déplacer ni dupliquer les gains sans évolution fonctionnelle distincte. Source : états vide/liste de `LiveLots.jsx`. |
| Basse | **Deux chemins au premier choix de commune.** Sans commune suivie, un bouton ouvre Mes communes alors que la recherche est déjà présente dans l’accueil. Optimisation de fluidité ; aucun blocage. | Faire du bouton un raccourci vers la recherche intégrée, avec focus dans le champ, puis garder Mes communes comme destination de gestion. Sources : `LiveCommunityScene.jsx` et `LiveDiscovery.jsx`. |
| Basse | **Repères de navigation invalides.** Une entrée de session volontairement corrompue avec `pages:{}` provoque un écran d’erreur ; Actualiser reproduit l’échec. Robustesse démontrée sur donnée injectée, pas défaut constaté en usage nominal. | Valider et ignorer les repères invalides, puis repartir de la première page. Tester structure erronée et stockage indisponible sans perdre les accès personnels. Sources : `liveDiscoveryNavigation.js`, `LiveDiscovery.jsx`. |

**Prise en compte des huit points :**

- Un traitement commun de la tabulation ajuste uniquement le défilement
  nécessaire pour révéler le contrôle devant les barres réellement visibles.
  Il mesure le conteneur extérieur même dans le formulaire d’inscription,
  respecte les actions fixes et celles dans le flux sur écran bas, et laisse
  les dialogues natifs ou ARIA gérer leur propre navigation. Les focus de
  retour programmatiques restent indépendants de ce traitement.
  Le piège de focus commun inclut les dialogues natifs ouverts et les éléments
  dépliables. L’inscription Live n’exécute plus la restauration différée de la
  marketplace, qui pouvait ramener en haut un formulaire déjà parcouru au clavier.
- Lorsque le lien d’origine n’est plus présent, focus et défilement reviennent
  ensemble au titre du programme ; une explication signale l’actualisation.
  Les repères de navigation sont validés depuis la session comme depuis l’état
  de l’historique, limités aux champs utiles et ignorés si leur structure est
  invalide. Ils ne remplacent jamais la lecture des données courantes.
- Tout changement de destination personnelle ferme le QR et invalide sa lecture
  en cours. Une nouvelle présentation explicite reste possible ; les pages de
  la liste et les accès personnels sont conservés.
- La présence locale prime dans la consigne de fiche : **Cette animation est
  enregistrée sur cet appareil. Retrouvez-la dans Mes participations.** Ce texte
  reste juste pour un ancien signet, sans promettre un accès personnel absent.
- Mes lots précise les bons numériques locaux, expose le lien vers les autres
  récompenses et permet de réessayer sa lecture. La réponse d’un écran quitté
  est ignorée ; le bouton est désactivé pendant la nouvelle lecture.
- Sans commune suivie, **Choisir mes communes** place le focus dans la recherche
  déjà affichée et la rend visible, sans changer de page. Si cette recherche
  n’est pas présente, notamment dans un contexte de lien communal invalide,
  le choix ouvre la page Mes communes.

Les tests et captures du correctif complètent les preuves initiales dans le
suivi. Le contrôle du focus s’appuie sur le principe de
[focus non entièrement masqué du W3C](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html).
Les largeurs réduites sont examinées selon le principe de
[redistribution du contenu](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html),
sans prétendre à un audit exhaustif de conformité WCAG.

Les preuves, commandes et résultats distincts sont consignés dans le
[suivi d’implémentation](suivi-implementation.md). Aucun arbitrage métier,
contrat API, droit, migration ou générateur ne change dans cet audit.

## Nouvel audit du 2 novembre 2026 — après les huit corrections

Relecture depuis le point de vue d’un habitant, sur l’arbre local intégrant les
huit corrections précédentes. Le périmètre comprend la découverte, les communes,
les inscriptions et leur récupération, les participations, les lots et les
interactions de jeu. Les résultats exécutés sont consignés dans le
[suivi de réalisation](suivi-implementation.md#2-novembre-2026--nouvel-audit-live-après-les-huit-corrections).
Cet audit ne modifie pas le code de production et ne vaut pas recette du site déployé.

Le parcours courant conserve ses améliorations : une entrée directe dans les
animations, des actions de participation distinctes de la récupération, un carnet
unique et une navigation utilisable au clavier avec les barres fixes. Les huit
points précédents restent corrigés dans les scénarios rejoués. Aucune nouvelle
refonte visuelle générale n’est justifiée par les observations de ce passage.

Trois points restent à traiter, dans l’ordre recommandé :

| Priorité | Observation reproduite | Conséquence pour l’habitant | Optimisation proposée |
| --- | --- | --- | --- |
| P2 — lien personnel | Un lien personnel est validé (200), puis la lecture du contact échoue (503). L’écran « Garder ma participation » n’affiche que l’erreur, sans réessai. Une recharge après rétablissement du service fonctionne. | Une personne arrivant depuis son e-mail peut croire que son inscription ou son lien est invalide. | Ajouter **Réessayer la vérification**, un état occupé et une explication rassurante ; garder les contrôles d’accès et ignorer les réponses tardives. |
| P2 — commune partagée | Après un 503 sur la lecture de la commune passée en URL, **Actualiser** ne refait pas cette lecture. Le message invite pourtant à réessayer. Une recharge du navigateur conserve le filtre et réussit. | L’action proposée ne permet pas de reprendre ; changer de commune paraît être la seule solution. | Relancer aussi la commune lors de l’actualisation ou proposer **Réessayer cette commune**, sans modifier les communes suivies. |
| P3 — visibilité de l’incident personnel | Avec six animations publiques, l’avis d’échec des priorités personnelles commence à environ 3 126 px du haut sur un écran 390 × 844. Le bouton d’actualisation est en haut, sans réessai à proximité de l’avis. | L’accueil paraît normalement chargé alors que les défis personnels ont disparu temporairement ; il faut parcourir le catalogue pour comprendre. | Afficher un avis compact près de l’emplacement des défis personnels, avec réessai et accès au carnet, tout en laissant la découverte disponible. |

Ces défauts de reprise ne démontrent ni perte de données ni inscription dupliquée.
Les deux premiers ont un contournement par recharge de page ; le troisième
conserve l’accès à **Mes participations** dans la navigation. Les captures et
comptages de requêtes distinguent les observations des recommandations. Les
tests exploratoires constatant un défaut ne sont pas comptés comme une preuve
de conformité de ce comportement.

## Critères ajoutés et preuves

Les numéros 01 à 12 reprennent les CA1 à CA12 fournis par l'utilisateur.

| Critère | Résultat observable et preuve attendue |
| --- | --- |
| E73-EVO-LIVE-01 | Catalogue et détail consultables sans compte, y compris sans carnet local ; aucune permission personnelle déduite de la consultation. |
| E73-EVO-LIVE-02 | Recherche et sélection de plusieurs communes, persistance locale, modification et stockage refusé ; aucun compte nouveau selon l'arbitrage confirmé. |
| E73-EVO-LIVE-03 | Deux périodes, seuls résultats publics retournés par le producteur, pagination et état vide permettant de modifier les communes. |
| E73-EVO-LIVE-04 | Fiche vers inscription ou participation, même contexte d'animation et code de diffusion ; conservation des mécanismes d'accès existants, aucun nouvel écran de connexion fictif. |
| E73-EVO-LIVE-05 | Même participation et historique après reprise volontaire du carnet, sans création de compte, doublon métier ou effacement de l'origine. |
| E73-EVO-LIVE-06 | `/live/decouvrir?commune=<UUID>` partageable ; `/live/animations/:id` et anciens liens personnels fonctionnels. |
| E73-EVO-LIVE-07 | Domaine HTTPS dédié, même backend, accès directs et actualisation ; vérification DNS/TLS et hébergée distincte des tests locaux. |
| E73-EVO-LIVE-08 | Anciens liens personnels et QR conservés ; aucune redirection globale des capacités ni utilisation du secret d'installation d'une autre origine. |
| E73-EVO-LIVE-09 | Ancien catalogue et `surface=animations` quittent l'interface marketplace, contexte commune/animation conservé ; reprise du carnet proposée avant sortie d'origine. |
| E73-EVO-LIVE-10 | Navigation Animation de la marketplace vers Live ; parcours Coffrets et anciens `/live/*` conservés. |
| E73-EVO-LIVE-11 | Découverte, communes, inscription et carnet utilisables à 320/390 px et en PWA ; safe-area et accès au clavier. |
| E73-EVO-LIVE-12 | Recette de bascule : domaine, lecture anonyme, inscription, reprise des accès, historique, redirections et non-régression Coffrets. Aucune mise en service déclarée sur la seule base d'un build. |

## Complément UX du 30 octobre 2026 — E73-EVO-LIVE-UX

Retour utilisateur après la première version : supprimer le rappel de marque
au-dessus de Découvrir, clarifier son icône et conserver **Mes communes** comme
unique écran de gestion. Les anciens accès Réglages `?focus=city` ouvrent cet
écran ; les réglages de carnet et notifications restent disponibles. Leur
ouverture ne remplace ni ne synchronise implicitement une commune par défaut.

La découverte présente la dynamique et le défi de chaque animation, en priorité
mobile, sans faux classement, probabilité de gain ou activité simulée.

| Critère ajouté | Comportement attendu |
| --- | --- |
| E73-EVO-LIVE-UX-01 | Marque conservée dans l'en-tête, sans rappel dans le contenu Découvrir ; boussole et libellé Découvrir, repère cartographique pour Mes communes ; suppression du raccourci icône redondant de la surface Animation. |
| E73-EVO-LIVE-UX-02 | Recherche et modification des communes dans Mes communes ; aucun second sélecteur dans Réglages ; catégories de notification et Push conservent exactement les communes choisies, y compris une sélection vide. |
| E73-EVO-LIVE-UX-03 | Cartes avec l'image personnalisée du Flyer si disponible, sinon sans illustration : statut serveur, défi configuré s'il existe, nombres publics de participants, gagnants et unités en dotation. Zéro confirmé distinct d'une valeur inconnue ; ancien backend compatible sans compteurs. |
| E73-EVO-LIVE-UX-04 | À 320/390 px, pas de débordement, liens tactiles et données lisibles ; texte agrandi, clavier et réduction des mouvements préservés. |

Contrat additif catalogue/détail : `dynamique` avec `nombre_participants`,
`nombre_gagnants`, `nombre_lots_a_gagner`, entiers non négatifs ou valeurs
inconnues nulles. Participants = inscriptions présentes, tous statuts confondus,
selon le compteur métier existant. Gagnants = participants disposant d'une
attribution courante, hors suppléants et attributions remplacées ; pour les lots
libres, le tirage doit être confirmé, selon les projections de bilan.
Lots = nombre total d'unités de la dotation, pas nombre de catégories de lots,
ni stock restant. Cette portée est indiquée sur la carte. Aucune identité,
capacité personnelle ou donnée de contact n'est publiée.

Le backend fournit cette projection de lecture groupée pour la page publique
autorisée ; aucun appel par carte et aucun calcul métier côté interface. Le
frontend omet les valeurs absentes, négatives ou non entières sans les convertir
en zéro. Le défi reprend le nombre de validations configuré sans fabriquer une
progression personnelle. Les compteurs sont ceux de la lecture, sans promesse
de mise à jour en temps réel. L'ancien champ `nombre_lots` reste compatible.

Impacts : backend et contrat OpenAPI documentaire additifs, consommateur Live
et fixtures adaptés ; pas de migration, nouveau compte, permission, commande
métier, tâche, fournisseur ou configuration DNS. Les données de démonstration
existantes alimentent les mêmes lectures ; pas de génération réelle nécessaire.
La validation hébergée et les mesures PostgreSQL de volumétrie restent distinctes
des tests isolés. Les preuves sont consignées dans le suivi d'implémentation.

## Évolution du 30 octobre 2026 — E73-EVO-LIVE-ACCUEIL-RAPPELS

Demande acceptée : un accueil personnel mobile et deux rappels personnels
facultatifs, pour terminer un parcours et agir avant sa fermeture. Cette
évolution remplace le premier onglet Découvrir par **Accueil**, conserve ses URL
et le catalogue public et étend le périmètre antérieurement exclu des nouveaux
rappels personnalisés. Aucun compte habitant n'est créé. L’EPIC 73 restait alors
**En cours** ; les critères et preuves historiques ne sont pas réécrits.

### Parcours et décisions retenues

**US-LIVE-ACCUEIL.** En tant que participant, voir immédiatement les parcours
proches de leur objectif ou de leur échéance et reprendre le bon accès personnel.
Depuis le correctif UX du **31 octobre 2026**, l'accueil ouvre sur le défi personnel
prioritaire lorsqu'il existe, afin de rendre son action visible dès l'arrivée
sur mobile. La vie des communes suivies vient ensuite, ou ouvre l'accueil en
l'absence de priorité : accroche contextualisée, animation à rejoindre avec l'image
personnalisée du Flyer si disponible, nombre réel de participants à cette
animation et accès directs aux périodes. Les nombres d'animations sont ceux
de l'aperçu chargé, dédupliqués par période ; pagination et erreurs sont
signalées comme un aperçu partiel. Aucune somme d'habitants uniques, activité
instantanée ou illustration par défaut n'est inventée. Une indisponibilité
totale propose de réessayer ; le vrai vide propose de modifier les communes.

Une priorité personnelle principale et deux suivantes compactes sont présentées
avant le programme communal. Un raccourci **Mes défis à reprendre**
dans l'en-tête y mène directement, même sur mobile. L'accueil ne présente plus
de section **Mes autres participations**, de pagination ni de liaison des accès.
Le lien **Toutes mes participations** rejoint `/live/animations`.
Cette page réunit le carnet local et les participations liées à l'installation,
avec déduplication par identifiant exact de participation ; deux inscriptions
à la même animation restent distinctes. Depuis le correctif UX du **1er novembre
2026**, elles apparaissent dans une seule liste : aucun bloc **Mes accès liés**
ni compteur technique vide. Les accès distants absents du carnet
proposent **Retrouver mon inscription**, qui ouvre le formulaire e-mail existant sans
créer ni substituer un token. Une entrée importée sans accès utilisable propose
aussi une récupération explicite ; elle ne permet pas de présenter un QR.

**Mes participations** reprend les images Flyer disponibles, les pictogrammes,
les anneaux et les étapes validées/restantes. Les nombres du carnet portent sur
les entrées présentes sur l'appareil, sans fabriquer un total global à partir
d'une page distante. Les gains et qualifications
conservent leurs statuts serveur, indépendamment du pourcentage. Une progression
absente ou incohérente n'est pas représentée par un anneau à zéro. La pagination
distante remplace la page précédente, au plus 50 éléments par page ; les anciens
accès se relient uniquement sur action explicite, par lots de 50 et avec deux
requêtes concurrentes au plus. Un échec de synchronisation laisse le carnet
local utilisable, avec ses informations conservées et l'état d'erreur visible.
Une unique action **Actualiser mes participations**, lorsqu'il existe des
participations ou une lecture à reprendre, recharge la liste et propose la
liaison explicite des anciens accès utilisables. Un lot supplémentaire reste
une action volontaire **Actualiser les participations suivantes**. Aucun
rattachement n'est déclenché par le simple affichage de la page.
La pagination distante conserve les entrées locales ; ses commandes restent
disponibles même lorsqu'une page entière est déjà présente dans le carnet.
Le vide d'accueil n'est présenté qu'après confirmation de l'absence de résultats,
jamais pendant le chargement ou à la suite d'une erreur de lecture distante.
Sur l'accueil, **Actualiser** recharge participations et catalogue, avec annulation des
anciennes lectures et sans parcourir toutes les pages implicitement.
Les visiteurs sans carnet disposent d'abord de la découverte. La navigation
comporte quatre entrées : Accueil, Mes participations, Mes lots, Mes communes.

Complément graphique du **31 octobre 2026** : privilégier l'image du Flyer en
pleine largeur plutôt qu'un grand panneau de texte. Limiter l'ouverture à un
titre local, une animation et des repères chiffrés avec pictogrammes et libellés.
La progression personnelle prend la forme d'un anneau chiffré, accompagné du
nombre d'étapes validées et restantes ; elle ne vaut ni qualification ni gain.
Les descriptions et conditions des cartes restent accessibles dans **En bref**,
sans être tronquées ; la fiche complète et son inscription restent accessibles.
Sans image configurée, conserver la présentation structurée sans illustration
de remplacement. Les pictogrammes d'interface restent décoratifs pour les aides
techniques ; les valeurs, libellés et noms accessibles portent l'information.

Sur l’**Accueil**, les communes suivies prennent la forme d’une seule ligne
**Choisir une commune**, avec pictogramme et nombre de communes suivies. Elle
se déplie pour afficher les noms complets et les accès individuels, puis
**Modifier mes communes**. Consulter une commune ouvre son contexte partagé
sans changer la sélection. Les dix choix restent accessibles sans défilement
horizontal, y compris avec des noms longs et du texte agrandi. Sans commune
suivie, conserver la recherche et la géolocalisation volontaire existantes.

La direction visuelle de Live est un **espace de jeu local** : navigation basse
en dock avec destination active contrastée, défi personnel sur surface sombre,
anneau et étapes restantes au premier plan, action de reprise ou de récupération
explicite. Chaque carte du programme associe le Flyer configuré, le type de jeu et les
compteurs disponibles à une action **Découvrir l’animation**. La fiche expose
ensuite l’action autorisée selon le statut et les règles du serveur. Les cartes mettent l'objectif et l'action avant
les textes détaillés. Passeport, tombola et chasse utilisent les mêmes libellés
de type dans l'accueil, le catalogue et la fiche ; seul un passeport explicite
présente un objectif public de validations. Les participations disposent de
surfaces distinctes pour lire leur progression et accéder à leur QR.

Cet habillage est limité à la surface Animation et conserve les parcours
Coffrets. La sensation de jeu repose sur les objectifs configurés et les
progressions réelles, sans points, classement, compte à rebours ni activité en
temps réel inventés. Les mouvements accompagnent l'entrée ou l'action ; le
réglage de réduction des animations les supprime. Les textes restent complets
à 200 %, les cibles tactiles et les marges de sécurité PWA sont conservées.

Le **centre de notifications** reprend la typographie, les couleurs, les
pictogrammes et les actions arrondies de Live. Les catégories et dates précèdent
le titre, l’animation éventuelle et le message complet. Les mentions **Non lue /
Lue** restent lisibles sans dépendre d’une couleur ou d’une baisse d’opacité.
Le compteur concerne uniquement les messages affichés, y compris après
pagination ; il ne prétend pas donner le total distant. La fermeture reste
accessible pendant le défilement et le dialogue est nommé dès son ouverture,
y compris depuis `/live/messages`. Chargement, absence de nouvelles, erreur et
pagination conservent leurs états explicites. Consulter le centre ne marque
aucun message comme lu et ne demande pas de permission Push ; la lecture d’un
message, le marquage des messages affichés et leurs destinations gardent les
commandes existantes. Ce composant partagé reste utilisable sur Live Coffrets.

Un parcours est « presque terminé » s'il est commencé, encore accessible et
incomplet, avec une étape restante ou une progression confirmée d'au moins 80 %.
Le nombre requis provient de l'objectif métier effectif, jamais du nombre de
commerces disponibles. « Derniers jours » signifie une échéance effective de
participation dans les 72 heures à venir, encore strictement future, avec des
étapes manquantes et une participation encore autorisée. Les deux indications
peuvent coexister sur une seule entrée. Une progression inconnue ou une erreur
de lecture ne devient pas zéro, une urgence ou une qualification.

Les priorités de la page sont triées : deux indications réunies, fin proche,
presque terminé, autres parcours ; puis échéance la plus proche et identifiant
stable. La page annonce explicitement une suite lorsqu'elle est partielle ;
aucun compteur ou classement global n'est déduit d'une page. Deux inscriptions
distinctes à une même animation gardent leurs accès et progressions distincts.
Le même identifiant de participation n'est pas présenté plusieurs fois.

**US-LIVE-RAPPELS.** En tant que participant, choisir deux rappels automatiques
indépendants, distincts des campagnes organisateur et sans quota commercial :

- **Mes parcours presque terminés** : une étape réellement restante sur un
  parcours commencé ; le seuil d'affichage de 80 % ne déclenche pas ce Push.
- **Mes animations qui se terminent bientôt** : échéance effective dans
  les 72 heures, participation encore possible, objectif incomplet.

Une participation terminée, annulée, inaccessible ou dont l'accès est révoqué
ne reçoit pas de rappel. Un parcours achevé en attente de régularisation ou
de qualification n'est pas réinterprété comme des étapes restant à jouer.
Les neutralisations et adaptations du parcours suivent les projections métier
existantes. Une qualification ou un gain reste exclusivement confirmé par le
backend ; le pourcentage ne les accorde pas.

Un seul rappel logique de chaque type par participation et installation,
avec au plus un rappel personnel par jour civil et installation. Les deux
types d'une même participation sont fusionnés ; plusieurs participations
éligibles peuvent être regroupées dans ce rappel quotidien. Aucun troisième
rappel à 24 heures n'est ajouté. La purge de la boîte de réception ne réarme
pas les rappels. Les doublons de transport éventuels réutilisent le même tag.

La préparation et l'envoi sont limités à **09 h incluses–20 h exclues, heure
de Paris**, avec gestion des changements été/hiver. Les états, préférences,
liens de suivi et échéances sont revérifiés juste avant l'envoi. Une attente
hors créneau ne prolonge pas le droit de participer ni une échéance dépassée.
Le transport peut répéter une remise après un incident réseau ; l'unicité
garantie porte sur le rappel logique et sa réservation durable.

Les préférences `RAPPEL_PRESQUE_TERMINE` et `RAPPEL_FIN_PROCHE` sont
**false par défaut**, y compris pour les installations existantes. Elles se
gèrent séparément dans Réglages ; ni l'inscription ni l'ouverture de l'accueil
ne demande la permission navigateur. Un refus de Push ne bloque pas l'accueil,
les participations ou la messagerie. Les catégories et communes antérieures
sont préservées. La préférence des campagnes organisateur reste indépendante.

### Architecture et contrats

Le domaine `animation_locale` possède la politique de priorisation et de rappel.
Il consomme la progression du moteur, ses preuves et son calendrier effectif ;
il ne dépend ni de l'ORM, ni du navigateur, ni du fournisseur Web Push.
L'application charge les faits, contrôle les accès et orchestre les transactions.
Le repository borne les lectures et écrit les réservations ; les interfaces
présentent les décisions, sans recalculer les seuils métier en JavaScript.

Lecture additive : `GET /public/localeo-live/installations/{id}/tableau-de-bord`,
avec `X-Localeo-Live-Secret` et `Cache-Control: private, no-store`. La réponse
expose `generated_at`, `items`, `count` de la page et `next_cursor`. Chaque item
contient `participation_id`, `animation_id`, `nom`, `commune:{id,nom}`, `type`,
`statut_participation`, `date_fin`, `progression:{total,validees,restantes,pourcentage}`,
`commencee`, `terminee`, `disponible`, `indicateurs:{presque_terminee,fin_proche}`
et un `deeplink`. La page est bornée à 50 participations, sans parcours exhaustif
implicite des pages ou chargement global préalable en mémoire. Seuls les suivis
autorisés de l'installation authentifiée sont consultables, même hors catalogue
public. Aucun token, e-mail, identité ou solution privée n'est exposé.

Le lien commun est `/live/animations?participation=<UUID>` : il ouvre uniquement
l'entrée locale portant cet identifiant. Un carnet absent propose la reprise
de l'accès ; aucune autre participation à la même animation n'est substituée.
Un digest de plusieurs participations ouvre Mes participations.

Les anciens suivis ne prouvent pas quel token personnel a été validé. Une
migration ajoute la référence nullable au token effectivement présenté, sans
rattachement historique heuristique. Le tableau et les rappels exigent une
capacité encore valide ; la réponse distingue les accès à actualiser par
`acces_a_actualiser` (indicateur entier 0 ou 1, sans comptage exhaustif). Depuis
le carnet local, l'action explicite **Actualiser mes participations** relie les
participations avec leurs propres tokens existants,
par lots de 50 et deux requêtes concurrentes au plus. Les échecs partiels sont
visibles. Ni nouveau token, ni inscription, ni autorisation de rappel ne sont
créés par cette opération ; un token révoqué reste refusé.

Lorsqu'une suppression par l'organisateur est confirmée, le carnet retire
l'accès à la participation à sa prochaine actualisation en ligne. Le serveur
confirme le retrait pour l'installation qui avait lié la participation, à partir
du suivi et de l'audit de suppression. Les accès expirés, révoqués ou en attente
d'une lecture conservent leur traitement habituel. Le retrait cible la
participation concernée, y compris si plusieurs inscriptions portent sur la
même animation.

Les deux catégories sont ajoutées au contrat de préférences existant. La
configuration publique expose `rappels_participations_disponibles: true` ; un
ancien backend sans ce champ conserve ses réglages et son catalogue. Un tableau
indisponible conserve les accès du carnet et propose une actualisation, sans
simuler l'absence de participations.

La préparation utilise un traitement batch protégé, borné, simulable par défaut,
destiné à un passage toutes les 15 minutes. Un curseur durable ou explicitement
reprenable évite de retraiter indéfiniment les premières installations. Les
réservations installation/jour et participation/type sont atomiques, uniques et
indépendantes de la rétention de l'inbox. Le verrou d'installation coordonne
préférences et rappels concurrents. La notification réutilise l'outbox et les
claims de transport existants, sans nouvelle intégration fournisseur.

### Critères et preuves attendues

| Critère ajouté | Résultat observable et preuve prévue |
| --- | --- |
| E73-HOME-01 | Accueil de jeu local : priorité personnelle et action visibles d'abord sur mobile, trois priorités au maximum, puis vie des communes suivies ; visiteur sans priorité vers découverte et participation publique. Image Flyer seule, aperçu partiel explicite, accès aux périodes, type de jeu cohérent et compteurs à pictogrammes. Autres participations et pagination sur Mes participations ; navigation et anciens liens conservés. |
| E73-HOME-02 | Indicateurs calculés par le domaine, frontière 80 %, une étape, 72 h, commencement et objectif effectif ; inconnus et états terminaux exclus. |
| E73-HOME-03 | Tri explicite, absence de doublon par participation, plusieurs accès à la même animation indépendants, pagination et état partiel. |
| E73-HOME-04 | Secret d'installation, refus croisé, aucune donnée sensible et aucune réponse personnelle mise en cache ; ancien backend et erreurs explicites. |
| E73-HOME-05 | Reprise exacte depuis l'accueil ou Push, accès absent sans substitution, parcours terminés/qualification/gains conservés. |
| E73-HOME-06 | 320/390 px et bureau, clavier, cibles tactiles, texte agrandi, mouvements réduits ; aucune nouvelle permission automatique. |
| E73-HOME-07 | Le retrait par l'organisateur fait disparaître l'accès lié du carnet à l'actualisation. Vérifier une participation déjà liée dans une vue ouverte, un suivi orphelin et une autre installation, ainsi que la conservation des autres accès et des échecs transitoires. |
| E73-ALERTE-01 | Deux préférences opt-in indépendantes, défaut false neuf/existant, retrait effectif sans altérer les autres catégories ou communes. |
| E73-ALERTE-02 | Une étape restante pour le Push, fin dans 72 h, fusion des deux types et regroupement de participations ; aucun rappel après terminaison. |
| E73-ALERTE-03 | Un type/participation/installation et un rappel/jour, deux workers concurrents, rollback, purge inbox, reprise après incident sans doublon logique. |
| E73-ALERTE-04 | Créneau Paris 09–20, été/hiver, expiration pendant attente, revalidation préférences/accès/progression juste avant transport. |
| E73-ALERTE-05 | Batch borné, simulation sans écriture/envoi, progression du curseur, fournisseur simulé ; recette réelle distincte. |

| Impact | Décision et preuve à produire |
| --- | --- |
| Backend / API / batch | Domaine pur, lecture privée, catégories additives, registre durable, refus et concurrence ; tests isolés et PostgreSQL jetable. |
| Marketplace / Live | Accueil et réglages, mêmes carnet/communes ; contrats et parcours Playwright sur API simulées. |
| ERP / Animation / Pro | Pas de nouvel écran ni de commande : les nouvelles fonctionnalités sont destinées aux habitants dans Live. |
| Données / migration | Migration additive du registre et des index, anciennes préférences sans opt-in implicite ; restauration et introspection du générateur à examiner. |
| Documentation / exploitation | Contrat canonique, guide Live, batch, cadence, limites de transport et ordre backend avant frontend à actualiser. |

Budgets locaux : page de 50 suivis maximum, aucun enrichissement HTTP personnel
par carte, deux lectures frontend concurrentes au plus, préparation de 100
installations maximum par lot et absence de transaction englobant l'envoi réseau.
Les tests vérifient les bornes, accès/index et reprises ; les mesures hébergées
de latence et de charge mixte restent une vérification d'activation distincte.
Les preuves locales exécutées et les limites de recette hébergée sont consignées
dans le [suivi d'implémentation](suivi-implementation.md), sous la référence
**E73-EVO-LIVE-ACCUEIL-RAPPELS**. Elles ne clôturent pas toute l'EPIC 73.

## Invariants, contrats et conservation

Le backend reste propriétaire de la visibilité publique, des dates et autorisations
d'inscription, des progressions, attributions, consommations et historiques.
L'interface groupe les projections existantes et n'accorde aucun droit supplémentaire.
Réutiliser `fetchPublicAnimations`, `fetchPublicAnimation`, `searchVilles`, le
formulaire d'inscription et les contrats de participation existants. Aucun nouveau
contrat OpenAPI n'est annoncé pour une association à un compte inexistante.

Le catalogue est borné : au plus dix communes suivies et deux lectures concurrentes,
pagination indépendante par commune et période, détection des curseurs répétés,
annulation des anciennes recherches et déduplication par animation. Une erreur
partielle ne devient pas un résultat complet vide. Ces bornes d'interface ne
constituent pas une mesure de capacité serveur ; avant activation, mesurer sur
1 puis 10 communes les requêtes, latences, volumes et erreurs en charge mixte.
Budget cible de navigation : interactions locales immédiates, état de chargement
visible sans attendre la dernière commune ; les résultats restent consultables
si une autre commune échoue. La tenue en charge hébergée reste à prouver.

Le carnet est en IndexedDB par origine. Un DNS ne peut pas migrer ce stockage.
Conserver `/live/reprise-carnet` sur l'ancien domaine : export privé puis import
volontaire sur le nouveau, validation et fusion transactionnelles existantes,
mêmes identifiants et capacités, sans nouvelle inscription. Aucun token ajouté à
une URL de transition. L'ancien carnet reste présent. Les anciens liens personnels
restent servis lorsque leur redirection ne peut préserver l'accès sans risque.

## Impacts et ordre de livraison de la bascule initiale

Ce tableau concerne **E73-EVO-LIVE-UNIQUE**. Le complément Accueil/Rappels
ci-dessus ajoute ensuite une migration backend, un contrat de lecture et un
traitement batch ; son ordre de livraison et ses impacts priment pour ces ajouts.

| Périmètre | Impact et vérification |
| --- | --- |
| Marketplace / Live | Routes, navigation, découverte multi-communes et sélection locale, inscription sous scope `/live/`, transition de l'ancien catalogue ; tests Node et navigateur mobile/bureau. |
| Backend / ERP / batchs | Aucun changement de règle, schéma ou commande métier prévu ; mêmes endpoints publics et privés. Les liens générés continuent à être acceptés par les routes de compatibilité. |
| Portail Animation / Pro | Aucun nouveau parcours métier ; liens publics et QR existants conservés. Les origines publiques dédiées déjà prévues restent applicables. |
| Données / migrations | Pas de migration SQL ni duplication de participation ; reprise locale du carnet explicite. Pas de synchronisation de compte ou de secret d'installation entre origines. |
| Démonstration | Réutiliser communes, animations et participations synthétiques existantes ; adapter les scénarios de navigation, sans régénérer des données réelles. |
| Exploitation | Deux services publics conservés, même API ; DNS/TLS du service Live, cache et PWA, maintien des anciens accès et reprise de carnet avant retrait de toute ancienne origine. |

Préparer le bundle et ses tests, déployer le même backend compatible et le frontend
Live sur TEST, configurer le domaine dédié et vérifier TLS. Contrôler ensuite les
douze parcours et la reprise du carnet avec un utilisateur de recette. Mettre à
jour les liens marketplace et générés après cette vérification. Ne pas retirer
l'ancien hébergement des accès personnels ni sa page de reprise du carnet.
Le repli conserve le même backend et les données ; rétablir le bundle précédent
et ses origines sans effacer de carnet. Un service worker précédent doit toujours
permettre l'ouverture des anciens accès. Commit, push et déploiement sont séparés.

## Suivi des preuves

Les résultats réels et limites sont consignés dans le
[suivi d'implémentation](suivi-implementation.md). Les 130 scénarios historiques
de [recette métier](recette-metier.md) conservent leurs statuts ; cette évolution
ajoute ses propres parcours de bascule et n'est pas validée par leurs anciens succès.

## Audit du 3 novembre 2026 — accueil recentré sur les animations

Référence **E73-UX-ACCUEIL-ALLEGE**, complément de E73-HOME-01 et de la
continuité habitant. L'audit expert porte sur l'arbre local et des parcours
navigateur synthétiques ; il ne constitue pas un test auprès d'habitants réels.

| Priorité | Obstacle | Présentation retenue |
| --- | --- | --- |
| Haute | Le grand bloc « Ça se passe à… » repousse le programme et répète la première animation | Bandeau communal compact, compteurs des périodes chargées ; une seule carte par animation, avec son Flyer réel. |
| Haute | Recherche et filtres occupent l'accueil avant toute intention de recherche | Loupe nommée dans le header, panneau ouvert volontairement, saisie focalisée ; fermeture clavier et bouton explicite vers les résultats. |
| Haute | La sélection des communes ajoute un bloc avant les animations | Une ligne dépliable avec compteur et mêmes liens, sans changer les communes suivies. |
| Moyenne | Actions secondaires aussi présentes que l'accès à l'animation | Un bouton principal par carte ; « Pour plus tard » et « Partager » en pictogrammes nommés, cibles de 44 px et état de conservation explicite. |
| Moyenne | Des filtres fermés pourraient masquer des résultats sans explication | Résumé visible des filtres actifs, accès à leur modification et effacement avec restitution du focus. |

Les participations prioritaires, gains et messages conservent leur place.
La recherche reste limitée au programme chargé : ouvrir les filtres ne relit
pas le catalogue. Les pages supplémentaires, erreurs partielles, liens directs,
retours avec filtre/position/focus et types de jeu restent couverts. Les grands
textes ne sont pas tronqués et aucune image ou activité n'est inventée.

Impacts : frontend Marketplace/Live et documentation uniquement. Aucun contrat
API, invariant métier, droit, donnée de démonstration, migration ou paramètre
d'exploitation ne change. Une mise en service nécessitera la livraison du
frontend ; les résultats locaux sont consignés dans le suivi d'implémentation.


## Correctif du 3 novembre 2026 — entrées publiques et origine Live

Les liens publics d’inscription, flyers, QR, catalogue et confirmation tombola
utilisent l’origine dédiée configurée et les chemins `/live/animations/{id}`,
`/inscription` ou `/confirmation-email` selon leur fonction. L’inscription reste
absente lorsque le backend la ferme. Aucun changement des règles d’admission,
des participations ou de leurs accès déjà émis.

Sur l’ancien service Marketplace, `/live`, `/live/decouvrir` et les fiches ou
inscriptions publiques ouvrent le domaine Live configuré. Seuls les contextes
publics autorisés (animation, commune, source) sont repris. Les confirmations avec
secret, ajouts au carnet, participations personnelles, lots et reprise de carnet
restent sur leur origine. Un carnet non vide ou inaccessible propose sa sauvegarde
avant sortie ; aucun accès n’est transmis automatiquement entre domaines.
Les pages personnelles historiques partagent désormais l’habillage et l’en-tête
Live, tout en conservant les fonctions Coffrets nécessaires sur leur origine.

Constat sur TEST, en lecture publique : le 3 novembre, le service Marketplace
configurait encore son propre domaine comme destination des animations et l’API
renvoyait des chemins relatifs `/animations/{id}`. La
[procédure de configuration](../../exploitation/environnements/configurer-epic-73.md#contrôle-des-liens-live-après-bascule)
détaille la valeur à corriger sur les services concernés. Cette observation ne
constitue ni une modification de configuration distante ni un déploiement.

Rattachement aux critères E73-EVO-LIVE-06/08/09/10/12. Contrats : mêmes champs et
paramètres, destinations publiques absolues ; aucune migration SQL ni réparation
de carnet. Les exemples de déploiement et le guide d’exploitation sont mis à jour.
Les tests utilisent des données synthétiques, sans email réel ; la production des
supports de démonstration reprend le même producteur de liens.


Preuves de ce correctif, bases backend `931cef4`, Marketplace `9be43e9` et
documentation `87b6da6`, avec modifications locales :

- Backend : 4 reproductions en échec avant correction (mail de confirmation,
  publication et projections résumé/détail), puis **225 tests ciblés réussis**
  via `scripts/validation/test_isolated.py` : 110 tests des services/API et
  115 tests de transport, CORS et profils. Le détail des nouveaux cas figure dans
  `tests/application/services/test_liens_publics_animation.py`,
  `test_flyer_animation.py` et `test_catalogue_animations_publiques.py` du backend.
  Contrôles d’architecture, classes de domaine et couverture des use cases :
  **637 succès**.
- Frontend : trois reproductions navigateur échouaient avant correction
  (/live sur ancien domaine, inscription sans changement d’origine, habillage
  historique différent). Les tests de routage et conservation des accès
  (`live-entry-routing.test.cjs`, `animation-surface-satisfaction.test.cjs`) :
  **7 succès** ; ESLint des fichiers modifiés : réussi.
- Playwright avec build isolé sans `.env`, API simulées :
  `live-entry-redirects.spec.cjs` et `live-animation-surface.spec.cjs`, **18 succès** ;
  `e74-tombola-email.spec.cjs`, **12 succès**. Les parcours vérifient ouverture
  directe/actualisation, contexte public, carnet conservé/exporté/repris,
  anciens accès Coffrets et confirmation tombola. Capture mobile de l’habillage
  historique inspectée, sans débordement horizontal.
- Deux assertions historiques cherchaient encore « Mes lots » parmi les onglets
  du carnet et des onglets Animation retirés : comparaison avec
  `HEAD:src/live/LiveCarnetHeader.jsx` confirmant cette divergence déjà présente.
  Elles vérifient maintenant l’entrée dédiée dans la navigation principale,
  l’absence de doublon et les liens Coffrets conservés. Une fixture HTML de
  redirection a aussi reçu son charset UTF-8 ; assertions de destination conservées.
- Revue indépendante ciblée des producteurs et consommateurs : aucun écart
  bloquant identifié, aucune migration implicite de capacité ou d’origine.
- Vérification documentaire : 98 guides, 1 124 liens locaux, zéro erreur ou
  avertissement ; 134 sources exportées vérifiées ; `git diff --check` réussi
  dans les trois dépôts modifiés.

Aucun commit, push, déploiement, email réel ou changement distant de configuration
réalisé dans cette phase. Les variables Animation de suivi/actualités restent à
aligner selon les exemples de déploiement ; l’origine Coffrets reste indépendante.

## Correctif du 5 novembre 2026 — QR participant à l’ouverture

Suivi : [ANO-MPL-E73-LIVE-04](../../roadmap/anomalies/marketplace.md#ano-mpl-e73-live-04--qr-participant-accessible-avant-le-début).
Cette correction précise l’action personnelle des critères E73-EVO-LIVE-04/05/08/11 ;
elle ne rouvre pas l’epic et ne modifie ni inscription ni éligibilité au tirage.

**Invariant :** l’accès personnel et l’inscription peuvent être consultés avant
l’animation, mais le QR de validation commerçant ne peut être présenté hors de
sa période autorisée. Début inclus, fin exclue et état compatible sont décidés
par `Animation.autoriser_scan` ; la préparation reste contrôlée par sa politique
existante. Les routes et la PWA ne recalculent pas les dates indépendamment.

Le détail personnel expose une capacité supplémentaire :

```json
{
  "presentation_qr": {
    "disponible": false,
    "motif": "ANIMATION_NON_DEMARREE",
    "ouvre_le": "2026-11-06T08:00:00Z"
  }
}
```

`motif` vaut `ANIMATION_NON_DEMARREE`, `ANIMATION_TERMINEE`,
`ANIMATION_INDISPONIBLE` ou null ; `ouvre_le` n’est fourni que pour le début futur
effectif. Une préparation non prête ne signifie pas automatiquement « à venir ».
L’ancienne `qr_url` reste présente et ne contient pas de token, mais les routes
`/public/localeo-live/participations/{id}/qrcode` et
`/public/animation-locale/participants/{token}/qrcode` refusent désormais la
génération non autorisée. Token, inscription et historique sont conservés.

Parcours :

- Carnet, passeport, tombola locale et chasse : action désactivée **Bientôt ouvert**
  avant le début, explication et date en heure de Paris lorsqu’elle est connue.
  L’utilisateur peut consulter sa participation ; aucun appel QR anticipé.
- À l’ouverture, une actualisation relit le serveur et permet l’action habituelle.
  L’horloge du téléphone ne décide pas du droit. Sans capacité (ancien serveur),
  repli prudent sur les états publics/jeu ; `PUBLIEE` et token seuls ne suffisent pas.
- Le chargement ne montre pas l’identifiant personnel. Un refus métier/accès du
  service QR ne déclenche pas le secours par code manuel ; actualiser la fiche.
  Les erreurs techniques restent distinctes des refus de période.
- Le lien e-mail `#qr` attend une lecture personnelle courante et ne contourne pas
  le refus. Une ouverture refusée n’est pas rejouée automatiquement à l’heure de début.
- Actualisation individuelle/globale, fermeture et navigation invalident les
  réponses QR retardées. La fenêtre dépend de la capacité courante, pas de la
  copie de participation au moment du clic.

Les QR de remise des lots (Coffrets/bons numériques), QR de lieu et d’inscription
restent distincts et inchangés. La tombola publique ne propose toujours pas de
QR commerçant. Les contrôles PIN déjà présents restent conservés.

Impacts : backend, PWA Live et schéma `ParticipationLivePayload` partagé. Le champ
est ajouté aux réponses ; le serveur actuel le produit toujours et la nouvelle
PWA accepte les anciens payloads. Les schémas fermés embarqués et empreintes
Marketplace, Animation et Pro sont alignés sur ce payload ; les deux modèles QR
des vues OpenAPI documentaires 41/42 et des consommateurs sont repris des exports
hors ligne. Les divergences historiques voisines (notamment CRM) ne sont pas
absorbées par cette correction. Aucun changement de version moteur de jeu,
migration SQL, donnée de démonstration, permission ou variable d’environnement.
Les fixtures synthétiques couvrent le nouveau DTO ; pas de génération sur TEST.

| Axe | Vérification locale et limite |
| --- | --- |
| Règle et API | `test_presentation_qr_participant.py`, `test_qr_participant_periode.py`, suites participants/préparation/PIN : 71 succès ; ancien comportement reproduit avec cinq refus manquants. Deux doubles historiques complétés, assertions conservées. |
| Contrats et projections | `test_contrats_moteur_t1.py`, `test_localeo_live_backend_api.py`, `test_projections_jeu_t4.py` : 34 succès ; modèles générés, empreintes et contrôles des consommateurs ciblés. |
| Architecture | Contrôles backend architecture, classes de domaine et couverture des use cases : 660 succès. |
| Présentation | Helpers QR, transport jeu et registre Marketplace : 13 succès ; ESLint ciblé réussi. Première campagne développement : 32 scénarios réussis (parcours, navigation et lots). Après revue : 17 scénarios réussis sur build de production isolé, dont dix QR (320/1280 px, ouverture, refus période/préparation, réponse tardive, actualisation globale et anciens liens e-mail) et sept de navigation. Aucun trafic métier réel ; les campagnes se recouvrent et ne s’additionnent pas. |
| Consommateurs | Animation : quatre tests registre/contrat publication réussis ; Pro : 34 tests contrats/registre réussis. Seuls les exports fermés et OpenAPI de ce payload changent dans ces deux dépôts, pas leur UI. |
| Données et exploitation | Aucun appel réel de QR/publication sur TEST et aucun envoi externe pour ce correctif ; pas de SQL ni migration. Livrer backend et PWA, avec contrats embarqués ; les anciens accès restent valides. Aucun déploiement attesté. |

## Commerçants partenaires — accès pratique depuis Live

Complément **E73-EVO-LIVE-COMMERCANTS**, demandé le **6 novembre 2026**, lié à
ANO-MPL-E73-LIVE-05. La clôture historique de l'epic reste conservée.

L'habitant doit pouvoir choisir où se rendre sans quitter Live pour le catalogue
Coffrets. L'entrée **Commerçants** apparaît à côté du titre de l'accueil, dans la
place déjà réservée à ses commandes ; la navigation basse à quatre entrées reste
lisible sur petit écran. L'annuaire dispose des entrées **Animations / Commerçants**.
Depuis une animation classique et son parcours personnel, **Les commerçants de
l'animation** ouvre directement sa liste filtrée. Les visites d'un passeport
proposent aussi **Adresse et horaires**.

| Critère | Comportement observable |
| --- | --- |
| LM01 | L'annuaire `/live/commercants` présente les commerçants actifs d'animations publiques en cours ou à venir, avec recherche par nom et filtre de commune. Une sélection explicite d'animation peut aussi consulter ses partenaires après clôture, si elle reste publiquement visible. |
| LM02 | `/live/commercants/:id` présente d'abord l'adresse, l'itinéraire et les horaires publiés, puis les animations publiques associées ; chaque animation rejoint sa fiche Live. Les contenus éditoriaux et informations d'accessibilité restent secondaires. |
| LM03 | Une adresse ou des horaires absents sont explicitement signalés. Aucune ouverture actuelle, distance, photo de remplacement, adresse ou donnée de contact n'est inventée. Les coordonnées opérationnelles ne deviennent pas publiques. |
| LM04 | Les filtres restent dans l'URL et le retour conserve le contexte animation, parcours ou liste. Après une erreur de page suivante, les résultats déjà chargés restent visibles et le réessai reprend cette page. Une réponse obsolète ne remplace pas un filtre plus récent. |
| LM05 | Aucun lieu futur d'une chasse n'est révélé par l'annuaire ni par le filtre commerçant du catalogue. La chasse conserve le lieu courant autorisé et son itinéraire ; aucune nouvelle fiche publique d'un lieu secret n'est créée. |
| LM06 | Sur mobile 320 px et bureau, les commandes restent accessibles et sans débordement horizontal. L'accès aux commerçants ne repousse pas la première action d'animation sous la navigation basse de l'accueil. |
| LM07 | Depuis la fiche commerçant, « Ses animations » affiche près du titre un unique badge « Déjà inscrit » pour chaque animation disposant d’une participation avec accès personnel dans le carnet local. Les identifiants sont rapprochés selon la normalisation partagée. Plusieurs participations ne dupliquent pas le badge ; favoris, simples suivis et entrées sans accès ne le déclenchent pas. Le clic conserve la fiche publique et son retour au commerçant. |
| LM08 | La section réutilise l’index des inscriptions de Découvrir et suit les ajouts, modifications et retraits du carnet, y compris entre onglets, sans consulter le détail de chaque animation. Pagination, ordre et focus restent stables. Carnet indisponible ou absence d’accès local n’affichent aucun « Non inscrit » ; la liste publique reste consultable. Le repère est propre à cette origine et cet appareil, sans accorder de droit d’accès. |

**Correctif du 22 novembre 2026 — LM07/08.** Dépôts affectés : Marketplace/Live
(présentation et tests) et Projet (critères et principes UX). Aucun changement
d’API, de règle métier, de stockage, de migration, de configuration ou du
générateur de démonstration. Les guides Commerçant et Animation ont été examinés :
sans impact, leurs écrans et procédures restent identiques. Les scénarios
`live-merchant-registrations.spec.cjs` couvrent le repère et ses mises à jour ;
les tests partagés d’index des inscriptions portent la sélection des accès.
Leur exécution locale reste distincte d’une vérification distante.

### Contrat et responsabilité

Deux lectures sous `/public/animation-locale` :

- `GET /commercants` : filtres `commune_id`, `animation_id`, `q` (100 caractères
  maximum), `cursor` et `page_size` (25 par défaut, 100 maximum ; Live demande 12).
  Réponse `items`, `count` de la page, `pagination.page_size`,
  `pagination.next_cursor` et `has_more`. Aucun total global déduit du nombre chargé.
- `GET /commercants/{commercant_id}` : fiche d'un commerçant actif associé à une
  animation classique publiquement visible, y compris clôturée. Refus 404 hors
  de ce périmètre ; filtres facultatifs `commune_id` et `animation_id` conservés.

Chaque ligne expose `id`, `nom`, `adresse`, `commune`, `image_url` et
`horaires_texte`. La fiche ajoute `profil_publie`, `description`, `site_web_url`,
`acces_transport` et `accessibilite`. Ces contenus sont lus uniquement dans la
version publiée du profil. Aucun numéro de téléphone public n'existe actuellement
sur ce contrat : `contact_telephone`, destiné aux opérations, n'est pas utilisé.
Les liens de site acceptent HTTP(S) uniquement, sans identifiant intégré.

`ServiceCommercantsLive` compose une projection de lecture avec les prédicats
existants de `ServiceCatalogueAnimationsPubliques` : publication, commune,
abonnement, modèle, période et associations effectives, dont retraits acceptés.
Cette lecture SQL reprend la frontière du catalogue public existant ; elle ne
porte aucune nouvelle transition ni règle de validation. La règle de passage
reste dans le domaine et les accès QR conservent leur contrôle d'ouverture.
Le partage du prédicat commerçant évite une seconde règle d'appartenance.

La recherche et les associations sont filtrées en stockage. La pagination ordonnée
nom/identifiant charge au plus `page_size + 1` lignes, avec un curseur lié aux
filtres ; un curseur invalide est refusé en 422. Les profils sont joints dans la
même requête, sans requête par commerçant ni collecte exhaustive d'animations.
Les animations de la fiche utilisent le catalogue public existant filtré par
`commercant_id`, avec sa propre pagination.

### Impacts et vérification

- Backend et Marketplace/Live : nouvelle lecture et parcours. Sources OpenAPI
  documentaires E41/E42 et copies embarquées Animation/Pro synchronisées depuis
  l'export hors ligne, uniquement pour les deux routes et cinq modèles concernés.
  Aucun changement d'interface Pro ou Animation, ni du contrat moteur de jeu.
- Sans migration : les adresses et versions publiées existent déjà. Le générateur
  de démonstration n'a pas de nouveau champ obligatoire ; les preuves utilisent
  des fixtures synthétiques. Aucun jeu ni compte TEST modifié.
- Exploitation : livrer backend et PWA ensemble ; une API ancienne produit une
  indisponibilité explicite et un réessai, jamais une liste fictive. Aucune nouvelle
  variable, permission, tâche planifiée ou notification.
- Backend : 34 tests ciblés réussis, dont six scénarios PostgreSQL/HTTP réels sur
  une base locale jetable ; 660 contrôles d'architecture réussis. Rejeu final de
  deux scénarios de curseur mal typé et parité des filtres réussi, avec recouvrement
  de la campagne précédente. Un scénario supplémentaire vérifie une seule requête
  et au plus 26 lignes pour une page de 25 sur 102 commerces ; cette mesure locale
  ne constitue pas une recette de charge. Base jetable arrêtée après vérification.
- Présentation : `live-merchants.spec.cjs`, `live-home-density.spec.cjs` et
  `live-qr-opening.spec.cjs` couvrent 22 scénarios distincts. La première intégration
  repoussait l'action de l'accueil sous la navigation ; correction vérifiée sans
  affaiblir l'assertion. Dernières exécutions : 12 scénarios parcours/QR réussis,
  puis dix scénarios annuaire/accueil réussis après compaction. Build de production
  isolé, écrans 320/390/1280 px, captures mobiles et bureau, aucun trafic métier
  réel. ESLint ciblé réussi ; les cinq modèles et deux routes exportés concordent
  avec le générateur et leurs références se résolvent. Contrats consommateurs :
  quatre tests Animation et 34 tests Pro réussis. Les campagnes antérieures se
  recouvrent et ne s'additionnent pas.
- Limite : aucun succès distant ou déploiement TEST n'est déduit des preuves locales.

## Évolution du 7 novembre 2026 — adhésion habitant (E73-EVO-LIVE-ADHESION)

### Besoin, décision et portée

En tant qu’habitant, je veux comprendre immédiatement ce que je peux faire,
retrouver facilement mon parcours et ressentir mes progrès, afin de prendre
plaisir aux animations locales et de revenir lorsqu’un événement me concerne.

La demande du 7 novembre intègre les **13 recommandations A01 à A13** du
[rapport d’audit](../../comptes-rendus/audits/marketplace/localeo-live-adhesion-ux-ui-2026-11-07.md)
dans E73. Cette section est leur source de spécification, distincte du constat
daté d’audit. Le backlog canonique référence les critères **E73-LA-01 à 17**.
**État de l’évolution : trois lots implémentés localement, qualification de
charge LA-16 encore partielle ; preuves et limites au
[bilan](verification-livraison.md#réalisation-locale-de-lévolution).** La
[conception détaillée](localeo-live-adhesion-conception.md) fixe désormais les
contrats, les choix bornés de V1, les budgets et les tests des 13 recommandations.
La clôture historique d’E73 reste inchangée ; aucune preuve ancienne ne valide
ces nouveaux critères. Le périmètre ne modifie pas les règles des jeux.

Référence examinée : Marketplace/Live `e94201b`. L’audit du code et des scénarios
existants constitue le point de départ ; aucune recette visuelle connectée sur
TEST ni mesure d’adhésion n’est disponible. Le bénéfice attendu reste à mesurer.

Décisions de conception de cette évolution :

- **LA-D01 — Prochaine action** : étendre l’accueil personnel au parcours non
  urgent. Cela complète E73-EVO-LIVE-ACCUEIL-RAPPELS ; les deux indicateurs
  d’urgence existants restent décidés par le backend. Aucun nouveau rappel
  automatique n’est créé par ce changement d’ordre de présentation.
- **LA-D02 — Recherche complète** : remplacer, pour le programme public, la
  recherche limitée aux pages déjà chargées de LC11 par une recherche serveur
  paginée sur le périmètre sélectionné. Le filtre local reste adapté aux
  références « Pour plus tard » stockées sur cet appareil, sans les faire passer
  pour un catalogue exhaustif. LC11 conserve son identifiant et ses preuves historiques.
- **LA-D03 — Continuité sans compte** : guider e-mail, carnet et installation
  en réutilisant les mécanismes E42/E74 ; ne pas promettre une synchronisation.
  L’inscription directe E74 est conservée : le mail donne accès au suivi, il ne
  constitue pas une nouvelle étape de qualification.
- **LA-D04 — Ludique et utile** : valoriser les acquis confirmés, sans points
  fictifs, séries quotidiennes, classement social, urgence artificielle ni
  incitation à ouvrir l’application sans événement utile.
- **LA-D05 — Réemploi** : conserver les quatre entrées basses, la recherche en
  loupe, l’annuaire, les lots unifiés, l’agenda de tirage, les notifications,
  les retours et rafraîchissements partagés ; harmoniser leur orchestration.
- **LA-D06 — Options du rapport** : les 13 recommandations sont couvertes
  ci-dessous. La carte interactive, une récupération groupée par e-mail,
  la synchronisation multi-appareils, un score permanent et le partage d’un
  bilan personnel restent des pistes hors première réalisation. Le filtre
  « en famille » reste conditionné à une qualification explicite des données ;
  il ne sera pas déduit du modèle de jeu ou d’un texte libre.

### Critères complémentaires et parcours attendus

| Critère | Audit / priorité | Déclencheur et résultat attendu, y compris refus ou absence de donnée |
| --- | --- | --- |
| **E73-LA-01** | A01 / P1 | À l’ouverture de Mon Live, une participation disponible non terminée peut être proposée même sans indicateur d’urgence. Une seule action principale personnelle est mise en avant ; les autres restent accessibles sans répéter une grille complète. Un blocage opérationnel explicite concernant cette action est présenté avant elle. Sans accès personnel, proposer la récupération ; sans participation, présenter la découverte ; en erreur, conserver l’accès au carnet et ne pas annoncer un faux état vide. |
| **E73-LA-02** | A02 / P1 | Après succès confirmé d’une inscription tombola directe, montrer « Inscription enregistrée » et deux étapes visuelles pour retrouver le lien personnel puis ajouter au carnet. Le tirage n’est daté que si sa date publique est connue. Une réponse incertaine ou en cours ne devient pas un succès. Aucun token, donnée d’un inscrit préexistant, seconde chance ou nouvel e-mail n’est créé par le simple affichage de cet écran. |
| **E73-LA-03** | A03 / P1 | Depuis un carnet vide ou l’aide d’installation, « Retrouver mes participations sur ce téléphone » propose : lien disponible, lien perdu, changement de téléphone. Chaque choix utilise la récupération autorisée ou la sauvegarde existante. Import impossible, stockage refusé et accès expiré donnent une issue utile sans effacer le carnet existant ni réinscrire. L’installation est facultative ; aucune conservation inter-navigateurs automatique n’est promise. |
| **E73-LA-04** | A04 / P1 | Chaque carte de découverte présente nom, commune, période, promesse du défi et action principale ; au plus un indicateur de dynamique est mis en avant, les autres restent consultables dans la fiche. Favori et partage restent secondaires. La formulation concrète reflète la mécanique réelle : une validation n’est pas automatiquement une visite. Image du flyer seulement si configurée ; sinon pictogramme et composition graphique. Règlement, conditions et données complètes restent accessibles avant inscription. |
| **E73-LA-05** | A05 / P1 | Une recherche du programme trouve une animation publique autorisée même située au-delà de la première page, sans télécharger toutes les pages. Commune(s), texte, type et période sont filtrés côté serveur. « Aujourd’hui » et « Ce week-end » sont expliqués en dates de Paris. Les favoris ont un accès nommé visible lorsqu’ils existent, distinct des participations. Une animation devenue inaccessible est signalée à l’ouverture sans perdre silencieusement le favori. |
| **E73-LA-06** | A06 / P1 | Dans une participation, un indicateur de nouvelles ouvre la messagerie filtrée sur cette animation. Le non-lu ne disparaît pas par simple affichage d’un badge. Le parcours distingue accord organisateur, permission navigateur et préférences de rappels, avec des états compréhensibles et une modification volontaire. Le refus de push ne bloque ni participation ni messages autorisés dans Live ; aucune activation groupée implicite. |
| **E73-LA-07** | A07 / P2 | Une étape nouvellement confirmée déclenche un retour visuel bref, une progression exacte et la prochaine action autorisée. Un réaffichage, une réponse obsolète ou un reçu déjà traité ne rejoue pas une victoire comme un nouvel acquis. Mouvement réduit : équivalent statique. Sans résultat confirmé, aucune célébration ni progression supposée ; 100 % n’équivaut pas à une qualification. |
| **E73-LA-08** | A08 / P2 | Mes lots distingue utilisable/à retirer, nouveauté et historique pour Coffrets, bons numériques et lots libres externes. Chaque carte fournit l’action réelle : présenter le bon, ouvrir le coffret ou consulter les consignes de retrait. Lieu/échéance connus sont visibles avant les détails ; absence explicitée, date non inventée. Lots consommés, retirés, expirés ou révoqués ne sont pas promus comme utilisables ; un état ancien est revalidé à l’ouverture. |
| **E73-LA-09** | A09 / P2 | Une participation qualifiée montre le prochain tirage connu, l’agenda existant, le résultat lorsqu’il est publié et les nouvelles associées. Sans date, afficher « Date à annoncer ». Après résultat, proposer un prochain défi public dans les communes sélectionnées s’il existe, sinon un retour au programme. Réutiliser les notifications existantes et expliciter leur disponibilité, sans promettre ni envoyer un nouveau type d’alerte non pris en charge. |
| **E73-LA-10** | A10 / P2 | Accueil, découverte, fiche, parcours, lots, communes et messages partagent les mêmes styles de titre, actions, retour, rafraîchissement et états. Une couleur ou un pictogramme ne porte jamais seul une information métier. La personnalité locale vient des contenus publiés et de motifs/pictogrammes sobres ; aucun flux, nombre de présents ou visuel de lieu n’est simulé. Les styles partagés sont consolidés, sans empilement de surcharges par écran. |
| **E73-LA-11** | A11 / P2 | Depuis une étape ou un commerce connu et autorisé, l’habitant trouve adresse, horaires publiés, itinéraire et retour au même contexte de participation. Un lieu futur de chasse reste caché. Sans adresse/horaires, expliquer l’absence ; ne pas inférer « ouvert maintenant », distance ou temps de trajet. L’annuaire existant est réutilisé. |
| **E73-LA-12** | A12 / P2 | L’aide distingue inscription, jeu et retrait ; elle propose un contact d’organisation uniquement s’il est explicitement publiable et disponible. Sans contact public, conserver l’orientation vers les supports connus. Aucun téléphone privé de commerçant, membre d’équipe ou support interne n’est exposé ; aucun message n’est envoyé automatiquement. |
| **E73-LA-13** | A13 / P3 | Après fin d’animation, un bilan personnel compact présente les seuls acquis attestés, le résultat autorisé et l’avis facultatif existant, puis une suite locale pertinente. Ne pas assimiler non-gagnant à non-participant, ni absence de lot à résultat perdu. Si les faits nécessaires manquent, omettre la statistique ; aucune reconstitution narrative de lieux secrets. |
| **E73-LA-14** | Transverse / P1 | Aux formats 320 × 568, 390 × 844 et 1280 × 800, aucun défilement horizontal ; commande principale identifiable, cibles principales de 44 px minimum, focus visible et retour cohérent. Tester aussi zoom/texte à 200 %, clavier ouvert, lecteur d’écran et mouvement réduit. La navigation fixe ne masque ni champ focalisé ni action. |
| **E73-LA-15** | Transverse / P1 | Sur réseau lent, indisponible ou rétabli, distinguer chargement, données déjà connues, indisponibilité et vide réel. Annuler/ignorer une réponse devenue obsolète, préserver filtres et accès lors des retours, permettre un réessai explicite. Aucun POST métier rejoué automatiquement pour améliorer la fluidité ; aucun QR ou droit nouveau tiré d’un cache ancien. |
| **E73-LA-16** | Transverse / P1 | Les lectures ajoutées ou étendues respectent filtrage/pagination en stockage, bornes de page et de concurrence, absence de N+1 et isolation des accès. Les preuves de performance déclarent données, budgets, cache, trafic et saturation ; une mesure absente n’est pas un succès. Les scénarios avec plusieurs communes, participations, messages et lots simultanés complètent la fixture d’accueil simple. |
| **E73-LA-17** | Transverse / P2 | Le plan de mesure distingue découverte, inscription confirmée, ajout au carnet, reprise, étape, message et usage du lot. Les événements respectent la politique d’analytics et son consentement ; aucun e-mail, token, QR, identifiant personnel ou position précise ajouté. Une mesure de retour indique population et période réellement observables ; aucune fusion implicite d’appareils ni promesse de gain chiffré sans référence initiale. |

### Ordre de l’accueil et règles de présentation

Le bloc personnel est une aide à la décision, pas un nouveau moteur métier.
Ordre cible : information opérationnelle explicitement bloquante pour le parcours
concerné ; participation réunissant fin proche et presque terminée, puis fin proche
seule, puis presque terminée seule (ordre existant conservé) ; nouveau lot
encore utilisable ; participation ordinaire disponible à reprendre ; rendez-vous
de tirage qualifié. Au sein d’une catégorie, départager par échéance connue
croissante, puis identifiant stable ; une date absente vient après les dates connues.
Un lot déjà connu mais utilisable reste accessible par Mes lots et un signal
secondaire. Les indicateurs non prioritaires restent compacts ; l’habitant conserve
l’accès à toutes ses participations. Une information manquante ne crée pas d’urgence.
L’importance `URGENT` d’un message ne prouve pas un blocage et ne peut désactiver
une action de jeu. Le motif bloquant et la capacité refusée doivent provenir de
l’état ou de l’action autoritaire du moteur. La V1 exploite seulement les motifs
effectivement présents dans les lectures autorisées. Sinon, le message reste une
information mise en avant, sans changement de droits.

Cette hiérarchie précise la proposition ouverte de l’audit ; elle est une décision
de présentation de cette spécification, pas un constat du produit existant.
Les projections personnelles sont bornées : ne pas parcourir toutes les pages
du carnet distant pour choisir un gagnant de classement. **Décision LA-T01** :
50 suivis, 25 récompenses et 25 tirages au maximum dans les fenêtres initiales ;
classement uniquement sur ces candidats, « Parmi vos suivis chargés » si une
source est partielle/indisponible ou un accès local non lié. Pas de nouvelle
projection de classement global. Ne pas appeler cette sélection « dernière
activité ». Aucun nouvel historique de comportement personnel n’est requis.

Pour le catalogue, « Aujourd’hui » couvre la date civile courante à Paris.
« Ce week-end » couvre samedi 00:00 à lundi 00:00 ; samedi/dimanche, il s’agit
du week-end en cours, sinon du prochain. L’animation doit chevaucher cette fenêtre
et satisfaire les prédicats publics existants ; début inclus, fin exclue selon
les conventions des dates du catalogue. Le libellé présente les dates résolues.
Une période ne promet ni inscription ouverte ni commerce ouvert à cet instant.

### Propriétaires, contrats et compatibilité

Les règles de publication, scan et parcours restent dans le domaine Animation
et les politiques de moteur existantes. Les états de gain/remise restent dans
leurs propriétaires E73 ; les règles d’accès personnel et d’inscription restent
E42/E74. La présentation ne calcule ni qualification, ni validité de QR, ni
éligibilité à partir du pourcentage, des dates du téléphone ou d’un e-mail déclaré.
Les préférences et droits de communication existants gardent leur propriétaire ;
un nouveau point d’entrée UI n’autorise aucune campagne supplémentaire.

| Surface / producteur et consommateur | Réemploi et contrat cible détaillé dans la conception |
| --- | --- |
| Catalogue public : `ServiceCatalogueAnimationsPubliques` → client Live / LiveDiscovery | La route `/animations/recherche` expose les filtres avec les prédicats publics. L’adaptateur de Découvrir demande le total filtré pour ses compteurs. Le curseur conserve ce total entre les pages et la route historique conserve son format. Paramètres, ordre, curseur et erreurs au §3.1 de la conception. |
| Tableau de bord : `ServiceTableauDeBordLive` → useLiveDashboard / LiveHome | Réutiliser progression, disponibilité, fin/résultat/date de tirage. Ordre actuel `ACTIVES_PUIS_HISTORIQUE_UUID` conservé ; classement local à la fenêtre déclaré selon LA-T01. Ni prochaine étape ni dernière activité ajoutées à ce DTO. |
| Participation / moteur / QR / PIN → jeu et commerçants | Réutiliser la prochaine action et les lieux déjà autorisés. Un DTO de prochaine action éventuel contient un identifiant et un contexte autorisés, jamais un lieu futur ni une règle réimplémentée. Les contrats moteurs fermés exigent alignement des copies embarquées si leur schéma change. |
| Messages / préférences → participation et messagerie | Filtre serveur par animation disponible ; nouvel indicateur booléen dédié par animation, basé sur EXISTS et mêmes accès, défini au §3.2. Pas de compteur global réinterprété. Publication, adaptation, clôture et résultat ont déjà des producteurs ; les réutiliser, ainsi que les rappels dédiés, sans doubler les envois. |
| Lots / tirages → Mes lots / accueil / bilan | `RecompenseLive` fournit nature, état, échéance, consignes, responsable et lien ; le détail du bon, sous accès personnel, fournit lieu de remise et actions disponibles. Ne pas produire un QR à partir du résumé. Le lot externe n’a pas d’adresse/échéance structurée : présenter les consignes existantes sans convertir le lot en bon ni extraire des droits du texte. |
| Contact de support public → aide Live | Nouveau contact facultatif dédié, publication explicite, sous-ressource de gestion versionnée et lectures publique/personnelle filtrées ; stockage et droits fixés aux §3.3/3.4. Aucun réemploi d’une coordonnée privée. Le repli sans contact ne remplace pas le développement du contact publiable. |
| Analytics → événements de parcours | Événements et enums fermés définis au §4.1 ; identité éphémère et collecte désactivée conservées. Pas de mesure de rétention inter-appareils ; tests transport désactivé/refus sans fournisseur réel. |

Les projections personnelles de **Mes lots**, du bon et de la participation
exposent `remise_at`, un instant UTC facultatif. Il provient de la déclaration
de remise en vigueur pour un lot externe ou de la validation en vigueur pour
un bon numérique. Le lien personnel d’attribution d’un lot externe expose le
même instant. Une correction retire l’horodatage de la remise annulée. Les
lots remis affichent « Retiré le » avec cet instant en heure de Paris.

L’annuaire public exclut actuellement toutes les chasses. Pour LA-11, conserver
l’itinéraire du lieu déjà autorisé par le parcours ; une fiche plus complète de
ce lieu utilise la lecture personnelle dédiée du §3.4, pas le retrait de l’exclusion
de l’annuaire public. Le propriétaire moteur décide ce qui est révélé.

Les OpenAPI documentaires restent dans `localeo-projet` (E41/E42 et schémas
concernés), leurs générateurs dans le backend, les copies embarquées chez leurs
consommateurs. Aucun OpenAPI runtime n’est modifié par cette spécification ;
les contrats cibles précis sont dans la conception et devront être générés avec
leurs producteurs lors de l’implémentation. Live ancien et backend nouveau doivent conserver
leurs contrats existants ; un Live nouveau sur backend ancien désactive les
nouveaux filtres avec une explication, sans les ignorer silencieusement.

### Données, bornes et livraison

Le volet purement UI ne demande pas de migration : les inscriptions, gains,
consentements et carnets ne sont pas transformés. La table additive
`animation_contacts_publics` est requise. La recherche réutilise les index v276 ;
les mesures pourront imposer un index additionnel. Pas de migration des moteurs.
Le numéro de migration sera attribué au développement, sans modifier les SQL appliquées.
Les dates et doublons d’une navigation vivante doivent être traités explicitement.

Bornes de conception pour la recherche étendue : 10 communes sélectionnées au
maximum, texte 120 caractères au maximum, 12 résultats demandés par Live,
plafond serveur 50 conservé, lecture `limit + 1` racines et enrichissement groupé.
Curseur par clé lié aux filtres, à l’accès et à l’ordre total ; pas d’offset
profond, de chargement exhaustif ni de total global fictif. Deux requêtes de
catalogue au plus en vol dans Live ; recherche temporisée et requête précédente
annulée lors d’un changement de saisie. Cache LRU de 5 contextes, 5 pages de 12
par période et 120 cartes au maximum par contexte ; puis navigation par fenêtres
avec retour utilisable, selon la conception §3.1.

Pour les nouveaux chemins, les budgets p95/p99,
requêtes, mémoire/DOM et saturation sont fixés au §5 de la conception, selon
la [convention de performance](../../architecture/general/performance-volumetrie.md).
Ce sont des objectifs à mesurer, pas des résultats de conformité. Prévoir N/10N,
filtres rares/vides, première/page profonde,
caches froid/chaud et charge mêlant lecture, inscription et validation sur une
cible isolée. La revue documentaire ne remplace ni ces mesures ni les plans SQL.

Livrer le backend compatible et ses éventuelles migrations/readiness avant les
capacités Live qui en dépendent. Aucun nouveau flag, job, permission caméra,
permission push ou envoi n’est activé par ce document. Les composants UI
indépendants peuvent être livrés séparément après leurs tests. Le retour à un
ancien frontend doit conserver carnets et droits ; un stockage local additionnel
ne contient ni nouveau secret ni projection narrative. Les garde-fous du service
worker restent en place. Configuration, ordre exact et diagnostic de version
sont décrits au §4.3 de la conception et seront vérifiés dans le bilan à l’implémentation.

### Lots et matrice de traçabilité

Les critères transverses 14–17 s’appliquent à chaque lot concerné. La matrice
ci-dessous sert au suivi de cette évolution ; aucun registre concurrent n’est créé.
Cette matrice décrit les tests prévus ; leurs résultats réels et leurs limites
sont consignés au [bilan de réalisation](verification-livraison.md).

| Lot / critères | Propriétaire et comportement | Preuves prévues | Documentation / contrats | Fixtures / démonstration | Exploitation / état |
| --- | --- | --- | --- | --- | --- |
| **1 — Accompagner** : LA-01/02/03/04, accès favoris de 05, contextualisation existante de 06 | Live présente l’action ; domaine existant conserve inscription et droits. | Accueil non urgent/urgent/vide, trois participations + gain + message ; tombola succès/incertain/rejeu ; carnet absent/restauration refusée ; favoris ; retour et navigation mobile. Étendre les suites home, density, registration, recovery et messages existantes. | Cette section ; E74 inscription directe et E42 carnet par référence ; conception détaillée LA-T01. | Fixtures synthétiques sans compte réel, dont backend ancien, plus de 50 suivis et stockage refusé. Pas de génération TEST. | Fenêtres 50/25/25 et couverture partielle explicite ; aucune promesse de classement global. **Implémenté localement ; preuves et limites au bilan.** |
| **2 — Participer avec plaisir** : LA-07/08/10/11/12 | État confirmé par moteur/gains ; Live présente ; coordonnées uniquement publiées. | Succès vs reçu en cours, réponse tardive, mouvement réduit ; trois types de lots + révocation ; commerce connu/inconnu/secret ; aide sans contact public ; styles, clavier et zoom. | E73 dotation, LM01–06, E70 PIN préservés. Contact public versionné et lieu courant personnel définis au §3 de la conception. | États variés de lot, données absentes, chasse à lieux cachés, grand texte et image absente. Fixtures de contact et sauvegarde/restauration de la nouvelle table. | Migration additive contact public, droits ERP/Animation et readiness ; aucun nouvel envoi. **Implémenté localement ; preuves et limites au bilan.** |
| **3 — Revenir utilement** : recherche serveur LA-05, approfondissement 06, LA-09/13/17 | Catalogue et droits côté backend ; bilan personnel à partir des faits autorisés ; analytics soumis au choix existant. | Résultat au-delà de page 1, filtres/cursor invalides, intercommunes, bornes et plans SQL ; non-lu et refus push ; tirage sans date/perdant/gagnant ; bilan sans donnée ; absence d’analytics sans consentement. | Contrats cibles §3, budgets §5 et recette §6 de la conception. Générer OpenAPI et aligner les lecteurs lors de l’implémentation ; guides message/aide et configuration à actualiser. | N/10N et données étrangères, lettres accentuées, week-end/changement d’heure, résultats partiels ; fournisseurs simulés. | Contrats et attributs implémentés ; mesures courtes N/10N exécutées. **Qualification de charge LA-16 encore partielle.** |
| **Tous — LA-14/15/16** | Présentation, transport et adaptateurs ; domaine inchangé. | Navigateurs isolés aux trois dimensions, 200 %, réseau lent/refus, annulation des requêtes, confidentialité, droits révoqués ; tests API/DB réels pour lectures modifiées. | Sources canoniques, contrats embarqués et reader tests selon changements effectifs. | Aucun mail, push ou base partagé requis pour les tests automatisés. | Vérification de livraison distincte du pilote et des appareils physiques ; **non exécutée**. |

Les scénarios et mesures d’adhésion avec habitants du rapport sont un suivi
produit recommandé. Conformément à **E73-DEC-CLOTURE-TESTS**, ils ne remplacent
pas les tests automatisés et ne constituent pas une condition de clôture du
développement. Les limites de vérification d’une PWA sur appareil réel restent
déclarées avant activation ; aucun résultat externe n’est présumé.

### Préparation détaillée et preuve documentaire

La couverture fonctionnelle A01–A13 est intégrée. La demande de spécification
détaillée du 7 novembre fixe les choix LA-T01–07 dans la
[conception](localeo-live-adhesion-conception.md) : fenêtres d’accueil assumées,
recherche complète paginée, présence de messages, contact public dédié,
lieu courant autorisé, bornes, budgets et recette. Les options exclues ne
constituent pas des arbitrages cachés bloquant ce périmètre. La réalisation,
la migration et les contrats ont ensuite été développés dans les dépôts concernés.
Les résultats applicatifs figurent au [bilan](verification-livraison.md).

La phase de spécification seule ne lançait pas le développement. La demande
d’implémentation suivante du 7 novembre est suivie dans le
[bilan E73](verification-livraison.md) avec la référence E73-EVO-LIVE-ADHESION.
Elle n’autorise pas de migration TEST, campagne, commit, push ou déploiement.

Contrôles documentaires du 7 novembre 2026, base projet `7245005` et modifications
locales : couverture des **13 recommandations et 17 critères uniques** contrôlée
par extraction, liens locaux sans erreur ni avertissement, **148 sources exportées
vérifiées**, contrôle des espaces du diff réussi. Revue indépendante de contrats
en lecture seule : inventaire des écarts intégré ; ordre des indicateurs combinés
préservé et importance d’un message distinguée d’une capacité bloquante du moteur.
Ces résultats prouvent la cohérence documentaire, pas l’exécution des critères.

La revue de conception détaillée a également précisé l’indicateur de non-lu
après révocation, les permissions ERP de contact public, les codes de conflit
existants et les trois révisions nécessaires au lieu courant. Ces constats sont
intégrés dans les contrats et les scénarios de recette du complément technique.

## Évolution du 8 novembre 2026 — hiérarchie et fluidité (E73-EVO-LIVE-HIERARCHIE)

**Spécification puis implémentation locale demandées le 8 novembre.** Les huit recommandations
R01–R08 de l’[audit après déploiement](../../comptes-rendus/audits/marketplace/localeo-live-hierarchie-fluidite-2026-11-08.md)
sont couvertes ci-dessous et dans le §7 de la
[conception existante](localeo-live-adhesion-conception.md#7-hiérarchie-et-fluidité--e73-evo-live-hierarchie).
La clôture historique E73 reste inchangée ; LA-16 conserve ses réserves de
performance. Les preuves de l’évolution précédente ne valident pas celle-ci.

### Objectif et décisions

Habitant sans compte nouveau : comprendre immédiatement le territoire proposé,
repérer les animations ouvertes et futures, trouver les commerces, puis agir
sans perdre son repère pendant une actualisation. L’agrément repose sur la
composition, les vrais visuels et les réponses de l’interface ; aucun indicateur
d’activité, gain ou disponibilité n’est fabriqué.

- **LH-D01 :** contexte communal compact → une action personnelle si disponible
  → navigation Animations / Commerçants → programme En ce moment / Prochainement
  → aides secondaires. Le résumé autonome « Ça se passe… » est absorbé dans
  cette composition ; aucun bandeau supplémentaire n’est ajouté.
- **LH-D02 :** périodes distinctes par composition, pictogramme et accent ; mêmes
  libellés dans les raccourcis et les sections, sans grossissement général des
  textes. Couleurs et composants réutilisent la charte Live.
- **LH-D03 :** première lecture, revalidation et changement de contexte sont
  trois états différents ; une donnée conservée ne constitue aucun droit.
- **LH-D04 :** navigation basse à quatre destinations conservée. La navigation
  Animations / Commerçants remplace l’entrée compacte de l’accueil et reprend
  le même composant dans l’annuaire. L’aperçu optionnel de deux/trois commerces
  évoqué dans l’audit n’est pas ajouté à l’accueil : visibilité assurée par cette
  navigation, sans appel réseau ni bloc supplémentaire. Cette option est
  explicitement traitée, pas un préalable manquant aux huit recommandations.
- **LH-D05 :** seuls les flyers configurés illustrent les animations. Sans
  flyer, variante graphique compacte avec pictogramme, jamais photographie de
  remplacement. Photos réelles des commerces conservées dans leur propre vue.
- **LH-D06 :** correction de présentation des doublons d’adresse exacts, sans
  réécriture automatique des données TEST. Commune de participation et adresse
  postale ne sont pas assimilées. Noms de démonstration « TEST… » conservés.

Ces décisions précisent LA-01/04/10/14/15/16 et remplacent les attentes de
composition incompatibles, notamment le résumé autonome et les messages
d’attente multiples. Elles ne retirent aucun contrôle de droits, de fraîcheur,
de couverture partielle, de dates Europe/Paris ou de performance.

### Critères complémentaires et preuves prévues

La réalisation locale des critères **E73-LH-01 à E73-LH-12** est suivie dans le
[bilan](verification-livraison.md), avec les preuves et contrôles non exécutés.
Les références R désignent le rapport, les références LA l’évolution précédente.

| Critère | Source | Précondition, action et résultat observable |
| --- | --- | --- |
| **E73-LH-01** | Composition, R01/04/07 ; LA-01/10 | Ouvrir l’accueil avec/sans suivi personnel : ordre LH-D01, contexte communal lisible avant l’action, une seule action personnelle et aucune zone vide réservée durablement à une action inexistante. À 390 × 844, jeu nominal de titres courts et sans action personnelle : première proposition et CTA entièrement visibles au-dessus de la navigation basse ; avec action personnelle, son CTA est prioritaire. À 320 × 568, titres longs et zoom 200 %, tout reste atteignable sans troncature utile ni défilement horizontal. |
| **E73-LH-02** | R01 | **En ce moment** et **Prochainement** possèdent un en-tête, un pictogramme et une séparation reconnaissables. Le compteur donne le total des résultats correspondant aux filtres, observé lors de la première page. Les cartes se chargent au défilement sans retirer les cartes précédentes. Le bouton de chargement reste utilisable au clavier. Si le serveur ne fournit pas de total, le libellé indique le nombre chargé. Zéro n’est annoncé qu’après une lecture réussie. |
| **E73-LH-03** | R02 | Première ouverture sans données, réponse lente puis succès/vide/erreur : titre et cadre stables, ossature non interactive de la liste et une annonce accessible par zone indépendante. Aucun message de chargement répété dans un titre, une explication et une ligne supplémentaire. Le vrai vide et le zéro ne précèdent jamais la réponse. Erreur avec Réessayer, sans boucle de relance. |
| **E73-LH-04** | R02 ; LA-15 | Actualiser le même contexte ou revenir après 60 s : conserver la dernière lecture de cette zone, sa position et le focus ; indiquer une seule revalidation discrète. Au succès, remplacer atomiquement la fenêtre affichée selon la procédure bornée du §7.3 de la conception ; un élément effectivement retiré restitue l’ancre au prochain élément conservé, sinon au titre avec annonce. En panne, indiquer que les résultats conservés datent de la dernière réussite avec Réessayer. Les zones saines restent utilisables. Les contenus privés révoqués/refusés sont retirés immédiatement ; aucun QR ou acte métier n’est autorisé depuis une copie périmée. |
| **E73-LH-05** | R02 ; LA-05/15/16 | Changer rapidement commune, filtre, capacité, installation ou participation : résultats uniquement du contexte courant ; annuler les demandes dépassées et ignorer leurs réponses tardives. Une invalidation d’accès purge la zone privée. Focus/visibilitychange/clics concurrents ne dupliquent pas une revalidation. Curseurs restent attachés à leur contexte ; pagination invalide propose une reprise sans mélange ni boucle. |
| **E73-LH-06** | R03 | Depuis l’accueil ou l’annuaire, ouvrir Animations / Commerçants : même navigation à deux liens, état actif explicite, accès au clavier et zone tactile de 44 px. Conserver l’URL et le retour de la vue précédente ; la sélection des communes suivies n’est pas modifiée. Un filtre d’animation issu d’une fiche reste visible et retirable dans l’annuaire, sans exposer les lieux secrets. Aucun cinquième onglet de navigation basse. |
| **E73-LH-07** | R04 ; LA-04 | Lire une carte passeport, tombola ou chasse : titre/commune, promesse adaptée au moteur, période, un indicateur réel maximum, CTA Découvrir l’animation. L’effort est compréhensible avant le CTA ; aucun passage imposé à la tombola publique, aucun lieu secret révélé. Favori/partage sont secondaires, nommés et accessibles. Favori ne vaut pas inscription ; ouverture de fiche ne prétend pas lancer le jeu. |
| **E73-LH-08** | R05 | Lire des cartes avec flyer, sans flyer, image lente ou en erreur : visuel configuré uniquement ; variante sans photo avec pictogramme et accent cohérents. Le chargement/échec d’une image ne déplace pas les commandes de la carte déjà affichée. Aucun grand rectangle vide pour une animation sans flyer connu. Informations complètes accessibles même sans image. |
| **E73-LH-09** | R06 | Consulter et filtrer l’annuaire, ouvrir un commerce puis revenir : cadre, retours, recherche, rafraîchissement et navigation cohérents avec Live. Résultat compact nom/repère territorial, Horaires et animations et Y aller si adresse exploitable. Adresse complète dans le détail ; absence explicite d’horaires/adresse, pas de statut « ouvert maintenant » déduit de texte libre. Photos réelles ou pictogramme, résultats paginés et couverture affichée. |
| **E73-LH-10** | R06, qualité des données | Une adresse comportant des lignes logiques consécutives strictement identiques n’est présentée qu’une fois par ligne dans le détail ; casse et espaces normalisés pour comparer, ponctuation/signification conservées. Valeur source et destination d’itinéraire inchangées. Des segments différents ou une répétition à l’intérieur d’une même ligne ne sont pas supprimés. Ne jamais remplacer l’adresse par la commune de participation ; libeller ce rattachement distinctement. Si le doublon vient de la source, le diagnostic le consigne ; aucun correctif de données distant implicite. |
| **E73-LH-11** | R07 | Après une réponse vide réussie, Prochainement affiche un état compact et un seul lien Modifier mes communes ; aides de récupération secondaires, fraîcheur discrète. Une panne affiche un état d’erreur, pas une absence d’animation. Aucun horodatage de participation ni lien personnel redondant n’occupe l’accueil sans suivi connu ; une couverture incomplète reste signalée. |
| **E73-LH-12** | R08 ; LA-07/14 | Navigation, clic, retour de fiche et succès confirmé : retour visuel immédiat, transitions courtes, focus et position cohérents. Mouvement réduit supprime les effets non essentiels. Aucun carrousel automatique, clignotement ou célébration sur GET/refresh ; réussite uniquement selon reçu confirmé existant. Les contrôles et la navigation fixe ne masquent aucun CTA ciblé au clavier. |

### Matrice des responsabilités et impacts

| Critères | Propriétaire / contrat | Recette cible ; résultats de réalisation au bilan E73 | Documentation / fixtures / exploitation |
| --- | --- | --- | --- |
| LH-01/02/06/07/08/11/12 | Marketplace/Live : présentation et navigation ; domaine Animation conserve statuts/dates/éligibilité. API publiques et contrat E42 inchangés. | Étendre Playwright home-density, home-community, discovery-dynamics, discovery-continuity et merchants ; clavier, zoom, mouvement réduit, image lente/absente, variantes moteur. | Cette section et conception §7 ; fixtures nominales et denses. Aucun SQL, permission, secret ou nouveau média requis. |
| LH-03/04/05 | Hooks Live/transport : état de lecture et concurrence ; backend reste autorité d’accès, gains, révocation et lieux. | Tests Node état/contexte puis navigateur : réponse différée/inversée, panne partielle, répétition refresh, installation retirée, ancien backend, curseur périmé ; comptage HTTP et limites mémoire/DOM. | Recette §7 ; données synthétiques et API simulée. Pas d’API privée en cache persistant, aucun nouvel appel par carte. Budgets LA-16 conservés. |
| LH-09/10 | Consommateur annuaire public ; producteurs d’adresse inchangés, aucun rapprochement métier local. | Fixtures adresse multilignes répétée, adresse monoligne, rattachement distinct, adresse manquante, pagination et retour contextuel ; diagnostic producteur si reproduction du défaut. | Démonstration par fixtures isolées, pas de réparation TEST ; itinéraire et stockage inchangés. Pas de migration ni de changement du générateur tant que le diagnostic ne démontre pas une cause générateur. |

**Préparation :** huit recommandations spécifiées ; pas d’arbitrage métier
bloquant identifié. Le rendu final sera validé par les critères ci-dessus,
sans promesse chiffrée d’adhésion. Tests techniques requis pour déclarer cette
évolution terminée ; essais habitants et appareils physiques suivis séparément
selon E73-DEC-CLOTURE-TESTS. Les résultats applicatifs de la réalisation suivante
du 8 novembre sont consignés au bilan et ne valent pas déploiement.

## Évolution du 8 novembre 2026 — performance des lectures Live (E73-EVO-LIVE-PERFORMANCE)

**Complément du 28 novembre 2026.** Le visuel choisi dans **Publication → Visuel de l’animation** alimente les vignettes et la fiche. **Découvrir → Animations** utilise le paysage de 480 × 270 px et 35 Kio maximum en couverture. **Ses animations** sur la fiche commerce demande le carré de 216 px et 15 Kio maximum. Pour E73-LH-08 et E73-LP-11, le pictogramme remplace le visuel absent ou indisponible dans l’emplacement réservé à chaque vue. La visibilité et le choix courant sont vérifiés à la lecture. [Rendu et recette E85-EVO-VISUEL](../epic-85-parcours-organisateur/visuel-animation.md#couverture-des-cartes-découvrir-dans-live)

**Spécification demandée, implémentation non engagée dans cette phase.** Cette
évolution traite tous les constats API-01 à API-08 et LIVE-01 à LIVE-03 du
[rapport de performance](../../comptes-rendus/audits/backend/audit-performance-api-localeo-live-2026-11-08.md).
Elle complète LA-16 et LH-03/04/05 sans modifier la clôture historique E73,
les règles de jeu, les droits, les gains ni l’historique des habitants.

Objectif : afficher les éléments utiles sans attendre le reste du carnet,
éviter les allers-retours répétitifs et qualifier les lectures sur des volumes
et un trafic représentatifs. Les mesures TEST et locales de l’audit décrivent
l’existant ; elles ne valident pas les critères cibles ci-dessous.
La [conception §8](localeo-live-adhesion-conception.md#8-performance-des-lectures--e73-evo-live-performance)
fixe les contrats, limites, budgets, migrations éventuelles et preuves.

### Critères complémentaires

| Critère stable | Source du rapport | Précondition, action et résultat observable attendu |
| --- | --- | --- |
| **E73-LP-01** | API-01 | Consulter l’ancien catalogue aux tailles 1/12/50 avec curseur : configurations, retraits et clé de continuation sont groupés. Le nouveau lecteur peut demander une page sans total exhaustif ; un ancien lecteur conserve son total et son format. Le nombre SQL n’augmente pas par carte et la visibilité reste identique. |
| **E73-LP-02** | API-02 | Ouvrir une fiche publique avec partenaires et lots : les temps sont attribués par étape, les enrichissements prouvés coûteux sont regroupés et le budget §8.6 est respecté. Fiche inaccessible ou capacité moteur incompatible : refus existant, aucun détail privé ni lieu secret exposé pour accélérer l’affichage. |
| **E73-LP-03** | API-03 | Lancer ensemble dashboard, récompenses et tirages : chaque requête authentifie l’installation courante dans sa UoW ; l’activité est rafraîchie au plus une fois par minute, sans trois écritures systématiques. Secret erroné ou installation révoquée : refus courant, aucun résultat conservé comme autorisation. |
| **E73-LP-04** | API-04 | Consulter des pages de 1/10/50 tombolas publiques : preuves email et faits sont chargés par page ; aucun SELECT par preuve. Qualification, absence de preuve, retrait et règlement restent décidés par le moteur existant. |
| **E73-LP-05** | API-05 | Hors messagerie, lire seulement un indicateur global ou par animation. Dans la liste, le nouveau lecteur peut paginer sans recompter les non-lus ; il ne présente jamais le nombre chargé comme un total global. L’ancien lecteur garde son entier exact. Lire une liste n’acquitte aucun message. Messages personnels : preuves courantes ; notifications historiques : périmètre installation conservé. L’indicateur par animation garde sa preuve personnelle sur les deux branches et ne révèle rien après révocation ; le badge global reflète les éléments encore lisibles dans la liste, sans accorder de droit sur leur destination. |
| **E73-LP-06** | API-06 | Demander une page initiale ou profonde de lots : contrôle minimal de visibilité avant une unique lecture de cette page, sans projeter toute la fiche ni relire la première page. Le retrait public entraîne le même refus qu’avant. |
| **E73-LP-07** | API-07, plafond | Rechercher des animations avec/sans plafond et 0/1 000/10 000 inscrits : l’ouverture garde la sémantique du décompte autoritaire actuel ; les plans et budgets sont vérifiés. Une optimisation n’utilise jamais le nombre de qualifiés à la place des inscrits ni un compteur désynchronisé. |
| **E73-LP-08** | API-07, annuaire | Rechercher les commerces par nom et commune/animation, premières et pages profondes : coût et plans qualifiés, index alignés sur le prédicat réel si nécessaire. Un commerce hors commune mais partenaire reste trouvable ; les lieux de chasse cachés restent exclus. |
| **E73-LP-09** | API-08, readiness | Mesurer et éviter les contrôles readiness redondants dans une même demande, sans affaiblir la détection de schéma/index/trigger invalide. V1 conserve un contrôle DB courant par recherche ; le cache positif inter-requêtes proposé dans l’audit n’est pas retenu sans mécanisme d’invalidation prouvé. Projection indisponible : refus `CATALOGUE_ANIMATION_EN_PREPARATION`, puis récupération après réparation. |
| **E73-LP-10** | API-08, cartes | Le nouveau lecteur négocie une projection de carte versionnée, sans règlement, description complète ni collections embarquées. Affichage de la même promesse et du même indicateur réel, sans inventer de valeur ; ancien client inchangé, détail complet accessible à son ouverture. |
| **E73-LP-11** | API-08, flyer | Afficher un flyer configuré : miniature bornée issue du vrai fichier, géométrie stable et retrait public vérifié à chaque lecture. Sans image ou en cas de refus/erreur, variante graphique existante ; aucun visuel inventé, aucune ancienne image publique servie par un cache durable. |
| **E73-LP-12** | LIVE-01 | Ouvrir un carnet 1/10/50 puis plus de 50 entrées : les résumés locaux sont immédiats et explicitement à vérifier, seules les 12 entrées de la page courante sont revalidées progressivement. Une entrée lente ne bloque pas les autres ; le lien personnel ciblé est prioritaire. Le clic n’entraîne pas une triple lecture. Deux participations à la même animation gardent des tokens, droits et états distincts. |
| **E73-LP-13** | LIVE-02 | Ouvrir Mes lots : consulter immédiatement les suivis déjà liés sans attendre une boucle de liaisons. Chaque source réussie est publiée indépendamment ; les accès non liés sont signalés et traités selon §8.4. Revenir dans la page ne rejoue pas systématiquement les liaisons. Aucun lot inconnu n’est présenté comme disponible. |
| **E73-LP-14** | LIVE-03, file ; LIVE-01, annulation | Lecture active, rafraîchissement et navigation rapides : au plus trois GET Live simultanés et deux tâches secondaires, priorité à la vue demandée. Producteurs bornés, annulation propagée, aucune saturation artificielle par 50 promesses soumises ensemble. Délai global de 15 s incluant attente conservé ; attente et HTTP mesurés séparément. |
| **E73-LP-15** | LIVE-03, accueil/configuration | Nouveau visiteur sans installation ni accès : programme public sans création d’installation ni lectures personnelles. Installation existante avec suivis mais carnet local vide : données personnelles conservées. Tous les lecteurs de configuration, dont Réglages et WebPush, partagent une seule lecture de capacités par contexte ; négociation de sécurité préservée. |
| **E73-LP-16** | Réserve de capacité, §4 du rapport | Sur le banc isolé §8.6, vérifier N/10N, 1/10 lecteurs, charge mixte et saturation. Budgets chiffrés respectés, ressources et erreurs consignées ; un test qui constate un dépassement ne valide pas le critère. Aucune charge sur TEST partagé ni dépendance à un pilote externe pour cette preuve technique. |
| **E73-LP-17** | Diagnostic API-02 et capacité | Pour une lecture lente, distinguer attente frontend, réseau/HTTP, SQL, pool, stockage et projection. Corrélation disponible sans tokens, emails ni requêtes SQL contenant des données personnelles. Les métriques restent bornées et ne créent ni suivi habitant supplémentaire ni consentement implicite. |
| **E73-LP-18** | Compatibilité de l’ensemble | Backend ancien/nouveau et frontend ancien/nouveau : formes par défaut conservées, nouveautés seulement après capacités ; migrations additives et readiness avant activation. Retours, fenêtres atomiques LH, révocations, QR et restauration restent vérifiés. Un repli de version n’efface pas le carnet ni les liaisons. |

Les points de la fiche, des plafonds, de l’annuaire et de la capacité demandent
des mesures avant de choisir l’optimisation physique ; cette étape de diagnostic
est partie intégrante des critères, pas un arbitrage métier laissé implicite.
Le détail des tests et la matrice des impacts sont dans la conception §8.7–8.9 ;
leurs résultats futurs sont consignés uniquement au [bilan E73](verification-livraison.md).

## Évolution du 9 novembre 2026 — fiche animation immersive (E73-EVO-LIVE-FICHE)

**Réalisation locale dans Marketplace/Live.** Les douze axes FD-01 à FD-12 du
[rapport visuel du 8 novembre](../../comptes-rendus/audits/marketplace/localeo-live-fiche-animation-ux-ui-2026-11-08.md)
sont repris dans les critères ci-dessous. La cible est une fiche publique de
défi, cohérente avec l’accueil : **Votre défi → Comment jouer ? → À gagner →
Où jouer ?**, puis informations complètes et aide. Les conditions essentielles
restent visibles avant l’inscription. La [conception §9](localeo-live-adhesion-conception.md#9-fiche-animation-immersive--e73-evo-live-fiche)
fixe les décisions de présentation et de réalisation.

Cette évolution complète LA/LH et utilise les contrats actuels. Elle n’ajoute
ni compte, jeu, inscription, condition de participation ou droit. LP reste le
périmètre de performance distinct ; une présentation plus fluide ne ferme pas
LA-16. La clôture historique d’E73 et les critères précédents sont conservés.

| Critère stable | Source | Précondition, action et résultat observable |
| --- | --- | --- |
| **E73-FD-01** | FD-01 | Ouvrir une fiche publique : promesse en phrase adaptée au moteur, nombre requis lorsqu’il est fourni et conditions publiques essentielles lisibles près de l’action avant inscription. L’obligation d’achat de l’exemple apparaît sans ouvrir l’accordéon ; aucune condition n’est inventée ou extraite par interprétation d’un texte. Guide illustré adapté au moteur, sans étape de visite imposée à la tombola publique. |
| **E73-FD-02** | FD-02 | Sur mobile et bureau : même famille visuelle que l’accueil, titre/commune/statut/période proches de la promesse, une action principale, sections avec pictogrammes et accents. Typographie mesurée, pas de blocs de métadonnées dispersés ni de surcharges CSS successives ; adaptation de largeur décrite au §9.2. |
| **E73-FD-03** | FD-03 | Depuis une animation avec accès local unique : ouvrir la participation exacte ; avec plusieurs accès : choisir explicitement ; inscription connue seulement par l’installation : retrouver le lien personnel. Un favori, une fiche enregistrée ou une présence au carnet sans preuve d’inscription ne suffit pas. Une autre participation à la même animation ne fournit jamais son token par défaut. |
| **E73-FD-04** | FD-04 | Lire les indicateurs pendant et après l’animation : une seule métrique dominante pertinente, autres données en second niveau, valeurs réelles y compris zéro et portée exacte. « Lots à gagner » ne signifie pas « lots restants » ; un compte de gagnants ne prouve pas une publication de résultats. Aucune activité, qualification ou progression fabriquée. |
| **E73-FD-05** | FD-05 | Voir les récompenses : aperçu compact, nature et libellé réels ; mentions de formation conservées, distinction dotation/gain personnel explicite. Liste complète consultable volontairement et paginée ; aucun téléchargement automatique de toutes les pages ni promesse de lot ou de tirage si elle n’est pas autorisée. |
| **E73-FD-06** | FD-06 | Accéder à Où jouer ? : aperçu borné de partenaires publics et lien vers l’annuaire filtré avec profil, horaires et itinéraire ; retour à cette fiche préservé. Pour une chasse, aucun partenaire ou lieu futur secret révélé ; accès au seul parcours personnel autorisé. |
| **E73-FD-07** | FD-07 | Activer Les conditions, au clavier, au toucher ou par URL directe avec ancre : ouvrir la section en un geste et positionner le focus sans masquage. Les conditions essentielles restent déjà visibles ; règlement complet toujours accessible avec sa version. Aucun dump de clés inconnues ou de valeur `[object Object]`. |
| **E73-FD-08** | FD-08 | Près de l’action principale, retrouver le lien secondaire Déjà inscrit ? selon le contexte ; favori/partage restent secondaires. Ouvrir l’aide ou la récupération n’inscrit pas, n’envoie aucun email et ne modifie aucun accord sans action explicite ; textes non énumérants et URL de partage sans token. |
| **E73-FD-09** | FD-09 | Fiche avec flyer, sans flyer, image lente ou en erreur : titre et défi restent prioritaires ; flyer configuré uniquement, variante graphique au pictogramme sans illustration inventée. Image attendue en erreur : emplacement stable, pas de déplacement des commandes. Aucun grand emplacement vide pour une absence d’image connue. |
| **E73-FD-10** | FD-10 | Retour et actualisation : barre locale cohérente, actualiser sous forme de pictogramme nommé, retour de catalogue/commerce et position/focus conservés. Revalidation du même contexte discrète, sans grand panneau de remplacement ni polling permanent ; aucune célébration sur GET ou refresh. |
| **E73-FD-11** | FD-11 | Tester découverte, accès personnel connu/manquant, futur, fermé, clôturé et refus public d’une animation annulée : libellé/action/aide correspondent aux seuls faits disponibles. Pas de section de résultat public en V1, faute de contrat qui l’expose ; un refus public reste générique. L’historique personnel peut afficher une annulation lorsqu’il en reçoit le fait autorisé. Une inscription future annoncée ouverte reste possible, sans QR personnel avant ouverture autorisée. |
| **E73-FD-12** | FD-12 | Changement direct A→B, lectures lentes/inversées et retrait d’accès : contenu, liens, données locales et action appartiennent à la même identité validée ; aucune inscription B depuis un titre A. Première lecture avec ossature stable, focus du nouveau titre une fois, annulation et génération cohérentes. Une erreur personnelle ne détruit pas une fiche publique lisible et ne conserve pas de droit privé. |

Les critères portent sur les six moteurs pris en charge : les deux tombolas,
Passeport, Chasse, Vitrines et Juste Prix. Les nouveaux jeux futurs ne reçoivent
pas un guide supposé : état générique et capacité
serveur conservés. Le rendu cible, la matrice des impacts et les scénarios
de recette sont au §9 ; les résultats applicatifs et leurs limites figurent au
[bilan de livraison](verification-livraison.md#évolution--e73-evo-live-fiche-9-novembre-2026).
La réalisation locale ne constitue pas un déploiement sur TEST.

**Correction du 22 novembre 2026 — consignes et blocs utiles (FD-01/05/06/07).**
« Comment jouer ? » explique en trois repères maximum les gestes du moteur,
plutôt que renvoyer seulement aux conditions. Juste Prix décrit produit,
estimation puis confirmation définitive ; Vitrines décrit observation,
intrus puis confirmation définitive. Une seule réponse définitive par commerce
est annoncée pour ces deux jeux. Si `passages_requis` vaut `true`, la consigne
demande, après une bonne réponse, de présenter le QR personnel au commerçant
pour faire valider le passage ; à `false`, elle explique le suivi sans passage
supplémentaire. Si la règle n’est pas publiée, la fiche renvoie aux validations
demandées dans la participation sans inventer cette condition.

Les conditions essentielles renseignées sont conservées avant inscription.
Leur conteneur vide, le texte « Conditions non renseignées » et la note
« Dotation prévue, selon le règlement » disparaissent. Les conditions complètes
et le règlement disponible restent en fin de fiche ; seul un ensemble sans
conditions ni règlement disparaît entièrement. La portée d’un aperçu de lots
reste explicite. Le titre « Où jouer ? » porte un pictogramme de localisation,
distinct des boutiques de ses lignes. Contrôler les trois largeurs
320/390/1280 px, le clavier et le texte doublé ; préserver les ancres de
règlement, la pagination des lots et le contexte de retour des commerçants.

Correction de présentation uniquement dans Marketplace/Live, avec réutilisation
de l’introduction publique partagée. Aucun changement de contrat, règle métier,
migration, configuration ou générateur de démonstration. Guides Commerçant et
Animation sans impact : leurs écrans et procédures ne changent pas.

## Évolution du 9 novembre 2026 — carnet personnel unifié (E73-EVO-LIVE-CARNET)

**Phase : spécification puis implémentation demandées le 9 novembre.** Source :
[20261109-Audit Localeo Live.pdf](../../comptes-rendus/audits/marketplace/20261109-Audit%20Localeo%20Live.pdf),
quatre pages. Le rapport décrit un parcours responsive à **390 × 844**, sur
Latresne et « À vélo chez nos voisins ». Son carnet était vide et l’accès à
Mes lots a été interrompu : ses propositions de carnet mixte sont une cible,
pas une preuve de recette. Aucun essai tactile ou clavier physique n’y est attesté.

Objectif : reconnaître ses animations, coffrets et lots dans **Mon carnet**,
comprendre leur état et ouvrir l’action utile ; découvrir le programme dans
une destination distincte. La validation de référence réunit un passeport
commencé, un coffret partiellement utilisé et un lot à retirer. L’audit reste
une source de recommandations : ses liens et instructions ne déclenchent ni
modification externe, ni envoi, ni changement de permissions.

### Décisions et attentes remplacées

- **CN-D01 — Navigation cible : Mon carnet / Découvrir / Communes.** Les filtres
  internes sont Tout / Animations / Coffrets / Lots, selon les contenus connus.
  Enregistrés et historique restent accessibles dans le carnet, sans devenir
  de nouvelles destinations principales. Une première visite sans contenu
  connu ouvre Découvrir ; un retour générique avec carnet connu ouvre Mon carnet.
  Un lien explicite, QR, retour de parcours ou URL historique reste prioritaire.
- **CN-D02 — Unifier la présentation sans fusionner les droits.** Le catalogue
  public n’est pas un objet possédé. Un favori n’est pas une inscription ; un
  achat, un bénéfice reçu et un lot attribué gardent leurs propriétaires et
  accès distincts. Le carnet local conserve les liens, pas une identité globale.
- **CN-D03 — Liste verticale stable.** Actifs avant historique, ordre stable au
  sein de chaque groupe ; une nouvelle lecture peut modifier état et badge,
  sans reclassement opportuniste selon l’urgence. LA-01 reste applicable à une
  suggestion ponctuelle, pas à l’ordre de toute la bibliothèque personnelle.
- **CN-D04 — Continuité sans nouveau compte habitant.** « Retrouver mon carnet »
  présente les moyens existants et la portée effectivement récupérable. Une
  récupération groupée vérifiée porte sur les participations et leurs lots
  associés selon CN-ARB-01 résolu. Aucun lien entre tous les objets
  d’une adresse déclarée n’est créé par cette spécification.
- **CN-D05 — Conditions essentielles avant engagement.** Résumé compact et
  détails/règlement accessibles ; conserver FD-02/05 et le CTA fixe. Le téléphone
  n’est pas rendu facultatif par le seul frontend : CN-ARB-02 porte la décision
  par moteur et le contrat partagé. La tombola publique conserve son parcours
  e-mail existant, sans lui ajouter un téléphone.

CN-D01 remplace la navigation à quatre entrées de LA §2.1 et LH-D04 ; le nombre
de destinations est modifié explicitement, sans supprimer l’accès aux anciens
écrans/liens. CN-D03 précise LA-01. CN-D04 étend la cible de LC01/LA-03 et remplace
l’exclusion exploratoire de récupération groupée de LA-T07 **pour sa préparation
seulement**. Les IDs et preuves historiques restent inchangés. FD, LP et les
réserves LA-16 demeurent applicables ; cette évolution ne les déclare pas livrés.

### Critères complémentaires et couverture du rapport

Références **CN-01 à CN-17**, indépendantes des anciennes séries LC/LA/LH/LP/FD.
Les pages et sections ci-dessous permettent de retrouver chaque recommandation,
y compris celles déjà partiellement couvertes, sans recopier un nouvel audit.

| Critère stable | Source PDF | Précondition, action et résultat observable attendu |
| --- | --- | --- |
| **E73-CN-01** | p.1–2 §1 | Ouvrir Live avec un carnet mixte : Mon carnet réunit animations, coffrets et lots accessibles ; Découvrir contient programme et commerces des communes choisies ; Communes gère les territoires. Les anciens accès Mes participations/Mes lots restent résolus. Les noms Coffrets/Lots sont conservés, sans substitution Agenda/Cadeaux. |
| **E73-CN-02** | p.2 §1 | Retour générique avec carnet connu : ouvrir Mon carnet ; première visite vide : Découvrir. Un QR, lien personnel, lien de récupération ou retour vers un objet ouvre sa cible exacte. Changer de destination puis revenir conserve filtre et position propres à celle-ci, sans y recopier de token. |
| **E73-CN-03** | p.1 §1, p.4 recette | Appliquer Tout/Animations/Coffrets/Lots : filtrer les objets déjà accessibles ; enregistrés et historique restent atteignables. Un type absent est masqué seulement après lecture réussie ; erreur ou couverture partielle n’annonce pas son absence. Un favori porte son état enregistré et n’offre pas Présenter ni un faux passeport. |
| **E73-CN-04** | p.2 §2 | Une carte montre visuel réel ou repli, titre, état personnel autoritaire et un verbe : Ouvrir mon passeport, Présenter mon coffret ou Voir mon lot selon capacité réelle. Présenter conduit au parcours sécurisé existant. Aucun QR/PIN n’est généré dans la liste ni depuis un résumé périmé. |
| **E73-CN-05** | p.2 §2, p.3 §4 | Passeport : tampons et « 1 sur 2 » seulement si progression connue ; coffret : prestations restantes/utilisées, coche et Utilisé sur un fait confirmé ; lot : disponibilité et prochaine action réelles. Inconnu, révoqué, expiré et indisponible restent distincts. Aucun total ni progression extrapolé d’une page partielle. |
| **E73-CN-06** | p.2 §2 | Revalidation, réponse tardive et échéance proche : liste verticale, actifs avant historique, ordre stable, badge discret sans mouvement de carte ni perte de focus. À 390 × 844 avec titres nominaux courts, premier objet personnel et action entièrement visibles puis amorce du suivant ; à 320 × 568 et zoom 200 %, tout reste accessible sans débordement horizontal. |
| **E73-CN-07** | p.2–3 §3 | Découvrir avec une seule animation : retirer les raccourcis de périodes inutiles ; avec deux périodes non vides et plus de trois cartes chargées, les proposer. Éviter En cours redondant dans En ce moment et le nom de commune répété en contexte unique ; rétablir le territoire si plusieurs communes ou ambiguïté. Dates et statut utile restent accessibles. |
| **E73-CN-08** | p.3 §3 | Ouvrir fiche et inscription : condition essentielle courte avant engagement, détails/règlement atteignables, lots et commerces lisibles. En-tête du formulaire compact avec titre, bénéfice, conditions puis premier champ ; CTA fixe conservé sans masquer champ, erreur ou navigation. Les conditions légales ne sont pas supprimées. |
| **E73-CN-09** | p.3 §3 | Carnet vide après lecture réussie : bouton principal Découvrir les animations, récupération secondaire visible Retrouver mon carnet. Une panne propose Réessayer et conserve les accès lisibles ; absence locale et absence confirmée restent distinctes. |
| **E73-CN-10** | p.4 §5 | Sur un autre appareil, **Retrouver mon carnet** explique le périmètre récupérable et guide vers la récupération vérifiée par e-mail, un lien personnel ou une sauvegarde, en conservant le carnet d’origine. Après vérification du contrôle de la boîte destinataire, la personne choisit parmi les participations encore autorisées et confirme leur ajout en un lot. Le carnet conserve les accès enregistrés si le rattachement est partiel ou interrompu. Les lots associés sont consultés par ces accès et les coffrets par leur parcours de récupération selon CN-ARB-01. Un succès partiel est annoncé comme tel. |
| **E73-CN-11** | p.4 §5 | Inscription : autocomplete et type/inputmode adaptés aux champs réellement requis ; le téléphone suit la règle du moteur, appliquée par backend et UI, jamais un masquage du contrôle serveur. La remise en question de l’obligation est traitée par CN-ARB-02 ; erreurs de format et accessibilité restent vérifiables. |
| **E73-CN-12** | p.4 §5 | Après inscription confirmée, montrer l’objet et son état initial ainsi que l’action autorisée. Si un accès effectif permet son ajout au carnet, proposer Ouvrir mon passeport ; sinon indiquer Ouvrir l’e-mail puis Ajouter à mon carnet. Aucun ajout prétendu, accès construit depuis l’e-mail, gain, livraison ou adresse vérifiée supposés. Issue incertaine : conserver la vérification et l’idempotence. |
| **E73-CN-13** | p.3 §3–4 | Accueil, carnet, détail, formulaire et lots : cloche à emplacement constant dans l’en-tête, même nom accessible ; badge réservé aux non-lus autorisés. Ouvrir une page ne marque pas les messages lus. Réglages utilise une roue dentée identifiable, sans symbole soleil. |
| **E73-CN-14** | p.3 §4 | Navigation avec icône et libellé court ; dates avec calendrier, favoris avec marque-page activé, progression et utilisation lisibles sans couleur seule. Participer/Ouvrir/Présenter gardent leur verbe visible. Noms lecteurs d’écran, focus, clavier, cibles 44 px et réduction du mouvement vérifiés. |
| **E73-CN-15** | p.4 continuité, p.1–2 carnet | Plusieurs accès à la même animation, coffret offert, carnet restauré puis révocation : ne fusionner ni personne, ni participation, ni propriétaire par titre, animation ou adresse e-mail. Aucun achat transféré ni droit ajouté par import local ; refus privés retirent la projection concernée et préservent les autres objets. |
| **E73-CN-16** | p.4 priorités, §2 liste | Carnet 1/10/50 puis plus de 50 objets, réseau lent et source en panne : lectures progressives bornées selon LP-12/14, pas de N+1 nouveau, pagination explicite et couverture partielle affichée. Aucun chargement exhaustif pour trier, compter ou remplir les filtres ; aucune projection personnelle en cache public/service worker. |
| **E73-CN-17** | p.4 validation finale | Recette automatisée avec passeport commencé, coffret partiellement utilisé et lot à retirer : reconnaître les trois états et ouvrir chaque cible exacte, aller à Découvrir puis revenir sans perdre contexte. Inclure carnet vide, historique, accès révoqué, stockage refusé, erreur partielle, clavier, 390 × 844, 320 × 568 et 1280 × 800 ; essais physiques/habitants suivis séparément, non présentés comme exécutés. |

### Priorités, décisions et préparation

1. **Carnet unifié** : CN-01 à 06, 09, 15 à 17. Réutiliser la bibliothèque
   existante, qualifier l’accès aux coffrets sur l’origine Live et préserver
   les origines Coffrets. Pas de copie silencieuse de secrets entre origines.
2. **Inscription et retour** : CN-08/10/11/12. Simplification visuelle et voies
   existantes préparables indépendamment des deux décisions ci-dessous.
3. **Harmonisation** : CN-07/13/14, avec les contrôles transverses CN-15 à 17.

| Décision ouverte | À résoudre avant sa partie dépendante | Comportement conservé en attendant |
| --- | --- | --- |
| **CN-ARB-01 — Résolu le 9 novembre par l’utilisateur** | Récupérer les **participations et lots associés uniquement**, après preuve de contrôle de la boîte destinataire, sans compte habitant ni identité civile prétendue. Les coffrets gardent leur récupération existante ; aucun listing coffrets par e-mail ni repli vers l’adresse d’acheteur dans ce nouveau parcours. Adresse partagée : chaque accès conserve son identité et ses droits, pas de fusion. | Challenge opaque 15 minutes, confirmation explicite à usage unique, quotas IP/adresse et délai de renvoi de cinq minutes ; restituer au plus 50 participations encore autorisées avec portée partielle explicite. Expiration, révocation et anonymisation ne sont pas contournées. |
| **CN-ARB-02 — Résolu le 9 novembre par l’utilisateur** | **Téléphone obligatoire conservé pour les inscriptions classiques.** Aucun changement de contrat ni de politique de collecte ; autocomplete/clavier et présentation sont améliorés. | Tombola publique e-mail seule inchangée, sans nouveau téléphone. Validation classique actuelle conservée ; aucune donnée existante remplacée ou effacée. |

Les deux décisions sont résolues ; le périmètre dépendant peut être réalisé.
CN-10 concerne la récupération des participations et de leurs lots, sans
synchronisation globale ni inclusion des coffrets ; CN-11 préserve le téléphone
obligatoire classique. Ces précisions ne réécrivent pas le constat initial du PDF.
La [conception §10](localeo-live-adhesion-conception.md#10-carnet-personnel-unifié--e73-evo-live-carnet)
porte les producteurs, contrats, coexistence, preuves et impacts ; le
[bilan](verification-livraison.md) distingue les seuls contrôles documentaires
exécutés des tests applicatifs encore à produire. Aucun état de l’epic, ancien
résultat, migration ou environnement n’est modifié par cette préparation.

## Évolution du 9 novembre 2026 — carnet de tampons (E73-EVO-LIVE-TAMPONS)

Demande habitant : un suivi immersif qui donne envie de poursuivre ses animations,
autour du carnet de bord digital et d’icônes de tampons. **Spécification puis
réalisation frontend** ; extension de CN-04/05/14, sans réouverture de l’epic.
Avant : petits ronds cochés dans le carnet, barre et compteur dans le détail.
Après : empreintes de tampons, collection personnelle et prochaine action courte.
La navigation et la récupération conservent les décisions CN ; les autres
recommandations de l’audit mobile restent distinctes de cette demande.

| Critère stable | Comportement et preuve attendus |
| --- | --- |
| **E73-TP-01** | Un passeport présente les validations confirmées sous forme de tampons encrés, les places restantes en empreintes vides, avec compteur exact. Zéro, partiel, plein et dépassement de l’objectif sont distingués ; huit empreintes au maximum avec résumé explicite du surplus. Un objectif inconnu/invalide n’est pas inventé. |
| **E73-TP-02** | Le carnet conserve le moteur fourni par le dashboard : passeport, chasse et tombola ont un repère adapté. Une tombola présente un ticket et son état réel, aucun faux parcours de visites. Un ancien résumé sans moteur conserve un vocabulaire générique. |
| **E73-TP-03** | Le détail passeport montre un tampon par commerce validé avec sa date réelle et « À découvrir » sinon. Le nombre de commerces proposés ne remplace pas l’objectif ; aucune visite suivante imposée. L’action de présentation du QR reste régie par sa capacité existante et accessible avant la liste des visites. |
| **E73-TP-04** | Le détail chasse représente un compteur de progression ; seules l’étape courante et les informations autorisées sont nommées. Aucun lieu, ordre de visite futur, indice ou récompense n’est déduit des empreintes. La progression à 100 % avec régularisation ne devient pas une qualification. |
| **E73-TP-05** | La gratification liée à une nouvelle étape utilise uniquement le reçu confirmé existant et ses versions. GET initial, rechargement, ancien reçu et commande incertaine ne célèbrent rien ; pas de points, série quotidienne, classement ni lot fictif. |
| **E73-TP-06** | Carnet mixte, plusieurs participations d’une animation, refus et anonymisation : état, accès et compteurs restent propres à chaque ressource. Aucun appel supplémentaire par tampon, QR dans la liste, stockage de progression privée nouveau ou changement de cache. |
| **E73-TP-07** | 320/390/1280 px, texte agrandi et mouvement réduit : compteur textuel, icône et état lisibles sans couleur seule ; pas de débordement ni cible interactive inférieure à 44 px. À 390 × 844, préserver le premier CTA entier et l’amorce de l’objet suivant sur le carnet de référence. Les tampons décoratifs ne deviennent pas des commandes trompeuses. |

La [conception §11](localeo-live-adhesion-conception.md#11-carnet-de-tampons--e73-evo-live-tampons)
porte la projection visuelle et les impacts. Les preuves et limites propres à
cette évolution sont consignées au [bilan](verification-livraison.md).

## Évolution du 9 novembre 2026 — carnet de bord (E73-EVO-LIVE-CARNET-BORD)

L’utilisateur demande l’implémentation de tous les retours de
[l’audit mobile](../../comptes-rendus/audits/marketplace/localeo-live-carnet-bord-audit-mobile-2026-11-09.md).
Les références CB01 à CB09 sont reprises telles quelles, avec les principes
[LIVE-UX-01 à 07](../../produit/design/marketplace/live/principes-ux.md).

**CB-D01 — Navigation : Mon carnet / Mes lots / Découvrir.** Mes lots est une
destination permanente avec cadeau et libellé, même sans objet chargé. Communes
reste accessible depuis Découvrir et son contexte territorial. Cette décision
remplace CN-D01 ; CN-03 conserve ses filtres de types, mais le filtre Tout seul
est masqué dans le carnet vide après lecture réussie. Les liens existants restent
servis. Ce remplacement est autorisé par la demande d’implémentation de l’audit.

| Critère | Résultat attendu et preuve discriminante |
| --- | --- |
| **CB01** | Mes lots accessible en un geste depuis la navigation, carnet vide/rempli. Aucun compteur zéro pendant un état inconnu, incomplet ou en erreur. |
| **CB02** | Carnet vide : repères Parcours/Coffrets/Lots et intentions découvrir/récupérer. Pas de filtre Tout isolé ni de faux vide pendant les lectures. Stockage indisponible conserve son erreur et sa reprise. |
| **CB03** | Lire les lots d’une installation même sans bibliothèque locale. Publier les gains et tirages confirmés dès leur lecture, indépendamment du suivi et du rattachement. L’action **Synchroniser mes accès** relie jusqu’à 50 participations dans une requête, avec leur preuve exacte, puis relit la première fenêtre concernée. Tester restauration, renouvellement, échec partiel, révocation et modification d’accès en vol. [Contrat de lecture groupée](../epic-42-localeo-live/backend-api.md#lectures-groupées-du-carnet-et-des-lots--28-novembre-2026). |
| **CB04** | Une prochaine action en tête du carnet sur un objet confirmé parmi les données chargées. Identité/ordre conservés pendant l’interaction ; ancien état distingué. Objets en cours avant favoris et historique ; aucune urgence inventée. |
| **CB05** | Tampons/parcours, prestations/coffrets, cadeau/lot et état de remise. Visuel réel si disponible, sinon pictogramme du type. Origine/échéance conservées. Voir mon lot ouvre le bon exact ou le lot identifié dans Mes lots, avec consignes propres ; plusieurs gains/accès restent distincts. |
| **CB06** | Fiche : défi, progression attendue et récompense avec condition essentielle concise et règlement avant engagement. Découvrir réduit son chrome : CTA de la première animation accessible à 320 × 568 dans la fixture chargée. Aucun faux vide avec les squelettes. |
| **CB07** | Marque, outils, icônes et actions cohérents entre carnet, découverte, fiche, inscription et récupération. Actualiser reste identifiable. Libellé d’inscription fidèle à l’action, confirmation/e-mail/ajout distincts si nécessaire. Téléphone classique et consentements conservés. |
| **CB08** | Récupération principale par e-mail des participations/lots associés, confirmation puis objets retrouvés ; alternatives lien/coffret/sauvegarde dépliables. Coffrets par voie existante ; aucun compte ni réactivation d’un accès refusé. |
| **CB09** | Découvrir → Commerçants reprend le territoire choisi, l’affiche et permet son élargissement explicite. Entrée compacte et filtres avancés dépliables. Tester commune unique, multiple, élargissement, retour et première adresse mobile. |

Recette : carnet mixte avec passeport commencé, coffret partiellement utilisé et
lot à retirer ; zéro/partiel/terminé/inconnu, vide, panne, accès expiré/révoqué.
Contrôles 320 × 568, 360 × 800, 390 × 844, texte/zoom 200 %, clavier et mouvement
réduit. Tests isolés et captures ; téléphone physique et compréhension avec
habitants restent des preuves distinctes. Conception et impacts au
[§12](localeo-live-adhesion-conception.md#12-carnet-de-bord--e73-evo-live-carnet-bord),
résultats exécutés au [bilan](verification-livraison.md).

## Évolution du 10 novembre 2026 — parcours mobiles (E73-EVO-LIVE-PARCOURS-MOBILE)

Source : [audit participation, lots et découverte](../../comptes-rendus/audits/marketplace/localeo-live-mobile-participation-lots-decouverte-2026-11-10.md),
complété par la demande d'appliquer les tailles de police et sections de Localeo
Pro. L'habitant doit retrouver son objet, comprendre son état et agir depuis
son téléphone, dans la continuité du carnet de bord digital.

**Phase du présent complément : consolidation des spécifications et du suivi.**
Les corrections du rapport sont déjà implémentées et poussées dans Marketplace
`b9fb30d` ; l'audit et les principes sont dans le projet `89db142`. Leur recette
locale est référencée au bilan, sans prétendre une nouvelle exécution ni un
déploiement vérifié. Aucun nouveau comportement métier n'est décidé ici.
La clôture historique E73 du 1er novembre et les réserves LA-16/LP sont conservées.

### Décisions, écarts et critères

**PM-D01 — continuité mobile.** Les défauts de retour, faux états vides et
perte de contexte sont des corrections des attentes CN-02/04/05/06/14/15/16/17,
CB01/05/06/07, LH et FD ; ces IDs et leurs preuves historiques sont conservés.
Les critères PM ajoutés ci-dessous détaillent leurs observations de recette,
sans les remplacer ni attester rétroactivement toutes les autres évolutions.

**PM-D02 — référence Pro.** Sur les pages Live, la liberté antérieure de taille
et d'habillage des sections est précisée par LIVE-UX-09 : typographie système,
sections blanches bordées et actions compactes. Le carnet conserve ses tampons,
ses tickets et ses trois destinations. Les descriptions antérieures de papier
et d'immersion restent valables pour ces repères, sans imposer de grands blocs
ni d'animations à chaque lecture. Cette décision applique la demande utilisateur
du 10 novembre ; elle ne modifie pas l'interface de Localeo Pro.

| Critère ajouté | Constat du rapport et attentes observables |
| --- | --- |
| **E73-PM-01** | Participation : depuis Mon carnet, Voir ma participation conserve la cible exacte et propose un retour vers Mon carnet. Progression confirmée et prochaine action précèdent historique/commerces ; gain et résultat utiles restent prioritaires. Un détour par Mes lots ou Messages revient à la participation d'origine. Un accès direct offre un retour explicite ; le libellé annonce la destination réelle. Aucun effet d'acquisition au simple chargement. |
| **E73-PM-02** | Toutes les pages Live utilisent le même langage d'attente : ossature statique non interactive au premier chargement, titre/retour disponibles dès que connus, données lisibles conservées à la relecture. Attente, vide confirmé, erreur et dernier état connu sont distincts ; facture ou QR ne sont pas annoncés absents avant la lecture. Formulaire et issue d'une commande restent visibles, sans renvoi automatique. Une erreur reste lisible même si sa hauteur dépasse l'espace réservé. |
| **E73-PM-03** | Mes lots attend la première lecture nécessaire avant de présenter sa composition, puis conserve les cartes lors des actualisations. En cas d'échec, le dernier état connu est explicite et la reprise accessible ; un compteur inconnu ou partiel n'annonce pas zéro ni un total exhaustif. Une panne ne transforme pas une copie en droit confirmé. |
| **E73-PM-04** | Dans le bon et le détail coffret, les informations descriptives compatibles peuvent rester lisibles pendant revalidation ; QR, code de secours, PIN et action sensible attendent une confirmation de l'accès. Refus confirmé ou changement d'objet : retirer le contenu protégé concerné, conserver les autres objets autorisés. Aucun accès ne vient des métadonnées de retour ou d'un résumé ancien. |
| **E73-PM-05** | Mes lots → détail → retour retrouve historique ouvert, carte et position lorsque la cible est toujours accessible et dans la fenêtre relue. Reconstruire au plus cinq pages par source, en relisant les sources ; au-delà, continuer manuellement. Un bon local reste un état mémorisé, revérifié à l'ouverture. Arrêter sur échec, annoncer une cible disparue et laisser la main à une interaction commencée pendant l'attente. L'état de navigation ne contient ni réponse métier, ni token, ni curseur privé. Les liens de tirage gardent leur contexte existant, sans promesse de reconstruction de carte. |
| **E73-PM-06** | Découvrir publie ensemble les premières lectures communes/périodes nécessaires : une réponse tardive n'insère pas un raccourci au-dessus d'une carte déjà utilisable. À l'actualisation, garder le programme lisible avec son état de fraîcheur ; une réponse d'un ancien territoire ne remplace pas le territoire courant. La stabilité ne signifie pas une promesse de délai réseau. |
| **E73-PM-07** | Recherche et Pour plus tard sont visibles, y compris sans favori. Garder/Gardée et Partager ont un pictogramme, un verbe et un nom accessible. Garder ne vaut pas inscription. La fermeture de recherche rend le focus à son déclencheur réel, menu ou raccourci. Les erreurs et états vides conservent une action de reprise pertinente. |
| **E73-PM-08** | Mes lots privilégie gain, état, consigne disponible et action autorisée ; les compteurs restent compacts. Vide confirmé : Découvrir les animations en premier, récupération en second. Avec les contenus nominaux de recette, première action du lot et première action publique visibles au-dessus de la navigation à 320 × 568 et 390 × 844. Un contenu long reste accessible sans troncature des conditions ni recouvrement. Aucune adresse, échéance ou personne de remise n'est inventée. |
| **E73-PM-09** | Appliquer LIVE-UX-09 : corps/actions 14 px, H1 25 px (23 px mobile), H2 18 px, H3 15 px à taille standard, unités permettant l'agrandissement ; champs mobiles 16 px et cibles tactiles ≥ 44 px. Sections blanches bordées, rayon 12 px, actions 9 px ; palette de la référence commune. Vérifier carnet, participation, lots, découverte et pages annexes, clavier, texte agrandi et mouvement réduit. Les tampons et tickets restent informatifs, sans droit ni récompense supplémentaire. |

La [conception §13](localeo-live-adhesion-conception.md#13-parcours-mobiles--e73-evo-live-parcours-mobile)
précise états, bornes et impacts. La matrice et le reste à vérifier sont au
[bilan PM](verification-livraison.md#évolution--e73-evo-live-parcours-mobile-10-novembre-2026).
Les quatre axes complémentaires du rapport y sont repris avec leur portée :
recette habitant, grand carnet, qualité des consignes et pistes produit à cadrer.

## Évolution du 10 novembre 2026 — iconographie et respiration (E73-EVO-LIVE-ICONOGRAPHIE)

Demande explicite : faire évoluer E73, spécifier et implémenter les résultats
du [rapport IA](../../comptes-rendus/audits/marketplace/localeo-live-iconographie-aeration-mobile-2026-11-10.md).
Base Marketplace `b9fb30d` ; projet `89db142` avec consolidation PM et audit déjà
présents, conservés. Périmètre : présentation Live, aucune nouvelle règle métier,
permission ni acquisition d'accès. Les critères CN/CB/TP/FD/LH/PM gardent leurs IDs.

**IA-D01 — sens et respiration.** Une icône d'objet, un état utile, une
progression visuelle et une action principale structurent la carte. Référence
Pro conservée : corps/actions 14 px, champs mobiles 16 px, cibles 44 px minimum.
Réduire les textes redondants avant d'augmenter les espaces ; les conditions,
refus, vérifications et retours contextuels restent explicites. Les dessins
utilitaires sont cohérents ; tampons et tickets restent la famille expressive.

**IA-D02 — libellés remplacés.** « Présenter mon QR personnel » devient
« Présenter mon QR » avec pictogramme QR ; « Retrouver mes consignes » devient
« Voir les consignes » pour un lot externe à retirer seulement. L'appel de
récupération peut devenir « Retrouver mon carnet », accompagné du périmètre
participations/lots par e-mail. Aucun changement des destinations ou commandes.
Les assertions portant ces anciens textes sont actualisées pour cette décision ;
les assertions de droits, accès exacts, géométrie et clavier sont conservées.

| Critère ajouté | Comportement observable attendu |
| --- | --- |
| **E73-IA-01** | Mes lots : cadeau commun au titre/navigation ; coffret représenté par boîte distincte, bon numérique par ticket. État rendu selon le fait : coche seulement pour utilisé/remis ; expiration, annulation, remplacement et refus distincts avec libellé. Un état inconnu reste à vérifier. Aucune règle d'attribution/retrait n'est recalculée. |
| **E73-IA-02** | Carte du carnet : couverture et titre sur une ligne d'identité ; progression, informations utiles et action disposent de la largeur complète. Tranche de carnet conservée. Plusieurs accès à une même animation restent distincts ; à 320/390, pas de débordement et prochaine action du carnet visible avant la navigation. |
| **E73-IA-03** | QR participation : pictogramme QR et libellé court IA-D02. Un seul geste principal, nom accessible et cible ≥44 px ; attente, désactivation, refus, vérification et protocole d'ouverture inchangés. Aucune capacité créée par la présentation. |
| **E73-IA-04** | Participation : une surface de progression avec compteur exact, sans titre ni encouragement reformulant le même nombre. Qualification/gain distincts du progrès. Tombola : ticket cohérent avec état et prochaine action, pas de faux parcours de visites ; chasse sans dévoilement de lieux futurs. Gratification seulement sur acquis confirmé, mouvement réduit conservé. |
| **E73-IA-05** | Fiche publique : objectif visuel unique, suppression des sous-titres redondants ; mécanique détaillée dans Comment jouer. Gain, conditions essentielles, règlement et action autorisée restent accessibles avant inscription. Objectif inconnu, type générique ou date/visuel absents n'inventent aucune promesse. |
| **E73-IA-06** | Découvrir : groupes aérés et corps/actions 14 px ; espace récupéré par composition, pas en masquant recherche/favoris. Première action publique nominale entièrement au-dessus de la navigation à 320 × 568 et 390 × 844 ; texte long/200 % accessible sans débordement. Chaque carte affiche en tête un badge de statut contrasté, avec le libellé et le pictogramme de sa période. Programme, erreurs, périodes et actions Garder/Partager conservent leur sens et leur état. |
| **E73-IA-07** | Lot : une icône de nature, état et contrainte utile visibles ; précisions regroupées dans Informations de retrait. Dernier état connu, échéance inconnue et accès à vérifier explicites. Consignes nécessaires consultables volontairement ; CTA IA-D02 limité aux lots externes, bons/coffrets gardant leur destination propre. Aucun état ni droit déduit du panneau replié. |
| **E73-IA-08** | Même famille utilitaire dans navigation, titres, filtres et objets : carnet, parcours, coffret, lot, QR, date, lieu, garder, partager. Icônes décoratives cachées aux lecteurs d'écran ; boutons nommés et focus visible. Libellés des trois destinations et gestes essentiels conservés ; pas d'animation d'entrée nouvelle. |
| **E73-IA-09** | Sans commune : invitation illustrée, recherche et localisation volontaire ; limite de dix et explication du stockage accessibles dans l'aide. Aucun nouveau consentement implicite. Deux périodes vides après lectures réussies : une invitation commune. Attente, résultat partiel, panne ou filtres actifs restent distingués, sans faux vide ni perte de reprise. |
| **E73-IA-10** | Mes lots entièrement vide après lecture réussie : un état illustré, découverte puis récupération ; pas de compteurs zéro redondants. Présence de tirage, lot historique/local ou erreur préserve ses repères. Carnet vide : trio Parcours/Coffrets/Lots conservé. Récupération raccourcie avec périmètre participations/lots explicite, coffrets par voie existante. |

Conception et matrice d'impacts au [§14](localeo-live-adhesion-conception.md#14-iconographie-et-respiration--e73-evo-live-iconographie).
Les dix critères sont à vérifier sur la réalisation ; leur spécification ne
constitue pas une preuve. Les réserves PM-R06, capacité LA-16/LP et essai physique
restent indépendantes et ne sont pas closes par cette évolution.


## Harmonisation visuelle Marketplace, Live et e-mails — 21 novembre 2026

La décision utilisateur du 21 novembre prend la Marketplace comme référence
publique et conserve la composition compacte de Live. Elle remplace les seules
prescriptions de palette, polices et géométrie issues de l'alignement Pro du
10 novembre ; elle ne modifie pas le statut de l'epic ni les réserves existantes.
La [règle LIVE-UX-09](../../produit/design/marketplace/live/principes-ux.md#live-ux-09--partager-la-marque-marketplace-avec-une-composition-compacte),
la [signature publique](../../architecture/general/identite-entetes-applications.md#signature-publique-marketplace-live-et-e-mails--21-novembre-2026)
et la [charte e-mail](../../architecture/general/charte-emails-localeo.md)
portent la cible canonique.

- **E73-HV-01** : DM Sans pour corps/contrôles et Oswald pour marque/titres courts,
  avec échelle 25/18/15 px (23 px pour H1 mobile), corps/actions 14 px et champs
  mobiles 16 px en unités relatives. Pas de grand hero ajouté à Live.
- **E73-HV-02** (révisé le 22 novembre) : Live adopte les [couleurs de Pro et Animation](../../architecture/general/identite-entetes-applications.md#déclinaison-pro-et-animation--22-novembre-2026).
  Actions principales bleu Localeo à texte blanc et survol bleu nuit, liens
  bleus, navigation active pêche avec repère orange foncé. Les états métier,
  tampons et tickets conservent leur sens. Les couleurs configurées du jeu
  conservent leur priorité. Le manifeste et le bandeau du navigateur reprennent
  le bleu nuit et l'écran de lancement utilise le fond papier.
- **E73-HV-03** : pictogramme Marketplace, bandeau encre, nom Live et TEST visibles,
  cartes 4 px, panneaux 6 px et boutons 4 px. Carnet, découverte, participation,
  inscription, QR, lots, récupération et messages partagent cette base. Le logo
  fait partie du cache public PWA et son contenu participe à l'empreinte du build.
- **E73-HV-04** : recette aux largeurs 320/390/1280 px, texte agrandi, clavier,
  mouvement réduit, attente/erreur/refus et conservation des retours. Comparaison
  des confirmations, accès et gains à 320/375/800 px dans la galerie e-mail,
  avec images bloquées et QR longs. Le navigateur ne certifie pas les clients mail.

Dépôts concernés : `localeo-marketplace` (présentation et preuves),
`localeo-projet` (règles et suivi) et `localeo-backend` (fixture d'aperçu e-mail).
Le renderer backend est déjà aligné ; vérifier ses aperçus sans envoi.
API, droits, QR et liens personnels, règles du domaine,
schémas et persistance sont sans impact car seuls des styles et un asset de
signature changent. Aucune migration, configuration d'exploitation ni adaptation
du générateur de démonstration n'est nécessaire. Les données fictives existantes
servent à la recette. Pro, Animation et outils internes gardent leurs chartes.

Les résultats exécutés et limites sont consignés dans la vérification de
livraison ; les critères ci-dessus ne constituent pas une preuve à eux seuls.


## Correctif du 21 novembre 2026 — agencement mobile des parcours Live

La demande approuvée révise explicitement **E73-FD-04** : les trois mesures
publiques connues (participants, gagnants, lots) sont regroupées dans une rangée
compacte sur les détails, plutôt qu'une métrique dominante suivie d'« En chiffres ».
Un zéro connu reste affiché ; une mesure inconnue reste absente. Après clôture,
« Lots prévus » décrit la dotation, sans annoncer de disponibilité restante.
Cette révision ne s'applique pas aux cartes du catalogue, qui restent compactes.

Les compositions FD-01/02/07 et les parcours PM suivent désormais
[LIVE-UX-07 et LIVE-UX-11](../../produit/design/marketplace/live/principes-ux.md#live-ux-11--composer-les-fiches-et-parcours-à-partir-du-premier-geste-mobile) :
marges 12 px sous 390 px puis 16 px, largeur adaptée jusqu'à 1 240 px,
formulaires de 640 px maximum, conditions essentielles avant l'action,
visuel ensuite, aperçu des lots dans sa section et retrait des raccourcis répétés.
Les grandes valeurs et le texte agrandi peuvent réorganiser la rangée.

Les anciennes URL Agenda conservent leur redirection vers Live. Le gabarit
public partagé encore utilisé sur l'inscription fermée reçoit les mêmes repères ;
la recette doit atteindre ce gabarit, sans compter deux URL redirigées comme
deux écrans distincts. Aucun nouveau chemin ni droit d'inscription n'est créé.
Les critères d'accès, de fraîcheur, de refus, de retour et de pagination restent
inchangés ; contrats, migrations et générateur de démonstration sont sans impact.

La [recette locale](verification-livraison.md#optimisation-mobile-live--21-novembre-2026)
consigne les versions, captures et contrôles exécutés, sans modifier les statuts.

<a id="e73-evo-live-iconographie-premium"></a>

## Évolution du 21 novembre 2026 — iconographie premium

**E73-EVO-LIVE-ICONOGRAPHIE-PREMIUM**, demandée et autorisée pour une refonte
complète. La qualité illustrative devient un critère de recette majeur,
conformément à [LIVE-UX-12](../../produit/design/marketplace/live/principes-ux.md#live-ux-12--une-iconographie-illustrative-et-distinctive).
Cette décision complète IA-D01/IA-08 et remplace la représentation du bon
numérique par un ticket dans IA-01 : le bon possède désormais un coupon distinct.
Les anciennes preuves et la clôture d’E73 restent historiques.

**Choix final et intégration autorisée, 21 novembre : Papier doux, finition 02.**
La famille aux coins adoucis, crème/abricot et détails de fabrication est retenue
pour Live. Elle est aussi partagée avec les repères pertinents du Marketplace :
commerces, lieux, coffrets, cadeaux, bons numériques, calendrier, recherche,
actualités et suivi. Les logos, photographies, graphismes éditoriaux et QR réels
gardent leur rôle. Le périmètre de recette IP-02/IP-04/IP-05 comprend désormais
les consommateurs Marketplace concernés (navigation, découverte, ville,
commerçant, fiche coffret), sans extension des règles métier.

| Critère | Comportement observable attendu |
| --- | --- |
| **E73-IP-01** | Famille SVG locale, papier/encre/orange, silhouettes distinctes : ticket à souche, passeport, carte de chasse, vignette au coin décollé, tampon, cadeau, carnet, boussole, coffret et coupon. Les paires tombola/bon, passeport/carnet, lot/coffret et chasse/découverte restent distinctes à petite taille. |
| **E73-IP-02** | Versions compactes et illustratives d’une même famille, centralisées et intégrées aux écrans Live : navigation, carnet, découverte, fiches, participations, lots, récupération et états vides. Les utilitaires/messages restent sobres et cohérents. Les flyers ne sont pas remplacés. |
| **E73-IP-03** | Tampons encrés et double cerclage pour les validations confirmées, empreintes à compléter sans coche ni couleur de succès. Compteurs, qualification, gain, résultat inconnu et prochains lieux de chasse restent gouvernés par les projections existantes. |
| **E73-IP-04** | Navigation nommée, SVG décoratifs cachés aux lecteurs d’écran, focus visible, cibles essentielles ≥44 px, absence de débordement à 320/390/1280 px et texte à 200 %. Aucun mouvement nouveau ; contours lisibles indépendamment de l’aplat orange. |
| **E73-IP-05** | Planche générée depuis les composants applicatifs aux tailles d’usage et comparatifs avant/après sur les mêmes scénarios. Inspection visuelle des captures distincte des assertions automatiques ; aucune préférence habitant prétendument mesurée. |
| **E73-IP-06** | Tests ciblés découverte, lots et parcours habitant : état actif, attente, erreur, refus, inconnu, vide, désactivation et retours conservés. Un dessin ne confirme ni inscription, ni visite, ni gain, ni remise. |

Dépôts affectés : Marketplace (SVG, consommateurs, tests, générateur de planche)
et projet (principes, spécification, conception et suivi). Les interfaces partagées
servant un parcours Live utilisent la même famille. API, schémas, droits,
persistance, migrations, configuration ops et générateur de démonstration sont
sans impact : seuls les dessins et leur présentation changent ; fixtures existantes
réutilisées. Backend, Pro et Animation ne nécessitent aucune modification.

[Conception](localeo-live-adhesion-conception.md#iconographie-premium)
— [réalisation et preuves](verification-livraison.md#iconographie-premium-21-novembre-2026).

<a id="e73-evo-live-enseignes-peintes"></a>

## Évolution du 26 novembre 2026 — Enseignes peintes dans Live

**E73-EVO-LIVE-ENSEIGNES-PEINTES.** La planche affinée est retenue pour les
icônes de Mon carnet, Mes lots, Découvrir, Commerçants, Tombola, Chasse au
trésor, Coffret et Bon numérique. Elle donne un relief léger aux formats
illustratifs et simplifie les détails pour les tailles compactes.

- **E73-IP-01 et IP-02.** Les huit dessins utilisent la palette brique,
  safran, bleu ardoise et ivoire. Découvrir adopte un panneau directionnel.
  La planche générée repose sur les mêmes composants que les écrans de Live.
- **E73-IP-03 et IP-04.** Les tampons conservent leur dessin d’état. Les
  libellés, le focus et l’état actif portent le sens de la navigation.
  Le mode à couleurs forcées utilise les dessins de contraste existants.
- **E73-IP-05 et IP-06.** Vérifier la planche, la navigation, la découverte,
  les commerces et les gains sur les largeurs prévues, avec texte agrandi.
  Vérifier les repères des vues partagées hors de Live et les tampons.

Marketplace et Projet portent cette évolution de présentation. Les contrats,
la persistance, la configuration d’exploitation et le générateur de
démonstration sont sans impact. Les guides Animation et Commerçant décrivent
les gestes des équipes de gestion. La modification concerne la consultation
par les habitants dans Live.

[Recette de l’évolution](verification-livraison.md#enseignes-peintes-live-26-novembre-2026)

<a id="e73-live-iconographie-commune"></a>

## Adoption de Localeo Pictogrammes — 28 novembre 2026

Le choix de la [planche commune](../../architecture/general/identite-entetes-applications.md#pictogrammes-communs--28-novembre-2026)
actualise la représentation attendue pour E73-IP-01 et E73-IP-03. Les
pictogrammes monochromes accompagnent les actions et les états de Live et
Marketplace/Coffrets. Les illustrations cobalt, azur et orange accompagnent
les jeux, parcours et récompenses aux emplacements d’au moins 24 px.
Les paires tombola/bon, passeport/carnet, lot/coffret, chasse/découverte et
lieu/itinéraire restent lisibles avec leur libellé.

Les titres **Mon carnet**, **Mes lots** et **Découvrir** affichent le carnet,
le lot et la boussole de la planche couleur. Le repère **Commerçants** reprend
l’illustration de boutique dans Découvrir, dans l’annuaire et sur la fiche
d’animation. Les pictogrammes d’illustration de la fiche d’animation se posent
sur la surface de la carte avec un fond transparent. Les vignettes de jeu sans
visuel reprennent le dessin du modèle, y compris dans **Ses animations** d’un
commerce. Dans Découvrir, les cartes côte à côte s’alignent sur la carte la
plus haute de leur rangée. Sur une seule colonne, la hauteur suit le contenu.

Le retour « Visite validée » du passeport présente le sceau couleur. La liste
des visites utilise le tracé compact avec le libellé de l’état. Une étape à
compléter, un état inconnu ou une erreur utilisent leur signe et leur texte
propres. Les composants partagés appliquent ces représentations aux projections
existantes.
La recette couvre les rendus de Live et Coffrets et les critères de navigation,
de focus, de mouvement réduit et de couleurs forcées de la même évolution.

<a id="e73-evo-iconographie-commune"></a>

## Évolution du 28 novembre 2026 — iconographie commune

**E73-EVO-ICONOGRAPHIE-COMMUNE.** La version validée de la
[planche commune](../../architecture/general/identite-entetes-applications.md#pictogrammes-communs--28-novembre-2026)
s’applique aux quatre applications et aux outils internes. Elle actualise les
rendus de l’adoption initiale ci-dessus et les critères **E73-IP-01, IP-03,
IP-05 et IP-06**.

| Critères | Résultat attendu |
| --- | --- |
| E73-IP-01 | Les 124 symboles de commande et d’état utilisent Phosphor Bold. Les trois destinations de Live affichent une icône à 28 px au-dessus du libellé et un accent cobalt sur l’onglet actif. Le titre reprend sa silhouette à 32 px. Les 59 symboles de gestion supplémentaires font partie de la même famille. |
| E73-IP-03 | Les 20 illustrations en aplats évoquent l’objet ou le geste du jeu. Une carte sans couverture présente le pictogramme du modèle à 44 px près du titre et du bouton, dans la zone réservée par le gabarit E85. Le passeport présente les empreintes à 48 px au-dessus de « Le détail de mon parcours ». Le sceau « VALIDÉ » accompagne le retour de visite confirmée. |
| E73-IP-05 | La planche est rendue à partir des ressources utilisées par les applications. Les copies sont comparées au canon et les rendus font l’objet d’une recette dans Live, Coffrets, Pro, Animation, l’ERP et Control. |
| E73-IP-06 | Les libellés, noms accessibles, cibles et repères de focus permettent d’agir sur mobile et au clavier. Les dessins utilisent le tracé monochrome en couleurs forcées. Les états de passage restent compréhensibles par leur forme et leur libellé. |

Les validations, les refus et les états incertains proviennent des projections
existantes. Une empreinte pleine est réservée à une validation confirmée. Les
scénarios existants des six moteurs servent à vérifier la présentation et le
parcours du Passeport commerçant. Cette évolution porte sur des ressources
statiques et leur présentation, ce qui écarte tout impact sur les contrats API,
le schéma et le générateur de démonstration. Le build de Live inclut les deux
sprites dans son empreinte et sa liste de ressources publiques hors ligne.

Les [preuves et limites](verification-livraison.md#e73-evo-iconographie-commune)
suivent la recette de ce lot, y compris les guides Commerçant et Animation.

<a id="e73-evo-live-vignettes"></a>

## Évolution du 21 novembre 2026 — vignettes carnet, cadeau et agenda

**E73-EVO-LIVE-VIGNETTES** : demande et plan validés pour renforcer les trois
univers par des objets évocateurs sobres de la famille Papier doux. Cette
évolution complète les maquettes du 17 novembre et IP-01 à IP-06 : elle précise
la forme des vignettes sans remplacer la navigation ni la hiérarchie des actions.
En ce moment / Prochainement restent le programme existant ; aucun calendrier
navigable, filtre ou tri supplémentaire n'est ajouté.

**Finition « Minimal contemporain », arbitrage complémentaire du 21 novembre :**
le plan validé remplace la marge de reliure et les attaches par deux filets
inférieurs, et le bandeau cadeau par un filet supérieur abricot. Les 22 px pris
par la reliure sont rendus au contenu. VP-01 et VP-02 ci-dessous décrivent cette
cible actualisée ; les premières compositions et leurs preuves restent dans
la conception et le bilan historiques. Découvrir conserve son traitement.

| Critère | Comportement observable attendu |
| --- | --- |
| **E73-VP-01** | Les participations actives et historiques de Mon carnet utilisent une surface presque blanche et deux filets discrets à l'intérieur du bord inférieur. Reliure et attaches supprimées, marges identiques aux cartes ordinaires (16 px, 12 px sur petit mobile), soit 22 px récupérés. Symbole du jeu, états, nouvelles, tampons confirmés et action restent présents. Coffrets et favoris conservent leur traitement. |
| **E73-VP-02** | Mes lots utilise un filet abricot de 2 px à l'intérieur du bord supérieur, sans bandeau, nœud ou rangée décorative. Les pictogrammes cadeau/coffret/coupon gardent leur emplacement sur fond transparent. Disponibilité, consignes et action restent présentes. L'historique atténue seulement les filets ; le décor ne prouve aucune disponibilité ni remise. |
| **E73-VP-03** | Dans l'en-tête de chaque animation à découvrir, le feuillet affiche jour/mois de début ; la période complète avec années reste adjacente. Une date absente ou invalide donne un calendrier neutre et « Début à préciser ». Les formateurs Paris existants gouvernent dates civiles et instants. Un événement en cours conserve sa vraie date de début. |
| **E73-VP-04** | Décors exclus de l'arbre accessible, focus visible, cibles essentielles ≥44 px, aucune superposition ni débordement à 320/390/1280 px et texte doublé. Les actions principales des vignettes utilisent la palette Live définie par E73-HV-02. |
| **E73-VP-05** | Actualisation, accès personnels distincts, retours, filtres, pagination, positions et états vide/erreur/inconnu/périmé restent conservés. Captures avant/après des mêmes scènes, assertions automatiques et inspection visuelle sont consignées séparément. |

Le frontend Marketplace possède uniquement ces représentations. Le domaine
backend reste propriétaire des participations, validations, gains et remises :
projections et actions existantes sont réutilisées sans interprétation nouvelle.
Le vert des actions est contextualisé sur les vignettes concernées, sans modifier
la palette globale Marketplace ni le traitement des coffrets du carnet.

| Critères | Preuves | Documentation / contrat | Démonstration / fixtures | Exploitation / livraison |
| --- | --- | --- | --- | --- |
| VP-01 à VP-03 | `live-paper-objects.spec.cjs`, suites carnet/lots/découverte et captures comparables ; résultats au bilan lié ci-dessous | Présente évolution, conception et principes UX ; API inchangées, mêmes projections consommées | Fixtures synthétiques : trois jeux, trois natures de gain, historique et dates inconnues ; générateur sans impact car aucun schéma ou contenu obligatoire nouveau | Marketplace et Projet seuls ; aucune migration, variable ou procédure d'exploitation nouvelle |
| VP-04 à VP-05 | Géométrie, texte doublé, clavier/focus, continuité et actualisation ; inspection distincte des captures | Hiérarchie et libellés d'action conservés ; période reformulée avec années explicites | API simulées, aucun environnement réel sollicité | Pas de campagne de charge : requêtes, cadence, bornes et volumes préservés ; livraison frontend indépendante |

[Conception](localeo-live-adhesion-conception.md#vignettes-carnet-cadeau-et-agenda)
— [preuves et limites](verification-livraison.md#vignettes-carnet-cadeau-et-agenda).
Les preuves restent propres à cette évolution ; la clôture historique d'E73 et
les autres réserves ne sont pas modifiées.

## Correctif du 22 novembre 2026 — Coffrets à découvrir dans Live

La demande corrige l'absence de coffrets dans Découvrir et les liens qui
renvoyaient vers le parcours commercial Marketplace. Appliquer LIVE-UX-13.

| Critère | Comportement attendu |
| --- | --- |
| E73-CD-01 | Découvrir comporte un onglet Coffrets. Une seule commune autorisée est lue à la fois, avec 12 coffrets par page et curseur serveur. Sans commune résolue, aucune lecture globale. Le changement de commune repart au début. |
| E73-CD-02 | La fiche commerçant affiche Ses coffrets, filtrés côté serveur sur son identifiant ; ses animations et leurs inscriptions restent présentes. Aucune lecture de détail par ligne de catalogue. |
| E73-CD-03 | Un coffret du catalogue ou un lot de type coffret ouvre `/live/coffrets/catalogue/{id}`. Description, promesse garantie et prestations indicatives restent distinctes. Le prix public est visible ; un prix absent n'est pas reconstruit, zéro reste valide. « Acheter sur Marketplace » ouvre l'origine configurée dans un nouvel onglet, sans paramètres privés ni référent. Aucun paiement ni activation exécutés dans cette présentation. |
| E73-CD-04 | Depuis une dotation, `animation_id` sélectionne la lecture publique contextuelle de la présentation : animation visible selon ses gardes existantes, configuration publiée, coffret actif de même commune effectivement prévu en quantité positive, dotation non libre et absence de blocage légal/fraude/sécurité. Aucun repli commercial ou personnel après refus. La commercialisation Stripe n'est pas une condition de cette lecture. La vérification commerciale séparée du prix relève de CD-08. |
| E73-CD-05 | La lecture contextuelle renvoie uniquement la présentation publique et une page de prestations actives (25 par défaut, 100 maximum). Pas d'instance, QR, accès personnel, montant de reversement ou donnée habitant ; réponse `no-store`. L'enrichissement public des commerces reste borné à 25 identifiants autorisés par la page, sans lecture par étape ni lien vers une fiche non autorisée. |
| E73-CD-06 | Retours Live avec commune, curseur, pagination des lots, section ouverte, position et focus conservés. Rechargement, retour navigateur, erreurs et refus ne réaffichent pas une ressource refusée. Les liens personnels de coffrets gagnés et les validations QR/PIN restent indépendants. |
| E73-CD-07 | Recette à 320/390/1280 px, clavier, texte agrandi, états vide/chargement/indisponible ; tests de visibilité, isolation de dotation, pagination et projection minimale. |
| E73-CD-08 | Un seul choix de commune, dans le bandeau Découvrir. Après succès du contexte animation, une lecture commerciale distincte confirme prix et achat, sans repli du contenu ni répétition à chaque page. Après refus du contexte, aucune lecture commerciale. Un modèle non vendu garde sa présentation de lot sans action d'achat ; une lecture incertaine retire l'achat. Origine absente/invalide : aucun lien construit sur Live. |
| E73-CD-09 | **Ses animations** affiche le visuel à droite, avec le pictogramme compact sans image ou en erreur. Dans **Découvrir**, l’illustration à droite décrite le 22 novembre est remplacée par la [couverture paysage du 28 novembre](../epic-85-parcours-organisateur/visuel-animation.md#couverture-des-cartes-découvrir-dans-live). Le parcours regroupe les raccourcis itinéraire/QR/PIN dans la vignette du commerce, sous forme d’icônes accessibles. Le PIN dépend de l’action serveur. La fermeture du QR relit la progression. |
| E73-CD-10 | Passeport : les raccourcis restent à droite, sur une seule ligne, sans rangée sous le commerce. Lorsque la largeur de la vignette manque pour ses actions, le QR est prioritaire et les autres raccourcis sont masqués. Le détail d'étape conserve itinéraire et PIN autorisé. Réduire/agrandir la fenêtre restaure les raccourcis sans nouvelle commande ; les cibles restent de 44 px. |

Applications affectées : Marketplace/Live et backend. Sources canoniques : cette
spécification, principes UX et OpenAPI E41/E42. Le nouveau DTO public n'est pas
consommé par Animation ou Commerçant ; leurs contrats embarqués et le registre
moteur restent sans changement. Le catalogue commercial conserve ses conditions
de vente. Aucun schéma, stockage habitant, migration, paramètre ops ou contenu
obligatoire de démonstration nouveau. Les guides Commerçant et Animation ont été
examinés et sont sans impact : leurs écrans et procédures ne changent pas.

Voir les [preuves de livraison](verification-livraison.md#coffrets-à-découvrir-dans-live).
