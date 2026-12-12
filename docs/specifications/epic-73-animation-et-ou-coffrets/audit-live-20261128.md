# Localeo Live — retours de l’audit du 28 novembre 2026

**E73-EVO-LIVE-AUDIT-20261128.** Le dossier `localeo-live-implementation-ux.zip`
compare 60 écrans de TEST et propositions mobiles. Les captures donnent les
cas à observer. Le parcours canonique et les [principes UX Live](../../produit/design/marketplace/live/principes-ux.md)
portent les décisions, en particulier la couverture paysage E85, le détail
des étapes, les horaires de preuve et les actions conditionnées par le serveur.

## Correctif du programme

**E73-AL-01 · Écrans 21 et 53, E73-WL-09 et LIVE-UX-08.** Le raccourci choisi
place le titre et le chargement dans la zone visible. Après l’arrivée des
cartes, il garde le titre et le début du résultat lisibles sous l’en-tête.
Le focus reste sur le titre, au clavier comme au toucher. Si l’habitant a
repris sa lecture ailleurs ou si le contexte a changé, sa nouvelle action
prime. La commune, les filtres et le retour depuis une fiche sont conservés.
Une période vide confirmée indique la sélection concernée et l’accès aux
communes. Une erreur distingue l’échec de lecture et offre une relance.

**Preuve avant correction.** À 375 × 812, sur l’arbre Marketplace basé sur
`ec7cf5f`, le titre gardait le focus mais passait de 196 px à plus de 4 000 px
sous le haut de la fenêtre à l’insertion de douze cartes. Le clic après
chargement réussissait. Les trois activations pendant la lecture échouaient,
avec résultat vide, résultat présent et filtre Passeport au clavier.

## Évolutions et critères d’acceptation

