# Backlog du programme interne

[Programme](README.md) · [Plan de création des agents et des skills](plan-agents.md) · [Conception](conception.md) · [Cas de recette](missions.md)

**Objectif prioritaire** — Constituer dans `localeo-projet` une équipe que la direction peut solliciter avec Codex CLI, console arrêtée. La première preuve attendue est un échange avec Léo — Directeur des opérations IA, puis, sur demande, une expression de besoin sourcée par Métio — Expert métier. Le pilote `localeo-ai` présente ces profils et exécute les consultations confirmées.

**Point de reprise · 2 janvier 2027** — Les 44 profils et les 52 skills affectés sont [installés](installation-44.md). Le [rapport de recette](recette-44.md) détaille les 44 appels individuels et le cas des deux marchés. Le pilote de lecture est réservé à la direction sur cas fictifs. D11 reprend son régime habituel. Rejouer les sept contrôles prioritaires, compléter les sept autres et organiser la recette du groupe Produit sur un besoin commun. L’exploitation continue et les connexions réelles restent ouvertes.

**LOT-06 · 2 janvier 2027** — Le [mandat de développement personnel](mandat-developpement.md) couvre le correctif et l’évolution jusqu’aux PR en brouillon. Une validation initiale, puis arbitrage des choix structurants. Recette sur dépôts fictifs avec consultations et commits locaux réels. La qualification sur produit, la publication réelle par la console et la CI restent à vérifier.

## Ordonnancement proposé

