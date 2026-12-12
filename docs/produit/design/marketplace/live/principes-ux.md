# Principes directeurs UX de Localeo Live

## Book de conception V2 — 8 décembre 2026

Le bandeau compact associe le blason officiel de Live, le mot-symbole,
**Notifications** et **Menu**.
Dans la navigation basse, le fond teinté identifie la destination active.
Dans **Découvrir → Animations**, en largeur compacte, **Filtrer** regroupe
la recherche et l’actualisation du programme. Les photos publiées occupent
la largeur de la première carte, puis une colonne dans les cartes suivantes.
Dans les écrans de visite et de retrait, le QR et la confirmation priment
sur les actions secondaires.
Dans **Mon carnet**, donner la priorité au prochain geste. Pour un passeport
à compléter, placer les tampons et l’échéance de visite avant l’accès aux
commerces. Le titre mène à la fiche. La date du tirage et le lien de
récupération se lisent après l’action principale. Si la photo publiée ne
charge pas, le pictogramme occupe le même cadre. Lorsque le seul objet
visible est un passeport à compléter et que la lecture est complète,
**Actualiser mon carnet** suit le lien de récupération. Dans les autres
cas, l’actualisation accompagne le titre du carnet.
Présenter l’échéance et le geste utiles à l’étape en cours. Les états d’attente
portent un libellé et les retours de succès suivent la confirmation du Backend.
Garder le contexte de commune, d’animation et de participation dans les liens,
ainsi que la position et le focus au retour.
[Planches et critères V2](../../../../specifications/epic-73-animation-et-ou-coffrets/localeo-live-entree-unique.md#e73-evo-live-ux-v2).

## Retrouver mes coffrets — 6 décembre 2026

Dans **Mon carnet**, placez **Mes coffrets** et le raccourci **Coffrets
utilisés** avant **En cours**. Le raccourci mène directement aux coffrets
utilisés visibles sur l’appareil. **Mes coffrets** sépare **À utiliser**,
**Utilisés** et **Expirés**. Une vignette de gain associe le texte **Coffret
d’animation** et le pictogramme du coffret. Ajoutez le nom de l’animation quand
l’attribution et l’instance correspondent. Présentez le nombre restant quand
il est connu. Une fiche utilisée donne directement accès aux prestations et à
leurs dates connues. [Critères E73-MC](../../../../specifications/epic-73-animation-et-ou-coffrets/localeo-live-entree-unique.md#e73-evo-live-mes-coffrets)

## Détail d’animation et chargement stable — 5 décembre 2026

Placez le retour et l’actualisation avant l’identité, le visuel et la
carte d’état sur les fiches publique et personnelle. La carte porte les
faits de l’accès courant et son prochain geste. **Mon suivi** suit la
carte personnelle. Le règlement publié et **Options** occupent les
mêmes emplacements sur mobile.

Depuis la Marketplace, un contexte communal confirmé donne comme retour
principal **Retour aux animations de [commune]**. Une entrée depuis Live
reprend son contexte de consultation. [Évolution E81-EVO-02](../../../../specifications/epic-81-parcours-ux-marketplace/README.md#e81-evo-02--la-commune-dabord--7-décembre-2026)

À la première lecture, utilisez une ossature neutre. Réservez le cadre du
visuel et affichez l’action avec l’état qui l’autorise. En actualisation,
gardez le dernier rendu confirmé et la place des gestes suspendus.
Présentez les données reçues ensemble, avec retour et focus conservés.
[Critères E73-FC](../../../../specifications/epic-73-animation-et-ou-coffrets/localeo-live-entree-unique.md#e73-evo-live-fiche-commune)

## Actions et états sur mobile — 5 décembre 2026

Gardez le nom Localeo Live sur une ligne à 320 px à taille de texte standard.
Dans la fiche personnelle jouable, rapprochez l’état, la progression
confirmée et **Continuer mon parcours**. Laissez **Mon suivi** visible.
Gardez un accès nommé au règlement et présentez le partage et les autres
raccourcis dans **Options**, avec des commandes explicites.

Dans **Mon carnet**, placez **Voir ma participation** sous l’état de la
carte. Dans **Découvrir**, une recherche complète sans correspondance
montre les filtres appliqués et permet de les effacer dans la commune
active. Dans **Mes lots**, les tirages qualifiés à venir précèdent l’état
vide lorsque les lots disponibles sont absents d’après la lecture complète.
Un retrait disponible garde la première place.
[Critères E73-MA](../../../../specifications/epic-73-animation-et-ou-coffrets/localeo-live-entree-unique.md#e73-evo-live-actions-mobile)

## Résultats personnels de tirage — 5 décembre 2026

Placez **Mon tirage** sous l’identité de la participation et avant la
frise **Mon suivi**. Donnez au résultat personnel un titre, un pictogramme,
une raison confirmée si elle est connue et une action adaptée. Un parcours
encore jouable indique ce qui reste à faire. La date prévue reste distincte
du résultat confirmé.

Le gagnant ouvre son lot. Le participant qualifié sans gain reçoit un
remerciement et un lien volontaire vers **Découvrir**. Si la lecture a
échoué, identifiez le dernier état connu et proposez l’actualisation.
[Critères E73-RT](../../../../specifications/epic-73-animation-et-ou-coffrets/localeo-live-entree-unique.md#e73-evo-live-resultats-tirage)

## Accès rapides de la fiche animation — 29 novembre 2026

Présentez l’identité, les conditions essentielles et l’action **Continuer mon
parcours** avant les raccourcis. Gardez l’illustration à droite du texte sur
mobile. La frise et le prochain geste restent lisibles dans le suivi. L’accès
**Consulter mes étapes** mène aux étapes en lecture après qualification ou
clôture.

La fiche regroupe les informations dans **Comment jouer**, **À gagner** et
**Où jouer**, selon le type d’animation. Les icônes ont une cible d’au moins
44 px et un nom accessible. **Conditions et règlement** ouvre une page
dédiée. **Notifications** ouvre la boîte filtrée sur cette animation.
**Besoin d’aide** et **Mon inscription** ouvrent une fenêtre avec retour du
focus. **Mes échanges** affiche le motif, la date, le dernier message et le
suivi de la réponse. Le retour du fil conserve les filtres, la ligne et le
brouillon. [Critères AF](../../../../specifications/epic-73-animation-et-ou-coffrets/localeo-live-entree-unique.md#e73-evo-live-acces-fiche)

## Navigation, notifications et coffrets — 29 novembre 2026

Alignez le titre de l’onglet et l’icône **Actualiser** sur la même rangée,
avec une respiration sous le bandeau Live. Dans une fiche, placez le retour
contextualisé et la même icône en tête. Le nom accessible de l’actualisation
identifie les données relues. Conservez les filtres, la position et le focus
au retour vers la liste.

Dans **Mon carnet**, placez **Statuts** à droite d’**En cours**. Un filtre
sélectionné affiche les animations correspondantes. L’historique reste à
part. Les bandeaux **Gagnant** et **Hors tirage** gardent leur icône et
un texte lisible sur une ligne respirante. Dans **Découvrir**, placez le volet
**Rechercher et filtrer** après la commune et les rubriques. L’animation en
cours rejoint la section **En ce moment**.

Dans **Notifications**, placez **Toutes / Non lues** et **Filtrer par
animation** avant les messages. Lisez la date, l’origine et le sujet sans
couper le texte. Donnez un repère **Non lue** et une action explicite par
message. Le retour restitue les filtres de la liste. La lecture groupée
s’applique aux notifications affichées que le service permet de marquer.

Sur la fiche coffret personnelle, rapprochez échéance, état, progression
et **Présenter mon QR**. Listez les prestations disponibles. Le détail de
chaque prestation présente le commerce et, si disponible, le volet
**Autre moyen de validation**. Les prestations utilisées et leurs dates
connues se retrouvent dans **Historique**. Un coffret utilisé ou expiré
reste consultable. [Critères E73-HNC](../../../../specifications/epic-73-animation-et-ou-coffrets/localeo-live-entree-unique.md#e73-evo-live-en-tetes-notifications-coffrets)

## Fiches en lecture et réponses vérifiées — 29 novembre 2026

Sur les fiches publique et personnelle, placez **Retour** et **Actualiser**
en tête. Dans l’état **En cours**, **Partager** diffuse l’adresse publique
de l’animation. Dans la fiche personnelle jouable, gardez une frise unique
et un prochain geste visible près de l’identité. Placez le PIN autorisé
dans le volet replié **Autre moyen de validation** de l’étape concernée.

À qualification ou clôture confirmée par le Backend, réservez la fiche
personnelle et les étapes à la consultation et à l’actualisation. Rendez
lisibles la qualification, le tirage annoncé ou le résultat disponible.
Les étapes disponibles, les lots, les conditions et les échanges restent
consultables. Le QR de participation, les réponses, les validations et le
partage disparaissent. Dans **Mes lots**, le bon suit le parcours de remise.

Pour le Juste Prix et le Jeu des vitrines, rendez visibles les essais
restants. La vérification présente la réponse choisie et permet de la
modifier avant la confirmation. Le reçu suit la confirmation du serveur.
Placez la preuve du passage en boutique dans son propre volet. Les quatre
vignettes mobiles ont des angles de 12 px jusqu’à 600 px.
[Critères et périmètre](../../../../specifications/epic-73-animation-et-ou-coffrets/localeo-live-entree-unique.md#e73-evo-live-lecture-et-reponses)

## Couvertures dans Découvrir — 28 novembre 2026

À partir de 601 px, dans **Découvrir → Animations** et **Mon carnet**, le
bandeau paysage ouvre la carte sur toute sa largeur. La pastille du cycle
occupe son coin supérieur gauche. Dans **Ses animations** sur une fiche
commerce, le visuel est carré à droite du titre. [Rendu et formats](../../../../specifications/epic-85-parcours-organisateur/visuel-animation.md#couverture-des-cartes-découvrir-dans-live)

## Vignettes mobiles et fiches de détail — 28 novembre 2026

Jusqu’à 600 px, les vignettes d’animation, de lot, de commerce et de coffret
placent l’identité à gauche et le visuel carré à droite. Toute la vignette
donne accès au détail quand une destination existe. Une image absente ou
indisponible garde le même emplacement avec l’illustration de repli.

- **Découvrir → Animations** rapproche le nom, le type, la commune et la date
  utile. **Achat requis** reste visible sous l’identité si la règle est
  publiée. **Mon carnet** met en avant l’avancement ou le résultat personnel
  et conserve les repères d’accès et de fraîcheur utiles.
- **Mes lots** garde le lot, sa provenance, son état et l’échéance connue dans
  la vignette. La fiche présente le retrait et le bon selon leur disponibilité.
- **Découvrir → Commerçants** garde le nom, l’activité renseignée et l’adresse
  courte. Les horaires publiés et **Y aller** sont accessibles dans la fiche.
- **Découvrir → Coffrets** affiche le prix confirmé et la durée de validité
  renseignée. Dans **Mon carnet**, l’état d’utilisation et l’échéance
  personnelle accompagnent le titre.

La fiche d’animation place les conditions essentielles avant l’inscription ou
le prochain geste autorisé près de l’identité. Les sections de détail donnent
accès aux consignes, lots, lieux, règlement et parcours personnel. Le retour
retrouve la vignette d’origine et les filtres du catalogue.
[Critères et périmètre](../../../../specifications/epic-73-animation-et-ou-coffrets/localeo-live-entree-unique.md#e73-evo-live-vignettes-mobiles)

## Vignettes et raccourcis — 22 novembre 2026

Dans le parcours, l'itinéraire et le QR personnel appartiennent à la vignette du
commerce et utilisent des icônes seules, avec nom accessible, infobulle, focus et
cible de 44 px minimum. Le PIN autorisé garde son raccourci à la clé et sa fenêtre
de saisie. L'ouverture du détail reste une action séparée ; cliquer sur ces icônes
n'ouvre pas l'étape et ne confirme aucune validation.

Dans le passeport, les raccourcis restent à droite sur une seule ligne, y compris
sur mobile. Ils ne passent jamais sous l'identité du commerce. La largeur réelle
de la vignette détermine leur présence : si les raccourcis ne tiennent pas avec
un nom lisible, seul le QR reste visible. Le PIN autorisé et l'itinéraire restent
accessibles dans le détail de l'étape ; une visite déjà validée sans QR garde son
unique itinéraire. La réduction ne change ni les droits ni la validation.

## Cohérence de lecture et accès pratiques — 22 novembre 2026

Les actions « Voir ma participation » utilisent le même bouton bleu à texte
blanc dans Mon carnet, Mes participations, Découvrir, la fiche
publique et Mes lots. Leur destination personnelle et leur retour contextuel
restent propres à la participation choisie.

Le détail personnel présente sa mission une seule fois dans le bloc principal.
La frise et le parcours ne répètent pas cet objectif. La nécessité générale
d’un passage commerçant est intégrée à cette mission ; les rappels ciblant un
passage réellement manquant restent visibles, ainsi que les explications de
clôture, suspension, régularisation ou lecture incertaine. « Les lots à gagner »
et « Mes échanges avec l’organisateur » reprennent le même résumé de section,
avec une icône et un repère replier/déplier utilisable au clavier. Les échanges
conservent leur position finale, leurs badges et leurs brouillons.

Animation et Découvrir ouvrent une même fiche commerçant Live. Les horaires
publiés y sont directement lisibles, avec leurs lignes et une absence explicite
s’ils ne sont pas renseignés. Chaque commerce ou lieu physique déjà autorisé du
parcours propose « Y aller » si son adresse est connue. Ce lien est distinct
de l’ouverture du détail d’étape, ne valide rien et ne révèle aucun lieu futur.
Le même raccourci accompagne les commerces de l’aperçu de la fiche publique,
avec leurs seules adresses publiques ; une chasse garde ses lieux masqués.
L’enrichissement public reste borné aux commerçants de la page autorisée, sans
requête par ligne. Dans Mes lots, l’état « À retirer » est mis en évidence
près du titre du lot ; un état ancien reste présenté comme dernier état connu.

Dans le passeport, une visite restant à valider propose aussi « Présenter mon
QR » et, uniquement si l’action est autorisée par le serveur pour ce commerce,
« Faire valider par PIN » à côté de l’itinéraire. Le premier ouvre le QR
personnel ; le second ouvre la saisie dans une fenêtre dédiée. Présenter ou
fermer le QR ne confirme aucun passage : la fermeture relit la progression.
La fenêtre PIN conserve les contrôles de version, la reprise d’une demande
incertaine et l’absence de double validation. Fermeture, suspension, refus ou
lecture incertaine n’accordent aucune nouvelle action.

## Consignes de la fiche publique — 22 novembre 2026

« Comment jouer ? » décrit les gestes concrets des six moteurs actuels en
trois repères maximum. Vitrines explique l’observation de la vitrine et le
choix définitif de l’intrus ; Juste Prix explique la découverte du produit et
l’estimation définitive. Un passage à faire valider est annoncé seulement si
la règle publique le demande ; une règle absente ne devient ni une dispense
ni une obligation. Les consignes n’accordent aucun droit de jeu.

Les blocs de conditions vides et le texte « Conditions non renseignées »
disparaissent. Les conditions essentielles réellement renseignées restent
lisibles avant l’inscription ; les conditions complètes et le règlement
disponible restent en fin de fiche. Une absence de règles structurées ne
masque pas un règlement existant. La note « Dotation prévue, selon le
règlement » est supprimée ; un aperçu paginé conserve seulement son repère
de portée. « Où jouer ? » utilise le repère de localisation, distinct des
pictogrammes de boutique des commerces présentés dessous.

## Suivi commun des participations — 22 novembre 2026

Toute participation affiche dans son bloc principal une seule frise commune
« Inscrit → Qualifié → Tirage → Résultat », visible dès l’inscription sans
déplier une section. Ses états, y compris absence de tirage, suspension,
clôture et lecture incertaine, viennent des faits serveur. La prochaine action
est adaptée au jeu : visites, étape de chasse, intrus ou estimation ; un
message technique de confirmation ne remplace pas une consigne utile.

Passeport commerçant, Chasse, Vitrines et Juste Prix utilisent la même
présentation du parcours, sur le modèle de la liste des vitrines : mission
dans le bloc principal, puis « Le détail de mon parcours » déplié par défaut,
progression commune et liste des commerces ou lieux autorisés avec état,
tampon et flèche vers le détail. Les tampons de synthèse sont des compteurs
bornés de l’objectif, pas des étapes cachées ni une liste exhaustive inventée.
Chaque ligne reçoit son tampon complet uniquement quand l’étape est
comptabilisée par le serveur. Bonne réponse et passage requis restent deux
faits distincts. Le passeport suit le même principe avec ses visites validées.

Cette structure doit être vérifiée à chaque évolution des participations,
pour tous les moteurs touchés et explicitement pour le passeport lors d’une
évolution commune. Les tombolas conservent leur ticket sans parcours artificiel.
Navigation, saisies, reprise incertaine, pagination et confidentialité des
étapes futures restent préservées (E73-PE-11 à E73-PE-14).

## Ajustements de lecture — 21 novembre 2026

Le détail d'une participation rapproche le suivi du parcours du contenu suivant :
un message de fraîcheur vide ne réserve pas de hauteur. « Mes échanges avec
l’organisateur » termine le détail et reste replié par défaut. Son résumé garde
visibles les réponses non lues, brouillons et envois à vérifier. Un lien vers
une conversation précise ouvre directement le fil. Replier conserve la saisie
et suspend l'acquittement des réponses cachées ; les gardes d'envoi incertain
restent actives.

Le retour contextuel de l'annuaire commerçants précède le titre « Découvrir »,
en haut à gauche, avec la destination et la restauration du parcours conservées.
Les raccourcis « En ce moment » et « Prochainement » partagent une ligne ; le
texte agrandi peut se répartir à l'intérieur de chaque raccourci. Les cartes
gardent au moins 16 px avant « Voir ma participation » ou « Voir l’animation ».

**28 novembre 2026.** Le raccourci d’une rubrique demandé pendant la lecture
garde son arrivée après le chargement. La rubrique **En attente de clôture**
et son compteur utilisent la sélection paginée quand le service la fournit.
Le badge et la fin prévue accompagnent le statut et l’action réellement
autorisée. [Critères AL du programme](../../../../specifications/epic-73-animation-et-ou-coffrets/audit-live-20261128.md).

Mes lots conserve « Marquer comme vu » pour un lot nouveau et le retire après
confirmation locale. Les textes explicatifs de ce repère et « Vu sur cet
appareil » disparaissent. Les états de retrait ou d'utilisation restent distincts.
Les dates de Live sont présentées sans heure, sauf les horodatages de validation
consultés dans le détail personnel d’une étape et les retraits confirmés
affichés dans l’historique et le détail du lot, selon la
[convention de dates](../../../../architecture/general/affichage-dates.md#présentation-live-sans-heure-21-novembre-2026).

**Séparation du parcours et de ses étapes — 21 novembre 2026.** Le bloc principal
affiche « Votre mission : … », avec un objectif court adapté au jeu. Passeport,
chasse, vitrines et juste prix rassemblent progression, tampons et liste autorisée
dans « Le détail de mon parcours », avec le style des autres sections et dépliée
par défaut. La liste distingue étapes validées, réponses enregistrées, passages
restant à valider et découvertes à faire. « Votre parcours est à jour » et son
texte explicatif disparaissent ; les consignes restent sur l’étape concernée.

La flèche d’une étape ouvre une page dédiée, avec « Retour à mon parcours » en
haut à gauche. Une étape disponible présente ses seules actions autorisées ; une
étape réalisée restitue la réponse définitive enregistrée ou l’action effectuée,
son résultat et ses date et heure réelles en Europe/Paris. La confirmation garde
cette page ouverte, même si la chasse a avancé. Le retour restaure page de liste,
position et focus ; les brouillons et validations incertaines sont préservés.
Les étapes futures de chasse restent masquées. Les détails d’exécution ne sont
plus développés dans la vue d’ensemble. Voir les
[comportements et contrats E73](../../../../specifications/epic-73-animation-et-ou-coffrets/localeo-live-entree-unique.md#évolution-du-21-novembre-2026--parcours-et-pages-détape).

**Passages restant à valider — 21 novembre 2026.** Lorsqu’un jeu exige aussi
une validation commerçante, une bonne réponse affiche « Jeu résolu » et
« Passage à faire valider » séparément. Le tampon complet reste réservé à
l’étape comptabilisée par le serveur. Le parcours présente le passage manquant
avant sa liste et ouvre le détail du commerce concerné ; un aperçu paginé
précise « Sur cette page », sans inventer de total global. Le détail rapproche
les deux repères du titre et propose « Présenter mon QR au commerçant », puis
« Vérifier mon passage ». La fermeture du QR déclenche une lecture, jamais une
validation locale. Une qualification déjà acquise ne devient pas conditionnelle
aux étapes supplémentaires. Les états fermés, suspendus ou incertains ne
proposent aucune action de validation interdite et gardent leur explication.
Ces repères appliquent LIVE-UX-04, LIVE-UX-05, LIVE-UX-06 et LIVE-UX-08.

**Inscriptions depuis une fiche commerçant — 22 novembre 2026.** Dans « Ses
animations », le badge partagé « Déjà inscrit » apparaît près du titre lorsqu’un
accès personnel à cette animation est présent dans le carnet de cette origine
et de cet appareil. Plusieurs participations donnent un seul badge. Favori,
animation suivie et accès absent ne confirment pas une inscription. L’absence
de badge ne devient pas un statut « Non inscrit ». La lecture locale est commune
à la section et suit les modifications du carnet entre onglets, sans requête
de détail par animation. Le clic ouvre la fiche publique existante ; le badge
ne confère aucun droit et ne remplace pas la vérification de l’accès personnel.
Pagination, contexte de retour et focus restent conservés (LIVE-UX-02/05/08).

Le bandeau supérieur du Marketplace donne un accès textuel direct « Live » au
carnet, sur mobile et ordinateur, en utilisant l'origine Live configurée.
Recherche, menu, marque et cibles de 44 px restent utilisables ; les actions
peuvent occuper une seconde ligne aux largeurs les plus étroites.

**Référence de conception et de revue — 9 novembre 2026.** À appliquer à toute
évolution de l’expérience habitant, sur le domaine Live et ses parcours servis
depuis une autre origine. Cette référence pérennise l’orientation demandée :
un carnet de bord digital personnel, simple, immersif et incitatif au quotidien.

Les spécifications [E42](../../../../specifications/epic-42-localeo-live/README.md) et
[E73](../../../../specifications/epic-73-animation-et-ou-coffrets/localeo-live-entree-unique.md)
portent les comportements détaillés et leurs critères d’acceptation. Les principes
ci-dessous guident leurs évolutions ; ils ne valent pas preuve de déploiement.
La navigation courante est définie par E73-EVO-LIVE-CARNET-BORD : **Mon carnet /
Mes lots / Découvrir**, avec les communes accessibles depuis Découvrir. Les
tampons sont définis par E73-EVO-LIVE-TAMPONS. Les compositions plus anciennes
restent historiques.

## Référence obligatoire du 17 novembre 2026 — maquettes validées

**L’UX de Localeo Live doit être revue pour se conformer strictement aux
maquettes validées dans l’[audit UX habitant du 17 novembre 2026](../../../../comptes-rendus/audits/marketplace/localeo-live-ux-habitant-maquettes-2026-11-17.md).**
Les deux planches conservées dans ce rapport fixent la composition, la hiérarchie
des informations, les actions, les confirmations, la navigation et la direction
artistique de la prochaine mise en conformité. Elles constituent une référence
de conception obligatoire, pas une simple source d’inspiration. La recette
doit comparer le rendu aux maquettes et vérifier les parcours ; toute divergence
doit être identifiée et faire l’objet d’un arbitrage explicite.

**Arbitrage du 18 novembre 2026 :** l’en-tête Localeo et ses outils Messages
et Menu sont conservés au-dessus du contenu. Leur présence et la hauteur
supplémentaire, absentes des planches, sont explicitement acceptées par le
demandeur et complètent la référence de conformité.

La navigation reste **Mon carnet / Mes lots / Découvrir**. La consultation d’une
commune et sa mémorisation sont distinctes. La reprise personnelle reste visible
même dans un carnet rempli. Dans une participation en cours, progression et
action utile précèdent le suivi du tirage ; après achèvement ou résultat, la
priorité s’adapte aux faits confirmés. Les vues de validation incertaine et
confirmée représentent des états d’un même écran. Pour un lot, disponibilité,
consignes pratiques et action adaptée précèdent les éléments secondaires ;
« Marquer comme vu » conserve un effet local distinct de la remise ou consommation.

**Complément du 21 novembre 2026 — vignettes évocatrices :** les participations
évoquent un carnet, les gains un cadeau personnel et le programme des feuillets
datés. La finition « Minimal contemporain » retenue ensuite utilise des surfaces
presque blanches et de fins filets intérieurs pour carnet et lots, sans réserver
de largeur au décor. La famille Papier doux, les actions principales
vertes et la hiérarchie des informations restent la référence. Ce complément
précise les maquettes sans créer de calendrier navigable ni de nouvel état métier :
[E73-EVO-LIVE-VIGNETTES et critères VP-01 à VP-05](../../../../specifications/epic-73-animation-et-ou-coffrets/localeo-live-entree-unique.md#e73-evo-live-vignettes).

Les textes et valeurs de démonstration ne créent aucune règle métier. Chaque
déclinaison utilise les données, conditions et droits réels, préserve les états
inconnus/refusés et reste accessible sur petit écran et avec texte agrandi.
Les dispositions datées ci-dessus précisent la prochaine cible UX ; les règles
métier existantes restent portées par les spécifications et le domaine backend.
La validation de conception ne vaut ni implémentation ni essai habitant réussi.

La demande de mise en œuvre est suivie dans **E73-EVO-LIVE-MAQUETTES** :
[critères LM-01 à LM-11, réalisation et preuves](../../../../specifications/epic-73-animation-et-ou-coffrets/localeo-live-entree-unique.md#évolution-du-17-novembre-2026--maquettes-habitant).
Dans le passeport, choisir un commerce prépare la visite ; présenter son QR
ne valide rien à lui seul. « Vérifier la validation » relit la preuve de ce
commerce. Dans Mes lots, le bon est présenté après lecture de son état et sa
fermeture relit le résultat ; « Marquer comme vu » garde uniquement un repère
dans ce navigateur. Les essais habitants restent une preuve distincte.

## LIVE-UX-01 — Le carnet de bord est le centre de l’expérience

L’habitant retrouve ses animations et ses coffrets dans Mon carnet, et ses gains
dans Mes lots. La vignette de l'animation signale le résultat personnel confirmé
avec une icône et un libellé : Gagnant ou « Vous n’avez pas gagné cette fois-ci ».
Les cartes de lots restent dans Mes lots. Le carnet raconte ce qu’il a commencé,
accompli et peut poursuivre.
La découverte locale nourrit ce carnet et reste facilement accessible.
Chaque écran répond rapidement à trois questions : « Où en suis-je ? »,
« Qu’ai-je à retrouver ? », « Que puis-je faire maintenant ? ».

## LIVE-UX-02 — Les objets personnels restent faciles à retrouver

Conserver des repères explicites et stables pour les animations, coffrets et lots.
Les lots disponibles et leur action d’utilisation ou de retrait sont identifiables
sans parcourir les règles d’un jeu. Les détails, le QR et la récupération d’un
accès restent accessibles depuis l’objet concerné. Deux participations à la même
animation conservent chacune leur identité, leur progression et leurs accès.
Toute simplification de navigation doit préserver cette facilité à retrouver
ses objets, y compris dans un carnet rempli et sur un autre appareil.

## LIVE-UX-03 — Donner envie par une collection visuelle et réelle

Le suivi des animations prend la forme d’un carnet à compléter : tampons encrés
pour les validations confirmées, empreintes vides pour ce qui reste à accomplir,
compteur court et exact. Les marques acquises rendent le chemin parcouru tangible ;
les places restantes donnent envie de continuer. Une date réelle peut enrichir
le souvenir d’une visite. La texture papier et les détails de carnet soutiennent
la lecture, avec une composition sobre et cohérente avec l’identité Localeo.

Un long parcours conserve un aperçu borné, explicitement présenté comme tel,
et son compteur exact. Tant que l’objectif n’est pas atteint, l’aperçu conserve
une empreinte vide. Une progression inconnue reste indiquée comme telle.

## LIVE-UX-04 — Adapter les repères à chaque expérience

| Expérience | Représentation attendue |
| --- | --- |
| Passeport commerçant | Tampons des visites validées, date réelle disponible et accès au QR avant la liste des visites. |
| Vitrines et juste prix | Commerces de la page autorisée, découverte et réponse définitive distinctes ; une réussite avec passage manquant reste à faire valider. La comptabilisation confirmée se distingue de la qualification. |
| Chasse | Progression visuelle, étapes déjà révélées et prochaine étape autorisée ; les lieux et indices futurs restent masqués. |
| Tombola | Ticket de participation et état confirmé ; la représentation ne suggère pas un parcours de visites. |
| Coffret | Prestations restantes et consommées, accès à leur utilisation et validité. |
| Lot | Nature du gain, disponibilité confirmée et action pour l’utiliser ou le retirer. |

Le motif visuel traduit le fonctionnement réel du jeu. Un type inconnu utilise
un repère générique. Un carnet rempli ne suffit pas à annoncer une qualification
ou un gain : leurs états sont distincts et confirmés par le backend.

## LIVE-UX-05 — Privilégier l’iconographie et une prochaine action claire

Associer un pictogramme reconnaissable à un libellé court ; réserver les textes
longs aux détails consultables volontairement. Les conditions nécessaires à une
décision restent visibles au bon moment. Mettre en avant une action principale
par contexte : reprendre, présenter son QR, découvrir une étape ou retirer un lot.
Employer des verbes concrets et des encouragements brefs, fondés sur l’état réel.
Les tampons décoratifs se distinguent des commandes ; une action essentielle
reste compréhensible avec son libellé et son nom accessible.

## LIVE-UX-06 — Récompenser les acquis avec justesse

Une nouvelle validation peut produire un effet de tampon et une gratification
brève, à partir du reçu confirmé de l’action. Le rechargement ou la simple lecture
d’un ancien acquis conserve une présentation stable. Les effets respectent la
réduction des mouvements et laissent l’action suivante disponible.

L’envie vient des découvertes, de la collection et des progrès réels. Points,
séries quotidiennes, classements ou récompenses supplémentaires exigent une
évolution métier explicite et spécifiée ; ils ne se déduisent pas du décor.
Les états de chargement, de progression inconnue, de refus et d’expiration restent
distincts. Une donnée locale ancienne ne confirme ni droit, ni validation, ni lot.

## LIVE-UX-07 — Concevoir pour un usage quotidien sur téléphone

Préserver une hiérarchie visuelle courte, des zones tactiles d’au moins 44 px,
des contrastes lisibles et une lecture possible sans couleur ni animation seule.
La navigation basse ne masque pas l’action principale. À 320 et 390 px de large,
le carnet reste utilisable sans débordement horizontal ; le zoom et le texte
agrandi restent possibles. L’illustration accompagne la progression sans repousser
le premier geste utile sous une longue introduction.

**Agencement précisé le 21 novembre 2026.** Utiliser 12 px de marge extérieure
sous 390 px, puis 16 px, en évitant les encadrements et marges intérieures
imbriqués. Sur bureau, adapter les colonnes jusqu'à une largeur de 1 240 px ;
les formulaires restent limités à 640 px. Le texte agrandi peut réorganiser les
blocs et les compteurs : conserver leurs valeurs et libellés plutôt que forcer
une ligne au prix d'un débordement ou d'une troncature.

## LIVE-UX-08 — Préserver le chemin et les repères pendant l’attente

Un objet ouvert depuis Mon carnet revient à Mon carnet, avec son filtre et un
repère de reprise. Le libellé du retour annonce sa destination réelle. Un détour
par les messages, les commerces ou une fiche conserve l’étape précédente ; un
lien direct propose un retour explicite. Les métadonnées de navigation ne
contiennent ni accès personnel ni projection métier.

Conserver l’en-tête, la navigation et les données déjà affichées lors d’un filtre
local ou d’une actualisation. Présenter une ossature non interactive et une
annonce courte le temps de lire la première source. Mon carnet et Mes
participations peuvent ensuite présenter les liens enregistrés visibles sur
l’appareil, avec un état à vérifier jusqu’à la réponse du tableau de bord.
Afficher l’état vide après vérification de la source concernée. Éviter
l’insertion tardive d’un bloc au-dessus d’une action disponible
et les translations d’entrée sur une simple consultation. Tester avec réponses
retardées, erreur, retour clavier et texte agrandi, pas seulement une page chargée.
Un refus confirmé reste prioritaire sur la conservation visuelle des données.
La conservation du bandeau ne doit pas conserver le QR, la saisie ou le panneau
d’un autre objet lors d’un changement de page.

Chaque libellé, compteur et action dépend des lectures qui le justifient.
Une section peut montrer les faits confirmés dès leur arrivée. Attendre la
résolution des autres lectures avant de présenter un bilan de l’ensemble ou
de proposer une action qui en dépend. Pendant la résolution d’un lien partagé,
réserver la place des résultats et afficher le nom de la commune après
confirmation. Une lecture partielle ne permet un nombre que si sa portée
est explicite.

Le même langage de chargement couvre les listes, détails, messages, commerces,
coffrets, inscriptions, récupération et documents Live. Une vérification en
cours ne signifie pas « indisponible ». Une actualisation échouée distingue le
dernier état connu du droit actuellement confirmé. Les QR, codes et actions
sensibles attendent cette confirmation. Une commande conserve son formulaire
et son résultat explicite ; elle n’est jamais relancée pour masquer une attente.

## LIVE-UX-09 — Partager la marque Marketplace avec une composition compacte

**Orientation révisée le 22 novembre 2026.** Live reprend les couleurs de
Pro et Animation et conserve la typographie et les finitions Marketplace
retenues le 21 novembre. La composition reste compacte avec un corps et des
actions à 14 px, des titres à 25 / 18 / 15 px et un titre
principal 23 px sur mobile à taille de texte standard. Employer des unités
relatives ; les champs mobiles restent à 16 px et les cibles tactiles à 44 px.

DM Sans porte le texte courant, les contrôles et la navigation ; Oswald porte
la marque et les titres courts de page ou section. Réutiliser les polices
auto-hébergées de la Marketplace. Fond papier `#f6f5f1`, encre `#082840`, surfaces
blanches, texte secondaire `#526575` et séparateurs `#d8e1e7` constituent la base.
Les actions principales sont bleu Localeo `#0b3d63` à texte blanc et passent en
bleu nuit au survol. Les liens utilisent le bleu Localeo. La navigation active
associe le pêche `#f9eee2`, le texte encre et un repère orange foncé `#a85213`.
L'orange vif `#f28a2e` souligne les repères graphiques et le focus sur bandeau
sombre. Le focus sur fond clair utilise l'orange foncé. Le vert distingue les
validations réussies. Cartes à 4 px, panneaux à 6 px et
boutons à 4 px reprennent les tokens Marketplace ; les silhouettes de tickets,
tampons, badges et repères de progression restent propres au carnet.

La [signature publique](../../../../architecture/general/identite-entetes-applications.md#signature-publique-marketplace-live-et-e-mails--21-novembre-2026)
reprend le pictogramme Marketplace sans déformation, le bandeau encre et la
marque blanche avec « Live » en orange clair `#f5ad6e`. TEST reste visible.
Conserver le carnet, ses trois destinations et la prochaine action immédiatement
accessible.

Dans une participation, placer progression confirmée et prochaine action avant
historique et détails secondaires. Dans Mes lots, privilégier le gain, son état
et son retrait plutôt que de grands compteurs. Dans Découvrir, rendre visible
la recherche et garder un partage public nommé. **Arbitrage du 18 novembre :**
retirer l’ajout « Garder pour plus tard » ; les anciennes idées restent accessibles
si elles existent, sans être assimilées à une inscription. Retirer les filtres
internes du carnet, conserver les coffrets et les animations dans la même liste.
L’état de l’animation se place en tête de vignette avec son pictogramme.
Dans Découvrir, le badge « Animation en cours » utilise un fond ocre clair
et le badge « Animation à venir » un fond bleu ardoise clair. La distinction
s’appuie aussi sur les libellés et les pictogrammes. L’état personnel reste
distinct. Les trois rubriques partagent leur ligne orange en tête, selon
l’orientation du 21 novembre.
Les [correctifs canoniques](../../../../specifications/epic-73-animation-et-ou-coffrets/localeo-live-entree-unique.md#correctifs-du-18-novembre-2026--carnet-découverte-et-notification)
précisent les lectures et la composition des cartes selon les maquettes validées.

## LIVE-UX-10 — Des pictogrammes utiles et de l'espace pour agir

**Orientation précisée le 10 novembre 2026.** Une carte s'organise autour de
l'objet, d'un état utile, d'une progression éventuelle et d'une action principale.
L'icône de couverture accompagne l'identité ; elle ne réserve pas une colonne
vide à côté de toute la progression et du bouton. Utiliser la largeur disponible
avant d'augmenter la hauteur. Conserver les marqueurs du carnet et un seul cadre
expressif de tampons ou ticket.

Les pictogrammes utilitaires partagent un dessin et un sens, selon la
[planche commune](../../../../architecture/general/identite-entetes-applications.md#pictogrammes-communs--28-novembre-2026).
Le carnet, la carte de chasse, le coffret, le cadeau et le bon numérique ont
leur propre silhouette. Le QR à présenter se distingue du scan et du PIN.
La coche indique un fait accompli confirmé ; expiration, annulation et refus ont
un repère distinct et leur libellé. Les icônes de navigation et gestes essentiels
restent accompagnées de mots courts. Une illustration ou un état local n'accorde
jamais de droit. Les règles, conditions et incertitudes nécessaires ne se retirent
pas pour raccourcir un écran.

Retirer les répétitions de l'objectif, du compteur et des précautions avant de
compresser la police ou les espaces. Viser 8 px dans un groupe, 12–16 px entre
groupes, 16 px entre cartes et 24 px entre sections, adaptés au premier viewport.
Les cartes visent 16 px de marge intérieure à 390 px, 12 px à 320 px. Les cibles
restent au moins 44 px, le corps/actions 14 px. Le premier geste utile reste
visible dans les cas nominaux ; titre long et texte agrandi gardent leur accès.

Un état vide confirmé dispose d'une invitation illustrée et d'une action ; des
compteurs zéro et phrases équivalentes ne remplacent pas cette orientation.
Lecture incomplète, refus et panne restent distincts. Les comportements et
preuves sont définis par [E73-EVO-LIVE-ICONOGRAPHIE](../../../../specifications/epic-73-animation-et-ou-coffrets/localeo-live-entree-unique.md#évolution-du-10-novembre-2026--iconographie-et-respiration-e73-evo-live-iconographie).

## LIVE-UX-11 — Composer les fiches et parcours à partir du premier geste mobile

**Orientation du 21 novembre 2026.** Les deux fiches publiques d'animation,
Agenda et Live, partagent cette hiérarchie : retour ; état et commune ; titre ;
objectif et dates ; compteurs publics ; conditions essentielles ; action
principale et récupération d'accès ; « Comment jouer ? » ; lots ; lieux
partenaires ; informations complémentaires et règlement. Viser 8 px entre
le retour et le premier contenu, sans ajouter d'espace pour une information
absente. Placer le visuel officiel après l'action principale ; un visuel absent
ou défaillant ne réserve pas un grand emplacement vide.

Présenter les participants, gagnants et lots dans une rangée commune de cellules
équilibrées à taille de texte standard : pictogramme et nombre, puis libellé,
avec séparateurs discrets. Masquer une mesure inconnue, conserver un zéro connu,
ne calculer aucun chiffre métier manquant dans l'interface. Après clôture,
employer « Lots prévus ». Les libellés peuvent occuper deux lignes et la rangée
se réorganise avec texte agrandi. Les cartes de catalogue gardent leur propre
présentation compacte ; la fiche ne répète pas les mêmes statistiques ailleurs.

Le badge d'état associe couleur et texte ; dates, tampons, pictogrammes et étapes
numérotées structurent l'information sans remplacer les consignes. Les conditions
nécessaires à l'inscription précèdent toujours l'action. Supprimer les raccourcis
redondants « Les lots » et « Les conditions » : présenter l'aperçu dans sa section,
avec « Voir tous les lots » si nécessaire, et un volet « Conditions et règlement ».
Le règlement reste également accessible depuis les conditions essentielles.
Les actions s'adaptent à la situation réelle : inscription, reprise, choix d'une
participation ou récupération d'accès ; champs, consentements et erreurs restent
complets et proches de leur contexte.

Dans Découvrir, réunir titre et actualisation sur une ligne, placer la recherche
dans l'en-tête des résultats et regrouper commune, catégories et périodes sans
répétitions. Dans le carnet et les coffrets, rapprocher identité, progression et
prochaine action ; une dotation inconnue prend une ligne sobre. Dans une
participation, progression et action utile précèdent les détails secondaires,
avec un QR accessible et correctement dimensionné même pour un identifiant long.
Dans Mes lots, compacter état et échéance, mutualiser les explications communes
et donner un traitement secondaire à l'historique ; les avertissements propres
à un lot restent visibles. Dans les messages, intégrer l'icône dans l'en-tête
pour rendre sa largeur au corps ; compacter les filtres et distinguer date,
animation et organisateur sans retirer le contenu.

La recette compare les rendus avant/après à 320, 390 et 1 280 px, complétés à
768 px pour les colonnes, puis avec texte à 200 %. Dans le cas nominal à
390 × 844 px, l'action principale reste visible au-dessus de la navigation
basse ; les titres longs et petits écrans gardent un défilement utilisable.
Les mesures absentes, grandes valeurs, dates, visuels défaillants et états
ouverts, futurs, clôturés ou indisponibles font partie des variantes. Préserver
chargement, refus, erreurs, saisies, filtres, navigation et restauration du focus.
La [recette E73](../../../../specifications/epic-73-animation-et-ou-coffrets/verification-livraison.md#optimisation-mobile-live--21-novembre-2026)
distingue la cible de conception des preuves réellement exécutées.

## Application aux évolutions futures

### Première participation et continuité

L'entrée explique en une phrase ce que l'habitant peut vivre. La découverte
présente le parcours, son bénéfice réel et l'effort avant l'engagement. Une
première visite sans carnet propose d'abord de découvrir ; la récupération
s'adresse explicitement à qui a déjà participé. La confirmation nomme l'objet
acquis et ouvre son prochain geste, puis Mon carnet. Une panne propose une
reprise compréhensible sans répéter l'inscription.

Le même orange d'action et les mêmes sections accompagnent ces étapes. Le livret
désigne le passeport, le ticket la tombola, le magasin un commerce ou une visite,
le parcours la chasse, la boussole Découvrir et l'épingle la localisation.
Une participation confirmée utilise une coche cerclée et son libellé ; le
trophée désigne un gain. Les tampons gardent une silhouette lisible à petite taille ; leur
interactivité repose sur des informations effectivement disponibles et utiles.
La mesure de l'adhésion distingue inscription confirmée, ajout d'accès et
progression ; elle conserve consentement, suspension et minimisation existants.
Voir [E73-EVO-LIVE-PARTICIPATION](../../../../specifications/epic-73-animation-et-ou-coffrets/localeo-live-entree-unique.md#évolution-du-10-novembre-2026--participation-e73-evo-live-participation).

Précision du 11 novembre : le carnet privilégie l'action de chaque objet et
évite un bandeau « À vous de jouer » qui la duplique. Le suivi de chaque animation
présente inscription, qualification, tirage et résultat dans un workflow visuel
unique, avec les mêmes repères pour passeport, chasse et tombola. Ce suivi
remplace le bloc textuel de qualification ; les tampons et activités restent
propres à chaque expérience, sans qualification ou résultat inventé.
Les onglets de Découvrir partagent un en-tête et une sélection de
communes stables. Les réglages de l'appareil restent dans Réglages ; la catégorie
Animations y pilote aussi les messages des organisateurs, sans accord individuel.
Dans le passeport, les visites tamponnées portent la progression : une seconde
rangée de tampons synthétiques ne la répète pas. Le lien vers les commerces
reste dans ce bloc principal, avec le QR et les informations de visite.
Les animations du carnet correspondent aux inscriptions personnelles non
archivées par l'organisateur ; les favoris appartiennent à Découvrir et les gains
restent dans Mes lots, y compris après clôture ou archivage. Distinguer état de
participation, progression et cycle
de l'animation. Une vignette donne accès à ses nouvelles non lues, avec reçu
de lecture confirmé. Le badge Mes lots représente les gains non encore vus,
acquittés par « J’ai vu ce lot » ; il ne représente jamais des retraits restant
à effectuer. Préciser la portée locale du repère et les compteurs incomplets.
La récupération « Retrouver mon carnet » reste dans le menu secondaire.
Une date de tirage annoncée est visible sur la vignette de l'animation, avec
repère calendrier et heure de Paris. Elle ne signifie ni qualification ni
résultat ; retrait de l'annonce, résultat et annulation actualisent ce repère.
Voir [E73-EVO-LIVE-SIMPLICITE](../../../../specifications/epic-73-animation-et-ou-coffrets/localeo-live-entree-unique.md#évolution-du-11-novembre-2026--simplicité-e73-evo-live-simplicite).


Lors du cadrage ou de la conception d’une évolution Live, référencer les principes
`LIVE-UX` concernés dans les critères ou la note de conception. Lors de la revue,
vérifier leur traduction dans les écrans touchés. Une dérogation se documente
dans la spécification avec son motif et son effet sur le parcours ; un changement
d’orientation durable actualise aussi la présente référence.

Pour un changement visuel du carnet ou de la navigation, contrôler un carnet
rempli avec participation en cours, coffret partiellement utilisé et lot disponible,
puis les états vide et indisponible. Vérifier l’accès au lot et à la prochaine
action sur mobile. Pour un suivi de jeu, couvrir les moteurs touchés, les états
zéro/partiel/terminé/inconnu, la lisibilité et le mouvement réduit. Réutiliser les
tests et captures ciblés ; adapter leur étendue au changement. Une retouche
documentaire seule se vérifie par ses liens et sa cohérence.

Ces principes concernent la présentation et ses preuves. Les règles de validation,
les permissions, les contrats API et les états produit gardent leurs propriétaires
et leurs spécifications. Leur inscription ici n’exige aucune migration, activation
ops ou modification du générateur de démonstration.

## LIVE-UX-12 — Une iconographie illustrative et distinctive

**Décision du 21 novembre 2026 — E73-EVO-LIVE-ICONOGRAPHIE-PREMIUM.**
L’iconographie est une exigence majeure de qualité de Live. Une simple
substitution de pictogrammes génériques ne suffit pas : les objets doivent
être reconnaissables, soignés et cohérents aux tailles réellement utilisées.

Les commandes, états compacts et repères de navigation utilisent Phosphor
Bold dans la couleur du texte. Les trois destinations de Live affichent leur
icône à 28 px et reprennent leur silhouette à 32 px dans les titres. Les
objets et parcours utilisent des illustrations en aplats à partir de 24 px.
Dans une carte sans couverture, le dessin du jeu apparaît à 44 px près du
titre et de l’action. Les libellés des destinations et des gestes essentiels
rendent le sens explicite. [Planche Localeo Pictogrammes](../../../../architecture/general/identite-entetes-applications.md#pictogrammes-communs--28-novembre-2026)

La tombola utilise le ticket incliné, le passeport le livret, la chasse la
carte pliée et Découvrir la boussole. Le carnet, le bon numérique, le cadeau
et le coffret conservent chacun une silhouette distincte. Le tampon de passage
confirmé prend la forme d’un sceau. L’illustration conserve le sens de l’état
présenté par le parcours, avec le libellé correspondant.

Le passeport présente la progression et les empreintes de 48 px au-dessus du
détail du parcours. Les tampons pleins représentent uniquement une validation
confirmée. Les états à compléter, inconnus et incorrects sont reconnaissables
par leur forme et leur libellé. Le retour de visite confirmée affiche le sceau
« VALIDÉ ». Réserver le mouvement au retour de validation et respecter la
préférence de mouvement réduit. Les flyers personnalisés et les actions
prennent leurs données dans les parcours et droits correspondants.

Le mode à couleurs forcées utilise les symboles monochromes. La
[décision Enseignes peintes du 26 novembre](../../../../specifications/epic-73-animation-et-ou-coffrets/localeo-live-entree-unique.md#e73-evo-live-enseignes-peintes)
documente la déclinaison précédente. Les critères de lecture et de
reconnaissance figurent dans la [décision d’intégration de l’iconographie commune](../../../../specifications/epic-73-animation-et-ou-coffrets/localeo-live-entree-unique.md#e73-evo-iconographie-commune).

La recette compare la planche vectorielle et les écrans réels avant/après,
à 320/390/1280 px, avec texte agrandi, navigation clavier et états dégradés.
La reconnaissance par des habitants nécessite un essai distinct. Voir les
[critères IP-01 à IP-06](../../../../specifications/epic-73-animation-et-ou-coffrets/localeo-live-entree-unique.md#e73-evo-live-iconographie-premium)
et les [preuves locales](../../../../specifications/epic-73-animation-et-ou-coffrets/verification-livraison.md#iconographie-premium-21-novembre-2026).

## LIVE-UX-13 — Découvrir les coffrets sans quitter Live

Découvrir propose Animations, Commerçants et Coffrets. Les coffrets sont filtrés
par commune ; sans commune utilisable, inviter à en choisir une sans charger
un catalogue global. La fiche commerçant propose « Ses coffrets », filtrés par
ce commerce, à côté de ses animations.

« Voir le coffret » ouvre une présentation dans Live, depuis ces listes ou les
lots d'une animation. Le contenu garanti et les exemples de prestations restent
distincts. La sélection de commune commune à Découvrir suffit ; aucun second filtre
n'est affiché sous « Les coffrets ». Le prix public est affiché lorsqu'il est
renseigné, y compris zéro. « Acheter sur Marketplace » ouvre explicitement un
nouvel onglet sur l'origine Marketplace configurée, sans accès personnel ni
référent. Paiement et activation restent dans leurs parcours existants ; le lien
personnel d'un coffret gagné conserve son ajout au carnet et son utilisation.

Un coffret de dotation se consulte dans le contexte de l'animation publique qui
l'annonce, même sans commercialisation. Un refus ne déclenche aucune tentative
de lecture commerciale ou privée. Les lots, instances, QR et données personnelles
gardent leurs contrôles propres. Les retours conservent commune, page, section
des lots, position et focus ; les lectures et enrichissements sont bornés.

Après une lecture contextuelle réussie seulement, une lecture commerciale séparée
peut confirmer prix et disponibilité à l'achat. Elle ne remplace aucun contenu de
dotation et ne se répète pas à chaque page de prestations. Un coffret non vendu
reste consultable comme lot, sans action d'achat trompeuse. Une lecture incertaine
ou une origine Marketplace absente n'accorde aucun raccourci d'achat.