| Critère | Écrans | Comportement observable et preuve attendue |
| --- | --- | --- |
| **E73-AL-02** | 01, 10, 22, 29, 54 | Une animation commencée et toujours ouverte affiche **En attente de clôture** et sa date de fin prévue dès la borne exclusive de fin. Découvrir, le carnet, la fiche publique et la participation personnelle emploient ce libellé. Une fiche ouverte depuis Messages suit le même rendu et garde son retour. Une date civile désigne le dernier jour inclus en Europe/Paris. Une date manquante conserve l’état confirmé. Une lecture personnelle incertaine garde son repère de fraîcheur. La clôture effective, la suspension, l’inscription et le jeu conservent leurs décisions serveur. Tester chaque état et les deux modes de lecture. |
| **E73-AL-03** | 10–15, 21, 53 | Découvrir propose **En ce moment**, **En attente de clôture** et **Prochainement** quand le catalogue sait lire la fin prévue. Les résultats en cours se répartissent entre les deux premières rubriques, avec des totaux et curseurs calculés pour leur sélection. Une date absente reste dans la première. À défaut de capacité, conserver le programme en deux périodes et le repère sur les cartes. Après recherche, le résumé nomme les communes, les critères appliqués et le nombre total confirmé ou chargé, en précisant sa portée. La remise à zéro et le retour restaurent les repères pertinents. Le volet territoire distingue la commune affichée des communes suivies. |
| **E73-AL-04** | 04–08, 40–42 | **Mes lots** expose en tête le nombre de retraits disponibles confirmés. État à vérifier, activation, utilisation et historique restent distincts. Un compteur incomplet explicite sa portée. Le badge Nouveau reste indépendant. Depuis un gain confirmé, ouvrir le lot lorsque sa clé et son accès exact sont connus sur la lecture autorisée. Les autres cas gardent la liste de la participation ou le chemin de suivi existant. Les consignes rapprochent échéance et aide, avec repli vers les informations disponibles. Dans l’historique, utiliser la date et l’heure de Paris du retrait confirmé. |
| **E73-AL-05** | 02–03, 43–50, 56–60 | Le passeport, Juste Prix et Vitrines rapprochent état, progression et prochain geste de leur identité. Une visite nouvellement confirmée rend le nouveau tampon perceptible, avec un équivalent statique en mouvement réduit. Une relecture d’un état déjà présenté reste stable. Le QR et son identifiant de secours gardent des rôles nommés, la fermeture relit l’état serveur, et les retours nomment leur destination. Les états de jeu invalide, de réponse définitive, de passage à valider et de qualification restent distincts. La preuve de détail, la mission et les aides autorisées restent accessibles. |
| **E73-AL-06** | 09, 26–29, 49–51 | Le fil filtré indique l’animation connue, l’attente nomme la lecture demandée et l’état vide donne un accès aux nouvelles déjà lues. Le clic décrit sa destination et le retour conserve les filtres. Les nouvelles notifications de clôture et de résultat ouvrent le suivi de l’animation autorisé par le parcours Live. Une notification liée à un lot identifié garde sa destination exacte. La date de la notification reste distincte de la date annoncée du tirage. Avis et contact gardent leurs formulaires et destinataires. |
| **E73-AL-07** | 16–20, 22–25, 54–55 | L’annuaire montre la portée de la recherche, son décompte affiché, la remise à zéro et le trajet avec une adresse exploitable. La fiche montre les horaires publiés ou leur absence, sans déduire une ouverture. Dans Coffrets, rapprocher prix confirmé, durée de validité et accès au détail, présenter la promesse et les exemples selon leur nature réelle. Les cartes d’animation conservent la [couverture E85](../epic-85-parcours-organisateur/visuel-animation.md#couverture-des-cartes-découvrir-dans-live). La tombola nomme son mode près du titre. Le formulaire annonce l’inscription immédiate après validation et le rôle de l’e-mail pour le carnet. Le QR et le code du jour restent requis sur place. Conditions, version du règlement et partage public suivent les parcours actuels. |
| **E73-AL-08** | 30–38, 52 | L’aide d’installation distingue le raccourci du retour vers les accès existants et ouvre **Retrouver mon carnet**. Une préférence confirmée reçoit un retour dans sa section. Une sauvegarde mal formée produit une explication et permet de réessayer, sans modifier le carnet. Les accès par e-mail, lien, coffret et sauvegarde conservent leur portée. Les alertes de l’appareil, les messages de Live, les notices juridiques et le consentement restent distincts. |
| **E73-AL-09** | Transverse | À 320, 375, 390 et 1 280 px selon le parcours, préserver contexte et focus, noms accessibles, cibles essentielles de 44 px, texte agrandi, chargement, vide et réessai. Pour programme, passeport et lots, tester une lecture lente ou incomplète et un refus significatif. Les essais physiques, outils d’assistance et gestes sur TEST ont leurs propres preuves. |

## Contrat, responsabilités et compatibilité

- Le domaine `Animation` décide de la clôture et de l’ouverture du jeu. Les
  lectures autorisées et leurs dates sont les seules entrées du repère Live.
  Date de fin exclusive, date annoncée de tirage et échéance de retrait ont
  chacune leur signification. Le QR de visite et les refus restent serveur.
- `GET /api/public/animation-locale/animations/recherche` accepte le paramètre
  facultatif `fin_prevue_depassee`. Il exige `statut_public=EN_COURS` lorsqu’il
  est fourni. `true` retient les fins atteintes et `false` les fins à venir
  ou inconnues dans la projection. La publication continue à exiger les
  dates du calendrier. Les filtres de commune, modèle, texte et fenêtre de
  dates s’appliquent avant total et pagination. Le curseur encode le filtre
  et réutilise son `as_of` pour les bornes de début et de fin. Les droits et
  la visibilité s’évaluent à la lecture. Sans paramètre, les anciens
  appels gardent leur comportement et leurs curseurs. La configuration
  Live annonce `recherche_clotures_attendues: 1` lorsque cette lecture est
  disponible. Les versions antérieures de l’interface ignorent la capacité.
  Chaque période conserve son propre instant de lecture. Si une échéance
  bouge entre deux lectures et rend une animation présente dans les deux
  périodes, l’interface l’affiche dans les clôtures attendues et signale que
  les compteurs sont à relire.
- La réponse personnelle `ParticipationLivePayload.animation` expose aussi
  `date_debut` et `date_fin` facultatives, issues du calendrier effectif du
  jeu déjà chargé pour cette lecture. `date_fin` est un instant exclusif.
  Un consommateur antérieur ignore ces deux champs et un ancien producteur
  laisse l’interface afficher le statut confirmé disponible.
- Le producteur de notifications réemploie `deeplink` et la route d’animation
  existants pour les nouveaux événements. Le lien reste relatif, avec un
  identifiant public d’animation. Les notifications historiques se lisent
  avec leur contenu courant. La reprise du suivi ou du lot conserve les
  règles de choix de participation et de lecture personnelle. L’état agrégé
  d’un tirage sur une installation ne désigne pas un lot individuel.
- Marketplace présente les états et orchestre le retour, sans nouveau stockage
  métier, déclenchement de clôture, envoi externe ou changement des conditions
  d’accès, de paiement et de retrait. Les contrats E41/E42 décrivent la lecture
  facultative. Pro et Animation ne consomment pas ce filtre. Les dates de la
  projection catalogue existante suffisent, sans migration ni donnée requise
  supplémentaire pour le générateur de démonstration.

## Recette et impacts

| Lot | Preuves à produire | Sources affectées |
| --- | --- | --- |
| AL-01 à AL-03 | Playwright avec réponse retardée, résultat vide et rempli, filtre actif, déplacement volontaire, badge dans le carnet et les fiches. Tests du contrat, borne exacte, total et curseur des deux sous-ensembles, absence de capacité. | Marketplace, backend, contrats E41/E42 et présente spécification. |
| AL-04 et AL-05 | Retrait avec zéro, un et plusieurs lots, sources partielles, détail exact et repli, réponse/résultat/validation côté serveur, mouvement réduit. Recette navigateur sur le parcours courant. | Marketplace. Le bon et les actions Pro et Animation restent ceux des guides existants. |
| AL-06 à AL-09 | Notifications réelles dans des fixtures du producteur, navigation et retour filtré, inscription à distance et sur place, confirmation et échec de préférences/import. Clavier, texte agrandi, plus petite largeur et données partielles. | Backend pour les notifications, Marketplace pour les parcours, Projet pour la documentation. |

Les guides **Animation** et **Commerçant** ont été examinés. Les écrans,
libellés et gestes décrits dans leurs applications restent applicables. Les
retouches de lecture dans Live ne demandent pas de remplacer leurs captures
ou leurs PDF. Le [bilan E73](verification-livraison.md) conserve les résultats
propres à ces critères. La recette de TEST et les essais habitants physiques
restent des vérifications distinctes de la recette locale.
