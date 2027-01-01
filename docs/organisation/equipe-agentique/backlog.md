# Backlog du programme interne

[Programme](README.md) · [Conception](conception.md) · [Cas de recette](missions.md)

**Avancement** — Huit lots terminés sur quinze, soit 24 travaux sur 45. Les lots 01 à 05 et 11 à 13 sont livrés sur leurs branches. Le LOT-13 a été vérifié localement sur trois sujets fictifs avec animation simulée et trois avis CLI supervisés. Sept lots restent à faire. La présente conception est une entrée pour les lots. Elle ne constitue ni une recette, ni une autorisation de mise en œuvre. Le tableau est la source de statut du programme. La roadmap produit reste indépendante.

## Ordonnancement proposé

La numérotation conserve les dix lots initiaux. Elle ne donne pas l’ordre de réalisation. Les cinq lots supplémentaires portent la console et le fonctionnement local. Toutes les priorités et dépendances ci-dessous sont proposées pour la planification.

1. **Démarrage.** LOT-01, puis LOT-11 dès que l’inventaire est disponible, en parallèle de LOT-02 et LOT-03. Les écrans et le stockage sont testables sur données fictives.
2. **Premier usage.** LOT-04 alimente LOT-05. Après LOT-04 et LOT-11, LOT-12 et LOT-13 avancent en parallèle. L’essai réel des réunions exige LOT-12, la maquette reste utilisable indépendamment.
3. **Extension.** LOT-06 utilise le besoin témoin de LOT-05. Communication, back-office et supervision se préparent après LOT-04. LOT-14 qualifie la voix et LOT-15 le service continu. L’activation de chaque accès réel reste conditionnée à ses contrôles.
4. **Qualification.** Préparer le jeu de tests de LOT-10 dès LOT-01 et évaluer chaque capacité séparément.

