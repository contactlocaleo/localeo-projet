# Localeo Animation — Gestes avancés et recette

Ce guide complète le [guide quotidien](guide-quotidien-animation.md) avec les
gestes avancés et les scénarios de recette, dont ceux des correctifs ANIM-001
à ANIM-014. Pour vérifier le résultat d’un paiement ou d’un tirage, appuyez-vous
sur l’état renvoyé par le serveur.

## Répondre aux habitants depuis une animation ou la boîte globale

Ouvrez **Suivre l'activité → Messages habitants** pour retrouver les demandes
des participants de la commune active. Dans une animation, **Communiquer →
Messages habitants** présente la même boîte, limitée à cette animation.

Choisissez une demande **À traiter**, lisez le motif et les échanges puis
répondez. La confirmation classe le fil **Répondu** ; une nouvelle réponse de
l'habitant le remet **À traiter**. L'ouverture seule ne traite pas la demande.
Un compte lecteur peut consulter le fil sans y répondre.

L'habitant retrouve la réponse et un indicateur non lu dans sa participation
Live, sans email. Les échanges restent possibles après la fin de l'animation,
tant que son accès personnel est valide. Aucun module Communication n'est
nécessaire. En cas de résultat incertain, utilisez **Vérifier l'envoi** avant
toute relance. La [procédure Messages habitants](../../../exploitation/operations-metier/animation/traiter-messages-habitants-animation.md)
détaille les accès, les refus et le diagnostic.

## Gérer les lots de plusieurs animations

Ouvrez **Suivre l’activité → Lots et remises**. La liste couvre les gains de
l’organisation et de la commune actives, y compris ceux des animations archivées.
Elle réunit les lots externes, bons numériques et coffrets gagnés. Les coffrets
achetés hors animation restent dans leur parcours habituel.
L’ancienne rubrique **Coffrets à gagner** est retirée du menu. Son adresse
ouvre désormais **Lots et remises** ; le choix des coffrets à mettre en jeu
reste disponible dans la préparation de chaque animation.

La rubrique **Tirages** conserve l’adresse `/tirages` et traite seulement les
tirages : **Prêts à être effectués**, **À venir** et **Effectués**. Elle couvre
toutes les natures de dotation. Un tirage prêt est autorisé par le serveur ;
un tirage effectué possède une confirmation datée. Les attentes, préparations
et blocages restent dans À venir avec leur état réel : ouvrir une préparation
n’en lance pas une seconde. Depuis la ligne, ouvrez l’onglet Tirage de
l’animation, puis suivez ses confirmations habituelles. Une édition terminée
ou archivée présente un résumé en lecture seule.

L’ancienne vision Coffrets de Tirages et gains est retirée. Pour retrouver un
gagnant, distribuer un coffret, suivre un envoi, une remise ou une consommation,
restez dans **Lots et remises**. Le choix des coffrets à mettre en jeu reste
dans la préparation de l’animation.

Dans **Lots et remises**, utilisez la recherche **Nom ou référence** au-dessus
de la liste. Ouvrez **Filtres** pour choisir les animations actives, archivées
ou toutes, sélectionner une édition ou préciser la nature, l’état, l’échéance,
la possibilité de rappel ou le commerce de remise. Le nombre affiché indique
les critères actifs dans le volet. Vous pouvez le refermer et garder ces critères,
ou choisir **Réinitialiser les filtres** pour les effacer.

Les indicateurs permettent de filtrer la liste par tâche. Ouvrez **Détails** pour
consulter les autres états et la date des chiffres. La clôture administrative d’un
dossier ne signifie pas que son lot a été retiré. Filtrez la liste puis ouvrez
le lot : les actions disponibles dépendent de vos droits et de son état actuel.
Vous pouvez enregistrer une remise externe, une attestation, un retrait
exceptionnel autorisé ou distribuer le coffret directement depuis ce détail.
Les bons et prestations conservent leur validation habituelle chez le commerçant.

Pour rappeler les gagnants, sélectionnez de 1 à 100 gains, choisissez **E-mail**,
**Notification téléphone**, ou les deux, puis préparez l’aperçu. Celui-ci indique
les bénéficiaires, les messages et les exclusions. Plusieurs gains d’une même
personne dans une animation sont regroupés. Confirmez après cette lecture ;
aucune sélection vide ne signifie « tous les gagnants ».

La case de sélection est affichée pour chaque lot. Lorsqu’elle est grisée,
consultez le motif dans le statut du lot : rappels désactivés, délai de 48 heures,
droits insuffisants ou lot non éligible. Les lots autorisés restent sélectionnables.

