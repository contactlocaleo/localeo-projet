# Backlog du programme interne

[Programme](README.md) · [Conception](conception.md) · [Cas de recette](missions.md)

**État initial** — Les dix lots et leurs trente travaux sont à faire. La présente conception est une entrée pour les lots. Elle ne constitue ni une recette, ni une autorisation de mise en œuvre. Le tableau est la source de statut du programme. La roadmap produit reste indépendante.

## Ordonnancement proposé

P0 couvre les fondations et le premier usage produit. P1 couvre la réalisation et la communication. P2 couvre les lectures opérationnelles et la qualification globale. Les dépendances portent sur les résultats nécessaires. LOT-02 et LOT-03 peuvent avancer ensemble, puis LOT-05, LOT-07, LOT-08 et LOT-09 après LOT-04. LOT-06 utilise le besoin témoin du LOT-05. Préparer les tests du LOT-10 dès le premier lot et clore le bilan après les essais.

| Lot | Priorité | Dépendances | Pilote | Statut |
|---|---|---|---|---|
| [LOT-01 · Audit des agents et skills existants](#lot-01) | P0 | Aucune | AG-01 | À faire |
| [LOT-02 · Architecture et gouvernance agentique](#lot-02) | P0 | LOT-01 | AG-01 | À faire |
| [LOT-03 · Référentiels de connaissances](#lot-03) | P0 | LOT-01 | AG-41 | À faire |
| [LOT-04 · Orchestrateur et catalogue des missions](#lot-04) | P0 | LOT-02, LOT-03 | AG-01 | À faire |
| [LOT-05 · Équipe Produit et Innovation](#lot-05) | P0 | LOT-04 | AG-02 | À faire |
| [LOT-06 · Factory de développement](#lot-06) | P1 | LOT-05 | AG-10 | À faire |
| [LOT-07 · Communication et assistant de Delphine](#lot-07) | P1 | LOT-04 | AG-36 | À faire |
| [LOT-08 · Expertise back-office](#lot-08) | P2 | LOT-04 | AG-26 | À faire |
| [LOT-09 · Supervision fonctionnelle et technique](#lot-09) | P2 | LOT-04 | AG-33 | À faire |
| [LOT-10 · Évaluation et amélioration continue](#lot-10) | P2 | LOT-05, LOT-06, LOT-07, LOT-08, LOT-09 | AG-42 | À faire |

## Suivi et clôture

Conserver les identifiants OA même si une tâche est reformulée. À la prise en charge, préciser périmètre, responsable effectif et références des sources. Passer de « À faire » à « En cours », « Bloqué » ou « En revue », puis « Terminé » sur examen des preuves. En cas de blocage, indiquer ce qui manque et le prochain geste. Une dépendance partielle ne suspend que les travaux concernés.

Les cas M renvoient au [cahier de recette](missions.md). Pour clore un lot, relier chaque critère à une preuve contrôlée par une personne ou un intervenant distinct de l’auteur, conserver les réserves et vérifier l’absence de dépense ou d’action hors mandat. Une dérogation ne transforme pas un test non exécuté en succès. Les dépendances n’autorisent aucune connexion, invitation, modification de production ou publication.

## LOT-01

**Audit des agents et skills existants** — Établir la base de comparaison et les inconnues avant toute création.

AG-01 avec AG-41. Cas de référence M01, M12.

- [ ] OA-01.1 — Recenser les six profils documentés, leurs droits et leur portée depuis chacun des dépôts.
- [ ] OA-01.2 — Rapprocher méthodes existantes, hooks, contrôles et sources de chaque responsabilité cible.
- [ ] OA-01.3 — Qualifier le mode de connexion et les limites observables sans extraire d’identifiant.

**Critères d’acceptation**

- CA-01.1 — Les six profils sont retrouvés ou tout écart est expliqué.
- CA-01.2 — Chaque rôle est classé couvert, partiel ou manquant. Les accès et quotas invérifiables restent inconnus.

**Preuves attendues** — Inventaire versionné et matrice des écarts. Aucun secret ni changement de configuration.

## LOT-02

**Architecture et gouvernance agentique** — Fixer les frontières de décision, d’accès et de contrôle.

AG-01 avec AG-20 et AG-42. Cas de référence M03, M08, M12.

- [ ] OA-02.1 — Affecter les responsabilités et identifier les cumuls incompatibles avec une revue indépendante.
- [ ] OA-02.2 — Définir l’arrêt, le mandat et les règles de transmission pour chaque type de mission.
- [ ] OA-02.3 — Éprouver le refus d’accès, le conflit d’avis et la suspension sur quota.

**Critères d’acceptation**

- CA-02.1 — Les 44 rôles ont chacun un responsable de restitution et une limite.
- CA-02.2 — Une simulation de revue par l’auteur est refusée comme preuve indépendante. Un quota épuisé ne déclenche aucun achat.

**Preuves attendues** — Matrice des autorisations, décisions tracées et résultats des simulations.

## LOT-03

**Référentiels de connaissances** — Permettre une réponse sourcée sans dupliquer les documents existants.

AG-41 avec AG-03 et AG-43. Cas de référence M04, M08, M11.

- [ ] OA-03.1 — Indexer les sources métier, produit, techniques, exploitation et communication.
- [ ] OA-03.2 — Attribuer audience, propriétaire, version et règle de rafraîchissement aux sources prioritaires.
- [ ] OA-03.3 — Qualifier les lacunes terrain et les divergences entre roadmap, guide et version déployée.

**Critères d’acceptation**

- CA-03.1 — Chaque direction dispose d’une entrée de référence ou d’une lacune attribuée.
- CA-03.2 — Sur une contradiction volontaire, les versions sont citées et l’incertitude est conservée. Le corpus éditorial exclut les données privées.

**Preuves attendues** — Index commenté, liste de lacunes et cas de contradiction documenté.

## LOT-04

**Orchestrateur et catalogue des missions** — Passer de la demande en langage naturel au résultat attendu.

AG-01 avec AG-10. Cas de référence M01, M03, M12.

- [ ] OA-04.1 — Associer les douze cas à leur responsable, au périmètre et au dernier acte permis.
- [ ] OA-04.2 — Prévoir la délégation explicite, le séquencement si capacité réduite et la restitution des avis manquants.
- [ ] OA-04.3 — Tester la reprise sur changement de version et l’arrêt sans écriture.

**Critères d’acceptation**

- CA-04.1 — Une conversation simple reste individuelle. Une demande de challenge préserve les avis séparés.
- CA-04.2 — En reprise, seules les conclusions affectées sont réexaminées. Aucun acte à effet de bord n’est rejoué sans vérification.

**Preuves attendues** — Table de routage, traces anonymisées de trois missions et note de reprise.

## LOT-05

**Équipe Produit et Innovation** — Passer de la discussion à une expression de besoin sur décision du demandeur.

AG-02 avec AG-03 à AG-09. Cas de référence M01, M02, M03, M04.

- [ ] OA-05.1 — Préparer les angles Animation, B2B, B2C et produit à partir des sources retenues.
- [ ] OA-05.2 — Distinguer atelier libre, challenge indépendant et consolidation métier.
- [ ] OA-05.3 — Essayer un cas de fidélisation jusqu’au besoin formalisé, avec objection commerciale.

**Critères d’acceptation**

- CA-05.1 — Trois pistes sont comparées selon les mêmes critères. Les hypothèses terrain sont signalées.
- CA-05.2 — Les avis contradictoires subsistent dans la synthèse. Seule la demande de formalisation produit les exigences, sans SFD anticipée.

**Preuves attendues** — Comparatif, registre des objections et expression de besoin témoin.

## LOT-06

**Factory de développement** — Relier le besoin validé au code, à la revue et à la recette dans les cycles existants.

AG-10 avec AG-11 à AG-25. Cas de référence M05, M06, M07.

- [ ] OA-06.1 — Définir les remises fonctionnel, UX, QA et architecture sur une évolution représentative.
- [ ] OA-06.2 — Préparer la spécialisation front et back, les contrats partagés et l’isolation des ressources selon la [convention WSL et worktrees](../sources-wsl.md).
- [ ] OA-06.3 — Organiser les revues indépendantes, la correction, la contre-vérification et le bilan de livraison.

**Critères d’acceptation**

- CA-06.1 — Chaque critère a une preuve, un écart ou un statut non exécuté. Deux lots concurrents en écriture dans un même dépôt ont des worktrees, branches et sorties distincts. Leur intégration est vérifiée sans changement de branche dans la copie partagée.
- CA-06.2 — Les revues code, performance et sécurité sont traçables. Un correctif isolé suit le cycle court et aucun déploiement ne découle de la recette.

**Preuves attendues** — Matrice de traçabilité, revue d’un défaut témoin, procès-verbal et impacts sur les guides.

## LOT-07

**Communication et assistant de Delphine** — Fournir des contenus exploitables avec une séparation claire des accès.

AG-36 avec AG-37 à AG-40 et AG-44. Cas de référence M11, M12.

- [ ] OA-07.1 — Sélectionner le corpus partageable et consigner les droits sur les visuels.
- [ ] OA-07.2 — Comparer discussion sous l’identité propre de Delphine et remise de livrables par la direction.
- [ ] OA-07.3 — Faire relire deux variantes de campagne sur données fictives et recueillir l’avis de Delphine lors d’un essai autorisé.

**Critères d’acceptation**

- CA-07.1 — Le parcours retenu respecte les capacités de chaque compte sans transfert de session ou abonnement supplémentaire.
- CA-07.2 — Les brouillons distinguent offre disponible et projet futur. Aucun accès aux données internes ni publication automatique.

**Preuves attendues** — Inventaire partageable, brouillons et compte rendu du test. Un essai humain non réalisé reste explicitement ouvert.

## LOT-08

**Expertise back-office** — Répondre sur les règles et les dossiers en respectant les habilitations.

AG-26 avec AG-27 à AG-30 et AG-44. Cas de référence M08, M09.

- [ ] OA-08.1 — Cartographier guides, versions et procédures ERP.
- [ ] OA-08.2 — Spécifier les lectures minimales, le filtrage par identité et l’audit des consultations.
- [ ] OA-08.3 — Tester dossier identifié, ambiguïté, donnée ancienne, refus et indicateur agrégé.

**Critères d’acceptation**

- CA-08.1 — Une référence documentaire seule ne justifie jamais un statut client réel.
- CA-08.2 — Les variantes refus et homonymie ne divulguent aucune information. Le calcul du cas témoin retrouve six activations uniques.

**Preuves attendues** — Matrice sources et droits, résultats anonymisés et définition des indicateurs.

## LOT-09

**Supervision fonctionnelle et technique** — Séparer alerte déterministe, interprétation métier et diagnostic.

AG-33 avec AG-31 à AG-35. Cas de référence M10, M12.

- [ ] OA-09.1 — Relier les signaux aux procédures existantes et attribuer les seuils non définis.
- [ ] OA-09.2 — Définir le bulletin avec fraîcheur, couverture et impact métier.
- [ ] OA-09.3 — Simuler un incident, un fournisseur indisponible et une interruption IA sans relance automatique.

**Critères d’acceptation**

- CA-09.1 — Une absence de mesure reste inconnue. Un retard technique seul ne prouve pas une cause métier.
- CA-09.2 — Le signal critique demeure visible sans IA. La fiche de reprise contient une preuve de rétablissement attendue.

**Preuves attendues** — Bulletin fictif, fiche incident et trace du mode dégradé. Les lectures de données réelles dépendent du contrôle des droits du LOT-08.

## LOT-10

**Évaluation et amélioration continue** — Décider quelles capacités peuvent être utilisées et quelles spécialisations conserver.

AG-42 avec AG-41, AG-43 et la direction. Cas de référence M01 à M12.

- [ ] OA-10.1 — Définir dès les premiers lots un jeu de référence versionné avec cas nominaux et refus.
- [ ] OA-10.2 — Rejouer les douze scénarios après évolution des profils et qualifier les écarts.
- [ ] OA-10.3 — Comparer qualité, consommation observable et indépendance avant de séparer ou regrouper des profils.

**Critères d’acceptation**

- CA-10.1 — Les douze cas ont un verdict et un responsable. Un contrôle absent n’est jamais compté conforme.
- CA-10.2 — Chaque écart critique a une correction attendue et un cas à rejouer. La direction statue capacité par capacité.

**Preuves attendues** — Bilan comparatif, écarts priorisés et décision de mise à disposition par capacité.