| Lot | Priorité | Dépendances | Pilote | Statut |
|---|---|---|---|---|
| [LOT-01 · Audit des agents et skills existants](#lot-01) | P0 | Aucune | AG-01 | Terminé |
| [LOT-02 · Architecture et gouvernance agentique](#lot-02) | P0 | LOT-01 | AG-01 | Terminé |
| [LOT-03 · Référentiels de connaissances](#lot-03) | P0 | LOT-01 | AG-41 | Terminé |
| [LOT-04 · Orchestrateur et catalogue des missions](#lot-04) | P0 | LOT-02, LOT-03 | AG-01 | Terminé |
| [LOT-05 · Équipe Produit et Innovation](#lot-05) | P0 | LOT-04 | AG-02 | Terminé |
| [LOT-06 · Factory de développement](#lot-06) | P1 | LOT-05 | AG-10 | À faire |
| [LOT-07 · Communication pour l’équipe Localéo](#lot-07) | P1 | LOT-04 | AG-36 | À faire |
| [LOT-08 · Expertise back-office](#lot-08) | P2 | LOT-04 | AG-26 | À faire |
| [LOT-09 · Supervision fonctionnelle et technique](#lot-09) | P2 | LOT-04 | AG-33 | À faire |
| [LOT-10 · Évaluation et amélioration continue](#lot-10) | P2 | LOT-05, LOT-06, LOT-07, LOT-08, LOT-09, LOT-14, LOT-15 | AG-42 | À faire |
| [LOT-11 · Console personnelle et SQLite](#lot-11) | P0 | LOT-01 | AG-10 | Terminé |
| [LOT-12 · Exécution personnelle et reprise](#lot-12) | P0 | LOT-04, LOT-11 | AG-13 | Terminé |
| [LOT-13 · Réunions et invitations autonomes](#lot-13) | P0 | LOT-04, LOT-11 | AG-01 | Terminé |
| [LOT-14 · Interaction vocale](#lot-14) | P1 | LOT-13 | AG-12 | À faire |
| [LOT-15 · Service continu, alertes et propositions](#lot-15) | P1 | LOT-12 | AG-32 | À faire |

## Suivi et clôture

Conserver les identifiants OA même si une tâche est reformulée. À la prise en charge, préciser périmètre, responsable effectif et références des sources. Passer de « À faire » à « En cours », « Bloqué » ou « En revue », puis « Terminé » sur examen des preuves. En cas de blocage, indiquer ce qui manque et le prochain geste. Une dépendance partielle ne suspend que les travaux concernés.

Les cas M renvoient au [cahier de recette](missions.md). Pour clore un lot, relier chaque critère à une preuve contrôlée par une personne ou un intervenant distinct de l’auteur, conserver les réserves et vérifier l’absence de dépense ou d’action hors mandat. Une dérogation ne transforme pas un test non exécuté en succès. Les dépendances ne donnent aucun droit de connexion, d’invitation externe, de modification de production ou de publication. Les invitations internes d’experts suivent D10.

### Travaux parallèles après le LOT-01

Le 1er janvier 2027, base commune `4ebad7e`. La copie d’intégration est `/home/localeo/Projets/Localeo/localeo-projet`, branche `docs/organisation-agentique-localeo`. Pour les lots 02 et 03, les espaces isolés ont été préparés dans `/home/localeo/Projets/Localeo-worktrees/oa-02/localeo-projet` et `/home/localeo/Projets/Localeo-worktrees/oa-03/localeo-projet`, branches `docs/oa-02-4ebad7e` et `docs/oa-03-4ebad7e`. Les documents de revue ont été consolidés directement dans la copie d’intégration. Ces deux lots sont documentaires, sans build, port ni base. Le LOT-11 a sa propre [fiche de recette](recette-lot-11.md). Le dépôt privé `localeo-ai` contient le code du LOT-11 à la révision `be8ecc861783`. Les documents des trois lots sont regroupés dans ce dossier.

**Revue du 1er janvier 2027** — Pour chaque lot, un intervenant Codex distinct de l’auteur a examiné les résultats et extraits transmis. Il n’a pas réexécuté les tests ni relu l’intégralité des fichiers. Les avis favorables portent sur les critères ci-dessous dans le périmètre documentaire ou simulé. Aucun achat, accès métier, lancement d’agent par la console ni publication externe lors de ces essais.

## LOT-01

**Audit des agents et skills existants** — Établir la base de comparaison et les inconnues avant toute création.

[Inventaire du LOT-01 et matrice des écarts](../../comptes-rendus/audits/codex/lot-01-agents-skills-2027-01-01.md) · Base `1f54fa3` · 1er janvier 2027.

Codex a réalisé l’inventaire pour AG-01 Orkéo — Directeur des opérations IA et AG-41 Méméo — Responsable des connaissances. Un second intervenant a contrôlé les preuves et les deux critères. Les six profils et treize skills sont retrouvés. Cinq responsabilités disposent d’un profil ciblé, 26 sont partiellement couvertes et 13 restent à outiller. M01 et M12 restent à qualifier en situation réelle. L’activation des agents, les quotas et l’exécution continue restent hors du verdict d’inventaire.

- [x] OA-01.1 — Recenser les six profils documentés, leurs droits et leur portée depuis chacun des dépôts.
- [x] OA-01.2 — Rapprocher méthodes existantes, hooks, contrôles et sources de chaque responsabilité cible.
- [x] OA-01.3 — Qualifier le mode de connexion et les limites observables sans extraire d’identifiant.

**Critères d’acceptation**

- CA-01.1 — Les six profils sont retrouvés ou tout écart est expliqué.
- CA-01.2 — Chaque rôle est classé couvert, partiel ou manquant. Les accès et quotas invérifiables restent inconnus.

**Preuves attendues** — Inventaire versionné et matrice des écarts. Aucun secret ni changement de configuration.

## LOT-02

**Architecture et gouvernance agentique** — Fixer les frontières de décision, d’accès et de contrôle.

AG-01 avec AG-20 et AG-42. Cas de référence M03, M08, M12.

[Matrice des 44 responsabilités et simulations G01 à G04](gouvernance.md) · Codex pour AG-01 Orkéo — Directeur des opérations IA. CA-02.1 et CA-02.2 satisfaits sur pièces. Les 44 entrées concordent avec le catalogue, avec un responsable et une limite par rôle. G02 écarte l’auto-revue et G04 suspend sans achat. La pertinence de chaque attribution et le contrôle automatique des droits restent à éprouver.

- [x] OA-02.1 — Affecter les responsabilités et identifier les cumuls incompatibles avec une revue indépendante.
- [x] OA-02.2 — Définir l’arrêt, le mandat et les règles de transmission pour chaque type de mission.
- [x] OA-02.3 — Éprouver le refus d’accès, le conflit d’avis et la suspension sur quota.

**Critères d’acceptation**

- CA-02.1 — Les 44 rôles ont chacun un responsable de restitution et une limite.
- CA-02.2 — Une simulation de revue par l’auteur est refusée comme preuve indépendante. Un quota épuisé ne déclenche aucun achat.

**Preuves attendues** — Matrice des autorisations, décisions tracées et résultats des simulations.

## LOT-03

**Référentiels de connaissances** — Permettre une réponse sourcée sans dupliquer les documents existants.

AG-41 avec AG-03 et AG-43. Cas de référence M04, M08, M11.

[Index des sources, lacunes et exercices M04, M08, M11](connaissances.md) · Codex pour AG-41 Méméo — Responsable des connaissances. CA-03.1 et CA-03.2 satisfaits sur pièces. Huit entrées couvrent les six directions. L’exercice E92 conserve l’incertitude de production et M11 écarte les données privées. Les accès ERP, le corpus social et le filtrage effectif restent à qualifier.

- [x] OA-03.1 — Indexer les sources métier, produit, techniques, exploitation et communication.
- [x] OA-03.2 — Attribuer audience, propriétaire, version et règle de rafraîchissement aux sources prioritaires.
- [x] OA-03.3 — Qualifier les lacunes terrain et les divergences entre roadmap, guide et version déployée.

**Critères d’acceptation**

- CA-03.1 — Chaque direction dispose d’une entrée de référence ou d’une lacune attribuée.
- CA-03.2 — Sur une contradiction volontaire, les versions sont citées et l’incertitude est conservée. Le corpus éditorial exclut les données privées.

**Preuves attendues** — Index commenté, liste de lacunes et cas de contradiction documenté.

## LOT-04

**Orchestrateur et catalogue des missions** — Passer de la demande en langage naturel au résultat attendu.

AG-01 avec AG-10. Cas de référence M01, M03, M12.

[Table de routage et délégation](routage.md) · Codex pour AG-01 Orkéo — Directeur des opérations IA et AG-10 Pilotéo — Responsable de réalisation. Bases `localeo-projet` à `edf9d40` et `localeo-ai` à `be8ecc8`. Simulations locales uniquement.

[Trois traces anonymisées et note de reprise](recette-lot-04.md) · CA-04.1 et CA-04.2 satisfaits en simulation hors ligne, après revue indépendante sur pièces. Les 22 tests ont réussi. Les 21 cas sont accessibles par identifiant. La reconnaissance de formulations libres reste limitée aux exemples de M01, M02, M03 et M12. Aucun moteur ni agent connecté.

- [x] OA-04.1 — Associer les cas M01 à M21 à leur responsable, au périmètre et au dernier acte permis.
- [x] OA-04.2 — Prévoir la délégation explicite, le séquencement si capacité réduite et la restitution des avis manquants.
- [x] OA-04.3 — Tester la reprise sur changement de version et l’arrêt sans écriture.

**Critères d’acceptation**

- CA-04.1 — Une conversation simple reste individuelle. Une demande de challenge préserve les avis séparés.
- CA-04.2 — En reprise, seules les conclusions affectées sont réexaminées. Aucun acte à effet de bord n’est rejoué sans vérification.

**Preuves attendues** — Table de routage, traces anonymisées de trois missions et note de reprise.

## LOT-05

**Équipe Produit et Innovation** — Passer de la discussion à une expression de besoin sur décision du demandeur.

AG-02 avec AG-03 à AG-09. Cas de référence M01, M02, M03, M04.

[Méthode de l’équipe Produit et essais](equipe-produit.md) · [Comparatif](../../../ateliers/ateliers-metier/retour-familles/2027-01-01/synthese.md) · [Registre des objections](../../../ateliers/ateliers-metier/retour-familles/2027-01-01/compte-rendu.md) · [Besoin témoin](../../../ateliers/ateliers-metier/retour-familles/2027-01-01/expression-besoin.md)

Codex pour AG-02 Prodéo — Directeur produit et AG-03 Métio — Expert métier, le 1er janvier 2027, base documentaire `dd0d53f`. Avis indépendant favorable sur pièces pour CA-05.1 et CA-05.2. Les trois pistes sont comparées selon sept critères communs. Les objections et les choix ouverts sont conservés. Une consigne M04 distincte a servi à la formalisation témoin. Le texte libre de cette consigne reste à qualifier. Aucune validation terrain, décision produit ou spécification détaillée.

- [x] OA-05.1 — Préparer les angles Animation, B2B, B2C et produit à partir des sources retenues.
- [x] OA-05.2 — Distinguer atelier libre, challenge indépendant et consolidation métier.
- [x] OA-05.3 — Essayer un cas de fidélisation jusqu’au besoin formalisé, avec objection commerciale.

**Critères d’acceptation**

- CA-05.1 — Trois pistes sont comparées selon les mêmes critères. Les hypothèses terrain sont signalées.
- CA-05.2 — Les avis contradictoires subsistent dans la synthèse. Seule la demande de formalisation produit les exigences, sans SFD anticipée.

**Preuves attendues** — Comparatif, registre des objections et expression de besoin témoin.

## LOT-06

**Factory de développement** — Relier le besoin validé au code, à la revue et à la recette dans les cycles existants.

AG-10 avec AG-11 à AG-25. Cas de référence M05, M06, M07, M20.

- [ ] OA-06.1 — Définir les remises fonctionnel, UX, QA et architecture sur une évolution représentative.
- [ ] OA-06.2 — Préparer la spécialisation front et back, les contrats partagés et l’isolation des ressources selon la [convention WSL et worktrees](../sources-wsl.md).
- [ ] OA-06.3 — Organiser les revues indépendantes, la correction, la contre-vérification et le bilan de livraison.

**Critères d’acceptation**

- CA-06.1 — Chaque critère a une preuve, un écart ou un statut non exécuté. Deux lots concurrents en écriture dans un même dépôt ont des worktrees, branches et sorties distincts. Leur intégration est vérifiée sans changement de branche dans la copie partagée.
- CA-06.2 — Les revues code, performance et sécurité sont traçables. Un correctif isolé suit le cycle court et aucun déploiement ne découle de la recette.

**Preuves attendues** — Matrice de traçabilité, revue d’un défaut témoin, procès-verbal et impacts sur les guides.

## LOT-07

**Communication pour l’équipe Localéo** — Fournir des contenus exploitables avec une séparation claire des accès.

AG-36 avec AG-37 à AG-40 et AG-44. Cas de référence M11, M12.

- [ ] OA-07.1 — Sélectionner le corpus partageable et consigner les droits sur les visuels.
- [ ] OA-07.2 — Tracer le brief d’un membre de l’équipe, la commande par la direction et la remise des seuls livrables approuvés.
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

AG-42 avec AG-41, AG-43 et la direction. Cas de référence M01 à M21.

- [ ] OA-10.1 — Définir dès les premiers lots un jeu de référence versionné avec cas nominaux et refus.
- [ ] OA-10.2 — Rejouer les vingt et un scénarios après évolution des profils et qualifier les écarts.
- [ ] OA-10.3 — Comparer qualité, consommation observable et indépendance avant de séparer ou regrouper des profils.

**Critères d’acceptation**

- CA-10.1 — Les vingt et un cas ont un verdict et un responsable. Un contrôle absent n’est jamais compté conforme.
- CA-10.2 — Chaque écart critique a une correction attendue et un cas à rejouer. La direction statue capacité par capacité.

**Preuves attendues** — Bilan comparatif, écarts priorisés et décision de mise à disposition par capacité.

## LOT-11

**Console personnelle et SQLite**

AG-10 avec AG-12, AG-13, AG-16 et AG-17. Cas de référence M13, M14, M17.

[Recette de la console et preuves M13, M14, M17](recette-lot-11.md) · Codex pour AG-10 Pilotéo — Responsable de réalisation. Douze tests réussis, deux largeurs d’écran et redémarrage du serveur vérifiés. CA-11.1 et CA-11.2 satisfaits dans la démo locale. Même mandat, arrêt sans mission, confirmation unique et reprise vérifiée. Le petit écran est simulé. Aucune exécution IA.

- [x] OA-11.1 — Préparer le projet indépendant, son accès personnel et la séparation démonstration/exécution.
- [x] OA-11.2 — Définir le modèle SQLite local, les migrations et la restauration sur données fictives.
- [x] OA-11.3 — Construire la vue mixte, les trois modes, la fiche de mission et les décisions simulées selon la [fiche de démarrage](demarrage-localeo-ai.md).

**Critères d’acceptation**

- CA-11.1 — Les trois entrées produisent un même mandat. Arrêt sans mission et confirmation unique survivent à la réouverture.
- CA-11.2 — La démonstration fonctionne sans compte externe, CLI, microphone, e-mail ou écriture dans les dépôts applicatifs.

**Preuves attendues** — Parcours ordinateur et mobile, restauration sur une copie et journal des transitions.

## LOT-12

**Exécution personnelle et reprise**

AG-13 avec AG-01, AG-20 et AG-32. Cas de référence M12, M14, M17, M20.

- [x] OA-12.1 — Qualifier les capacités de la session sur le forfait existant, les limites et le déclenchement permis.
- [x] OA-12.2 — Lier une commande confirmée à sa révision, aux droits, au répertoire de travail et à ses preuves.
- [x] OA-12.3 — Tester commande supervisée, arrêt, incident, changement de révision et absence de moteur.

**Critères d’acceptation**

- CA-12.1 — Une session invalide ou un mandat périmé bloque le départ. Aucun relais de commande libre pour un tiers.
- CA-12.2 — Après interruption, une seule prise en charge est reconnue et un résultat incertain impose une vérification.

**Preuves attendues** — Matrice des capacités, trace minimisée et essai de reprise sans achat.

**Recette du 1er janvier 2027** — [Matrice, trace du CLI et reprise](recette-lot-12.md). CA-12.1 et CA-12.2 satisfaits pour une commande N1 prédéfinie sur données fictives. Un appel réel, 38 tests hors ligne réussis et revue indépendante sur pièces. Arrêt et incident vérifiés sur moteurs de test. L’usage d’équipe et le fonctionnement continu restent hors périmètre.

## LOT-13

**Réunions et invitations autonomes**

AG-01 avec AG-02, AG-04 à AG-06 et AG-44. Cas de référence M02, M03, M15, M16.

- [x] OA-13.1 — Gérer entretien, table ronde et réunion déléguée avec un fil commun et des avis indépendants quand ils sont demandés.
- [x] OA-13.2 — Arbitrer les demandes, permettre interruption, réaction citée et invitation ciblée sans accord préalable.
- [x] OA-13.3 — Restituer motifs des invitations, points non traités, positions, conclusion et décisions attendues.

**Critères d’acceptation**

- CA-13.1 — La direction interrompt à tout moment. Orkéo reprend le bon tour et le même expert ne rejoint la séance qu’une fois.
- CA-13.2 — Un invité ne reçoit que le contexte autorisé. La clôture ne crée aucune mission. Distinguer simulation et essai effectif avec LOT-12.

**Preuves attendues** — Chronologie de M15 et M16, cas sans invité pertinent et compte rendu.

**Recette du 1er janvier 2027** — [Chronologie M15 et M16, avis séparés et compte rendu](recette-lot-13.md). CA-13.1 et CA-13.2 satisfaits sur les cas témoins. 53 tests hors ligne réussis, trois consultations individuelles du CLI et revue indépendante sur pièces. Animation et réactions libres simulées, aucune mission à la clôture.

## LOT-14

**Interaction vocale**

AG-12 avec AG-01, AG-20 et AG-44. Cas de référence M13, M15, M16.

- [ ] OA-14.1 — Comparer les moyens de captation, transcription et lecture compatibles avec D04 et la machine cible.
- [ ] OA-14.2 — Prévoir les états du micro, la correction du texte, les voix distinctes si disponibles et la priorité de la direction.
- [ ] OA-14.3 — Tester le passage au clavier, le refus de microphone, la coupure de lecture et la reprise sur le même fil.

**Critères d’acceptation**

- CA-14.1 — Une interruption arrête la lecture et conserve le tour. Une transcription incertaine ne vaut jamais autorisation.
- CA-14.2 — Documenter les capacités réellement testées, les traitements de données et les latences mesurées. Aucun repli payant.

**Preuves attendues** — Essais sur poste cible, mode dégradé et preuve de la politique de conservation.

## LOT-15

**Service continu, alertes et propositions**

AG-32 avec AG-01, AG-31 et AG-42. Cas de référence M10, M18, M19, M21.

- [ ] OA-15.1 — Préparer démarrage, surveillance, reprise SQLite et réaffectation contrôlée sur le mini-PC.
- [ ] OA-15.2 — Router les sollicitations vers e-mail ou PR et configurer briefing quotidien, relances et dédoublonnage.
- [ ] OA-15.3 — Séparer propositions, approbations de missions et validation des changements de compétences ou d’instructions.

**Critères d’acceptation**

- CA-15.1 — Une panne ou un quota indisponible reste visible. Une décision en attente ne bloque que ses dépendances.
- CA-15.2 — Une réponse arrête les rappels. Aucun changement de skill ni démarrage de mission par simple suggestion.

**Preuves attendues** — Chronologie de panne, briefing fictif, relances neutralisées et comparaison des versions approuvées.