Les rappels restent possibles après la fin ou l’archivage pour les droits encore
utilisables ou les lots à retirer. Il faut attendre au moins 48 heures entre
deux rappels à la même personne pour la même animation, tous canaux confondus.
Une notification téléphone demande un appareil personnel lié et des alertes
Animations actives. Un canal absent ne déclenche aucun autre canal de secours.

Le suivi distingue l’enregistrement, la préparation, l’acceptation par le service
d’envoi, les exclusions, les échecs et les résultats incertains. Une acceptation
ne prouve pas la lecture du message. Après une réponse réseau perdue, vérifiez
le reçu dans la fenêtre avant de reprendre l’action. L’actualisation relit chaque
bloc ; changer de commune ou d’organisation efface la sélection.

Voir la [réalisation E73 Gestion des lots](../../../specifications/epic-73-animation-et-ou-coffrets/gestion-lots-remises.md).
L’activation sur un environnement suit la recette et les réglages du déploiement.

## Terminer une animation et consulter ses archives

Après **Clôturer**, traitez le tirage et les remises, puis ouvrez
**Résultats → Fin et archivage**. Les compteurs couvrent toute
l’animation, même si les dossiers occupent plusieurs pages.

L’ouverture ordinaire présente **À résoudre** ; **Tous** permet de retrouver les
dossiers déjà traités. Le lot et le bénéficiaire servent de repères. La prochaine
action et le responsable de remise sont indiqués lorsqu’ils sont connus ;
**Acteur à confirmer** signale une attribution inconnue, pas une tâche déduite
pour le bénéficiaire. Une actualisation conserve le filtre choisi.

- Un lot externe est traité après remise déclarée, ou clôture explicite du
  dossier avec un motif (refus, abandon…). Un simple contact ne suffit pas.
- Un bon numérique est traité après utilisation ; clôturer son dossier révoque
  le bon et exige une confirmation explicite. Une expiration seule ne suffit pas.
- Un Coffret mis à disposition peut être attesté remis ; l’envoi de l’email
  ne prouve pas sa réception. Son utilisation ultérieure reste possible.
- Les lots sans gagnant demandent une justification pour le nombre exact
  d’unités indiqué. Aucun gagnant fictif n’est créé.

La clôture d’un dossier arrête aussi la préparation des e-mails de ce gain
qui ne sont pas encore déposés. Les messages déjà déposés restent historiques.
Réglez les opérations encore en cours ou programmées avant de terminer.
**Terminer l’animation** exige une confirmation : la gestion devient en
lecture seule, le bilan est consultable et l’animation reste dans Mon carnet.
Les actions encore autorisées sur les gains restent accessibles dans **Lots et
remises**, notamment le retrait exceptionnel d’un lot externe et les rappels.

**Archiver l’animation** est une seconde action, accessible après la fin.
Elle retire l’animation de Découvrir et Mon carnet ; les gains acquis restent
dans Mes lots. Dans **Animations → Mes archives**, recherchez l’animation et
ouvrez sa fiche ou son bilan en lecture seule. Après une réponse réseau
incertaine, consultez le reçu avant une reprise ; un clic ne prouve pas le succès.

Voir la [spécification et les critères de vérification](../../../specifications/epic-73-animation-et-ou-coffrets/fin-animation-archives.md).

## Commune et session

Choisir la commune dans le sélecteur en haut de l'application, puis attendre le
rechargement. Les factures et demandes de deux communes d'un même partenaire
restent séparées. En cas de confirmation réseau perdue, le contexte du serveur
est relu. Une facture historique sans commune doit être traitée par le support.

Le rechargement vérifie la session serveur avant de présenter les vues privées.
Elle expire même si aucune action n'est effectuée. La déconnexion ferme immédiatement
la session locale ; un message indique si le serveur n'a pas confirmé sa révocation.
Après reconnexion, la page demandée reste accessible si les droits le permettent.

## Compte et équipe — évolution E73

Ce parcours fait partie de la [réalisation locale E73](../../../specifications/epic-73-animation-et-ou-coffrets/suivi-implementation.md) ; son ouverture sur un environnement reste une opération distincte.

Depuis la connexion, **Mot de passe oublié** prépare un lien valable une heure. Le même message apparaît que l’adresse corresponde ou non à un compte. Après utilisation, reconnectez-vous avec le nouveau mot de passe ; les anciennes sessions sont fermées. Depuis **Compte et équipe**, le changement de mot de passe exige également votre mot de passe actuel.

