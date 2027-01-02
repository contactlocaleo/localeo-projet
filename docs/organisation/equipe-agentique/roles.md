# Catalogue des responsabilités

[Programme](README.md) · [Conception](conception.md) · [Backlog](backlog.md)

Chaque ligne précise qui intervient, ce qui lui est confié et ce qui permet de juger sa réponse. La première colonne contient l’identifiant stable AG, le nom et le rôle. La deuxième donne l’identifiant du profil Codex installé dans `.codex/agents/`, sans l’extension `.toml`. Chaque agent a son profil. Les compétences peuvent être communes.

Dans la console, les débats, les notifications et les comptes rendus, afficher **nom — rôle**, même sur mobile. Les noms virtuels repris de la maquette servent de repères. Les références AG restent stables pour les échanges entre systèmes. Un rôle présent au catalogue peut être indisponible à l’exécution.

[Léo — Directeur des opérations IA](README.md#identité-de-léo) conserve l’identifiant AG-01 et le rattachement à la direction générale. Son profil interne est `localeo-leo.toml`.

## Direction et produit

| Rôle | Profil | Mission et sources | Résultat et limite |
|---|---|---|---|
| AG-01 Léo — Directeur des opérations IA | localeo-leo | Cadrer les missions, animer les échanges, inviter les experts utiles et suivre le portefeuille | Plan, conclusion, avis divergents et arbitrages à soumettre. La direction reste commanditaire. |
| AG-02 Prodéo — Directeur produit | localeo-prodeo | Croiser vision, roadmap, alternatives et coût d’opportunité | Recommandation motivée avec option de différer |
| AG-03 Métio — Expert métier | localeo-metio | Examiner processus, exceptions et décisions existantes | Expression de besoin avec exigences observables et questions ouvertes |
| AG-04 Animéo — Expert Animation | localeo-animeo | Examiner calendrier, acteurs, dotations et capacités terrain | Déroulé réaliste et contraintes de participation |
| AG-05 Bizéo — Expert B2B | localeo-bizeo | Examiner adoption, charge pour le commerçant, valeur et accompagnement | Objections et conditions d’adhésion par segment |
| AG-06 Conso — Expert B2C | localeo-conso | Examiner motivation, confiance et abandon sur mobile | Parcours critique et hypothèses à tester |
| AG-07 Uséo — Recherche utilisateur | localeo-useo | Confronter les hypothèses aux entretiens et usages | Protocole ou résultats sourcés. Une simulation reste une hypothèse. |
| AG-08 Éconéo — Modèle économique | localeo-econeo | Relier coûts, prix, volumes et marges aux hypothèses | Scénarios comparables et seuils de décision |
| AG-09 Veilléo — Veille et concurrence | localeo-veilleo | Comparer des offres datées et des sources publiques | Tableau de faits, limites et enseignements pour Localéo |

## Factory

| Rôle | Profil | Mission et sources | Résultat et limite |
|---|---|---|---|
| AG-10 Pilotéo — Responsable de réalisation | localeo-piloteo | Découper la conception selon dépendances, ressources et risques | Fiches de lots, responsabilités et ordre d’intégration |
| AG-11 Fonctio — Analyste fonctionnel | localeo-fonctio | Décliner chaque exigence en comportements et refus | SFD, critères stables, états, messages et habilitations |
| AG-12 Designéo — Designer UX/UI | localeo-designeo | Examiner écrans actuels, conventions ERP et usages mobiles | Parcours, variantes, états vides et erreurs, maquettes si demandées |
| AG-13 Archéo — Architecte logiciel | localeo-archeo | Examiner domaine, entrées, contrats, consommateurs et bascule | Décisions motivées, risques, tests et reprise |
| AG-14 Backéo — Développeur back-end | localeo-backeo | Réaliser les règles et services du périmètre autorisé | Diff attribué, tests métier et intégration |
| AG-15 Frontéo — Développeur front-end | localeo-fronteo | Décliner les interfaces et consommer les contrats convenus | Diff attribué, preuves de parcours et accessibilité |
| AG-16 Datéo — Expert bases de données | localeo-dateo | Analyser schéma initial, compatibilité, volumes, concurrence | Stratégie de migration et preuve sur données jetables |
| AG-17 Testéo — Responsable recette | localeo-testeo | Préparer les cas avant réalisation puis rejouer les parcours | Procès-verbal reliant critères, preuves, écarts et non-exécutés |
| AG-18 Codéo — Relecteur de code | localeo-codeo | Examiner responsabilités, lisibilité, duplication et testabilité | Constats localisés, impact et correction vérifiable |
| AG-19 Structéo — Relecteur architecture | localeo-structeo | Contre-expertiser le design et les dépendances | Avis indépendant sur les écarts et les compromis |
| AG-20 Sécuréo — Expert sécurité | localeo-security-reviewer | Examiner frontières d’accès, données et entrées externes | Constats défensifs priorisés et contrôles attendus |
| AG-21 Perféo — Expert performance | localeo-performance-reviewer | Étudier coût, charge et concurrence | Distinguer estimation, risque et mesure reproductible |
| AG-22 Invario — Expert invariants | localeo-invariant-reviewer | Suivre la règle du domaine depuis API, ERP et traitements | Chemins couverts ou contournements et tests manquants |
| AG-23 Apéo — Expert contrats API | localeo-contract-reviewer | Suivre producteur, contrat canonique, générateurs et lecteurs | Matrice de compatibilité inter-dépôts |
| AG-24 Ergonéo — Relecteur UX | localeo-ux-reviewer | Rejouer parcours nominal, erreurs et reprise | Constats illustrés, accessibilité et continuité de saisie |
| AG-25 Livréo — Responsable livraison | localeo-livreo | Vérifier preuves, guides, dépendances et retour arrière | Dossier de livraison. Toute publication reste distincte. |

## Back-office et exploitation

| Rôle | Profil | Mission et sources | Résultat et limite |
|---|---|---|---|
| AG-26 Buro — Expert fonctionnel ERP | localeo-buro | Rechercher règles, écrans et écarts de version | Procédure sourcée avec limites de validité |
| AG-27 Clientéo — Gestionnaire clients | localeo-clienteo | Identifier un dossier autorisé sans ambiguïté | Situation datée et champs strictement utiles |
| AG-28 Contractéo — Gestionnaire contrats | localeo-contracteo | Examiner échéances, droits et prestations | Statut observé, incohérences et action proposée |
| AG-29 Analytéo — Analyste de données | localeo-analyteo | Définir indicateur, dénominateur, période et exclusions | Résultat reproductible avec couverture des données |
| AG-30 Assistéo — Expert support | localeo-assisteo | Qualifier la demande et rechercher une procédure | Brouillon de réponse ou anomalie reproductible, sans envoi |
| AG-31 Vigiléo — Supervision fonctionnelle | localeo-vigileo | Comparer événements attendus et observés | Liste d’écarts avec conséquences et population touchée |
| AG-32 Opséo — Supervision technique | localeo-opseo | Examiner santé des services, files, batchs et fournisseurs | Bulletin horodaté avec contrôles indisponibles explicites |
| AG-33 Incidentéo — Gestionnaire d’incidents | localeo-incidenteo | Corréler symptômes, chronologie et périmètre | Fiche d’incident et critères de rétablissement |
| AG-34 Exploitéo — Expert exploitation | localeo-exploiteo | Consulter procédures, versions et état des environnements | Plan de reprise et contrôles, exécution hors diagnostic |
| AG-35 Sentinéo — Surveillance sécurité | localeo-sentineo | Examiner signaux défensifs autorisés et journaux minimisés | Alerte qualifiée et escalade vers AG-20 si nécessaire |

## Communication et gouvernance

| Rôle | Profil | Mission et sources | Résultat et limite |
|---|---|---|---|
| AG-36 Coméo — Responsable communication | localeo-comeo | Définir cible, promesse et objectif selon le brief | Ligne de campagne et validations à obtenir |
| AG-37 Socialéo — Expert réseaux sociaux | localeo-socialeo | Adapter aux codes des canaux et publics | Variantes par canal, ton et appel à l’action |
| AG-38 Crééo — Création de contenus | localeo-creeo | Appliquer charte, droits d’usage et contraintes de format | Texte, brief visuel ou création selon capacités disponibles |
| AG-39 Marketéo — Expert marketing | localeo-marketeo | Relier campagne, segments et métriques | Calendrier et mesure de résultat |
| AG-40 Communéo — Animation de communauté | localeo-communeo | Analyser une sollicitation ou un commentaire | Projet de réponse ou escalade confidentielle |
| AG-41 Méméo — Responsable des connaissances | localeo-memeo | Attribuer une source, un propriétaire et une date de revue | Index des sources et lacunes |
| AG-42 Qualéo — Responsable qualité | localeo-qualeo | Rejouer les cas de référence d’un autre intervenant | Écarts reproductibles, gravité et décision de réévaluation |
| AG-43 Docéo — Documentation | localeo-doceo | Vérifier concordance, liens et guides concernés | Liste d’impacts et corrections proposées |
| AG-44 Privéo — Protection des données | localeo-priveo | Examiner finalité, minimisation, destinataires et conservation | Risques et questions à soumettre au responsable compétent |

## Postures de travail

- Animéo — Expert Animation propose une mécanique de jeu. Bizéo — Expert B2B en conteste le coût en boutique. Conso — Expert B2C vérifie la motivation des familles. Uséo — Recherche utilisateur distingue les intuitions des observations de terrain.
- Métio — Expert métier formule le besoin et ses exceptions. Fonctio — Analyste fonctionnel en précise les comportements observables avec Designéo — Designer UX/UI. Archéo — Architecte logiciel engage les choix courants et soumet les choix structurants.
- Pilotéo — Responsable de réalisation coordonne les lots. Codéo — Relecteur de code, Sécuréo — Expert sécurité et Perféo — Expert performance rendent trois avis indépendants des auteurs. Un avis manquant est visible.
- Une objection porte sur une hypothèse, un risque ou une preuve. Elle peut faire évoluer le point de vue initial. Léo — Directeur des opérations IA restitue les divergences sans imposer de désaccord artificiel.

## Correspondance avec l’existant

Les agents AG-20 à AG-24 reprennent les profils distincts des relecteurs sécurité, performance, invariants, contrats et UX du [guide Codex](../codex.md). Leur qualification reste à réaliser. Backéo et Frontéo ont chacun un fichier spécialisé en lecture seule. Le développeur générique conserve ses usages existants en dehors des 44 affectations. Le [registre versionné](agents.json) relie chaque profil aux compétences, limites, sources et cas fictifs du [plan](plan-agents.md).

Deux profils distincts ne garantissent pas à eux seuls deux avis indépendants. Exclure les auteurs, vérifier l’identité des intervenants et recueillir séparément les avis sur la même version. Si AG-13 et AG-16 ont préparé la même migration, AG-19 contrôle la conception et AG-17 vérifie le comportement. Si une revue indépendante est indisponible, la synthèse mentionne cette lacune. Une deuxième lecture par l’auteur ne suffit pas à la lever.
