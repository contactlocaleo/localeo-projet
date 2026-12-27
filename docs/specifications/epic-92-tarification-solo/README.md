# EPIC 92 — Tarification Solo

**Spécification fonctionnelle V0.1 · Soumise à validation le 24 décembre 2026.** Le cadrage M1 et le barème de simulation ont été validés le 24 décembre 2026. Les repères T-01 et T-02 portent sur la simulation ERP et le rejeu de conditions versionnées. [Cadrage validé](../../roadmap/a-faire/epic-92-tarification-solo-backlog.md) · [Programme Solo et Club](../transverses/localeo-solo.md#roadmap-dimplémentation-proposée)

## Résultat attendu et portée

Le gestionnaire habilité choisit un profil de qualification pour l’établissement exact et mesure ce que coûterait une animation Solo selon son nombre d’événements éligibles. L’ERP explique le seuil gratuit, le prix unitaire, le plafond et la base TTC. Le gestionnaire peut retrouver le profil et les conditions qui expliquent un résultat historique, même après un changement de politique.

L’offre validée pour la simulation facture 0,50 € TTC par événement éligible au-delà du seuil, avec un plafond de 39 € TTC par animation, sans abonnement ni frais de lancement. M1 fournit les conditions qui serviront à l’acceptation et à la publication en M2. Le suivi des événements et leur décompte arrêté relèvent de M2, le relevé et le paiement de M3, la remise Club de M4. [Base tarifaire Solo](../transverses/localeo-solo.md#base-tarifaire-solo) · [Dépendances du programme](../transverses/localeo-solo.md#dépendances-entre-lots)

## Existant vérifié et responsabilités

L’ERP E91 permet, sous habilitation, de consulter un profil de résultat ou un profil choisi dans l’historique d’un SIRET. La lecture par référence fournit l’identité qualifiée, le SIRET, la date, la version de qualification, l’état complet ou incomplet, et le niveau ou les motifs disponibles. E91 peut produire un profil pour un établissement actif confirmé indépendamment de son rattachement à une fiche Localeo. La simulation part de cette lecture et réutilise le profil persisté. [Calculette ERP E91](../epic-91-qualification-commerciale-solo/exploitation.md#calculette-erp) · [Contrat interne E91](../epic-91-qualification-commerciale-solo/openapi.json)

Le domaine Tarification possède l’association entre profil et conditions tarifaires ainsi que le calcul en centimes. À conditions et décompte identiques, la base est identique. L’application contrôle les autorisations, obtient les données de référence et appelle le domaine. L’ERP présente le résultat et l’explication. [Architecture E40](../epic-40-domaines-fonctionnels/README.md) · [Matrice de contrôles](../../architecture/general/controle-architecture.md)

## Acteurs et habilitations proposées

| Acteur | Action et précondition |
| --- | --- |
| Gestionnaire habilité à la tarification | Simuler pour un profil E91 qu’il est autorisé à lire et relire les conditions de simulation de cet établissement. La consultation du profil persisté suffit côté E91. |
| Administrateur habilité à la politique tarifaire | Consulter la version active, comparer une version candidate approuvée, confirmer son activation et consulter la décision. |
| Titulaire Pro habilité en M2 | Prendre connaissance des conditions de l’animation et les accepter avant la publication dans le parcours Solo. |

Le serveur contrôle le droit et le périmètre d’établissement à chaque accès, y compris lors de l’ouverture directe d’une référence historique et du rejeu. La consultation E91, la simulation tarifaire et l’activation d’une politique correspondent à des droits distincts. Un compte limité à la consultation E91 dispose des actions E91. L’attribution nominative des droits tarifaires et le canal d’activation sont proposés dans les [arbitrages](#arbitrages-soumis-à-validation).

## Règles de simulation

### Profil et seuil gratuit

| Profil pour un SIRET actif confirmé | Seuil de simulation | Explication affichée |
| --- | ---: | --- |
| Complet · `LOW` | 5 | Seuil de la politique pour ce niveau |
| Complet · `MEDIUM` | 10 | Seuil de la politique pour ce niveau |
| Complet · `HIGH` | 15 | Seuil de la politique pour ce niveau |
| Complet · `VERY_HIGH` | 20 | Seuil de la politique pour ce niveau |
| `INCOMPLET` avec motif | 10 | Seuil de secours appliqué et motif fourni par E91 |

Ces valeurs constituent le barème de simulation validé. La qualification fournit les faits et le niveau. Le secours fixe le seuil tarifaire du profil incomplet en conservant son état et son motif. Le barème commercial du pilote sera décidé à partir des résultats de M1 et de Q-07. [Bilan Q-07](../epic-91-qualification-commerciale-solo/bilan-sources-q07.md#conséquence-pour-le-pilote)

### Décompte et montant

Le gestionnaire saisit `N`, un nombre entier positif ou nul d’événements déjà considérés comme éligibles dans le scénario. La simulation utilise la règle de calcul suivante en centimes TTC.

```text
retours_au_dela_du_seuil = max(0, N − seuil_gratuit)
montant_avant_plafond = retours_au_dela_du_seuil × prix_unitaire_centimes
base_solo = min(montant_avant_plafond, plafond_centimes)
```

Le barème de simulation applique 50 centimes par événement au-delà du seuil et un plafond de 3 900 centimes. Les opérations portent sur des centimes entiers. L’ERP affiche les montants en euros avec deux décimales. Le résultat explicite le décompte fourni, le nombre couvert par le seuil, les événements au-delà du seuil et, si le plafond s’applique, le montant avant et après plafond. Un décompte valide au seuil ou en dessous donne une base de 0,00 € TTC.

La remise Club vaut 0 dans cette simulation M1. Si le jeu de simulation fournit un budget SMS, l’ERP l’affiche à part et calcule la même base Solo. La référence à un budget SMS accepté sera portée par le parcours M2. [Répartition des responsabilités](../transverses/localeo-solo.md#domaines-et-contrats-proposés)

### États et refus

| Situation | Résultat et suite proposée |
| --- | --- |
| Aucun profil sélectionné | Indiquer comment choisir un profil depuis le résultat E91 ou son historique. |
| Identité non résolue, inactive ou discordante avec le profil | Expliquer le blocage de l’offre et inviter à revoir l’établissement dans E91. |
| Profil introuvable | Indiquer que le profil ne peut pas être retrouvé et permettre de revenir à l’historique E91. |
| Lecture du profil indisponible | Afficher une erreur de lecture et permettre un réessai ciblé sur le même profil. |
| Niveau ou état incohérent, politique tarifaire absente ou inutilisable | Indiquer l’incohérence ou l’indisponibilité du barème. Le calcul devient possible après correction de la donnée correspondante. |
| Décompte absent, négatif, fractionnaire ou illisible | Indiquer le champ et la valeur attendue. Garder la saisie pour correction. |
| Autorisation insuffisante ou session expirée | Refuser l’accès côté serveur et appliquer le parcours ERP d’accès refusé ou de reconnexion. À expiration ou perte de droit, retirer les données privées et les saisies de la surface concernée. |

Les refus produisent un état d’erreur identifiable dans la zone de résultat. Le montant de zéro correspond à un calcul réussi et le résultat d’une demande précédente est identifié par son contexte.

## Parcours ERP et maquettes

### Simuler depuis le profil E91

1. Depuis **Catalogue et commerçants → Qualification commerciale**, afficher le résultat E91 courant ou choisir **Lire le profil** sur une ligne de l’historique. Dans le profil effectivement affiché, choisir **Simuler le prix Solo**.
2. Vérifier l’établissement, le SIRET, la date, l’état ou le niveau et la version de qualification. Saisir les événements éligibles puis choisir **Calculer le montant**. Le serveur utilise la politique active au début du calcul et restitue sa version avec les conditions calculées.
3. Lire la base TTC et le détail du calcul. Pour retrouver les conditions, utiliser la référence affichée et la lecture de l’historique du profil concerné. Le retour rouvre le profil d’origine, courant ou historique, dans son contexte de navigation.

Maquette de la simulation pour un profil complet et 68 événements.

```text
Retour au profil de qualification

Simuler le prix Solo
Boulangerie exemple · SIRET de la fixture
Profil du 24 décembre 2026 · Niveau moyen · Qualification Q1

Événements éligibles de simulation     [ 68 ]
[ Calculer le montant ]

Estimation du jeu                     29,00 € TTC
68 événements · 10 offerts · 58 au-delà du seuil
58 × 0,50 € · Plafond du jeu 39,00 € TTC
Politique tarifaire T1 · Conditions C1
Budget SMS de référence                8,00 € TTC à part
```

Le formulaire et le résultat peuvent se lire côte à côte sur bureau. En vue étroite, les blocs se suivent dans cet ordre.

```text
Retour au profil
Simuler le prix Solo
Boulangerie exemple
SIRET de la fixture
Niveau moyen · Qualification Q1
Profil du 24 décembre 2026

Événements éligibles
[ 68 ]  [ Calculer le montant ]

Estimation du jeu
29,00 € TTC
58 × 0,50 € après 10 offerts
Plafond 39,00 € TTC
Tarification T1 · Conditions C1
SMS de référence 8,00 € à part
```

Les libellés, montants et actions passent à la ligne à 320 et 390 px et avec texte à 200 %. La tabulation suit l’ordre des actions et des champs affichés, avec des libellés accessibles. Les changements de résultat sont annoncés tout en gardant le focus sur l’action déclenchée. Une erreur de saisie est associée au champ concerné. L’affichage du budget SMS dépend des données de simulation disponibles.

Pendant une lecture ou un calcul, garder en place l’identité, la saisie, les filtres E91, la page d’historique, la navigation et le focus. Actualiser le résultat et son état local. Un réessai reprend le même contexte. Si le profil, le décompte ou la demande a changé, seule la réponse correspondant à la demande encore courante est affichée. Après expiration ou retrait de droit, écarter les réponses en cours. [Actualisation ciblée](../../architecture/general/conventions-backoffice.md#recherche-et-actualisation-ciblée-des-résultats)

### Relire et rejouer des conditions

Le gestionnaire ouvre des conditions identifiées depuis le profil auquel elles sont rattachées. La lecture historique rappelle la date, l’établissement et les versions utilisées. Lorsqu’un résultat de référence accompagne les conditions, il affiche son décompte et son montant d’origine. Le bouton **Rejouer les conditions** calcule avec le seuil, le prix et le plafond de la référence historique. Une nouvelle simulation est une action distincte, qui applique la politique active au profil choisi et affiche la référence utilisée.

```text
Conditions historiques C1
Boulangerie exemple · Profil P1 · Qualification Q1
Tarification T1 · 10 offerts · 0,50 € TTC · Plafond 39,00 € TTC
Événements à simuler   [ 68 ]   [ Rejouer les conditions ]
Base Solo             29,00 € TTC
[ Nouvelle simulation avec la politique active ]
```

Une arrivée directe applique les mêmes droits et offre un retour vers le profil autorisé. L’historique garde une navigation paginée si plusieurs pages existent. Une lecture qui échoue garde le formulaire et le contexte disponibles pour un réessai ciblé. [Checklist ERP-UX-12](../../architecture/general/conventions-backoffice.md#erp-ux-12--vérifier-les-parcours-et-entretenir-les-références)

## Politique versionnée et activation

Une nouvelle simulation applique une seule version tarifaire de bout en bout. Les conditions identifiées conservent le SIRET, le profil et sa version E91, la date, le niveau ou le motif de secours, la version tarifaire, le seuil, le prix et le plafond. Une activation s’applique aux nouvelles propositions. Un nouveau résultat E91 est utilisable en sélectionnant son profil. La consultation historique et le rejeu utilisent les valeurs rattachées à la référence historique.

L’administrateur habilité compare la politique active et la version candidate approuvée. Lors de l’initialisation, il vérifie les valeurs de la première version à activer. La confirmation indique le champ d’application et les valeurs modifiées. Une activation réussie laisse une trace avec l’auteur, la date et les références avant et après. Une candidate invalide ou dont l’approbation manque entraîne un refus motivé. La politique de simulation initiale couvre les quatre niveaux et le secours, avec des seuils entiers positifs ou nuls et les valeurs de prix et plafond validées pour M1.

En cas d’activation concurrente, la confirmation fondée sur une ancienne version active affiche un conflit. L’administrateur relit la version effective, compare à nouveau puis décide de confirmer. En cas d’issue incertaine, il relit l’état confirmé avant toute nouvelle commande. La maquette décrit l’interaction proposée si l’activation ERP est retenue.

```text
Activer une politique tarifaire Solo
Version active T1             Version candidate T2
Seuil MEDIUM 10                Seuil MEDIUM 12
Prix 0,50 € TTC                Prix 0,50 € TTC
Plafond 39,00 € TTC            Plafond 39,00 € TTC
Application aux prochaines propositions
[ Annuler ]   [ Confirmer l’activation de T2 ]
```

Les valeurs de T2 illustrent une variation de recette. [Règles ERP de décision et de reprise](../../architecture/general/conventions-backoffice.md#erp-ux-07--faire-comprendre-une-décision-et-son-résultat)

## Échanges fonctionnels et impacts

| Échange ou sujet | Information et garantie attendues |
| --- | --- |
| Qualification commerciale → Tarification | Lire le profil E91 choisi par référence stable et vérifier son rattachement au SIRET. Utiliser état, date, version et niveau ou motif. La lecture suffit à la simulation. Les faits détaillés et l’enrichissement restent du ressort d’E91. |
| Tarification → ERP | Restituer les conditions utilisées, leur référence, le décompte fourni et le détail du montant. Appliquer le même calcul de domaine en simulation et en rejeu. Une évolution du contrat ERP sera documentée avec son générateur et ses lecteurs lors de la conception. |
| Tarification → Publication et Pro en M2 | Fournir les conditions complètes à présenter au titulaire et rattacher l’acceptation aux références utilisées. La publication fige les valeurs, la référence d’accord SMS et la règle d’éligibilité de l’animation. |
| Animation → Tarification et Facturation en M2/M3 | Appliquer les conditions figées au décompte arrêté et versionné fourni par Animation. La base du bilan et du relevé est traçable jusqu’aux mêmes entrées. |
| Club en M4 | Fournir la base plafonnée pour le calcul de la remise. La simulation M1 utilise la base du jeu avec remise nulle. |
| Persistance et exploitation | La conception précise le stockage, l’activation, la relecture des références et les contrôles de migration. Tester la lecture des profils E91 existants ainsi que l’indisponibilité du profil ou de la politique. Documenter le montage sur TEST et la procédure de diagnostic pour un gestionnaire. |
| Données de démonstration | Prévoir des fixtures pour les niveaux, les profils incomplets et les refus, avec deux politiques et un budget SMS de référence. Le générateur de démonstration dépend d’un scénario ERP retenu pour sa livraison. |

La documentation fonctionnelle et d’exploitation portera le geste **Simuler le prix Solo**, le secours, l’historique et l’activation. Les gestes d’invitation, de lecture de fiche et de bilan dans le guide Commerçant relèvent de Pro. Les gestes de publication et de bilan dans le guide Animation concernent les animations collectives. La simulation M1 est une opération ERP interne. Réexaminer ces guides lors du branchement des parcours consommateurs. [Guide Commerçant](../../produit/formation/commercant/guide-quotidien-commercant.md) · [Guide Animation](../../produit/formation/animation/guide-quotidien-animation.md)

## Critères et jeux de recette

### T-01 — Calcul et simulation

| Jeu de recette | Résultat attendu |
| --- | --- |
| Profil `MEDIUM`, seuil 10. Simuler 0, 10, 11, 68, 87, 88 puis 200 événements. | Bases TTC respectives de 0,00 €, 0,00 €, 0,50 €, 29,00 €, 38,50 €, 39,00 € et 39,00 €. Pour 200, le détail indique 190 événements au-delà du seuil, 95,00 € avant plafond et 39,00 € après plafond. |
| Simuler 30 événements pour chaque niveau et pour un profil incomplet motivé sur SIRET confirmé. | Pour `LOW`, `MEDIUM`, `HIGH` et `VERY_HIGH`, obtenir 12,50 €, 10,00 €, 7,50 € et 5,00 € TTC. Pour le profil incomplet, obtenir 10,00 € TTC, avec seuil de secours 10 et motif E91. |
| Rejouer 88 événements avec un budget SMS de référence de 8,00 € TTC. | La base Solo est de 39,00 € TTC et l’ERP affiche le budget SMS séparément. |
| Saisir un décompte vide, négatif ou fractionnaire. Tester un SIRET non résolu ou fermé, un profil absent, un profil d’un autre établissement, une lecture indisponible et une politique absente. | Chaque cause donne le refus approprié. Le parcours permet de corriger la saisie, de choisir un profil ou de réessayer la lecture selon le cas. |
| Lire un profil historique avec un compte habilité à consulter E91 et à simuler, dont le droit de qualifier est restreint. Répéter avec un compte limité à la consultation E91. | Le premier compte simule à partir du profil persisté avec sa version. Le second dispose de la seule lecture E91. |
| Envoyer deux simulations successives et faire arriver la première réponse en dernier. Modifier le décompte pendant un calcul. Changer de profil ou perdre la session pendant une lecture. Revenir au profil d’origine. | La restitution correspond au profil et à la demande courants. À expiration, la surface privée est vidée. En usage courant, navigation, filtres, sélection, saisie et focus sont conservés dans le contexte qui les a produits. |

### T-02 — Versionnement et rejeu

| Jeu de recette | Résultat attendu |
| --- | --- |
| Avec le profil P1 `MEDIUM` produit sous Q1 et la politique T1 (seuil 10), calculer 30 événements. | Les conditions C1 identifient P1, Q1 et T1. La base vaut 10,00 € TTC. |
| Remplacer T1 par la politique de recette T2 (seuil `MEDIUM` de 12). Simuler avec P1, puis avec P2 `HIGH` calculé sous Q2 pour le même SIRET. | La nouvelle simulation avec P1 identifie Q1 et T2 et donne 9,00 € TTC. Celle avec P2 identifie Q2 et T2 et donne 7,50 € TTC. |
| Relire C1 depuis l’historique du profil P1 et rejouer 30 événements après ces changements. | La lecture affiche les références et les valeurs initiales. Le rejeu donne 10,00 € TTC. |
| Ouvrir les actions de simulation, de lecture historique et d’activation avec des comptes aux droits différents. Soumettre une candidate invalide, puis confirmer deux décisions d’activation distinctes fondées sur la même version active. | Le serveur autorise chaque action selon son droit et sa portée. La candidate invalide est refusée avec un motif. Une activation valide aboutit et la seconde affiche le conflit. La version effective et la décision correspondante peuvent être relues. |

## Matrice de traçabilité et preuves à produire

| Critère | Propriétaire et entrée | Preuve attendue | Contrat, données et exploitation |
| --- | --- | --- | --- |
| T-01 | Domaine Tarification pour le seuil et la base, application pour la lecture et les refus, ERP pour la simulation. | Cas déterministes du domaine, contrôles d’orchestration et restitution ERP concordante sur fixtures. Recette ciblée bureau, 320/390 px, zoom texte 200 %, clavier, erreur locale, réponse tardive, expiration et retour au profil. ERP-UX-01 à 06 et 08 à 12. | Projection E91 et montant TTC pour la simulation. Jeux de niveaux et de décomptes de référence. Sous TEST, vérifier profil complet, incomplet et refus d’identité. |
| T-02 | Domaine Tarification pour la stabilité des conditions, application pour le rejeu, les droits et la décision d’activation, ERP pour la lecture. | Rejouer les conditions C1 après changement de versions, contrôler la portée d’accès et le conflit. Vérifier la notification de conflit, la reprise, la consultation historique et le focus. ERP-UX-02, 05, 07 à 10 et 12. | Historique, politique active, traçabilité de l’activation et compatibilité avec les profils E91 existants. Preuve sur persistance réelle à prévoir si elle porte ces garanties. Documentation des opérations de politique et de leurs refus. |

**Recette autonome M1.** Exécuter T-01 et T-02 avec profils, politiques et décomptes de référence. Consigner les commandes, la révision et les résultats effectivement observés.

**Jonction E91 sur TEST.** Relever les SHA servis, constituer les cas complets et incomplets sur des SIRET autorisés et vérifier les références prises en compte par l’ERP. Contrôler le refus pour un SIRET non résolu, puis vérifier le rejeu d’une référence avec le producteur E91 raccordé. Q-07 éclaire le choix du barème du pilote. [Passage M1 et M2](../transverses/localeo-solo.md#conditions-de-passage)

**Intégrations M2 et M3.** Vérifier le gel lors d’une publication réelle, y compris l’association à la règle et au budget SMS acceptés. Après un changement de politique ou de profil, vérifier le montant produit à partir du décompte arrêté et sa concordance avec le bilan puis le relevé.

## Arbitrages soumis à validation

1. **Attribution des droits et canal d’activation.** Proposition de donner la simulation et la relecture aux gestionnaires ERP désignés, sur les profils E91 qu’ils peuvent consulter. Pour l’activation, proposition de réserver à un administrateur habilité la confirmation explicite, dans l’ERP, d’une version préparée et approuvée. La procédure opérateur initiale et le besoin d’un écran d’activation restent à confirmer.
2. **Validité d’une proposition avant publication M2.** Proposition de produire une nouvelle offre et de demander une nouvelle acceptation si le profil applicable ou la politique change avant publication. La durée d’emploi éventuelle est à fixer pour le parcours M2. Les références et la date des conditions affichées en M1 permettront ce contrôle.
3. **Barème commercial pilote.** Les seuils de la simulation M1 sont validés. Confirmer les valeurs et l’emploi du secours pour le pilote après Q-07 et les observations de jonction.

La validation fonctionnelle porte sur cette version V0.1 et les choix nécessaires à la conception. [Cycle d’epic](../../organisation/cycle-epic.md#spécifier)