Le responsable invite un collaborateur par email, choisit son profil et ses communes parmi celles vérifiées par Localeo, puis attribue séparément les autorisations complémentaires. Le lien d’invitation dure sept jours. Renvoyer une invitation invalide le précédent lien. Un collaborateur ayant déjà un compte se connecte puis accepte explicitement le rattachement ; il garde son compte et ses autres organisations.

Pour la toute première invitation du responsable, Localeo utilise **ERP → Accès Animation → Demandes d’organisation → Invitations initiales**. Si le lien a expiré, le renvoi prépare un nouveau message et invalide l’ancien lien. Il ne confirme ni la réception de l’email ni l’acceptation du responsable.

Pour changer de responsable, proposez le transfert à un collaborateur actif. Vous restez responsable jusqu’à son acceptation. En cas de perte de tous les accès responsables, contactez Localeo : la récupération exige une vérification d’identité et d’autorité, enregistrée dans l’ERP.

Le choix d’organisation recharge le contexte ; vérifiez ensuite la commune avant de travailler. Un compte sans commune accessible peut accepter une invitation et gérer son mot de passe, mais n’ouvre aucun écran métier. Une erreur réseau sur une commande laisse son résultat incertain : actualisez les informations avant de confirmer une reprise. Le simple clic ne prouve pas l’enregistrement.

## Acheter un module en cours d'abonnement

Dans **Abonnement et modules**, le catalogue indique le tarif de référence pour
**12 mois**. Choisissez les modules puis **Obtenir un devis** : le prix à payer
est calculé au prorata de la période restante, avec la même échéance que votre
abonnement. La date affichée comme « fin exclusive » est le premier jour sans
couverture. Acheter un module ne prolonge pas l'abonnement.

Le devis présente la référence annuelle, le montant HT pour votre période et
les totaux HT, TVA et TTC. Par exemple, à six mois restants, un module à
49 € HT/an coûte 24,50 € HT ; la chasse à 190 € HT/an coûte 95 € HT et apporte
3 chasses. Le module Communication conserve ses 5 campagnes par mois, y compris
le premier mois incomplet ; l'import n'a pas de quota commercial.

Vérifiez les dates et montants avant de confirmer. Le paiement reprend le
montant du devis accepté ; le module devient utilisable après confirmation de
son activation. Si le devis a expiré, demandez-en un nouveau. Au renouvellement,
les modules retenus couvrent la nouvelle période de 12 mois au tarif confirmé.

## Préparer et publier une animation

Lorsqu’une réponse commerçante bloque la publication, le contrôle présente les
demandes concernées par pages, avec les noms, échéances et actions disponibles
selon vos droits. **Relancer** enregistre une demande de relance ; la réponse
reste attendue. Si la relance n’est pas encore possible, son motif et la prochaine
possibilité connue sont indiqués. **Annuler** reste une décision distincte,
avec confirmation : la demande ne pourra plus recevoir de réponse. Le lien vers
les invitations ouvre le suivi complet. Après une action, relisez les conditions :
une relance ne permet pas à elle seule de publier.

Après une erreur réseau de création, réessayer avec le formulaire inchangé :
la même clé retrouve le même brouillon. Une modification constitue une nouvelle
intention. Le double clic est bloqué et le serveur garantit l'idempotence.

Le seuil correspond au nombre de commerçants distincts à visiter. Quatre
validations sur dix commerçants suffisent pour un seuil de quatre. Une seule
validation effective par commerçant est possible. Le serveur refuse la publication
si les commerçants ayant accepté ne permettent pas d'atteindre ce seuil.
Les règles historiques canoniques ne sont pas changées rétroactivement.

Les jours sont exprimés en Europe/Paris. Le dernier jour choisi est inclus :
une animation se termine au minuit suivant. Un changement d'heure ne rajoute ni
ne supprime une journée du calendrier. Les échéances de réponse commerçant restent
valables pendant toute la journée choisie à Paris.

## Dotation libre et remise externe — évolution E73, lot 04

Ce parcours est réalisé et vérifié localement ; son ouverture sur un environnement
reste distincte. À la création, choisir explicitement **Coffrets** ou **Lots libres**,
puis **Gestion externe** pour les lots remis hors Localeo. Aucun choix n’est précoché.
Les bons numériques seront complétés au lot 05.

Dans la dotation, renseigner pour chaque lot son libellé, sa quantité, le responsable
de la remise et les consignes du gagnant. Mettre les lots dans l’ordre d’attribution
souhaité. Les consignes et le responsable sont réservés au suivi autorisé et au
gagnant ; la fiche publique présente les libellés et quantités. Les listes sont
paginées : passer à la page suivante pour voir les autres lots.

