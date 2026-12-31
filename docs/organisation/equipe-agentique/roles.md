# Catalogue des responsabilités

[Programme](README.md) · [Conception](conception.md) · [Backlog](backlog.md)

Chaque ligne précise qui intervient, ce qui lui est confié et ce qui permet de juger sa réponse. Les codes PR désignent les regroupements envisagés. AG identifie une responsabilité stable, même si sa répartition évolue.

## Direction et produit

| Rôle | Profil | Mission et sources | Résultat et limite |
|---|---|---|---|
| AG-01 Orchestrateur | PR01 Pilotage | Qualifier demande, contraintes, périmètre et arrêt | Plan proportionné, synthèse et désaccords. L’arbitrage métier appartient à la direction. |
| AG-02 Directeur produit | PR02 Produit | Croiser vision, roadmap, alternatives et coût d’opportunité | Recommandation motivée avec option de différer |
| AG-03 Expert métier | PR03 Métier | Examiner processus, exceptions et décisions existantes | Expression de besoin avec exigences observables et questions ouvertes |
| AG-04 Expert Animation | PR04 Animation | Examiner calendrier, acteurs, dotations et capacités terrain | Déroulé réaliste et contraintes de participation |
| AG-05 Expert B2B | PR05 Professionnels | Examiner adoption, charge pour le commerçant, valeur et accompagnement | Objections et conditions d’adhésion par segment |
| AG-06 Expert B2C | PR06 Consommateurs | Examiner motivation, confiance et abandon sur mobile | Parcours critique et hypothèses à tester |
| AG-07 Recherche utilisateur | PR06 | Confronter les hypothèses aux entretiens et usages | Protocole ou résultats sourcés. Une simulation reste une hypothèse. |
| AG-08 Modèle économique | PR02 | Relier coûts, prix, volumes et marges aux hypothèses | Scénarios comparables et seuils de décision |
| AG-09 Veille | PR02 | Comparer des offres datées et des sources publiques | Tableau de faits, limites et enseignements pour Localéo |

## Factory

| Rôle | Profil | Mission et sources | Résultat et limite |
|---|---|---|---|
| AG-10 Responsable de réalisation | PR07 Coordination | Découper la conception selon dépendances, ressources et risques | Fiches de lots, responsabilités et ordre d’intégration |
| AG-11 Analyste fonctionnel | PR08 Fonctionnel | Décliner chaque exigence en comportements et refus | SFD, critères stables, états, messages et habilitations |
| AG-12 Designer UX/UI | PR09 Design | Examiner écrans actuels, conventions ERP et usages mobiles | Parcours, variantes, états vides et erreurs, maquettes si demandées |
| AG-13 Architecte logiciel | PR10 Architecture | Examiner domaine, entrées, contrats, consommateurs et bascule | Décisions motivées, risques, tests et reprise |
| AG-14 Développeur back-end | PR11 Back-end | Réaliser les règles et services du périmètre autorisé | Diff attribué, tests métier et intégration |
| AG-15 Développeur front-end | PR12 Front-end | Décliner les interfaces et consommer les contrats convenus | Diff attribué, preuves de parcours et accessibilité |
| AG-16 Bases de données | PR10 | Analyser schéma initial, compatibilité, volumes, concurrence | Stratégie de migration et preuve sur données jetables |
| AG-17 QA et recette | PR13 Recette | Préparer les cas avant réalisation puis rejouer les parcours | Procès-verbal reliant critères, preuves, écarts et non-exécutés |
| AG-18 Qualité du code | PR14 Revue de conception | Examiner responsabilités, lisibilité, duplication et testabilité | Constats localisés, impact et correction vérifiable |
| AG-19 Revue architecture | PR14 | Contre-expertiser le design et les dépendances | Avis indépendant sur les écarts et les compromis |
| AG-20 Sécurité | PR15 Sécurité | Examiner frontières d’accès, données et entrées externes | Constats défensifs priorisés et contrôles attendus |
| AG-21 Performance | PR16 Performance | Étudier coût, charge et concurrence | Distinguer estimation, risque et mesure reproductible |
| AG-22 Invariants | PR17 Invariants | Suivre la règle du domaine depuis API, ERP et traitements | Chemins couverts ou contournements et tests manquants |
| AG-23 Contrats | PR18 Contrats | Suivre producteur, contrat canonique, générateurs et lecteurs | Matrice de compatibilité inter-dépôts |
| AG-24 Revue UX | PR19 Revue UX | Rejouer parcours nominal, erreurs et reprise | Constats illustrés, accessibilité et continuité de saisie |
| AG-25 Livraison | PR07 | Vérifier preuves, guides, dépendances et retour arrière | Dossier de livraison. Toute publication reste distincte. |