1. **Acquis · LOT-01 à LOT-03.** Conserver l’inventaire, les limites d’autorité et les sources. Les six profils Codex et les treize skills existants sont le point de départ.
2. **Équipe · LOT-04 à LOT-09.** Créer les profils et les skills par métier, les exercer sans console et vérifier les refus. Commencer par Léo, Métio et Méméo, puis les avis indépendants Produit. Enchaîner avec la Factory et les autres directions. Voir [les livrables et essais par profil](plan-agents.md).
3. **Qualification · LOT-10.** Contrôler les versions et les preuves hors console. La direction arrête la liste des capacités admises et les exclusions motivées. Un agent manquant reste à créer. Un écran ou une réponse simulée ne vaut aucune preuve d’exécution.
4. **Console · LOT-11 à LOT-15.** Après qualification, intégrer les références approuvées, exécuter les mandats, animer les réunions, puis reprendre la voix et le service continu. Rejouer les scénarios d’intégration à chaque étape selon le [contrat de la console](demarrage-localeo-ai.md#pilotage-des-agents-qualifiés).

## Calendrier indicatif sur quinze jours

Les quinze lots gardent leurs identifiants. Le calendrier ci-dessous rappelle le séquencement initial. La mission exceptionnelle du 2 janvier a accéléré la création des profils jusqu’au LOT-09. Les contrôles de qualification et de raccordement conservent leurs dépendances.

| Période | Travail dans `localeo-projet` | Résultat observable |
|---|---|---|
| J1 à J2 | LOT-04 · Appliquer les 44 affectations validées et préparer les limites par agent. Préparer les cas de référence du LOT-10. | Arbitrages consignés, rôles manquants et désaccords visibles. |
| J3 à J5 | LOT-04 · Présenter les instructions et les skills de Léo, de Métio et de Méméo. Après accord sur chaque texte, créer les fichiers et vérifier leur chargement. | Trois profils identifiables, versionnés et testables sans interface. |
| J6 à J7 | LOT-04 · Tester l’échange libre, la formalisation explicite, le refus et la reprise sur un sujet inédit. | Avis indépendant sur les traces, corrections soumises à validation si nécessaire. |
| J8 à J11 | LOT-05 · Soumettre puis constituer les profils Produit, Animation, B2B et B2C avec leurs compétences. | Avis séparés sur une même question, sources et incertitudes visibles. |
| J12 à J14 | LOT-05 · Rejouer M01 à M04, y compris le cas de fidélisation, puis changer le besoin et retirer un expert. | Synthèse avec avis minoritaire ou manquant, expression de besoin sur commande uniquement. |
| J15 | Examiner les preuves des sept premiers agents. Préparer les priorités des LOT-06 à LOT-09. | Décision par capacité, écarts, responsable et prochain essai. La console attend le LOT-10. |

Un retard d’approbation décale le travail dépendant. Aucune échéance ne vaut accord. La direction peut poursuivre la préparation des sources et des cas de test indépendants.

## État des quinze lots

L’ancien périmètre comptait huit lots terminés et 24 tâches cochées sur 45. Les tâches et recettes d’origine sont conservées. Les lots 04, 05 et 11 à 13 sont rouverts pour les livrables supplémentaires. Le pilote vocal du LOT-14 est raccordé au portefeuille. La recette humaine reste ouverte. Le tableau fait foi pour le programme interne, distinct de la roadmap produit. Les pilotes indiquent les responsabilités cibles, sans présumer qu’un agent est déjà disponible.

| Lot | Priorité | Dépendances pour la suite | Pilote | Statut |
|---|---|---|---|---|
| [LOT-01 · Audit des agents et skills existants](#lot-01) | P0 | Aucune | AG-01 | Terminé |
| [LOT-02 · Architecture et gouvernance agentique](#lot-02) | P0 | LOT-01 | AG-01 | Terminé |
| [LOT-03 · Référentiels de connaissances](#lot-03) | P0 | LOT-01 | AG-41 | Terminé |
| [LOT-04 · Léo, Métio et leurs skills](#lot-04) | P0 | LOT-02, LOT-03 | AG-01 | En revue · trois intervenants sur le cas inédit |
| [LOT-05 · Agents Produit et Innovation](#lot-05) | P0 | LOT-04 | AG-02 | En cours · sept essais individuels, débat à rejouer |
| [LOT-06 · Factory de développement](#lot-06) | P1 | LOT-05 | AG-10 | Réalisé en pilote · deux parcours fictifs, transport GitHub simulé |
| [LOT-07 · Communication pour l’équipe Localéo](#lot-07) | P1 | LOT-05 | AG-36 | En cours · cinq essais, relecture humaine à prévoir |
| [LOT-08 · Expertise back-office](#lot-08) | P1 | LOT-05 | AG-26 | En cours · cinq essais sans lecture réelle |
| [LOT-09 · Supervision fonctionnelle et technique](#lot-09) | P1 | LOT-05, LOT-08 pour les données métier | AG-33 | En cours · cinq essais sur signaux fictifs |
| [LOT-10 · Qualification des agents hors console](#lot-10) | P1 | LOT-04 à LOT-09 pour le bilan | AG-42 | En revue · 44 reçus, sept réserves prioritaires et sept compléments |
| [LOT-11 · Console personnelle, catalogue et SQLite](#lot-11) | P2 | LOT-10 | AG-10 | En revue · portefeuille et annuaire personnels |
| [LOT-12 · Exécution des profils et reprise](#lot-12) | P2 | LOT-11 | AG-13 | En revue · consultations réelles et reprise contrôlée |
| [LOT-13 · Réunions des experts](#lot-13) | P2 | LOT-12 | AG-01 | En cours · animation et arbitrage à confirmer en groupe réel |
| [LOT-14 · Interaction vocale](#lot-14) | P3 | LOT-13 | AG-12 | En revue · essai synthétique, micro réel à vérifier |
| [LOT-15 · Service continu, alertes et propositions](#lot-15) | P3 | LOT-12, LOT-13 | AG-32 | À faire |

## Suivi et clôture

La [matrice du pilote](recette-44.md#suivi-des-21-scénarios) précise les scénarios partiels et leurs responsables. Le passage au pilote ne vaut pas clôture des lots. Les consultations des trois intervenants de OA-04.6 sont des processus isolés avec profil et skills transmis par le moteur. L’appel natif entre sous-agents n’est pas établi. Le même cas a été relu dans le navigateur sans répéter la génération. OA-12.4 reste ouvert pour une comparaison complète des deux parcours. Les tours vocaux testés avec doubles doivent encore être rejoués avec le microphone de la direction.


« Rouvert » conserve les preuves du périmètre initial et appelle une nouvelle recette. « En pause » conserve les travaux en cours jusqu’à satisfaction des dépendances. Les cases cochées historiques ne valident pas les critères ajoutés.

Conserver les identifiants OA même si une tâche est reformulée. À la prise en charge, préciser périmètre, responsable effectif et références des sources. Passer de « À faire » à « En cours », « Bloqué » ou « En revue », puis « Terminé » sur examen des preuves. En cas de blocage, indiquer ce qui manque et le prochain geste. Une dépendance partielle ne suspend que les travaux concernés.

Les cas M renvoient au [cahier de recette](missions.md). Pour clore un lot, relier chaque critère à une preuve contrôlée par une personne ou un intervenant distinct de l’auteur, conserver les réserves et vérifier l’absence de dépense ou d’action hors mandat. Une dérogation ne transforme pas un test non exécuté en succès. Les dépendances ne donnent aucun droit de connexion, d’invitation externe, de modification de production ou de publication. Les invitations internes d’experts suivent D10.

### Travaux parallèles après le LOT-01

Le 1er janvier 2027, base commune `4ebad7e`. La copie d’intégration est `/home/localeo/Projets/Localeo/localeo-projet`, branche `docs/organisation-agentique-localeo`. Pour les lots 02 et 03, les espaces isolés ont été préparés dans `/home/localeo/Projets/Localeo-worktrees/oa-02/localeo-projet` et `/home/localeo/Projets/Localeo-worktrees/oa-03/localeo-projet`, branches `docs/oa-02-4ebad7e` et `docs/oa-03-4ebad7e`. Les documents de revue ont été consolidés directement dans la copie d’intégration. Ces deux lots sont documentaires, sans build, port ni base. Le LOT-11 a sa propre [fiche de recette](recette-lot-11.md). Le dépôt privé `localeo-ai` contient le code du LOT-11 à la révision `be8ecc861783`. Les documents des trois lots sont regroupés dans ce dossier.

**Revue du 1er janvier 2027** — Pour chaque lot, un intervenant Codex distinct de l’auteur a examiné les résultats et extraits transmis. Il n’a pas réexécuté les tests ni relu l’intégralité des fichiers. Les avis favorables portent sur les critères ci-dessous dans le périmètre documentaire ou simulé. Aucun achat, accès métier, lancement d’agent par la console ni publication externe lors de ces essais.

## LOT-01

**Audit des agents et skills existants** — Établir la base de comparaison et les inconnues avant toute création.

[Inventaire du LOT-01 et matrice des écarts](../../comptes-rendus/audits/codex/lot-01-agents-skills-2027-01-01.md) · Base `1f54fa3` · 1er janvier 2027.

Codex a réalisé l’inventaire pour AG-01 Léo — Directeur des opérations IA et AG-41 Méméo — Responsable des connaissances. Un second intervenant a contrôlé les preuves et les deux critères. Les six profils et treize skills sont retrouvés. Cinq responsabilités disposent d’un profil ciblé, 26 sont partiellement couvertes et 13 restent à outiller. M01 et M12 restent à qualifier en situation réelle. L’activation des agents, les quotas et l’exécution continue restent hors du verdict d’inventaire.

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

[Matrice des 44 responsabilités et simulations G01 à G04](gouvernance.md) · Codex pour AG-01 Léo — Directeur des opérations IA. CA-02.1 et CA-02.2 satisfaits sur pièces. Les 44 entrées concordent avec le catalogue, avec un responsable et une limite par rôle. G02 écarte l’auto-revue et G04 suspend sans achat. La pertinence de chaque attribution et le contrôle automatique des droits restent à éprouver.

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

**Léo, Métio et leurs skills** — Créer le binôme qui passe de la discussion au besoin sourcé, en conservant le catalogue des missions.

AG-01 avec AG-03, AG-10 et AG-41. Cas de référence M01, M03, M04, M12. Les spécialistes indisponibles restent signalés jusqu’au LOT-05.

[Table de routage et délégation](routage.md) · Codex pour AG-01 Léo — Directeur des opérations IA et AG-10 Pilotéo — Responsable de réalisation. Bases `localeo-projet` à `edf9d40` et `localeo-ai` à `be8ecc8`. Simulations locales uniquement.

[Trois traces anonymisées et note de reprise](recette-lot-04.md) · CA-04.1 et CA-04.2 satisfaits en simulation hors ligne, après revue indépendante sur pièces. Les 22 tests ont réussi. Les 21 cas sont accessibles par identifiant. La reconnaissance de formulations libres reste limitée aux exemples de M01, M02, M03 et M12. Aucun moteur ni agent connecté.

- [x] OA-04.1 — Associer les cas M01 à M21 à leur responsable, au périmètre et au dernier acte permis.
- [x] OA-04.2 — Prévoir la délégation explicite, le séquencement si capacité réduite et la restitution des avis manquants.
- [x] OA-04.3 — Tester la reprise sur changement de version et l’arrêt sans écriture.
- [x] OA-04.4 — [Organisation validée](README.md#identité-de-léo) et [correspondance des 44 agents](plan-agents.md) consignées. La direction retient un profil par agent, avec des skills partagés.
- [x] OA-04.5 — Présenter pour validation les instructions, compétences, droits et tests de Léo (AG-01), Métio (AG-03) et Méméo (AG-41). Créer les fichiers approuvés dans `localeo-projet` et relier chaque rôle à ses sources.
- [x] OA-04.6 — Vérifier dans Codex CLI, console arrêtée, l’appel de Léo puis de Métio sur un cas inédit et la vérification d’une source contradictoire par Méméo. Conserver les preuves d’identification, de transmission et d’arrêt.

**Critères d’acceptation**

- CA-04.1 — Une conversation simple reste individuelle. Une demande de challenge préserve les avis séparés.
- CA-04.2 — En reprise, seules les conclusions affectées sont réexaminées. Aucun acte à effet de bord n’est rejoué sans vérification.
- CA-04.3 — Les trois profils et leurs skills sont identifiés par version et réellement sollicités. L’échange libre ne crée rien. Sur ordre de formalisation, Métio produit le besoin sourcé, Léo restitue les questions ouvertes. Une indisponibilité est signalée.

**Preuves attendues** — Table de routage, traces anonymisées de trois missions et note de reprise. Décisions de la direction, références des fichiers et traces distinctes des trois agents.

## LOT-05

**Équipe Produit et Innovation** — Passer de la discussion à une expression de besoin sur décision du demandeur.

AG-02 avec AG-03 à AG-09. Cas de référence M01, M02, M03, M04.

[Méthode de l’équipe Produit et essais](equipe-produit.md) · [Comparatif](../../../ateliers/ateliers-metier/retour-familles/2027-01-01/synthese.md) · [Registre des objections](../../../ateliers/ateliers-metier/retour-familles/2027-01-01/compte-rendu.md) · [Besoin témoin](../../../ateliers/ateliers-metier/retour-familles/2027-01-01/expression-besoin.md)

Codex pour AG-02 Prodéo — Directeur produit et AG-03 Métio — Expert métier, le 1er janvier 2027, base documentaire `dd0d53f`. Avis indépendant favorable sur pièces pour CA-05.1 et CA-05.2. Les trois pistes sont comparées selon sept critères communs. Les objections et les choix ouverts sont conservés. Une consigne M04 distincte a servi à la formalisation témoin. Le texte libre de cette consigne reste à qualifier. Aucune validation terrain, décision produit ou spécification détaillée.

- [x] OA-05.1 — Préparer les angles Animation, B2B, B2C et produit à partir des sources retenues.
- [x] OA-05.2 — Distinguer atelier libre, challenge indépendant et consolidation métier.
- [x] OA-05.3 — Essayer un cas de fidélisation jusqu’au besoin formalisé, avec objection commerciale.
- [x] OA-05.4 — Installer Prodéo, Animéo, Bizéo et Conso, puis Uséo, Éconéo et Veilléo avec leurs skills. Voir les [preuves de configuration](installation-44.md).
- [ ] OA-05.5 — Obtenir des avis séparés d’Animéo, Bizéo et Conso sur la même version. Comparer avec un cas inédit, un refus et une expertise absente.

**Critères d’acceptation**

- CA-05.1 — Trois pistes sont comparées selon les mêmes critères. Les hypothèses terrain sont signalées.
- CA-05.2 — Les avis contradictoires subsistent dans la synthèse. Seule la demande de formalisation produit les exigences, sans SFD anticipée.
- CA-05.3 — Les avis initiaux sont attribuables à des exécutions distinctes. Léo préserve les objections et propose d’approfondir. Métio formalise sur demande. Aucun débat ne lance la Factory.

**Preuves attendues** — Comparatif, registre des objections et expression de besoin témoin. Révisions, essais de chaque profil et synthèse comparée aux avis initiaux.

## LOT-06

**Factory de développement** — Relier le besoin validé au code, à la revue et à la recette dans les cycles existants.

AG-10 avec AG-11 à AG-25. Cas de référence M05, M06, M07, M20.

- [x] OA-06.1 — Définir les remises fonctionnel, UX, QA et architecture sur une évolution représentative.
- [x] OA-06.2 — Préparer la spécialisation front et back, les contrats partagés et l’isolation des ressources selon la [convention WSL et worktrees](../sources-wsl.md).
- [x] OA-06.3 — Organiser les revues indépendantes, la correction, la contre-vérification et le bilan de livraison.
- [x] OA-06.4 — Créer ou réutiliser les profils AG-10 à AG-25 et AG-42 à AG-44 et leurs skills.

**Critères d’acceptation**

- CA-06.1 — Chaque critère a une preuve, un écart ou un statut non exécuté. Deux lots concurrents en écriture dans un même dépôt ont des worktrees, branches et sorties distincts. Leur intégration est vérifiée sans changement de branche dans la copie partagée.
- CA-06.2 — Les revues code, performance et sécurité sont traçables. Un correctif isolé suit le cycle court et aucun déploiement ne découle de la recette.
- CA-06.3 — Une évolution témoin passe de Métio à Fonctio et Designéo, puis à Archéo, Backéo et Frontéo. Les avis de Codéo, Perféo et Sécuréo sont indépendants des auteurs. Fusion sur main et déploiement d’une branche sur TEST restent exclus.

**Preuves** — [Mandat de développement et procès-verbal](mandat-developpement.md). Les remises, le parallélisme, les contrôles, les avis, le recontrôle après correction et les refus sont testés. Deux cas ont utilisé Codex CLI. La correction après revue et les incidents de publication ont utilisé des réponses simulées. Les preuves sur produit, le contrôle d’une PR réelle et la recette sur TEST restent ouverts. La direction choisira elle-même le premier périmètre produit.

## LOT-07

**Communication pour l’équipe Localéo** — Fournir des contenus exploitables avec une séparation claire des accès.

AG-36 avec AG-37 à AG-40 et AG-44. Cas de référence M11, M12.

- [ ] OA-07.1 — Sélectionner le corpus partageable et consigner les droits sur les visuels.
- [ ] OA-07.2 — Tracer le brief d’un membre de l’équipe, la commande par la direction et la remise des seuls livrables approuvés.
- [ ] OA-07.3 — Faire relire deux variantes de campagne sur données fictives et recueillir l’avis de Delphine lors d’un essai autorisé.
- [ ] OA-07.4 — Les cinq profils AG-36 à AG-40 sont installés avec leurs skills. Exercer les cinq responsabilités sur un brief partageable et contrôler l’absence de publication.

**Critères d’acceptation**

- CA-07.1 — Le parcours retenu respecte les capacités de chaque compte sans transfert de session ou abonnement supplémentaire.
- CA-07.2 — Les brouillons distinguent offre disponible et projet futur. Aucun accès aux données internes ni publication automatique.
- CA-07.3 — Le brief ne déclenche aucun travail sans commande de la direction. Coméo restitue les variantes par canal, les droits à vérifier et les contenus réservés à une validation humaine.

**Preuves attendues** — Inventaire partageable, brouillons et compte rendu du test. Un essai humain non réalisé reste explicitement ouvert. Révision et trace de remise sans publication.

## LOT-08

**Expertise back-office** — Répondre sur les règles et les dossiers en respectant les habilitations.

AG-26 avec AG-27 à AG-30 et AG-44. Cas de référence M08, M09.

- [ ] OA-08.1 — Cartographier guides, versions et procédures ERP.
- [ ] OA-08.2 — Spécifier les lectures minimales, le filtrage par identité et l’audit des consultations.
- [ ] OA-08.3 — Tester dossier identifié, ambiguïté, donnée ancienne, refus et indicateur agrégé.
- [ ] OA-08.4 — Les cinq profils AG-26 à AG-30 sont installés avec leurs skills. Séparer la recherche documentaire des lectures de dossiers et tester chaque habilitation sur données fictives.

**Critères d’acceptation**

- CA-08.1 — Une référence documentaire seule ne justifie jamais un statut client réel.
- CA-08.2 — Les variantes refus et homonymie ne divulguent aucune information. Le calcul du cas témoin retrouve six activations uniques.
- CA-08.3 — Buro cite une procédure sans consultation de dossier. Clientéo et Contractéo refusent les dossiers ambigus ou non autorisés. Aucune écriture métier.

**Preuves attendues** — Matrice sources et droits, résultats anonymisés et définition des indicateurs. Révisions et traces de réponses et de refus par profil.

## LOT-09

**Supervision fonctionnelle et technique** — Séparer alerte déterministe, interprétation métier et diagnostic.

AG-33 avec AG-31 à AG-35. Cas de référence M10, M12.

- [ ] OA-09.1 — Relier les signaux aux procédures existantes et attribuer les seuils non définis.
- [ ] OA-09.2 — Définir le bulletin avec fraîcheur, couverture et impact métier.
- [ ] OA-09.3 — Simuler un incident, un fournisseur indisponible et une interruption IA sans relance automatique.
- [ ] OA-09.4 — Les cinq profils AG-31 à AG-35 sont installés avec leurs skills. Exercer surveillance, diagnostic et escalade sur signaux fictifs.

**Critères d’acceptation**

- CA-09.1 — Une absence de mesure reste inconnue. Un retard technique seul ne prouve pas une cause métier.
- CA-09.2 — Le signal critique demeure visible sans IA. La fiche de reprise contient une preuve de rétablissement attendue.
- CA-09.3 — Vigiléo distingue l’écart métier du diagnostic technique d’Opséo. Une mesure absente est signalée et aucun incident ne déclenche une intervention hors mandat.

**Preuves attendues** — Bulletin fictif, fiche incident et trace du mode dégradé. Les lectures de données réelles dépendent du contrôle des droits du LOT-08. Révisions, bulletin attribué et trace de transmission du cas d’incident.

## LOT-10

**Qualification hors console et amélioration continue** — Décider quelles capacités peuvent être utilisées et quelles spécialisations conserver.

AG-42 avec AG-41, AG-43 et la direction. Cas de référence M01 à M21.

- [ ] OA-10.1 — Définir dès les premiers lots un jeu de référence versionné avec cas nominaux et refus.
- [ ] OA-10.2 — Examiner M01 à M21. Rejouer les parties applicables aux agents en direct. Pour les contrôles d’interface, de voix et de service continu, inscrire « non exécuté », un responsable et le lot de reprise entre 11 et 15. Rejouer après chaque intégration ou changement concerné.
- [ ] OA-10.3 — Comparer qualité, consommation observable et indépendance pour chacun des 44 profils distincts.
- [ ] OA-10.4 — Les [contrôles hors ligne](installation-44.md) couvrent les 44 responsabilités et l’unicité des profils. Vérifier les skills effectivement chargés, les refus et les conflits d’intérêts. Consigner les résultats par version avant tout raccordement.

**Critères d’acceptation**

- CA-10.1 — Les vingt et un cas ont un verdict et un responsable. Un contrôle absent n’est jamais compté conforme.
- CA-10.2 — Chaque écart critique a une correction attendue et un cas à rejouer. La direction statue capacité par capacité.
- CA-10.3 — Les LOT-04 à LOT-09 apportent les preuves hors console pour les profils retenus. La direction approuve une liste versionnée des capacités intégrables. Une capacité exclue est motivée et reste indisponible. Une simulation seule ne qualifie aucun profil.

**Preuves attendues** — Bilan comparatif, écarts priorisés et décision de mise à disposition par capacité. Liste approuvée, écarts, preuves de chargement et liste des contrôles à rejouer aux LOT-11 à LOT-15.

## LOT-11

**Console personnelle, catalogue et SQLite**

AG-10 avec AG-12, AG-13, AG-16 et AG-17. Cas de référence M13, M14, M17.

[Recette de la console et preuves M13, M14, M17](recette-lot-11.md) · Codex pour AG-10 Pilotéo — Responsable de réalisation. Douze tests réussis, deux largeurs d’écran et redémarrage du serveur vérifiés. CA-11.1 et CA-11.2 satisfaits dans la démo locale. Même mandat, arrêt sans mission, confirmation unique et reprise vérifiée. Le petit écran est simulé. Aucune exécution IA.

- [x] OA-11.1 — Préparer le projet indépendant, son accès personnel et la séparation démonstration/exécution.
- [x] OA-11.2 — Définir le modèle SQLite local, les migrations et la restauration sur données fictives.
- [x] OA-11.3 — Construire la vue mixte, les trois modes, la fiche de mission et les décisions simulées selon la [fiche de démarrage](demarrage-localeo-ai.md).
- [x] OA-11.4 — Afficher depuis la liste du LOT-10 le nom, le rôle, les compétences, la révision et l’état de chaque expert. Conserver le mode démonstration isolé.

**Critères d’acceptation**

- CA-11.1 — Les trois entrées produisent un même mandat. Arrêt sans mission et confirmation unique survivent à la réouverture.
- CA-11.2 — La démonstration fonctionne sans compte externe, CLI, microphone, e-mail ou écriture dans les dépôts applicatifs.
- CA-11.3 — Un profil absent ou non approuvé apparaît indisponible. Après réouverture, le mandat et sa sélection restent vérifiables sans reproduire les instructions en SQLite.

**Preuves attendues** — Parcours ordinateur et mobile, restauration sur une copie et journal des transitions. Correspondance avec le référentiel et essai de référence absente.

## LOT-12

**Exécution personnelle des profils et reprise**

AG-13 avec AG-01, AG-20 et AG-32. Cas de référence M12, M14, M17, M20.

- [x] OA-12.1 — Qualifier les capacités de la session sur le forfait existant, les limites et le déclenchement permis.
- [x] OA-12.2 — Lier une commande confirmée à sa révision, aux droits, au répertoire de travail et à ses preuves.
- [x] OA-12.3 — Tester commande supervisée, arrêt, incident, changement de révision et absence de moteur.
- [ ] OA-12.4 — Relier le mandat aux profils et aux skills qualifiés. Rejouer le cas inédit du LOT-04 avec le même périmètre via la console et contrôler la reprise.

**Critères d’acceptation**

- CA-12.1 — Une session invalide ou un mandat périmé bloque le départ. Aucun relais de commande libre pour un tiers.
- CA-12.2 — Après interruption, une seule prise en charge est reconnue et un résultat incertain impose une vérification.
- CA-12.3 — Chaque exécution est rattachée aux versions approuvées et à sa preuve CLI. Un fichier modifié ou un profil invérifiable bloque le départ. Aucun remplacement silencieux par une requête générique.

**Preuves attendues** — Matrice des capacités, trace minimisée et essai de reprise sans achat. Comparaison des deux parcours, journal minimisé et essai de blocage.

**Recette du 1er janvier 2027** — [Matrice, trace du CLI et reprise](recette-lot-12.md). CA-12.1 et CA-12.2 satisfaits pour une commande N1 prédéfinie sur données fictives. Un appel réel, 38 tests hors ligne réussis et revue indépendante sur pièces. Arrêt et incident vérifiés sur moteurs de test. L’usage d’équipe et le fonctionnement continu restent hors périmètre.

## LOT-13

**Réunions des experts et invitations autonomes**

AG-01 avec AG-02, AG-04 à AG-06 et AG-44. Cas de référence M02, M03, M15, M16.

- [x] OA-13.1 — Gérer entretien, table ronde et réunion déléguée avec un fil commun et des avis indépendants quand ils sont demandés.
- [x] OA-13.2 — Arbitrer les demandes, permettre interruption, réaction citée et invitation ciblée sans accord préalable.
- [x] OA-13.3 — Restituer motifs des invitations, points non traités, positions, conclusion et décisions attendues.
- [ ] OA-13.4 — Confier l’animation à Léo et solliciter les experts qualifiés selon le mandat. Vérifier les interruptions, la réaction ciblée et l’invitation d’un rôle indisponible.

**Critères d’acceptation**

- CA-13.1 — La direction interrompt à tout moment. Léo reprend le bon tour et le même expert ne rejoint la séance qu’une fois.
- CA-13.2 — Un invité ne reçoit que le contexte autorisé. La clôture ne crée aucune mission. Distinguer simulation et essai effectif avec LOT-12.
- CA-13.3 — La restitution nomme chaque rôle et son auteur effectif, distingue avis reçus et manquants, conserve les désaccords et sépare conclusion et commande.

**Preuves attendues** — Chronologie de M15 et M16, cas sans invité pertinent et compte rendu. Traces attribuées d’animation et d’avis indépendants sur M15 et M16.

**Recette du 1er janvier 2027** — [Chronologie M15 et M16, avis séparés et compte rendu](recette-lot-13.md). CA-13.1 et CA-13.2 satisfaits sur les cas témoins. 53 tests hors ligne réussis, trois consultations individuelles du CLI et revue indépendante sur pièces. Animation et réactions libres simulées, aucune mission à la clôture.

## LOT-14

**Interaction vocale**

AG-12 avec AG-01, AG-20 et AG-44. Cas de référence M13, M15, M16.

- [x] OA-14.1 — Comparer les moyens de captation, transcription et lecture compatibles avec D04 et la machine cible.
- [x] OA-14.2 — Prévoir les états du micro, la correction du texte, les voix distinctes si disponibles et la priorité de la direction.
- [ ] OA-14.3 — Tester le passage au clavier, le refus de microphone, la coupure de lecture et la reprise sur le même fil.
- [x] OA-14.4 — Raccorder la dictée relue et la lecture locale au même fil que le clavier. Voir la [recette vocale](recette-44.md#console-développement-et-voix).

**Critères d’acceptation**

- CA-14.1 — Une interruption arrête la lecture et conserve le tour. Une transcription incertaine ne vaut jamais autorisation.
- CA-14.2 — Documenter les capacités réellement testées, les traitements de données et les latences mesurées. Aucun repli payant.
- CA-14.3 — Le changement de mode conserve l’expert, le fil et le mandat. Une transcription seule ne déclenche aucune mission.

**Preuves attendues** — Essais sur poste cible, mode dégradé et preuve de la politique de conservation. Comparaison voix et clavier avec le même profil.

## LOT-15

**Service continu, alertes et propositions**

AG-32 avec AG-01, AG-31 et AG-42. Cas de référence M10, M18, M19, M21.

- [ ] OA-15.1 — Préparer démarrage, surveillance, reprise SQLite et réaffectation contrôlée sur le mini-PC.
- [ ] OA-15.2 — Router les sollicitations vers e-mail ou PR et configurer briefing quotidien, relances et dédoublonnage.
- [ ] OA-15.3 — Séparer propositions, approbations de missions et validation des changements de compétences ou d’instructions.
- [ ] OA-15.4 — Surveiller disponibilité et versions des profils, désactiver une capacité retirée et rejouer les contrôles d’intégration du LOT-10 pour les fonctions livrées.

**Critères d’acceptation**

- CA-15.1 — Une panne ou un quota indisponible reste visible. Une décision en attente ne bloque que ses dépendances.
- CA-15.2 — Une réponse arrête les rappels. Aucun changement de skill ni démarrage de mission par simple suggestion.
- CA-15.3 — Un profil retiré ou modifié ne redémarre pas sous une ancienne autorisation. La direction reçoit le motif et les travaux autorisés indépendants restent disponibles.

**Preuves attendues** — Chronologie de panne, briefing fictif, relances neutralisées et comparaison des versions approuvées. Bilan par scénario, essai de retrait et de rétablissement sous version validée.