Le choix reste modifiable en brouillon tant qu’aucun engagement ne le bloque.
La publication fige le mode et l’ordre ; elle ne demande pas de paiement Coffrets
pour une dotation libre. Un paiement Coffrets ancien reçu après un changement de
mode reste à rapprocher par Localeo, sans transformer la dotation libre.

Après clôture, ouvrir l’animation puis son suivi des lots. Le tirage prépare les
gagnants et les suppléants en arrière-plan. **En préparation** ne confirme aucune
attribution : attendre le résultat enregistré et l’actualiser si la réponse a été
perdue. Un même participant reçoit au maximum un lot. En cas de candidats
insuffisants, le surplus reste non attribué.

Pour chaque gain, distinguer trois informations : l’attribution, l’état réel de
l’email et le suivi de remise. Le gagnant reçoit les consignes et un lien de
consultation ; aucun QR de consommation ni compte commerçant n’est imposé pour
une remise externe. **Email envoyé** ne signifie jamais **Lot remis**. Un échec
de préparation du mail se reprend depuis le même gain.

Consigner le contact, la réponse, le refus, l’incident ou la remise déclarée.
Une correction référence l’événement erroné et conserve son historique. Pour un
gagnant injoignable, le remplacement est possible après quatorze jours depuis le
premier email envoyé avec succès ; un refus explicite permet de le faire plus tôt.
Confirmer le remplacement pour utiliser le premier suppléant encore éligible.
Si la réserve est épuisée, le retirage est une action distincte et explicite.
Un lot dont la remise reste déclarée ne peut pas être réattribué.

Depuis le correctif du 15 novembre 2026, la rubrique générale **Tirages**
réunit toutes les natures de dotation, dont les lots libres, avec les trois
groupes décrits plus haut. Le traitement du tirage reste dans la fiche de
l’animation ; les gains et leur suivi restent dans **Lots et remises**.

## Préparer le terrain d’une chasse

La rubrique **Terrain** distingue les préparatifs de votre équipe et ceux des commerces :

1. **Supports des lieux publics** : préparer et télécharger les QR à installer
   dans les lieux publics du parcours. Ce bloc disparaît s’il n’y en a aucun.
2. **Préparation des participants** : consulter les commerces qui se sont déclarés
   prêts, si ce suivi a été activé. Ouvrir le détail seulement si nécessaire.

Chaque commerçant reçoit les supports de son étape dans son kit et les installe
lui-même. Vous n’avez aucun QR commerce à créer ni à confirmer à sa place.
Une erreur de chargement demande une actualisation ; elle ne signifie pas que
le parcours ne contient aucun lieu public.

Il n’y a plus de checklist obligatoire, de fiche de visite ni de confirmation
à saisir pour chaque mission. Le guide pratique reste disponible à la demande.
Accepter de participer, déclarer son commerce prêt et publier l’animation restent
des actions distinctes. La jauge indique les préparatifs réellement nécessaires.

## Payer, suivre et clôturer

Après un retour Stripe ou un timeout, consulter la commande existante. Attendre
la confirmation serveur et les lots réservés. Un financement intégral par crédit
ne passe pas par Stripe; la capture est contrôlée côté backend. L'état
A_RECONCILIER nécessite le support, sans forcer de statut ni créer un nouvel achat.

Le live se recharge toutes les 15 secondes lorsque l'onglet est visible. Une
interruption d'actualisation est signalée avec les dernières données reçues.
La clôture fige les participants éligibles; un scan, une annulation ou une édition
en attente ne peut pas ensuite rouvrir l'animation ou altérer la population figée.

Pour une opération asynchrone, PENDING/RUNNING signifie qu'elle est encore en
cours. Seul SUCCEEDED permet d'annoncer le succès. Si l'attente dépasse la durée
de suivi, consulter l'état avant de relancer.

## Documents et exports

Une erreur de chargement des documents est distincte de l'absence de documents.
Les exports validations et bilans téléchargent les données réelles parcourues
sur toutes les pages de l'API. Le préfixe `Texte: ` neutralise les cellules
susceptibles d'être interprétées comme formules, y compris un téléphone avec +.
Les données sources restent intactes. Les journaux techniques n'incluent pas
les coordonnées, les corps d'erreur, les tokens ou les QR.

## Lire l'activité dans votre commune