## Back-office et exploitation

| Rôle | Profil | Mission et sources | Résultat et limite |
|---|---|---|---|
| AG-26 Expert ERP | PR20 Assistance ERP | Rechercher règles, écrans et écarts de version | Procédure sourcée avec limites de validité |
| AG-27 Gestionnaire clients | PR21 Données métier | Identifier un dossier autorisé sans ambiguïté | Situation datée et champs strictement utiles |
| AG-28 Gestionnaire contrats | PR21 | Examiner échéances, droits et prestations | Statut observé, incohérences et action proposée |
| AG-29 Analyste | PR21 | Définir indicateur, dénominateur, période et exclusions | Résultat reproductible avec couverture des données |
| AG-30 Support | PR20 | Qualifier la demande et rechercher une procédure | Brouillon de réponse ou anomalie reproductible, sans envoi |
| AG-31 Supervision fonctionnelle | PR22 Santé métier | Comparer événements attendus et observés | Liste d’écarts avec conséquences et population touchée |
| AG-32 Supervision technique | PR23 Exploitation | Examiner santé des services, files, batchs et fournisseurs | Bulletin horodaté avec contrôles indisponibles explicites |
| AG-33 Gestionnaire d’incidents | PR23 | Corréler symptômes, chronologie et périmètre | Fiche d’incident et critères de rétablissement |
| AG-34 Exploitation | PR23 | Consulter procédures, versions et état des environnements | Plan de reprise et contrôles, exécution hors diagnostic |
| AG-35 Surveillance sécurité | PR23 | Examiner signaux défensifs autorisés et journaux minimisés | Alerte qualifiée et escalade vers AG-20 si nécessaire |

## Communication et gouvernance

| Rôle | Profil | Mission et sources | Résultat et limite |
|---|---|---|---|
| AG-36 Responsable communication | PR24 Communication | Définir cible, promesse et objectif selon le brief | Ligne de campagne et validations à obtenir |
| AG-37 Réseaux sociaux | PR24 | Adapter aux codes des canaux et publics | Variantes par canal, ton et appel à l’action |
| AG-38 Création | PR24 | Appliquer charte, droits d’usage et contraintes de format | Texte, brief visuel ou création selon capacités disponibles |
| AG-39 Marketing | PR24 | Relier campagne, segments et métriques | Calendrier et mesure de résultat |
| AG-40 Communauté | PR24 | Analyser une sollicitation ou un commentaire | Projet de réponse ou escalade confidentielle |
| AG-41 Connaissances | PR01 | Attribuer une source, un propriétaire et une date de revue | Index des sources et lacunes |
| AG-42 Qualité des agents | PR13 | Rejouer les cas de référence d’un autre intervenant | Écarts reproductibles, gravité et décision de réévaluation |
| AG-43 Documentation | PR08 | Vérifier concordance, liens et guides concernés | Liste d’impacts et corrections proposées |
| AG-44 Protection des données | PR15 | Examiner finalité, minimisation, destinataires et conservation | Risques et questions à soumettre au responsable compétent |

## Correspondance avec l’existant

Les profils PR15 à PR19 reprennent respectivement les relecteurs sécurité, performance, invariants, contrats et UX du [guide Codex](../codex.md). PR11 et PR12 partageraient le socle du développeur actuel. PR01 serait porté par l’interlocuteur principal. Le regroupement des fonctions transverses évite de maintenir un profil supplémentaire uniquement pour le classement documentaire.

Un profil mutualisé n’apporte pas deux avis indépendants. Si AG-13 et AG-16 ont préparé la même migration, AG-19 contrôle la conception et AG-17 vérifie le comportement. Si une revue indépendante est indisponible, la synthèse mentionne cette lacune. Une deuxième lecture par l’auteur ne suffit pas à la lever.
