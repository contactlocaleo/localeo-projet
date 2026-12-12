# Valider et informer les gagnants après le tirage

Évolution E73-EVO-VALIDATION-GAGNANTS du 6 décembre 2026. Elle couvre les lots externes, les bons numériques et les Coffrets gagnés. Elle révise E73-DEC-43 sur le déclenchement de l’annonce et GS-02, GS-03 et GS-05 sur le choix des canaux et le point de départ du délai sans réponse. Les rappels de retrait suivent leur propre [parcours de gestion](gestion-lots-remises.md#rappels--règles-retenues).

## Parcours et règles

**Lancer le tirage** scelle le classement et réserve chaque unité au résultat provisoire. **Informer le gagnant** propose les canaux encore utilisables pour cette inscription. L’organisateur choisit pour cette personne un ou plusieurs canaux, puis confirme. Cette confirmation enregistre l’attribution et la mise en file des messages. Elle ouvre la disponibilité du lot dans Live et démarre la validité du bon ou du Coffret. Un résultat sans canal disponible reste à valider.

**Annuler ce résultat** exige un motif et agit sur le résultat provisoire. **Tirer un remplaçant** conserve la position et l’unité, prend le premier suppléant disponible dans l’ordre aléatoire du tirage ou sélectionne un candidat restant dans la population gelée. Le participant écarté et les participants déjà retenus sortent de la sélection. Le remplaçant passe à valider. À épuisement, le dossier passe sans gagnant et la justification rejoint les contrôles de fin.

Depuis **Suivre l’activité → Lots et remises**, l’indicateur **Lots à valider** permet de retrouver les résultats provisoires de la commune pour les trois natures de lots. **Traiter le résultat** ouvre le détail et les décisions permises par l’habilitation de gestion. **Informer le gagnant** propose les canaux utilisables pour cette inscription. **Annuler ce résultat** conserve le motif et affiche **Ouvrir le tirage au sort** pour rejoindre le tirage de l’animation et y choisir **Tirer un remplaçant**. La liste distingue **À remplacer** de **À valider** et conserve ses filtres au retour.

Les résultats provisoires restent dans la gestion. Les participants qualifiés voient un état d’attente tant qu’un résultat peut changer, et chaque lot validé devient accessible à son bénéficiaire. Un Web Push seul ouvre **Mes lots**. L’accès au bon ou au Coffret s’établit depuis la preuve personnelle de l’installation et la participation liée.

**Voir les coordonnées** ouvre le détail du gagnant courant dès que le tirage est enregistré, y compris avant sa validation. Le détail affiche le prénom, le nom, l’e-mail et le téléphone recueillis à l’inscription lorsque le gestionnaire détient l’habilitation `animation:envoyer_gain` pour la commune active. Une inscription anonymisée ou un résultat écarté n’expose aucune coordonnée. Un champ non renseigné est indiqué comme tel. La consultation inclut les gains historiques courants et ne déclenche aucun envoi.

L’historique distingue e-mail, SMS et Web Push, avec l’heure de la demande et les faits remontés par le transport. Un service Push peut accepter l’envoi à certains appareils et le refuser à d’autres. L’acceptation, la livraison confirmée par le fournisseur, l’ouverture signalée et la remise sont des faits distincts. Un e-mail ou un Push dont l’issue est connue peut être renvoyé explicitement pour le droit courant encore utilisable. Le SMS s’appuie sur ses reprises techniques. Pour un gain du nouveau parcours soumis au remplacement après 14 jours, le délai démarre au premier envoi accepté par son service, tous canaux sélectionnés confondus. Cette date est conservée lors d’un renvoi.

## Contrats et bascule

Le domaine Animation porte les transitions. Les commandes de gestion utilisent la session de la commune active, la permission d’envoi, la version du résultat et une clé d’idempotence. La confirmation, les droits et les intentions sont commités ensemble. Les workers réutilisent les sorties transactionnelles et revérifient le droit et le destinataire avant une émission encore révocable. Les secrets d’accès restent dans les parcours personnels.

- Les lectures et commandes organisateur sont sous `/protected/animation-locale/animations/{animation_id}/attributions-tirage`. Le détail inclut les actions autorisées, une page des envois et `coordonnees_beneficiaire`, dont la valeur peut être nulle. Ce champ appartient uniquement à la réponse privée de lecture du détail. Le reçu permet de relire une commande dont la réponse est incertaine.
- La liste et le détail globaux de [Lots et remises](gestion-lots-remises.md) projettent les états `A_VALIDER` et `A_REMPLACER`. Les étiquettes d’action orientent vers les commandes existantes d’attribution et la fiche Tirage. Un résultat provisoire ne rend possible ni remise, ni utilisation du lot, ni rappel.
- L’ouverture dans Live passe par `POST /public/localeo-live/installations/{installation_id}/recompenses/{gain_id}/acces`, dans le périmètre de l’installation, avec une réponse privée sans cache.
- À la bascule, toute animation dont le tirage initial n’est pas enregistré suit la validation individuelle. Un classement en cours conserve son opération, sa population, ses rangs et ses réservations. Les intentions de préparation de l’ancien circuit restent hors du traitement automatique pour ces résultats. Les résultats déjà enregistrés suivent leur circuit historique et le suivi exploite leurs preuves disponibles.

La [procédure d’exploitation](../../exploitation/operations-metier/animation/gerer-tirages-libres-animation.md#bascule-vers-la-validation-individuelle) décrit l’ordre de livraison et la reprise.

## E73-EVO-DETAIL-ENVOIS-GAGNANTS

Évolution du 6 décembre 2026. Le suivi présentait le canal, la date et l’état des
tentatives. Le détail du lot présente aussi le dernier e-mail et le dernier SMS
enregistrés. **Suivre les envois** donne le même niveau de détail pour chaque
tentative de l’historique, avec les commandes de renvoi déjà disponibles.

Pour chaque e-mail ou SMS, le détail reprend le destinataire de la tentative,
l’objet pour l’e-mail et le texte de la copie conservée. Le texte est rendu sans
mise en forme HTML et les liens d’accès sont masqués côté serveur. Les corps
d’e-mail déjà effacés restent indisponibles. L’adresse ou le numéro utilisés
pour une tentative proviennent de son envoi, y compris si l’inscription a
changé depuis.

Le GET privé du détail de l’attribution accepte `inclure_messages=true`.
`derniers_envois` contient au plus un e-mail et un SMS, indépendamment de la page
d’historique. Chaque tentative peut porter un `message` avec `destinataire`,
`objet` et `contenu`. Cette projection est réservée à `animation:envoyer_gain`
pour le gagnant courant dont les coordonnées restent consultables. Un lecteur
simple ou un dossier anonymisé conserve les métadonnées de suivi. Les listes,
réponses d’action et reçus conservent leur projection de métadonnées.

La lecture du lot sélectionné alimente l’aperçu et la première page du suivi.
Les listes gardent leurs lectures groupées. L’historique lit 25 tentatives,
avec au plus deux aperçus supplémentaires. Le backend réutilise les outboxes et
la conservation existantes. Les données de démonstration utilisent les mêmes
preuves de transport. Les procédures de rapprochement et de renvoi s’appliquent
depuis l’historique enrichi.

## Critères et preuves

| Critère | Résultat observable | Contrôle |
| --- | --- | --- |
| VG-01 | Tirage provisoire sur les trois natures. Le classement en cours bascule sans changer les rangs ni émettre un résultat personnel. | PostgreSQL, migrations et lectures Live, contrats et navigateur Animation |
| VG-02 | Une décision validée produit un seul droit, les canaux sélectionnés et un reçu. Un refus de version, d’habilitation ou de canal laisse un dossier relisible. | Concurrence et rejeu PostgreSQL, scénarios canal seul, isolation des périmètres |
| VG-03 | Une annulation motivée libère la place pour un seul remplaçant issu de la population gelée. Le lot sans candidat rejoint la fin. | Domaine, classement et suppléance PostgreSQL, parcours clavier et lectures de fin |
| VG-04 | Les faits de transport et l’incertitude restent visibles. Le renvoi conserve le gain et l’origine du délai. | Adaptateurs transport, preuves natives PostgreSQL et recette Animation |
| VG-05 | Un lot validé accessible par Push seul s’ouvre dans le carnet de son titulaire. | PostgreSQL et navigateur Live, régressions QR/PIN |
| VG-06 | Les documents, les contrats embarqués et la recette de démonstration décrivent les gestes actuels. | Contrôles de sources, guide Animation rendu et servi, revue du geste de remise Commerçant |
| VG-07 | Le gestionnaire habilité consulte les coordonnées inscrites du gagnant courant dès le résultat provisoire. Une habilitation de simple lecture ou une inscription anonymisée masque les coordonnées. | Lecture et habilitation sur PostgreSQL, contrat de détail, recette Animation sur mobile et bureau |
| VG-08 | Le gestionnaire traite un lot provisoire dans Lots et remises. Après annulation, il retrouve le tirage de l’édition pour tirer le remplaçant. La liste confirme le changement sans perdre ses critères. | Lectures filtrées et droits sur PostgreSQL, contrat et recette Animation |
| VG-09 | Le dernier e-mail et le dernier SMS sont visibles dans le détail du lot. L’historique donne les données encore disponibles pour chaque tentative, avec les droits du gagnant courant, le suivi des états et le renvoi existant. | Projection et droits sur PostgreSQL, contrat de détail, recette Animation et guide rendu |

Les éditions de démonstration à tirer passent par le parcours normal. Les historiques synthétiques conservent leurs preuves, et la table de suivi est incluse dans le registre de conservation.

### Vérification du détail des envois

- **VG-09, backend `f654ec4d` avec l’évolution locale.** Les 878 tests isolés
  couvrent l’architecture, le contrat et les services touchés. Les neuf tests
  PostgreSQL des suites `test_communications_gagnants_postgres.py` et
  `test_validation_gagnants_postgres.py` vérifient l’adresse effectivement
  utilisée, les droits et l’anonymisation, le masquage des liens, le corps purgé
  et le dernier canal absent de la page courante. Les deux contrats OpenAPI
  reprennent la route et les schémas produits par l’export hors ligne.
- **VG-09, Animation `50f2095` avec l’évolution locale.** Les recettes
  `lots-remises.mjs trace-envois` et `draw-awards.mjs` vérifient le détail dès
  l’ouverture du lot, la réutilisation de la lecture dans l’historique, la
  pagination et le renvoi aux formats mobile et ordinateur. Les tests emploient
  une API simulée. Un refus d’accès efface le contenu privé. En cas de reçu de
  renvoi inaccessible, la vérification garde la même clé et l’issue incertaine.
  La recette `animation-guide.mjs --only=remise` confirme les
  envois visibles dans le détail du gain et sert le guide Animation synchronisé.
  Le PDF de 41 pages inclut le geste à la page 34. Les recettes Organisateur,
  Dotation et les scénarios Gains isolés de Productivité passent. La recherche
  mobile AP15 du banc élargi échoue aussi sur la version de référence `50f2095`.

### Vérification du détail d’inscription

- **VG-07.** Sur PostgreSQL jetable, la lecture a été vérifiée avant et après validation, sans habilitation de remise, sans téléphone et après anonymisation avec une identité conservée pour l’envoi. Les réponses de liste et de commande ne transmettent pas les coordonnées du détail. Le contrat documentaire et sa copie Animation reprennent le schéma produit par le backend.
- La recette Chromium a vérifié l’ouverture à la demande, le clavier, les champs manquants et le réessai de lecture. Le [guide Animation](../../produit/formation/animation/guide-quotidien-animation.md#21-bis--consulter-les-coordonnées-du-gagnant) a été rendu et sa copie contrôlée dans le build. Le [guide Commerçant](../../produit/formation/commercant/guide-quotidien-commercant.md#4--remettre-un-lot-à-un-gagnant) décrit la validation du bon présenté en commerce, qui garde son parcours actuel.
- La lecture utilise les coordonnées d’inscription existantes, sans migration ni adaptation du générateur de démonstration.

### Vérification du traitement depuis Lots et remises

- **VG-08.** Les contrôles sur PostgreSQL jetable couvrent les trois natures, le filtrage, la pagination, le périmètre et les droits. Les résultats provisoires restent hors des rappels et des droits de remise. Le stock distingue le résultat en attente de remplacement et le lot resté sans gagnant. Le banc de capacité N/10N n’a pas été rejoué.
- La recette Chromium a vérifié la validation, l’annulation, le passage par l’onglet Tirage et le retour avec les filtres conservés. Le [geste du guide Animation](../../produit/formation/animation/guide-quotidien-animation.md#21-quater--traiter-les-résultats-à-valider-depuis-lots-et-remises) a été rendu et servi dans le build. Le [guide Commerçant](../../produit/formation/commercant/guide-quotidien-commercant.md#4--remettre-un-lot-à-un-gagnant) s’applique à la remise d’un lot déjà validé.
- La lecture repose sur les états déjà stockés du tirage et ne requiert ni migration ni modification du générateur de démonstration.

### Vérifications locales du 6 décembre 2026

- **VG-01 à VG-03.** Les tests PostgreSQL de validation et de régression Tombola/Coffrets ont vérifié la reprise d'un classement libre, la reprise d'une préparation Coffrets, la concurrence entre information et annulation, le remplacement d'une seule position et la validité du bon à partir de la confirmation. Les tests de lecture ont contrôlé les compteurs publics, les bilans, les dossiers ERP, la pagination à 10 000 attributions et les engagements pris au retrait d'un commerce.
  Les tests des tirages globaux ont confirmé le budget de deux requêtes. Le comptage des résultats à valider porte sur les éditions de la page.
- **VG-04 et VG-05.** Les tests de transport ont utilisé des fournisseurs simulés, dont des résultats Web Push différents par appareil et la conservation du premier succès après purge. Les recettes Chromium ont vérifié le choix des canaux et le renvoi dans Animation, ainsi que l'ouverture d'un bon, l'ajout d'un Coffret et la reprise de son accès via Live avec Web Push seul.
- **VG-06.** Les tests ont contrôlé les routes et schémas embarqués dans Animation et le contrat de lecture/validation dans Pro. Le [guide Animation](../../produit/formation/animation/guide-quotidien-animation.md#21--tirer-au-sort-et-remettre-les-lots) a été rendu sur 38 pages et vérifié dans le build. Les gestes de [remise dans Pro](../../produit/formation/commercant/guide-quotidien-commercant.md#4--remettre-un-lot-à-un-gagnant) s'appliquent au bon utilisable présenté après la validation de l'attribution.
- **Démonstration.** Le lanceur `scripts/validation/run_demo_compatibility_tests.py` a validé les 14 scénarios de génération, d'installation et de restauration sur PostgreSQL 18 jetable. Le test unitaire `test_proofs_require_a_participating_merchant_and_an_open_period` a échoué de la même façon sur la révision de départ `0742ebbc`.
