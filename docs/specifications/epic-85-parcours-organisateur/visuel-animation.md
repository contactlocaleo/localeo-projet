# E85-EVO-VISUEL · Choisir le visuel de l’animation

Le visuel de l’édition alimente les cartes et la fiche Marketplace et Live, la fiche Localeo Pro et le prochain flyer généré. Le gestionnaire ouvre **Visuel de l’animation** depuis **Publication → Visuel et supports** ou **Dossier → Historique et documents** selon l’étape. [Navigation de la fiche](README.md#retrouver-les-rubriques-actuelles) · [Contexte du flyer](../epic-73-animation-et-ou-coffrets/flyers-contextualises.md)

## Choisir et diffuser

- L’écran présente trois exemples du modèle et **Importer une image**. La sélection affiche un aperçu du recadrage avant **Enregistrer le visuel**. L’organisateur peut remplacer ou retirer son choix. Une nouvelle édition ou un clone commence sans visuel choisi. Une image déposée depuis le flyer est déjà le visuel choisi de son édition.
- Le lecteur autorisé peut consulter le visuel. Seul un gestionnaire habilité peut le modifier lorsque l’édition est en brouillon, configurée, publiée ou en cours. Le changement confirme la nouvelle version de l’édition. La revue et l’Assistant relisent leur contrôle facultatif après ajout ou retrait. Le lien historique d’édition du flyer retrouve ce même écran et le retour au contrôle d’origine.
- Les lecteurs web voient le visuel lorsque l’édition est visible publiquement. **Ses animations** sur une fiche commerce Live utilise la miniature carrée. Les cartes illustrées de Marketplace, de **Découvrir** et de **Mon carnet** dans Live utilisent la miniature paysage. Dans Live, **Découvrir** et **Mon carnet** la recadrent dans un carré sur mobile. La fiche publique et la fiche Pro utilisent la version de fiche. Au retrait, chaque lecteur reprend son repli habituel. Le PDF existant signale la régénération lorsqu’il ne correspond plus à la présentation courante.

## Images et contrat

L’import accepte JPEG, PNG et WebP fixes jusqu’à **5 Mio**, de 64 pixels minimum sur chaque côté et jusqu’à 24 mégapixels. Recommander un paysage de **1 600 × 900 px** avec le sujet au centre. Le serveur contrôle le fichier, applique l’orientation, efface les métadonnées et garde le PNG normalisé pour la génération du flyer. Les sorties WebP sont bornées selon l’usage.

| Usage | Dimensions maximales | Poids maximal |
| --- | --- | --- |
| Vignette compacte Live dans Ses animations | 216 × 216 px | 15 Kio |
| Carte Marketplace, Découvrir et Mon carnet dans Live, avec recadrage carré mobile dans Live | 480 × 270 px | 35 Kio |
| Fiche | 1 600 px sur le côté le plus long | 300 Kio |

Les six modèles implémentés possèdent chacun trois images distinctes livrées dans le backend. Le manifeste rattache les exemples à leur modèle. La sélection enregistre une copie sur l’édition pour préserver le choix lors d’une révision du catalogue d’images. Le contrôle d’exhaustivité suit le registre des moteurs, y compris les modèles dont l’activation est conditionnée par le catalogue.

Les exemples sont conçus comme des couvertures Live lumineuses, lisibles en vignette. Les pictogrammes numériques et les objets du décor propres à chaque jeu identifient le modèle. Le geste mis en scène est le scan d’un QR sur téléphone, à l’ouverture d’un défi ou lors d’un passage validé par le commerçant. Les motifs QR des visuels illustrent le geste. Les QR publics à partager se préparent dans **Supports de diffusion**. Les QR personnels se présentent depuis Localeo Live.

- La ressource d’édition `GET /protected/animation-locale/animations/{id}/visuel` expose `animation_version`, `visuel_url`, `exemple_id` et les entrées `id`, `libelle`, `apercu_url`. Les lectures binaires passent par le contrôle d’accès de la fiche. Le `PUT` accepte `expectedVersion` et un fichier `image_base64` ou un `exemple_id` du modèle. Le `DELETE` accepte `expectedVersion`. Les mutations et la consultation du reçu réutilisent le registre idempotent du flyer.
- L’agrégat Animation protège l’état et la version. L’application prépare le PNG et les WebP hors transaction SQL et rattache la sélection et ses dérivés ensemble. Le retrait archive le choix courant. L’identité du visuel participe à l’empreinte du PDF. Les anciens contrats du flyer continuent à exercer la même règle.
- La projection publique fournit `visuel_url`, `visuel_vignette_url` et `visuel_vignette_compacte_url`. La route historique `illustration-flyer` sert le PNG en l’absence de paramètre et propose `variante=fiche`, `vignette` ou `compacte`. Les PNG historiques restent la source de leurs WebP, calculés à la demande avec un cache interne borné par révision. Chaque lecture vérifie la visibilité et le choix courant. Pro reçoit `visuel_url` uniquement quand la même édition est visible publiquement. Les tables documentaires existantes portent la reprise et la conservation.

## Visuels de repli du catalogue

Chaque modèle dispose d’une **illustration de repli sobre, contemporaine et non photographique**. Un motif centré évoque le type d’animation et se reconnaît à 44 × 44 px. Les six modèles déjà implémentés disposent chacun d’un fichier WebP carré de 216 × 216 px sous 15 Kio. [Visuels et consignes de génération](../../../livrables/design/animation/epic-85-parcours-organisateur/visuels-de-repli/README.md)

Lors de l’ajout d’un modèle au catalogue, générer et livrer son illustration de repli en plus des **trois exemples sélectionnables**. Référencer le visuel de repli par le code du modèle. Il est destiné aux miniatures de Localeo Animation pour les éditions sans visuel enregistré.

## Couverture des cartes Découvrir dans Live

**Décision du 28 novembre 2026.** À partir de 601 px, dans **Découvrir →
Animations** et **Mon carnet**, un bandeau de 160 px couvre la largeur de
chaque carte d’animation. Le titre, les dates et l’action se lisent sous le
bandeau et le badge du cycle reste en haut à gauche. La grille de Découvrir
garde ses colonnes sur ordinateur, même lorsqu’une période comporte une
seule carte.

Jusqu’à 600 px, la [maquette validée E73](../epic-73-animation-et-ou-coffrets/localeo-live-entree-unique.md#e73-evo-live-vignettes-mobiles)
remplace le bandeau initial par un carré à droite du titre. Les repères
utiles sont à gauche ou sur la ligne inférieure de la vignette. L’illustration
de repli occupe le même carré.

- Quand `visuel_vignette_url` est fourni, le paysage est recadré au centre. La carte le charge à l’approche de l’écran et la version de fiche se charge à son ouverture.
- Une réponse publique plus ancienne affiche le visuel compact ou historique centré dans le même emplacement. Une image absente ou indisponible laisse place au pictogramme illustré du modèle sur fond papier.
- L’aperçu organisateur distingue **Fiche et cartes Live sur grand écran** et **Cartes Live sur mobile et miniatures**. Le guide Animation montre ces deux cadrages.

Pour E85-CA-27, vérifier le cadrage du Passeport et du Jeu des vitrines à 320,
390 et 1 280 px, les périodes avec une seule carte ou des cartes mixtes, le repli
sans déplacement du reste de la vignette, les requêtes d’image et le retour
clavier à la carte.

## Couverture des cartes de Mon carnet

Les cartes d’animation de **Mon carnet** reprennent les cadrages et le repli
illustré de **Découvrir**. La vignette présente le cycle de l’animation quand
il est utile, y compris **En attente de clôture** et le repère de fraîcheur
lors d’une lecture incertaine. Le résultat personnel et la progression se
lisent sous le titre.

Le tableau de bord Live projette `visuel_vignette_url` pour les participations
autorisées de la page. L’URL désigne le visuel courant d’une édition publique selon
les mêmes contrôles que la route d’image. Le champ est facultatif et nullable.
La lecture groupée sélectionne deux colonnes sur les 50 identifiants distincts
au maximum de la page, avec un rattachement documentaire indexé. La requête
charge uniquement les références. Le garde de visibilité peut ajouter sa lecture
de politique habituelle. Le navigateur charge l’image publique à l’approche de
l’écran. Une demande locale de tombola peut conserver l’URL publique de sa propre
animation reçue à l’inscription. Sa carte affiche le repère de demande avec
l’identité.

Relier E85-CA-27 à LIVE-UX-01, LIVE-UX-07 et LIVE-UX-08. Vérifier le carré
mobile, le bandeau sur grand écran, la lecture à 200 %, le repli et le retour
clavier sur un carnet mixte. Le contrat initial livre le backend avant le
frontend Live. Le recadrage mobile réutilise le champ facultatif, qui permet
de traiter une réponse plus ancienne. Le jeu de démonstration fournit déjà
les deux éditions nécessaires à la recette.

## Miniatures dans les listes de Localeo Animation

Dans **Animations**, **À traiter** et **Mes archives**, un visuel enregistré
apparaît dans un carré de 44 px à gauche du titre, sur téléphone et sur ordinateur.
L’édition peut être en brouillon. Sans visuel enregistré, l’emplacement contient
une image barrée et la ligne indique **Aucun visuel** sous le titre. Un échec de
chargement ou une réponse ancienne sans référence affiche **Visuel indisponible**.
Le titre garde son rôle d’ouverture de fiche. Le retour et l’actualisation
relisent la liste avec le contexte et le focus du parcours.

- `GET /protected/animation-locale/lectures-globales/animations` renvoie le champ
  facultatif et nullable `visuel_vignette_compacte_url`. La projection ajoute une
  lecture documentaire groupée après pagination, pour les identifiants autorisés
  de la page. Elle sélectionne le dernier original et applique les mêmes
  conditions de lecture que la fiche organisateur.
- Cette URL privée désigne `/protected/animation-locale/animations/{id}/visuel/image?variante=compacte&v={revision}`.
  La lecture vérifie la session, la permission de lecture, le partenaire et la
  commune. Elle résout le choix courant, sert le WebP carré de 216 px et 15 Kio
  maximum, et réutilise la conversion bornée pour les PNG historiques. Le
  paramètre de révision renouvelle l’affichage au remplacement. Le GET sans
  variante continue de servir le PNG. Les réponses binaires restent privées.
- Le navigateur charge les seules miniatures proches de l’écran et annule les
  téléchargements devenus obsolètes. Vérifier le nombre de requêtes et les
  octets transférés, la compatibilité, les refus et le retrait avec les [budgets
  AP-08 et AP-22](../epic-73-animation-et-ou-coffrets/ux-productivite-organisateur.md#performance-données-et-migrations).

Le stockage et le jeu de démonstration fournissent déjà les sources et les
deux états à vérifier. Livrer le contrat backend avant le portail et mettre à
jour le guide Animation. Le guide Commerçant décrit le visuel dans la fiche Pro.

### Affichage proposé des visuels de repli

Dans **Animations**, **À traiter** et **Mes archives**, la miniature utiliserait en priorité le visuel enregistré. Quand l’absence de visuel est confirmée (`visuel_vignette_compacte_url: null`), elle afficherait en carré le repli associé à `modele_code`, avec le repère **Visuel du modèle** sous le titre. Un modèle sans image de repli afficherait **Aucun visuel**. Une référence omise ou un échec de chargement afficherait **Visuel indisponible**.

Le portail peut utiliser des ressources statiques avec le code du modèle déjà fourni. La revue de publication et les visuels personnalisés des supports se fondent sur le choix enregistré pour l’édition.

Pour la recette, réutiliser les éditions de démonstration avec et sans visuel. Vérifier le cadrage à 44 px, la priorité du visuel enregistré, le retrait et l’indisponibilité sur téléphone et ordinateur. À l’intégration, actualiser la section 3 et sa capture dans le guide Animation. Le guide Commerçant décrit le visuel choisi sur la fiche Pro, hors de ce périmètre. [Guide Animation](../../produit/formation/animation/guide-quotidien-animation.md)

## Critères de livraison

| ID | Résultat observable | Preuve |
| --- | --- | --- |
| E85-CA-25 | Choisir un exemple ou importer une image, la relire depuis le flyer et revenir au contrôle de publication. | Parcours navigateur Animation sur téléphone et bureau, accès en lecture seule et lien historique. |
| E85-CA-26 | Chacun des six modèles propose exactement trois exemples distincts. Une édition garde la sélection confirmée. | Contrôle d’exhaustivité backend et refus d’un exemple étranger au modèle. |
| E85-CA-27 | Le même visuel apparaît sur les supports autorisés, aux dimensions et budgets attendus. | Tests de conversion et des lectures Animation, Live, Marketplace et Pro. Vérifier le rendu, les octets transférés, un ancien PNG et une édition sans visuel. [Listes Animation](#miniatures-dans-les-listes-de-localeo-animation) · [Carte Découvrir](#couverture-des-cartes-découvrir-dans-live) · [Carte Mon carnet](#couverture-des-cartes-de-mon-carnet) |
| E85-CA-28 | Remplacement, retrait ou refus laissent un seul choix courant. Un reçu rejoué retrouve la version confirmée. | Commandes et concurrence PostgreSQL isolées, empreinte du PDF, ancienne URL après retrait et refus inter-tenant. |
| E85-CA-29 | Une édition de recette est illustrée et une autre conserve son repli. Les guides indiquent le geste au bon endroit. | Génération locale, contrats embarqués, guides Animation et Commerçant rendus et accessibles. |
| E85-CA-30 | Chaque modèle a un visuel de repli non photographique. L’ajout d’un modèle livre son repli avec les trois exemples sélectionnables. | Vérifier la couverture du catalogue par code, les quatre ressources des nouveaux modèles et la lisibilité à 44 × 44 px. |

Exporter les contrats EPIC 41 et 42, synchroniser les lecteurs Animation et Pro, et livrer le backend avant les interfaces. La démo s’appuie sur les commandes ordinaires du produit. La recette web compare notamment une vignette Live, une carte Marketplace et une fiche Pro après publication.
