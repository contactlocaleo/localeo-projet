# EPIC 85 — Simplifier la gestion de chaque modèle d’animation

**Évolution du 1er décembre 2026.** La [fiche participant suit le dernier email
d’inscription et permet son renvoi](../../specifications/epic-85-parcours-organisateur/README.md#e85-evo-email-inscription)
selon les droits et la validité de l’accès (E85-EI-01 à E85-EI-03).

**En cours · Cadrage du 25 novembre 2026 · Localeo Animation**

[Roadmap commune](../README.md) · [Spécification de l’epic](../../specifications/epic-85-parcours-organisateur/README.md) · [Maquette des parcours par modèle](../../../livrables/design/animation/epic-85-parcours-organisateur/parcours.html) · [Maquette détaillée de la fiche](../../../livrables/design/animation/epic-85-parcours-organisateur/fiche.html)

## Principe directeur de la refonte

**Le gestionnaire doit pouvoir piloter chaque animation dans un parcours continu, de sa création à sa publication, puis pendant son déroulement, jusqu’à sa clôture et à la gestion du tirage au sort lorsqu’il s’applique.** Le résultat du tirage mène aux gains à traiter.

Au quotidien, le gestionnaire peut avoir une édition à publier, une autre avec un incident en cours et une troisième prête au tirage. Depuis le tableau de bord ou la liste, il doit reconnaître celle qui appelle son intervention, comprendre pourquoi et ouvrir directement le dossier concerné. Après son action, il voit le résultat, ce qui reste à faire et peut revenir à ses autres animations en conservant ses filtres.

Les modèles partagent les mêmes repères d’étape, les mêmes verbes pour un même geste et les mêmes conventions de tableaux, filtres, pagination et métriques. Le contenu s’adapte au jeu et à son état. Chaque choix de conception se juge sur une tâche concrète : aide-t-il le gestionnaire à décider, à agir ou à reprendre son travail avec moins de détours ?

## Problème et résultat attendu

Un gestionnaire ouvre une animation clôturée et choisit « Lancer le tirage ». Il arrive dans « Résultats », avec « Tirage » sélectionné dans une liste. Il doit encore déterminer si le tirage a eu lieu, où agir et quel bouton « Actualiser » utiliser. Ce parcours a été signalé par l’utilisateur. Le portail comporte bien une action de ce nom qui sélectionne la rubrique, ainsi que quatre groupes de navigation et des raccourcis variables selon l’état de l’édition. [Navigation actuelle](../../../../localeo-animation/src/app/components/AnimationDetailNavigation.tsx) · [Fiche et commande de tirage](../../../../localeo-animation/src/app/App.tsx)

À l’ouverture de la fiche, le gestionnaire doit pouvoir répondre à trois questions : **où en est mon édition, quel geste puis-je faire maintenant, et comment saurai-je qu’il a abouti ?** Pour une tombola clôturée, « Préparer le tirage » ouvre directement les éligibles et les lots. « Confirmer le tirage » déclenche l’attribution. Le résultat confirmé mène aux gains et aux remises. Pour une chasse en préparation, le même emplacement conduit à la mission commerçante en attente ou à la revue de publication. La préparation des QR des lieux publics reste accessible indépendamment de cette revue.

Le parcours commence par le choix du modèle dans le catalogue. Une création ou une demande accompagnée mène à la fiche de l’édition, également accessible depuis le tableau de bord ou les listes. Les gestionnaires en lecture seule, les responsables de publication et les personnes habilitées au tirage doivent chacun y retrouver leurs gestes. E85 reprend les exigences de productivité et de continuité d’E73 et porte la refonte transversale de la navigation. Les règles du jeu, les droits, l’offre commerciale et l’activation des modèles relèvent de leurs epics respectives. [Création commune E73](../../specifications/epic-73-animation-et-ou-coffrets/perimetres-parcours-saas.md) · [Parcours organisateur E73](../../specifications/epic-73-animation-et-ou-coffrets/parcours-organisateur.md) · [Productivité et atelier UX](../../specifications/epic-73-animation-et-ou-coffrets/ux-productivite-organisateur.md)

## Maquettes à parcourir

| Pour examiner… | Ouvrir et essayer |
| --- | --- |
| Le parcours commun jusqu’à l’archivage | [Maquettes du parcours en six étapes](../../../livrables/design/animation/epic-85-parcours-organisateur/parcours-six-etapes/index.html). Comparer les modèles et les droits en retrouvant les contenus depuis Vue d’ensemble, la rubrique de travail et Dossier. |
| Le travail après publication | [Accès direct au déroulement, à la clôture, au tirage et aux dossiers de gains](../../../livrables/design/animation/epic-85-parcours-organisateur/creation-cloture/exploitation.html). Choisir un modèle et ouvrir l’une des quatre vues. Pour comparer les parcours sur papier ou à l’écran, consulter les [planches par modèle](../../../livrables/design/animation/epic-85-parcours-organisateur/creation-cloture/planches/index.html). |
| La création d’une édition jusqu’à sa clôture | [Neuf maquettes détaillées, une par modèle](../../../livrables/design/animation/epic-85-parcours-organisateur/creation-cloture/index.html). Saisir le nom et la période, définir la présentation, traiter les préparatifs du modèle, publier, suivre la participation, vérifier la population de fin et confirmer la clôture applicable. Les situations alternatives s’explorent dans l’étape concernée. |
| L’enchaînement pour un modèle | [Parcours interactifs](../../../livrables/design/animation/epic-85-parcours-organisateur/parcours.html). Ouvrir « Tombola locale », puis « Tirage ». Préparer, annuler, confirmer et suivre la fin après résolution des dossiers. Faire ensuite le même trajet sur un autre modèle. |
| Le travail quotidien dans la fiche large | [Fiche interactive](../../../livrables/design/animation/epic-85-parcours-organisateur/fiche.html). Ouvrir « Passeport commerçant », filtrer les participants, consulter un dossier et revenir à la liste. Passer au format téléphone et retrouver l’étape en cours. |

**Le tirage sur ordinateur**

![Maquette de la tombola locale sur ordinateur, avec l’entrée Tirage, les éligibles, les coffrets réservés et l’action de préparation.](../../../livrables/design/animation/epic-85-parcours-organisateur/tirage-bureau.png)

**Le même tirage sur téléphone**

![Maquette mobile du même tirage avec les lots, les libellés de chaque valeur et la même action principale.](../../../livrables/design/animation/epic-85-parcours-organisateur/tirage-mobile.png)

Les fichiers HTML s’ouvrent localement dans un navigateur avec des données et commandes simulées. Les boutons de suite suivent une même édition et conservent son résultat d’un écran au suivant. Dans le portail, la situation réelle de l’édition détermine les actions autorisées.

### Après la publication · E85-EVO-DEROULEMENT-TIRAGE · 25 novembre 2026

Lors de la première revue, le suivi présentait quelques compteurs et la simulation détaillée revenait au catalogue après la clôture. La proposition relie désormais quatre tâches dans la même fiche. Le statut de l’édition reste visible quand le gestionnaire consulte une autre rubrique.

| Travail du gestionnaire | Ce que présente la fiche | Prochain geste |
| --- | --- | --- |
| Piloter pendant la période ouverte | Un indicateur du modèle, la liste qu’il explique et un point à traiter. Par exemple, une chasse peut compter davantage de récits terminés que de joueurs qualifiés lorsqu’une preuve de passage manque. | Filtrer l’extrait, ouvrir le dossier, lire la preuve ou l’incident et revenir à sa page. Dans le Jeu des vitrines, consulter le nouveau contrôle puis confirmer la reprise pendant la période autorisée. |
| Contrôler et clôturer à l’échéance | Les éligibles, les situations hors tirage et la règle appliquée. Un retour au déroulement permet d’examiner une situation avant de décider. | Confirmer ou annuler la clôture. Le reçu indique ce qui est figé et ouvre le tirage applicable. Les gains sont attribués lors d’une confirmation distincte. |
| Préparer et confirmer le tirage | La population figée, les exemplaires disponibles, le nombre d’attributions possibles et les restrictions liées à la dotation. | Confirmer le tirage. Si la réponse est incertaine, relire l’opération en cours. Une confirmation retrouvée ouvre la liste des attributions et leurs dossiers. |
| Traiter les gains puis terminer | Pour chaque exemplaire, le bénéficiaire, la preuve attendue et la situation du dossier. Une réception de Coffret, une remise de lot externe et une consommation de bon requièrent des preuves différentes. | Traiter les dossiers ou justifier les unités restées sans gagnant. Une fois les dossiers résolus, « Terminer l’animation » demande une décision explicite et donne accès au bilan final. |

**Deux parcours de revue.** Dans la Tombola locale, partir de 27 passages et 18 personnes qualifiées, ouvrir un dossier avec plusieurs achats, clôturer sur les 18 personnes, puis tirer deux Coffrets et examiner leur réception. Dans la Tombola publique, distinguer les 21 inscriptions qualifiées des trois anciennes demandes en attente, puis suivre les deux bons numériques jusqu’au retrait. Les issues « population insuffisante » et « aucun éligible » dépendent de la nature des lots.

Le Calendrier de l’Avent conserve une population et un résultat **par journée**. La revue globale intervient au niveau du calendrier parent, avec les envois encore à traiter. Dans l’Escape Game en projet, le résultat est la réussite narrative de la mission. Le mode de récompense relève de l’arbitrage E79-ARB-07. Les vues de ces projets servent à examiner le parcours avant décision produit. [Calendrier E54](../a-faire/epic-54-calendrier-avent-local-backlog.md) · [Escape Game E79](../a-faire/epic-79-escape-game-assiste-ia-backlog.md)

Cette évolution précise les critères E85-CA-02 à 06, 09 et 10. L’interface organisateur présente les capacités et les résultats du domaine. À la livraison applicative, la recette devra vérifier les véritables refus, reçus, retraits dans Pro et droits de fin. Les commandes de tirage et de remise des maquettes utilisent uniquement des données fictives. [Gestion des lots E73](../../specifications/epic-73-animation-et-ou-coffrets/gestion-lots-remises.md) · [Fin et résolution des dossiers](../../specifications/epic-73-animation-et-ou-coffrets/fin-animation-archives.md)

### Accès direct aux maquettes de création à clôture

Dans la Chasse au trésor, l’organisateur commence par une demande accompagnée puis retrouve le récit et les missions commerçantes. [Aperçu de la préparation sur ordinateur](../../../livrables/design/animation/epic-85-parcours-organisateur/creation-cloture/chasse-preparation-bureau.png) · [Même étape sur téléphone](../../../livrables/design/animation/epic-85-parcours-organisateur/creation-cloture/chasse-preparation-mobile.png)

| Modèle | Situation que le gestionnaire peut examiner |
| --- | --- |
| [Passeport commerçant](../../../livrables/design/animation/epic-85-parcours-organisateur/creation-cloture/passeport.html) | Seuil, condition d’achat, accords et décompte des commerces distincts à la clôture. |
| [Tombola locale](../../../livrables/design/animation/epic-85-parcours-organisateur/creation-cloture/tombola-locale.html) | Consigne de caisse, financement des Coffrets, première validation qualifiante et population figée. |
| [Tombola publique](../../../livrables/design/animation/epic-85-parcours-organisateur/creation-cloture/tombola-publique.html) | Inscription sur place, support et code du jour, gestion des anciennes demandes et fermeture du formulaire. |
| [Chasse au trésor commerçante](../../../livrables/design/animation/epic-85-parcours-organisateur/creation-cloture/chasse.html) | Demande accompagnée, récit à relire, missions acceptées, supports publics facultatifs et preuves de passage à la clôture. |
| [Juste Prix Local](../../../livrables/design/animation/epic-85-parcours-organisateur/creation-cloture/prix.html) | Produits proposés, références acceptées, tolérance, passages, qualification et ouverture du corrigé. |
| [Jeu des vitrines](../../../livrables/design/animation/epic-85-parcours-organisateur/creation-cloture/vitrines.html) | Défis approuvés, installations contrôlées, suspension, reprise en période et traitement du cas encore suspendu à l’échéance. |
| [Mots croisés assistés par l’IA](../../../livrables/design/animation/epic-85-parcours-organisateur/creation-cloture/mots-croises.html) | Projet E75. Brief, version de grille, fiches commerçants et double condition de qualification avant fermeture. |
| [Calendrier de l’Avent local](../../../livrables/design/animation/epic-85-parcours-organisateur/creation-cloture/avent.html) | Projet E54. Programmation des cases, suivi du jour puis revue du calendrier entier après la dernière case. La règle de clôture de l’édition parente reste à préciser. |
| [Escape Game assisté par l’IA](../../../livrables/design/animation/epic-85-parcours-organisateur/creation-cloture/escape-game.html) | Projet E79. Brief, contrôle du scénario et des énigmes, suivi des parties et revue des réussites à l’échéance. Les conséquences sur les récompenses restent à arbitrer. |

## Organisation de la fiche et de ses onglets

La fiche garde trois repères, **Vue d’ensemble**, la rubrique de travail et **Dossier**. Une frise en lecture seule identifie l’étape métier confirmée pendant la consultation d’une autre vue. La tâche suivante est accessible depuis Vue d’ensemble. Les liens directs rejoignent la vue autorisée avec son contexte. [Rubriques du parcours et inventaire des accès](../../specifications/epic-85-parcours-organisateur/README.md#retrouver-les-rubriques-actuelles)

## Couverture des modèles

Les six modèles ci-dessous ont une stratégie implémentée. Leur ouverture dépend du catalogue et des droits de la commune. Chaque ligne fournit une situation de recette dans laquelle une interface trop générique ferait perdre une information métier.

| Modèle | Préparer et exploiter | Clôturer et vérifier |
| --- | --- | --- |
| Passeport commerçant | Inviter les commerces, annoncer le seuil et le choix « Achat requis » ou « Visite sans achat ». Suivre les tampons par commerce distinct. | Expliquer pourquoi deux visites au même commerce ne complètent pas un passeport, puis retrouver les qualifiés et leurs lots. |
| Tombola locale | Faire valider l’achat chez un commerce participant. Distinguer le nombre d’achats du nombre de personnes qualifiées. | Le premier achat validé donne une chance. Un deuxième achat du même participant conserve cette chance unique. |
| Tombola publique | Préparer le lien public ou le QR sur place et le code du jour quand il s’applique. Suivre les inscriptions directes et les anciennes demandes en attente. | Figer les inscriptions qualifiées. Un éventuel retrait de bon chez un commerçant intervient après le gain. |
| Chasse au trésor commerçante | Revoir la version du parcours, les missions acceptées, les étapes et les supports vérifiés sur place. | Un récit achevé avec une preuve requise manquante reste identifiable. Le tirage utilise les personnes effectivement éligibles. |
| Juste Prix Local | Approuver les produits et prix de référence. Annoncer la tolérance, le seuil de commerces distincts et les passages requis dans ces commerces. | À clôture confirmée, ouvrir le corrigé aux participants autorisés, même si le tirage est en attente. Présenter les agrégats autorisés dans le bilan. |
| Jeu des vitrines | Contrôler les installations. En cas de suspension, montrer les incidents, les nouveaux contrôles exigés et la possibilité de reprendre dans la période. | Si la suspension persiste à l’échéance, orienter vers l’annulation selon les droits. Sur une édition reprise puis clôturée, présenter les qualifiés et le corrigé autorisé. |

**Trois modèles en projet** éprouvent la capacité de la navigation à accueillir un nouveau jeu. Leur développement et leurs arbitrages restent dans leurs backlogs.

| Modèle prospectif | Ce que la maquette permet d’évaluer |
| --- | --- |
| [Calendrier de l’Avent local · E54](../a-faire/epic-54-calendrier-avent-local-backlog.md) | Identifier la case ouverte et les résultats d’une journée tout en gardant le calendrier ouvert. Relier les populations quotidiennes au bilan global. |
| [Mots croisés assistés par l’IA · E75](../a-faire/epic-75-mots-croises-assistes-ia-backlog.md) | Valider la version de la grille et les fiches indices. Reconnaître qu’une grille correcte et tous les passages requis sont nécessaires à la qualification. |
| [Escape Game assisté par l’IA · E79](../a-faire/epic-79-escape-game-assiste-ia-backlog.md) | Revoir le scénario importé puis le parcours terrain sur un téléphone. Distinguer la réussite de l’énigme finale d’une récompense éventuelle, dont E79 doit encore fixer le mode. |

## Plan de réalisation proposé

1. **Refondre la navigation sur une tranche complète.** Cartographier les liens existants, du tableau de bord aux dossiers. Traiter d’abord la Tombola locale, du bouton d’en-tête à la confirmation du tirage et à la première remise. Comparer le nombre de changements de rubrique avec le parcours actuel.
2. **Harmoniser le contenu des onglets.** Appliquer les composants de gestion aux listes, filtres, compteurs, états vides et erreurs. Étendre aux tâches transversales de communication, de fin et de bilan. Vérifier le retour d’une fiche détail vers sa page de résultats.
3. **Décliner les six modèles et éprouver les exceptions.** Exécuter les scénarios de la matrice sur ordinateur et téléphone. Examiner les trois parcours prospectifs en revue de conception. Actualiser les guides des gestes qui évolueront lors de la livraison.

## Critères d’acceptation

| Critère | Situation de recette | Résultat attendu |
| --- | --- | --- |
| E85-CA-01 | Ouvrir une édition depuis le tableau de bord, une liste ou un lien direct. | Nom, commune, étape métier et rubrique consultée sont identifiables. Le prochain geste autorisé conduit à la même destination depuis chaque entrée. |
| E85-CA-02 | Ouvrir une édition clôturée prête au tirage et choisir « Préparer le tirage ». | En une activation, le gestionnaire voit la population figée, les lots et les conditions. Aucun choix supplémentaire de rubrique et aucune attribution à l’ouverture. |
| E85-CA-03 | Annuler puis confirmer un tirage autorisé. Simuler un double clic et une réponse incertaine. | L’annulation préserve les lots. La confirmation rend le résultat ou l’état de traitement explicite. Une relecture ciblée retrouve l’opération, sans second tirage. |
| E85-CA-04 | Traiter une édition bloquée, déjà tirée, en lecture seule ou sans tirage applicable. | La fiche affiche la cause ou le résultat disponible et propose le geste permis. Une simple consultation et un changement d’onglet préservent l’état métier. |
| E85-CA-05 | Depuis « Suivi », comparer deux modèles puis ouvrir le détail d’un indicateur. | Même alignement et même ordre de lecture. Chaque métrique nomme l’unité, le périmètre ou la période utile. La liste ouverte reprend ce périmètre et distingue total de l’édition et total filtré. |
| E85-CA-06 | Rechercher, filtrer, changer de page, ouvrir un dossier puis revenir. | Les libellés et les commandes de pagination sont cohérents. Total filtré, page courante et bornes sont visibles. Changer un critère repart en première page. Au retour, critères, page et focus sont retrouvés. |
| E85-CA-07 | Une lecture locale échoue pendant une saisie ou après une commande réussie. | La navigation et la saisie restent en place. Un seul contrôle de relecture par résultat concerné permet de réessayer. L’interface distingue chargement, liste vide, absence de correspondance, refus et erreur. |
| E85-CA-08 | Retrouver Participants, Validations, Communication, Gains et Audit depuis une fiche et un ancien lien. | Chaque destination autorisée reste accessible et rattachée à l’édition. Le retour restaure le contexte. Un départ avec saisie en cours conserve la protection existante. |
| E85-CA-09 | Depuis le catalogue, créer une édition de chacun des six modèles, ou transmettre sa demande accompagnée. Après publication, examiner un dossier de participation ou un incident jusqu’à sa résolution applicable, contrôler la population à l’échéance et clôturer. Vérifier les accès de fin et d’archive. | Le reçu de création est explicite. Les mêmes repères guident chaque modèle. Les vues conditionnelles suivent la mécanique, les droits et la dotation. Les preuves expliquent le décompte et le reçu conduit au tirage ou à la suite autorisée. Rejouer au moins un blocage pertinent par modèle en préservant la confidentialité. |
| E85-CA-10 | Tester les dotations Coffrets, lots libres et bons numériques, puis une édition avec un dossier non résolu. | Les contrôles portent sur la dotation réelle. Après le tirage, la prochaine action concerne l’envoi, la remise ou le retrait approprié. Terminer puis archiver suit les conditions de fin existantes. |
| E85-CA-11 | Parcourir au clavier et au toucher la même fiche à 320 et 390 px, sur grand écran et avec texte agrandi à 200 %. | Étape et sélection ont un libellé lisible en plus de leur couleur. Les valeurs gardent leur en-tête sur mobile. Le gestionnaire peut atteindre chaque action autorisée et lire son retour sans défilement horizontal de la page. |
| E85-CA-12 | Revue d’usage avec plusieurs animations à des étapes différentes. Depuis la liste filtrée, repérer une publication en attente, traiter un incident sur une autre édition, puis retrouver une édition clôturée prête au tirage. | Pour chaque tâche, vérifier que le gestionnaire identifie l’édition, l’étape et le motif d’intervention, atteint l’action appropriée, comprend son résultat et retrouve sa liste filtrée. Comparer au trajet actuel les détours et les hésitations avant confirmation. Corriger les confusions d’étape ou de commande avant validation. |
| E85-CA-13 | Ouvrir un brouillon ordinairement, puis une revue ou un dossier depuis un lien direct. Comparer les situations publiée avant démarrage, en cours, clôture attendue, gel engagé, clôturée, terminée, archivée et annulée. | L’ouverture ordinaire mène à Vue d’ensemble et une destination explicite ouvre la vue autorisée. La frise conserve le repère confirmé lors d’une consultation, y compris pendant une revue ou un gel. Le gestionnaire identifie un prochain geste et son effet. Un lien devenu indisponible explique la situation. |
| E85-CA-14 | En brouillon, suivre le conseil facultatif, ajouter et retirer une illustration, retrouver le flyer et préparer un QR de diffusion. | Le contrôle relu reflète le visuel courant. Les droits de modification et les conditions d’accès du public sont préservés. Le formulaire de génération et le QR terrain restent accessibles à leur emplacement prévu. |
| E85-CA-15 | Enregistrer puis gérer une vue, appliquer un filtre et cloner une édition éligible depuis la liste. | La portée privée ou partagée est lisible. Le clonage est visible depuis la ligne et le retour restaure le contexte. La liste conserve la prochaine action et les commandes groupées. |
| E85-CA-16 | Créer ou reprendre une préparation, ouvrir l’aide, saisir un lot libre et revenir à la liste. | Le modèle se fixe au premier changement métier ou à la reprise. L’aide et la confirmation indiquent les effets de la création. Le lot explique la remise et l’ordre, garde la saisie après refus, puis rend le focus au retour. |
| E85-CA-17 | Ouvrir **Préparations** depuis l’en-tête de la liste, reprendre un travail et revenir avec un filtre et une recherche actifs. | Les accès à **Préparations** et **Mes archives** sont visibles. Les liens existants et le retour navigateur conservent le parcours. Le retour restaure le contexte filtré et le focus pertinent. |
| E85-CA-18 | Ouvrir la fiche aux six étapes sur ordinateur et téléphone. Rejouer des accès de l’inventaire par navigation et lien historique, dont bilan provisoire, tirage et dossier de gain. | Vue d’ensemble, rubrique de travail et Dossier restent à leur place. Les sous-sections portent le nom de leur rubrique parente et suivent l’étape, le modèle et les droits. Le bilan provisoire complet reste accessible pendant le déroulement et la clôture. Les vues terminales conservent les lectures applicables. Un ancien lien Tirage avant clôture explique le prérequis. |
| E85-CA-19 | Retrouver les réglages et la clôture d’une édition publiée depuis Dossier et les anciens liens. | **Dossier → Informations** ouvre les dates, le contact public, la configuration publiée et **Clôture des participations**. La revue, la confirmation autorisée et le résultat restent dans le dossier. L’annonce de date rejoint Tirage après fermeture. Les permissions serveur contrôlent les champs et les commandes, dont la clôture avant terme et le retrait du contact public après clôture. |
| E85-CA-31 | Exploiter une édition publiée depuis Participants, Événements ou un réglage. Ouvrir ensuite un dossier ou une pièce depuis une vue de clôture ou d’archive. | Les vues complètes et leurs exports restent accessibles selon la phase et les droits. Les réglages, Événements récents et l’audit gardent leurs vues et relectures propres. L’export des validations reste dans leur détail. Le lien rejoint la section ou le dossier demandé, avec reprise de la saisie, des filtres, de la page et du focus selon le contexte. |
| E85-CA-20 | Ouvrir le détail d’un gain et choisir le geste à effectuer. | **Déclarer la remise du lot** est l’action principale d’un lot externe à remettre lorsque le serveur la permet. **Ajouter un suivi** ouvre sa saisie à la demande. Les deux formulaires sont distincts et leur annulation rend le focus à leur commande. |

### E85-EVO-01 — Fiche et préparation du 26 novembre 2026

L’évolution sépare la frise et la navigation, réduit les rubriques en brouillon, regroupe le flyer et les QR par canal dans Publication et remplace l’ancienne rubrique **Publication et clôture** par ses destinations de travail. Elle remplace également le clonage en menu de ligne, la création de vues dans leur popin de gestion, le changement permanent de modèle et l’aide dépliable dans la création. La saisie des lots libres externes explicite le lot, sa remise et l’ordre d’attribution. Voir [les comportements cibles](../../specifications/epic-85-parcours-organisateur/README.md) et [la recette E85-CA-13 à 16](../../specifications/epic-85-parcours-organisateur/recette.md).

Le backend étend le calcul de l’avertissement de visuel en réutilisant l’illustration courante du flyer. Les commandes, droits, routes et structures API existants s’appliquent. Le stockage existant suffit. Les gestes dans Pro et Live restent ceux du flyer actuel. La recette de démonstration utilise une édition illustrée et une édition sans visuel pour vérifier la lecture de l’avertissement par le portail. Le guide Animation et sa copie distribuée suivent les libellés et parcours de cette évolution.

### E85-EVO-02 — Rubriques adaptées à la situation de l’édition du 26 novembre 2026

Cette évolution rend la liste des éditions directement accessible, avec **Préparations** près de **Mes archives**. La fiche distingue la rubrique principale de ses vues. Une fois publiée, l’édition propose **Exploitation** pour ses réglages et sa configuration publiée. Avant clôture, le bilan reste une lecture contextuelle de Participation. **Tirage** et **Bilan** rejoignent la navigation principale après la fermeture effective et selon le modèle et les droits. Les statuts et capacités du serveur restent les sources de référence. Les fixtures et éditions existantes couvrent la validation de cette navigation. [Comportements cibles](../../specifications/epic-85-parcours-organisateur/README.md#retrouver-les-rubriques-actuelles) · [Recette E85-CA-17 à 19](../../specifications/epic-85-parcours-organisateur/recette.md)

### E85-EVO-03 — Priorité à la remise du lot du 26 novembre 2026

**Traiter ce gain** ouvre l’état de la remise et ses actions. Auparavant le
formulaire de suivi était affiché à l’ouverture. La déclaration d’une remise
effective devient le geste principal. Le suivi s’ouvre séparément à la demande.
[Parcours cible](../../specifications/epic-85-parcours-organisateur/README.md#passer-dune-vue-à-lautre-dans-une-rubrique) · [Recette E85-CA-20](../../specifications/epic-85-parcours-organisateur/recette.md) · [Preuves locales](../../specifications/epic-85-parcours-organisateur/verification-livraison.md#e85-evo-03-priorite-remise)

### E85-EVO-BILAN-DIFFUSION — Bilan et rapport à partager du 27 novembre 2026

**Résultats** rend les chiffres clés et le téléchargement PDF directement
accessibles. Le rapport à partager présente la chronologie de la participation,
les objectifs, les retombées observables et la couverture des mesures. La
version interne conserve les commentaires et l’audit. Les critères **E85-CA-21
à E85-CA-24** et les impacts figurent dans la [spécification du bilan](../../specifications/epic-85-parcours-organisateur/bilan-diffusion.md).

### E85-EVO-VISUEL · Visuel partagé de l’édition du 28 novembre 2026

**Publication → Visuel de l’animation** propose un import et trois exemples livrés par modèle. Le choix explicite fournit les vignettes, la fiche publique, la fiche Pro à la mise en ligne et le prochain flyer. Les critères **E85-CA-25 à 29** couvrent les choix, les formats, la reprise, les lecteurs et la recette. [Spécification](../../specifications/epic-85-parcours-organisateur/visuel-animation.md) · [Vérifications locales](../../specifications/epic-85-parcours-organisateur/verification-livraison.md#e85-evo-visuel--28-novembre-2026)

Pour E85-CA-27, les cartes **Découvrir → Animations** et **Mon carnet** utilisent le paysage sur grand écran et le recadrent en carré à droite sur mobile. **Ses animations** sur la fiche commerce affiche la miniature carrée. [Rendu](../../specifications/epic-85-parcours-organisateur/visuel-animation.md#couverture-des-cartes-découvrir-dans-live) · [Rendu et contrat de Mon carnet](../../specifications/epic-85-parcours-organisateur/visuel-animation.md#couverture-des-cartes-de-mon-carnet) · [Évolution et preuves mobiles](../../specifications/epic-73-animation-et-ou-coffrets/verification-livraison.md#e73-evo-live-vignettes-mobiles)

Dans **Animations**, **À traiter** et **Mes archives**, le visuel enregistré apparaît à gauche du titre. Une image barrée et le libellé **Aucun visuel** repèrent une édition sans image. [Rendu et contrat](../../specifications/epic-85-parcours-organisateur/visuel-animation.md#miniatures-dans-les-listes-de-localeo-animation)

Le critère **E85-CA-30** associe une illustration de repli non photographique à chaque modèle. Les fichiers couvrent les six modèles existants. À l’ajout d’un modèle, livrer son repli avec les trois exemples sélectionnables. [Règle et fichiers](../../specifications/epic-85-parcours-organisateur/visuel-animation.md#visuels-de-repli-du-catalogue) · [Affichage proposé](../../specifications/epic-85-parcours-organisateur/visuel-animation.md#affichage-proposé-des-visuels-de-repli)

### E85-EVO-EXPLOITATION · Fiche d’exploitation du 30 novembre 2026

Les maquettes remplacent la page de réglages empilés par **Dates**, **Contacts** et **Tirage**, et donnent aux **Événements** leur propre vue dans **Participation**. Elles précisent les critères **E85-CA-18 et 19** et ajoutent **E85-CA-31**. La fiche garde les lectures et les commandes autorisées par le serveur, ainsi que les liens historiques. [Parcours cible](../../specifications/epic-85-parcours-organisateur/README.md#retrouver-les-rubriques-actuelles) · [Recette](../../specifications/epic-85-parcours-organisateur/recette.md) · [Preuves](../../specifications/epic-85-parcours-organisateur/verification-livraison.md#e85-evo-exploitation--30-novembre-2026)

### E85-EVO-MINIMUM-COMMERCANTS · 30 novembre 2026

**E85-CA-32.** Lorsqu’un modèle fait appel à des commerçants, l’organisateur peut passer l’étape de sélection avec un seul commerce. À zéro, l’étape invite à sélectionner un commerce. Le Passeport utilisait auparavant un minimum de deux dans l’assistant. Le contrôle des commerces effectivement participants à la publication et les seuils choisis pour l’édition restent applicables. La Tombola publique reste ouverte aux organisations sans commerce. [Règle par modèle](../../specifications/epic-85-parcours-organisateur/modeles.md#minimum-de-commerçants-par-modèle) · [Vérifications locales](../../specifications/epic-85-parcours-organisateur/verification-livraison.md#e85-evo-minimum-commercants--30-novembre-2026)

### E85-EVO-CHOIX-CHASSE · 30 novembre 2026

**E85-CA-33.** À l’étape **Mission & règles** de la chasse au trésor, les champs en texte libre **Public visé** et **Difficulté souhaitée** deviennent deux listes à choix unique. Les préparations enregistrées retrouvent leurs valeurs. [Choix et reprise](../../specifications/epic-85-parcours-organisateur/modeles.md#choisir-le-public-et-la-difficulté) · [Recette](../../specifications/epic-85-parcours-organisateur/recette.md) · [Vérifications locales](../../specifications/epic-85-parcours-organisateur/verification-livraison.md#e85-evo-choix-chasse--30-novembre-2026)

### E85-EVO-PARCOURS-SIX-ETAPES · 1er décembre 2026

La fiche affichait des groupes différents avant et après clôture. L’accès aux dossiers de fin dépendait de la présence du tirage et la publication partageait ses rubriques avec le déroulement. Le parcours validé rend chacune des six étapes identifiable, avec une place stable pour le prochain geste et le dossier. Les vues complètes restent joignables depuis la tâche, le dossier ou un lien direct. Cette évolution complète **E85-CA-09, 13, 18, 19 et 31**. Les regroupements précédents d’E85-EVO-01, E85-EVO-02 et E85-EVO-EXPLOITATION constituent les repères historiques de la fiche. [Spécification et inventaire](../../specifications/epic-85-parcours-organisateur/README.md#retrouver-les-rubriques-actuelles) · [Maquettes](../../../livrables/design/animation/epic-85-parcours-organisateur/parcours-six-etapes/index.html)

Localeo Animation réutilise les vues, les réponses et les droits existants. La recette vérifie les accès et leur reprise sur les six modèles, les situations de gel, d’absence de tirage et de lecture seule, les liens historiques et les confirmations. Les fixtures d’interface servent cette recette. Les règles métier, les API, les migrations et le générateur de démonstration sont hors du périmètre de cette évolution de navigation. Le guide Animation doit suivre les parcours livrés. Le guide Commerçant décrit les gestes dans Pro, qui restent compatibles avec les mêmes contrats. [Matrice de recette](../../specifications/epic-85-parcours-organisateur/recette.md) · [Maintenance des guides](../../organisation/maintenance-guides-utilisateurs.md)

### E85-EVO-PANNEAU-LATERAL · 1er décembre 2026

Dans la fiche TEST, le parcours **Dossier → Informations → détail** faisait passer par une vue intermédiaire. Pour les six étapes, les onglets de premier niveau ouvrent désormais une vue et son panneau de navigation. Le panneau déplié affiche les entrées accessibles. Il se replie en icônes sur ordinateur et se consulte à la demande sur téléphone. La fiche retrouve la vue consultée au retour dans l’onglet si elle est encore autorisée. Cette évolution complète **E85-CA-08, 13, 18 et 19** et précise l’accès aux vues de l’évolution en six étapes. [Navigation et accès](../../specifications/epic-85-parcours-organisateur/README.md#passer-dune-vue-à-lautre-dans-une-rubrique) · [Recette](../../specifications/epic-85-parcours-organisateur/recette.md)

Les vues métier, transitions confirmées et droits viennent des mêmes producteurs. Le panneau relie les destinations déjà disponibles dans Animation. Les contrats, migrations et jeux produits par le générateur de démonstration suivent le périmètre existant. Le guide Animation illustre le nouveau geste. Le guide Commerçant décrit les tâches de Pro. [Vérifications](../../specifications/epic-85-parcours-organisateur/verification-livraison.md)

### E85-EVO-CODE-DU-JOUR · 1er décembre 2026

Pendant une tombola publique en mode sur place, le gestionnaire consultait le code du jour dans **Configuration** ou avec l’aperçu du flyer. Avec le droit de lecture, il le retrouve dès **Vue d’ensemble** lorsque le statut est **En cours**. Le bloc reprend la lecture utilisée par le flyer et se renouvelle à minuit, heure de Paris. Cette évolution complète **E85-CA-09 et 13**. [Affichage par modèle](../../specifications/epic-85-parcours-organisateur/modeles.md#tombola-publique) · [Recette](../../specifications/epic-85-parcours-organisateur/recette.md#jeux-de-recette)

### E85-EVO-ARBORESCENCE · 1er décembre 2026

La fiche affiche les sous-vues dans le panneau latéral de chaque onglet de premier niveau. **Configuration publiée** donne accès à **Information**, **Règles** et **Lots**. Le bilan et la Chasse au trésor suivent la même navigation. Le contenu ouvre avec le nom de la vue active dans un en-tête commun. **Résultats** présente les mesures et la navigation donne accès aux dossiers associés. Cette évolution complète **E85-CA-18, 19 et 31**. [Parcours](../../specifications/epic-85-parcours-organisateur/README.md#passer-dune-vue-à-lautre-dans-une-rubrique) · [Recette](../../specifications/epic-85-parcours-organisateur/recette.md)

### Correctif du 3 décembre 2026 · Clôturer et supprimer une inscription depuis le dossier

**Clôture des participations** ouvre la revue et la confirmation autorisée
dans **Dossier → Informations**, y compris avant la date de fin. Le détail
**Voir le participant** permet la suppression autorisée dans les listes
des six modèles. Le correctif précise **E85-CA-09, 19 et 31**.
[Gestes et droits](../../specifications/epic-85-parcours-organisateur/README.md#supprimer-une-inscription-et-clôturer-depuis-le-dossier) ·
[Recette](../../specifications/epic-85-parcours-organisateur/recette.md)

### E85-EVO-DATES-DOSSIER · 5 décembre 2026

Dans **Dossier → Informations → Dates, inscriptions et capacité**, le
gestionnaire modifie les champs autorisés et justifie sa décision dans un
commentaire unique. Cette saisie remplace les vérifications détaillées dans
Animation. Un refus indique la règle à corriger et conserve la saisie.
Le serveur continue à vérifier les changements et décide si l’organisateur
doit confirmer une réouverture. Ce parcours précise **E85-CA-19**.
[Spécification](../../specifications/epic-85-parcours-organisateur/README.md#modifier-les-dates-les-inscriptions-et-la-capacité) ·
[Recette](../../specifications/epic-85-parcours-organisateur/recette.md) ·
[Preuves locales](../../specifications/epic-85-parcours-organisateur/verification-livraison.md#e85-evo-dates-dossier--5-décembre-2026)

## Impacts et passage à la spécification

| Sujet | Impact initial |
| --- | --- |
| Localeo Animation | Application concernée. Cartographier les 18 rubriques actuelles, les recommandations, les liens entrants, la protection de saisie et les composants de gestion réutilisables. [Conventions de recherche et d’actualisation](../../architecture/transverse/conventions-backoffice.md) |
| Backend, API et données | La recommandation serveur « Lancer le tirage » est consommée par plusieurs entrées. Vérifier son libellé et sa destination sur chacune. Le domaine décide des transitions, droits, éligibilités, tirages et remises. Examiner les états de commande disponibles pour chaque dotation. Aucune migration identifiée au cadrage. [Règles de recommandation](../../../../localeo-backend/app/domaine/animation_locale/services/recommandation_animation.py) |
| Localeo Pro, Live et ERP | Vérifier la continuité aux frontières concernées, notamment accord commerçant, validation de passage, accès au corrigé et remise du lot. L’interface à refondre est celle de l’organisateur. |
| Générateur et fixtures | Réutiliser les éditions de démonstration représentatives. Vérifier la disponibilité des cas suspendu, population vide, résultat incertain, dossier à résoudre et édition archivée. Compléter les fixtures nécessaires à la recette. |
| Documentation | Le [guide Animation](../../produit/formation/animation/guide-quotidien-animation.md) décrit les entrées de suivi et de tirage à réviser avec leurs captures et le PDF lors de la livraison. Le [guide Commerçant](../../produit/formation/commercant/guide-quotidien-commercant.md) décrit la validation et la remise dans Pro. Vérifier la cohérence de ces gestes et des libellés partagés. |
| Exploitation | Pas de changement d’environnement demandé pour le cadrage. À la livraison, vérifier liens directs, droits et accès aux archives sur la cible prévue. |

[Implémentation locale, couverture et recette restant à effectuer](../../specifications/epic-85-parcours-organisateur/verification-livraison.md)

La recette mobile vérifie notamment l’accès aux messages habitants, la reprise d’un dossier de gain et le retour à la liste filtrée. [Navigation sur téléphone](../../specifications/epic-85-parcours-organisateur/README.md#téléphone-clavier-et-arbitrage-dusage) · [Recette comparative](../../specifications/epic-85-parcours-organisateur/recette.md#épreuve-comparative-du-pilotage-quotidien)
