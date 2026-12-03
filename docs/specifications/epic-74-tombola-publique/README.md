# E74 — Tombola publique sans commerçant

Spécification V1 du **3 novembre 2026**, fondée sur les choix explicites du porteur produit et l'examen des producteurs et consommateurs. L'état produit est **Terminée** depuis la [clôture forcée du 30 novembre 2026](verification.md#clôture-forcée-du-30-novembre-2026). Le bilan suit les preuves locales, la recette cible et la mise en service du modèle.

- [Backlog canonique : 8 US et 16 critères](../../roadmap/terminees/epic-74-tombola-publique-backlog.md).
- [Architecture, contrats et livraison](architecture-contrats.md).
- [Matrice des preuves et recette](verification.md).

## Évolution E74-EVOL-SUIVI-REPONSES — 3 décembre 2026

Dans **Participation → Participants**, le gestionnaire peut déjà consulter les inscriptions d’une tombola publique avec question. Le total de la population éligible apparaît dans le tirage après clôture. Le détail individuel présente les coordonnées et le suivi de l’inscription.

| Critère | Comportement attendu |
| --- | --- |
| E74-Q-10 | **Éligibles au tirage** affiche le total de l’édition, y compris zéro, indépendamment de la page ou de la recherche. Avant la clôture, il est provisoire et suit les inscriptions prouvées et la réponse attendue en vigueur. Après la clôture, il affiche le nombre figé pour le tirage, gagnants inclus. **Actualiser** relit le total en gardant la recherche, le filtre et la page. |
| E74-Q-11 | **Voir le participant** ouvre le détail et affiche la réponse enregistrée lors de la première inscription valide, avec l’unité publiée lorsque la question est numérique. Une participation sans réponse disponible l’indique. Les lectures restent réservées au périmètre autorisé. La tombola simple conserve son suivi habituel et les habitants consultent toujours leur verdict à la clôture. |

Voir les [contrats et impacts](architecture-contrats.md#suivre-les-réponses-et-les-éligibles--3-décembre-2026).

## Évolution E74-EVOL-CORRIGER-REPONSE — 3 décembre 2026

Dans Localeo Animation, le gestionnaire ouvre **Dossier → Informations → Configuration publiée → Information** et choisit **Modifier la réponse attendue**. Cette action est disponible pour une tombola publique avec question après publication, jusqu’à l’heure de fin effective du jeu ou à la clôture si elle intervient avant. La fermeture des inscriptions seule laisse la correction possible.

| Critère | Comportement attendu |
| --- | --- |
| E74-Q-07 | Le gestionnaire habilité peut enregistrer une nouvelle réponse du type publié, avec un motif. Le récapitulatif privé affiche la nouvelle réponse et la plage recalculée selon la marge publiée. Le libellé, le type, l’unité, la marge et le choix d’affichage restent ceux de la publication. |
| E74-Q-08 | La même réponse attendue, celle en vigueur à la clôture, sert à évaluer toutes les inscriptions. Le serveur conserve la première réponse de chaque inscrit. Le gel du tirage et la correction éventuelle dans le carnet utilisent cette réponse attendue. La confidentialité avant clôture reste celle de E74-Q-05. |
| E74-Q-09 | Le serveur refuse la correction sans question publiée, sans droit de modification sur cette édition, à la fin de la période ou dès le gel. Il journalise le changement, contrôle la révision relue et conserve le résultat d’un rejeu de la même commande. |

Cette évolution remplace le gel de la réponse attendue prévu le 1er décembre. Elle concerne la question qui décide de la qualification de la Tombola publique. La progression d’une Chasse, les réponses par étape du Juste Prix et des Vitrines et les codes d’accès suivent leurs propres règles. Voir [le contrat et les impacts](architecture-contrats.md#corriger-la-réponse-publiée--3-décembre-2026).

## Évolution E74-EVOL-QUESTION-QUALIFICATION — 1er décembre 2026

L’organisateur peut demander une bonne réponse pour accéder au tirage d’une
**Tombola publique**, par exemple pour estimer la valeur d’un panier exposé
sur un stand. Le réglage est facultatif. La publication fixe la question,
la marge et le choix d’affichage dans Localeo Live. La réponse attendue suit
les conditions de modification décrites dans l’évolution du 3 décembre.

| Critère | Comportement attendu |
| --- | --- |
| E74-Q-01 | Dans **Informations**, configurer la question, le type **Nombre** ou **Texte court** et la réponse attendue. Pour un nombre, l’unité et la marge sont facultatives. Le récapitulatif privé permet de vérifier la règle. Une tombola simple qualifie à l’inscription. |
| E74-Q-02 | Une marge numérique vide vaut zéro. Une valeur attendue de 75 € avec une marge de 5 € accepte 70 € et 80 € ainsi que les valeurs intermédiaires. Le calcul utilise des nombres à deux décimales au maximum. Pour un texte court, la comparaison ignore la casse, les accents et les espaces superflus. |
| E74-Q-03 | Depuis le QR ou le bouton **S’inscrire** autorisé, Live demande le nom, le prénom, l’e-mail, l’acceptation du règlement et la réponse si configurée. Le code du jour est requis en mode **Sur place**. Le téléphone est facultatif pour la Tombola publique. Un astérisque et sa légende repèrent les champs obligatoires. |
| E74-Q-04 | Par tombola et adresse normalisée, la première inscription valide conserve son identité et sa réponse, y compris si deux commandes arrivent ensemble. Une nouvelle tentative sur la même tombola montre **Déjà inscrit** dans Live et permet de demander le lien personnel. L’adresse peut servir sur une autre animation. Le rejeu du même reçu restitue l’issue initiale. |
| E74-Q-05 | Pour une tombola à question, le formulaire, l’e-mail et le carnet confirment l’inscription et annoncent le verdict à la clôture. Verdict et correction sont privés jusqu’à la clôture effective. Le lien personnel reste accessible aux inscrits après clôture, quel que soit le verdict. |
| E74-Q-06 | La clôture fige les répondants dont la réponse est acceptée. Chacun a une chance au tirage selon la dotation existante. Dans **Mon carnet**, le ticket indique la qualification dès la clôture effective et, si l’organisateur a choisi de l’afficher, la correction. Le résultat du tirage suit sa confirmation. |

Cette décision actualise les critères E74-CA-07, 08, 09, 10, 12 et 15 pour ce
périmètre. Elle introduit une exception E74 à l’obligation du téléphone
définie le 11 novembre. Le [guide d’utilisation](guide-utilisation.md) décrit
les gestes, et la [recette de l’évolution](verification.md#question-de-qualification-et-inscription--1er-décembre-2026)
relie les critères aux preuves.

## Harmonisation des inscriptions — 11 novembre 2026

La décision du 11 novembre avait harmonisé les animations sur la tombola commerçante :
**nom, prénom, e-mail et téléphone obligatoires**, dans cet ordre et avec les mêmes
libellés, claviers et règles de saisie. Elle remplace la collecte « e-mail seul »
de l’évolution du 3 novembre et l’exception sans téléphone de CN-ARB-02.
L’inscription publique reste immédiate, gratuite et limitée à une chance par
adresse normalisée ; aucune vérification intermédiaire ni identité civile vérifiée
n’est introduite. La politique `EMAIL_DECLARE` conserve ce sens. Pour la
Tombola publique, appliquer les coordonnées décrites dans l’évolution du 1er décembre.

Les nouvelles coordonnées sont enregistrées à la création ou lors de la première
confirmation explicite d’une ancienne attente non confirmée. Une nouvelle saisie
publique pour une adresse déjà inscrite ne remplace pas l’identité existante.
Les anciennes participations restent lisibles et récupérables sans inventer les
coordonnées absentes. La collecte ne vaut ni accord marketing ni activation Push.
Les règles propres à la chasse (majorité/équipe), au règlement et à la qualification
restent conservées. Aucune migration de données n’est nécessaire.

## Évolution E74-EVOL-INSCRIPTION-DIRECTE — 3 novembre 2026

La demande produit supprime l’e-mail intermédiaire : depuis le QR ou **S’inscrire** dans Live, l’habitant saisit uniquement son adresse, accepte le règlement et valide. La commande enregistre immédiatement une participation qualifiée et prépare un seul e-mail de confirmation. Ce mail explique le tirage, donne l’accès personnel au carnet et invite à installer Live ; le consulter n’est plus nécessaire pour obtenir une chance.

Cette décision remplace les anciens arbitrages ARB-01/03 qui imposaient prénom et adresse vérifiée. Une adresse déclarée n’est pas marquée vérifiée. Les participations déjà qualifiées, anciens liens et historiques sont conservés ; les anciennes demandes abandonnées ne sont pas qualifiées automatiquement. Les critères CA07/08/09/12/15/16 gardent leurs identifiants. L’état de l’epic reste **En cours**.

## Décisions et périmètre

La tombola publique est une nouvelle mécanique `TOMBOLA_PUBLIQUE`, version initiale `1.0`. Elle rejoint la catégorie standard et utilise le quota standard existant, également pour les souscriptions déjà actives. Elle n'accorde ni quota supplémentaire ni module payant gratuit. La tombola commerçante E53 conserve sa qualification par achat validé.

| Arbitrage du backlog | Règle applicable |
| --- | --- |
| E74-ARB-01 | Nom, prénom, e-mail, acceptation explicite du règlement et validation immédiate. Téléphone facultatif. Réponse obligatoire pour une tombola à question. Un e-mail de confirmation après inscription. |
| E74-ARB-02 | Par défaut, QR et lien Live partageables, sans preuve de présence au stand. En mode « sur place », le QR du flyer ouvre seul le formulaire et un code renouvelé chaque jour, affiché sur le lieu, est requis. Le QR et le code peuvent être retransmis : ce contrôle ne prouve pas physiquement la présence et n'utilise pas la géolocalisation. |
| E74-ARB-03 | Une inscription par e-mail normalisé et par tombola. La politique `EMAIL_DECLARE` indique une identité déclarée. La question et son réglage déterminent l’accès au tirage après clôture. |
| E74-ARB-04 | Trois modes existants : Coffrets, bons numériques Localeo et lots libres gérés en externe. Les lots externes fonctionnent sans commerce. |
| E74-ARB-05 | Quota standard et conditions acquises conservés, y compris pour les souscriptions déjà actives. Consommation idempotente à la publication. |
| E74-ARB-06 | Suivi facultatif de la commune dans Live, sans nouveau canal d'envoi ni campagne inter-animations. |

« Une adresse » n'est pas une preuve d'unicité d'une personne physique : deux personnes partageant une boîte disposent d'une chance commune ; plusieurs adresses ne sont pas fusionnées. La normalisation conserve la règle existante `strip().lower()` ; aucune suppression des points ou suffixes `+` propres à un fournisseur.

Sont exclus : achat ou billet payant, preuve Pro/PIN pour qualifier, chances multiples, attestation forte de présence physique, fonctionnement hors connexion, nouveau compte habitant, nouveau référentiel de joueurs, second moteur de tirage, prospection CRM ou campagne future déduite de l'inscription. Les lots n'introduisent aucun mélange de modes au-delà des configurations déjà autorisées par E73.

## Parcours organisateur

1. **Choisir** « Tombola publique » dans le catalogue Animation. Afficher « Incluse dans votre forfait » et le quota réellement disponible. Les droits d'organisation, de commune et de publication restent requis.
2. **Préparer** en étapes : Commune → Présentation et dates → Lots → Règlement et support → Vérifier et publier. Le modèle est choisi auparavant. Choisir `LIVE_ET_QR` ou `QR_SUR_PLACE` et, si utile, configurer la question dans **Informations**. Après publication, la réponse attendue reste modifiable dans les conditions de E74-Q-07 à E74-Q-09. Pour une tombola publique, l’organisateur pilote l’inscription et le tirage.
3. **Vérifier** dans l'assistant : montrer d'abord le prochain blocage réel et son action. Distinguer acquis, manquant et non applicable à partir du serveur. Les actions secondaires restent accessibles sans encombrer le guide. Dates, règlement, droits et disponibilité de la dotation restent contrôlés ; l'absence de commerce n'est pas une alerte.
4. **Publier** avec les contrôles et la consommation de quota E73. Une organisation sans commerce peut publier une dotation externe. Coffrets conserve ses prérequis de dotation/paiement ; un bon numérique conserve ses prérequis de remise par un commerce. Ce commerce de remise ne devient pas une condition de qualification.
5. **Diffuser** le QR public et le lien équivalent en mode standard. En mode sur place, le flyer porte un lien QR spécifique et le portail organisateur affiche le code du jour à placer à côté du QR ; le code change à minuit, heure de Paris. Le flyer présente commune, dates, lots et conditions d’inscription. Avec une question, le formulaire annonce la condition d’accès au tirage.
6. **Suivre** les demandes en attente, les inscrits, la population du tirage, les gagnants et les remises. Listes paginées côté serveur et catégories explicites. Le compteur public dénombre les inscriptions enregistrées.
7. **Clôturer, tirer et remettre** avec les workflows E73. Les nouvelles inscriptions et les confirmations des anciens liens sont fermées à la fin des inscriptions ; la population du tirage est figée à la clôture. La confirmation des résultats et les actions irréversibles restent explicites.

Les opérations ERP, API et batch passent par les mêmes politiques métier. L’ERP ne doit pas rendre un habitant éligible en contournant la preuve d’inscription et le règlement. Une inscription directe ne prouve pas la possession de la boîte e-mail.

## Parcours habitant dans Live

| Étape | Présentation et action principale | Résultat et issue alternative |
| --- | --- | --- |
| Découvrir | Fiche publique mobile avec commune, dates, lots et conditions. Bouton « S’inscrire » en mode standard ; en mode sur place, fiche visible dans l'Agenda sans bouton d'inscription. | Le QR du flyer ouvre le formulaire. L’inscription est créée à la validation. Le catalogue public présente les accès correspondant au mode publié. |
| S’inscrire | Nom, prénom, e-mail et règlement obligatoires. Téléphone facultatif. Réponse obligatoire si la question est activée et code du jour obligatoire en mode sur place. | Le serveur valide les conditions publiées. Live confirme l’inscription ou signale **Déjà inscrit**. Avec une question, la qualification devient consultable à la clôture. |
| Retrouver | Toucher **Ajouter à mon carnet Live** dans l’e-mail | Le lien ajoute le ticket au carnet et ouvre son suivi. Live réutilise « Mes participations », « Mes lots » et les tirages à venir. L’accès personnel vient du lien reçu par e-mail. La chance au tirage est celle de l’inscription enregistrée. [Parcours depuis l’e-mail](../epic-73-animation-et-ou-coffrets/localeo-live-entree-unique.md#e73-evo-live-ajout-depuis-email). |
| Installer Live | Proposition facultative dans le mail et les parcours Live existants | Installer facilite le retour au carnet ; aucune obligation pour participer ni synchronisation automatique entre appareils promise. |
| Suivre la commune | Action secondaire « Suivre cette commune » avec portée « dans ce navigateur » | Facultatif ; aucun changement de chance, abonnement marketing ou autorisation de notifications implicite. |

Une nouvelle saisie de la même adresse sur la même tombola conserve l’identité et
la première réponse. Avec un lecteur compatible, choisir **Retrouver ma participation**
pour demander un lien par e-mail. Le rejeu avec la même clé et le même corps
restitue le premier reçu. **Modifier l’adresse e-mail** ramène au formulaire
pour corriger une erreur de saisie.

L’e-mail confirme l’inscription et présente **Ajouter à mon carnet Live** avant les détails du tirage et l’installation facultative. L’ouverture du lien personnel enregistre et affiche le ticket. La confirmation annonce le tirage et les résultats sans promesse de gain. Une inscription ne constitue ni un compte ni un consentement marketing. Le prénom absent reste absent, y compris dans les messages, listes et résultats.

Les anciens liens de vérification restent utilisables dans leur durée de validité et nécessitent leur confirmation explicite. Une ancienne demande en attente peut être qualifiée par une nouvelle inscription explicite pendant l’ouverture ; cette transition invalide son challenge et empêche l’envoi d’un mail intermédiaire encore en attente. Aucune migration ne qualifie les attentes abandonnées.

Après fermeture, **Retrouver ma participation** reste disponible pour les
inscriptions enregistrées, qualifiées ou non, jusqu’à 90 jours après la fin.
La récupération conserve une réponse neutre.

### États et refus lisibles

- **Ancienne demande à confirmer** : attente créée avant la simplification, zéro chance tant qu’aucune commande valide ne l’a qualifiée. Cet état n’apparaît plus après une nouvelle inscription directe réussie.
- **Inscription enregistrée** : preuve d’inscription dans la période autorisée. Une tombola à question indique **Qualification à venir** jusqu’à la clôture.
- **Déjà inscrit** : participation existante pour cette tombola et cette adresse, avec accès à la récupération par e-mail.
- **Ancien lien expiré ou remplacé** : proposer une inscription directe si elle reste ouverte ; aucun token personnel livré par une adresse seule.
- **Fermée ou annulée** : aucune nouvelle qualification, même avec un lien émis avant fermeture. Une confirmation déjà réussie reste une réussite au rejeu de son reçu valide, sans nouvelle mutation.
- **Résultat incertain** : ne pas annoncer un succès ; reprendre la commande ou récupérer l'accès par e-mail.
- **Connexion indisponible** : expliquer que l’inscription nécessite le réseau. Ne pas mettre la commande en file hors ligne.

Les interfaces privilégient une action principale, des libellés courts, pictogrammes avec nom accessible, cibles tactiles d'au moins 44 px, focus visible, erreurs près du champ et annonces accessibles des transitions. Le parcours doit rester utilisable à 320 px, au clavier et avec réduction des animations. L'état n'est jamais communiqué uniquement par une couleur ou une animation de célébration.

## Tirage et lots : différences à conserver

| Mode E73 | Zéro ou peu de candidats | Remise |
| --- | --- | --- |
| Lots libres externes | Nombre de gagnants = minimum entre exemplaires et candidats ; zéro reste un résultat explicite sans gain. Confirmation et version de population existantes. | Déclaration de remise par l'organisateur, aucun commerce requis. |
| Bons numériques | Même protocole de tirage libre ; disponibilité et affectation des bons contrôlées par E73. | Consommation selon les accès, QR/PIN et règles de remise existants ; indépendante de la qualification initiale. |
| Coffrets | Le moteur existant refuse un tirage avec moins de candidats que de lots. Afficher ce blocage, sans supprimer silencieusement des lots ou créer des gagnants. | Parcours Coffrets existant ; aucune émission ou distribution sur un tirage refusé. |

La qualification ne promet pas un lot. Les états d'envoi, de livraison éventuelle, de retrait et de consommation sont distincts. Les reprises du tirage et des notifications ne recréent pas de gains. Les politiques de suppléants et de remplacement restent celles du mode choisi.

Pour Coffrets, tous les exemplaires publiés participent au tirage et la dotation est figée : aucune sélection réduite ni correction après publication n'est disponible dans le parcours actuel. Prévenir l'organisateur lors du choix de ce mode et expliquer le refus si le seuil n'est pas atteint. E74 ne modifie pas implicitement cette règle ; permettre un tirage Coffrets partiel demanderait une évolution distincte.

## Suivi de la commune et notifications

Réutiliser « Mes communes » et la préférence locale existante (maximum dix communes). L'ouverture du QR n'ajoute pas la commune automatiquement. Si la limite est atteinte, proposer « Gérer mes communes » ; une indisponibilité du stockage n'empêche pas de participer et n'est pas annoncée comme un suivi sauvegardé.

Le retrait dans « Mes communes » enlève le suivi de cet appareil et synchronise les préférences d'installation lorsqu'elles existent. Il conserve la participation et les lots. Il ne désabonne pas silencieusement des messages propres à une animation : ce choix dispose déjà de sa gestion distincte. Aucune synchronisation entre appareils ni association à un compte inexistant n'est promise.

L’e-mail de confirmation d’inscription, les anciennes vérifications, la récupération d’accès et les notifications transactionnelles du jeu restent dans leurs finalités. Le suivi commune n'active ni push, ni préférence organisateur, ni module Communication. Les communications facultatives existantes restent limitées à leur animation, à leurs droits et à leur fenêtre d'envoi.

L’annonce d’une nouvelle tombola est déclenchée à sa **publication**, pas à la
création du brouillon. Elle utilise le circuit commun des annonces d’animation :
commune enregistrée dans les préférences de l’installation et catégorie Animations
active. Dans les réglages Live, **Appliquer mes communes aux messages** permet
d’enregistrer explicitement ce choix même sans Push ; les catégories refusées
restent refusées. L’activation des alertes du téléphone reste distincte. Cette
action concerne les prochaines publications, sans recréer les annonces passées.

## Préparation de l'implémentation

Les six arbitrages sont résolus. La conception technique et les preuves sont détaillées dans les deux documents liés en tête. L’évolution d’inscription directe porte sur l’identité déclarée, la preuve de qualification, l’e-mail, les lecteurs et la compatibilité des anciens liens. Ses résultats de tests sont distingués des preuves historiques du parcours avec vérification.

La clôture technique reposera sur les tests unitaires, d'intégration et fonctionnels de la [matrice](verification.md), y compris migrations, concurrence et volumétrie. Les démarches de mise en service et la revue du règlement ne sont pas des preuves techniques ni un pilote requis pour clôturer ; elles restent suivies séparément avant utilisation réelle.

- [Guide organisateur, habitant et support](guide-utilisation.md).
- [Migration, activation et exploitation](exploitation.md).