Dans le suivi d’une animation, choisissez le chiffre selon votre question :
inscriptions enregistrées, parcours terminés, qualification pour le tirage ou
validations effectives. Plusieurs validations peuvent concerner une même
participation ; aucun de ces chiffres ne donne automatiquement un nombre de
personnes physiques. Une inscription au passeport n’est pas un parcours terminé.
Dans une tombola commerçante, la première validation effective qualifie ; les
suivantes n’ajoutent pas de chance. Dans le Juste Prix, l’inscription ne prouve
ni réponse ni qualification ; les passages dépendent de la configuration.
Consultez la définition et la fraîcheur affichées. Une statistique différée n’est
pas instantanée et une valeur indisponible n’est pas un zéro.

Dans **Bilans**, ou dans le Bilan d'une animation, le bloc **Votre activité
dans la commune** présente les douze derniers mois et les douze précédents :
animations publiées, participations, commerces visités et passages validés.
Il porte sur votre organisation uniquement, indépendamment des filtres de la
liste et de l'édition ouverte. Les autres organisations ne sont pas comptées.

Les flèches et pourcentages indiquent une évolution, sans score ni classement.
Une référence à zéro n'affiche pas de pourcentage. Des publications historiques
sans date fiable rendent leur comparaison indisponible ; les volumes datés
restent visibles. Ouvrez **Comprendre ce profil d'activité** pour les périodes
exactes et les définitions. **Actualiser l'activité** relit les données.

Les participations ne représentent pas des habitants uniques. Un commerce
visité a reçu un passage validé ; une tombola publique peut ne pas prévoir de
visite. Archives et éditions publiées puis annulées restent dans l'historique,
et les corrections de passages peuvent réviser les chiffres précédents.

## Scénarios de recette avant activation

### Lots libres numériques

Dans **Lots numériques**, créer un modèle avec son commerce de remise et ses
consignes, puis générer les exemplaires. Attendre la fin de cette génération
avant de les affecter à une animation. Choisir explicitement la dotation
**Lots libres**, puis **Bons numériques**, et ordonner les exemplaires affectés
avant publication. Les lots sont remis en une seule fois ; leur validité est
de 90 jours par défaut, configurable de 1 à 365 jours avant publication.

Après clôture, le tirage prépare ses résultats puis les confirme. L’état de
l’email est distinct de l’attribution. Le gagnant reçoit un bon personnel qui
indique où et jusqu’à quand retirer le lot. Le commerce le valide par QR dans
Localeo Pro ou par son PIN sur le téléphone du gagnant. Un salarié autorisé
utilise le même parcours de scan et l’historique du commerce.

Depuis le gain, les actions disponibles permettent de renvoyer le bon, remplacer
son QR perdu, prolonger sa validité dans la limite prévue ou le révoquer.
La correction d’une remise erronée exige un motif et conserve la trace initiale.
Après une réponse incertaine, consulter le résultat avant de recommencer.
Les exemplaires restés non attribués peuvent être libérés explicitement après
les attributions ; un bon déjà attribué ne retourne pas automatiquement au stock.
Voir la [procédure opératoire](../../../exploitation/operations-metier/animation/gerer-bons-numeriques-animation.md).

### Parcours communs

| Scénario | Résultat attendu |
| --- | --- |
| Deux communes du même partenaire | Refus des accès croisés, fichiers compris |
| Profil lecture puis gestion | Mutations refusées/autorisées par le serveur selon les droits |
| Réponse de création perdue, puis rejeu | Un seul brouillon |
| Crédit intégral puis rejeu | Une seule capture, aucun checkout Stripe |
| Deux scans simultanés | Deux validations distinctes, progression exacte |
| Scan ou édition pendant clôture | Population figée cohérente, aucune réouverture |
| 101 participants ou validations | Tous les éléments accessibles |
| Onglet masqué puis réouvert | Pause puis reprise du live |
| Fin au changement d'heure | Journées locales correctes, fin exclusive |
| Réseau coupé pendant logout | Session locale fermée, absence de fausse confirmation serveur |
| Job en attente ou en échec | Aucun succès prématuré |

Consigner l'environnement, les versions, le compte de recette, les résultats et
les références de corrélation sans enregistrer de credentials. Les preuves locales
sont dans le [suivi de remédiation](../../../comptes-rendus/audits/animation/remediation-2026-09-06.md).

## Tombola publique : préparer, publier et suivre

Le [guide E74](../../../specifications/epic-74-tombola-publique/guide-utilisation.md) décrit le parcours sans commerçant, la vérification d’e-mail, les listes paginées et la remise des lots. Son ouverture dépend de l’activation du modèle sur l’environnement.
