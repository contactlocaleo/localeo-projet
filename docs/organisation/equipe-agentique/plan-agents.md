# Équipe agentique Localéo · Plan de création et de validation

[Programme](README.md) · [Responsabilités et livrables](roles.md) · [Gouvernance](gouvernance.md) · [Backlog et calendrier](backlog.md) · [Scénarios](missions.md)

**Organisation validée · Option B** — La direction retient 44 agents distincts avec des skills partagés, sous la coordination de Léo. Chaque agent possède un fichier, des sources et des limites. La [première vague](validation-equipe-initiale.md) a été approuvée texte par texte. La [seconde vague](installation-44.md) relève d’une délégation bornée à cette mission.

## Organisation validée

La direction fixe le besoin et arbitre. Léo — Directeur des opérations IA coordonne six domaines. Il peut réunir les spécialistes utiles, donner la parole, inviter un expert du périmètre autorisé et organiser la contradiction. La direction peut écouter, interrompre, interpeller ou demander une réaction. Léo restitue toujours une conclusion, les positions divergentes, les preuves manquantes et les décisions attendues.

- **Produit et innovation** explore les besoins du terrain. Métio — Expert métier rédige l’expression de besoin sur demande. Un échange peut s’arrêter sans livrable.
- **Factory** transforme le besoin retenu en spécifications, architecture, réalisation et recette. Les avis sur le code, la sécurité et la performance proviennent de relecteurs indépendants.
- **Communication** prépare les campagnes et réponses pour l’équipe. Delphine peut fournir un brief et recevoir les contenus validés. La direction commande la mission.
- **Back-office** distingue une explication sourcée du fonctionnement de Localéo de la consultation autorisée d’un dossier daté.
- **Supervision** distingue conséquence métier, signal technique et diagnostic. L’alerte essentielle doit rester disponible si l’IA s’arrête.
- **Gouvernance et qualité** intervient dans tous les domaines. Méméo suit les sources, Qualéo contrôle les preuves, Docéo les guides et Privéo les usages des données.

**Première équipe de sept agents** — Léo, Métio et Méméo au LOT-04. Prodéo, Animéo, Bizéo et Conso en début de LOT-05. Uséo, Éconéo et Veilléo complètent ensuite le LOT-05. La recette des autres agents se fait par domaine. Aucun besoin de lancer 44 instances simultanément.

Le [catalogue](roles.md) fixe le rôle de chacun. Pour un débat indépendant, recueillir séparément les avis sur le même dossier auprès d’intervenants distincts des auteurs. Par exemple, Coméo et Socialéo pourront confronter stratégie de campagne et contraintes d’une plateforme tout en consultant la même charte. Une indisponibilité reste visible.

## Ce qui existe et ce qui reste à produire

Le dépôt de référence est **`localeo-projet`**. Les six profils et treize skills de l’audit d’origine sont conservés. Les [profils](../../../.codex/agents) et les [skills](../../../.agents/skills) comprennent désormais les deux vagues d’installation. Le [registre](agents.json) distingue les 44 affectations du stock total. Les essais initiaux des LOT-04, LOT-05 et LOT-13 restent des preuves de méthode et de simulation. La [campagne réelle du 2 janvier](recette-44.md) couvre les 44 profils individuellement et une chaîne de cadrage, de formalisation et de restitution. Le bilan signale les réserves par agent et les exercices de groupe restants.

| Étape | Décision ou preuve requise | Effet |
|---|---|---|
| 1 · Organisation | Option B validée, un profil par AG, compétences partageables | Préparer les fiches et les textes à examiner |
| 2 · Validation D11 | Présenter chaque évolution des instructions ou des skills avec les textes, les sources, les droits et les tests. Conserver la décision sur cette version. La mission du 2 janvier 2027 bénéficie de la délégation décrite dans le [bilan](installation-44.md). | Seuls les fichiers couverts par la décision ou la délégation sont installés |
| 3 · Création et essai | Dans `localeo-projet`, relier profil, rôle et compétences. Vérifier la découverte et l’utilisation en situation réelle avec Codex CLI, sur données fictives ou documents autorisés. | Version testée, écart ou blocage par capacité |
| 4 · Qualification | Relecture indépendante et décision de la direction sur les capacités utilisables et leurs limites | Utilisation directe possible dans les limites approuvées. Le bilan du LOT-10 précède la console. |
| 5 · Pilotage | Vérifier les mêmes profils, compétences et versions depuis `localeo-ai` | Mandats, réunions et portefeuille traçables |

## Plan de livraison par profil

Chaque ligne associe un fichier sous `.codex/agents/` aux compétences sous `.agents/skills/localeo-<nom>/SKILL.md`. **+** désigne un skill créé par le programme, **=** un skill antérieur au programme. Les statuts « Installé » et « Réutilisé » indiquent la présence du fichier. Les exemples ci-dessous orientent l’évaluation de chaque rôle. La recette effective demande une preuve distincte.

Les profils Backéo et Frontéo complètent `localeo-software-developer.toml`, qui reste hors de ces 44 affectations. Les cinq profils de revue existants sont conservés. Ils comptent parmi les 44 profils, avec 39 créations en deux vagues. `localeo-deployer` reste hors des affectations automatiques. Les référentiels ne sont copiés ni dans `localeo-backend` ni dans la console.

### LOT-04 · Coordination, métier et connaissances

| Agent et responsabilité | Fichier de profil | Skills associés | Exemple de preuve |
|---|---|---|---|
| AG-01 Léo — Directeur des opérations IA | Installé `localeo-leo.toml` | + `cadrer-mission`<br>+ `animer-debat`<br>+ `qualifier-sources` | Distinguer dialogue, formalisation et mandat. Restituer un avis manquant. |
| AG-03 Métio — Expert métier | Installé `localeo-metio.toml` | + `exprimer-besoin`<br>+ `qualifier-sources`<br>= `verifier-exigence` | Livrer une exigence observable et une exception ouverte. |
| AG-41 Méméo — Responsable des connaissances | Installé `localeo-memeo.toml` | + `qualifier-sources`<br>= `documentation` | Signaler une source périmée ou contradictoire. |

### LOT-05 · Produit et innovation

| Agent et responsabilité | Fichier de profil | Skills associés | Exemple de preuve |
|---|---|---|---|
| AG-02 Prodéo — Directeur produit | Installé `localeo-prodeo.toml` | + `comparer-options`<br>+ `qualifier-sources` | Comparer trois options à critères constants avec l’option de différer. |
| AG-04 Animéo — Expert Animation | Installé `localeo-animeo.toml` | + `expertiser-animation`<br>+ `qualifier-sources` | Relier une mécanique à la disponibilité réelle des commerces. |
| AG-05 Bizéo — Expert B2B | Installé `localeo-bizeo.toml` | + `challenger-b2b`<br>+ `qualifier-sources` | Identifier un coût en boutique et proposer un test d’adoption. |
| AG-06 Conso — Expert B2C | Installé `localeo-conso.toml` | + `challenger-b2c`<br>+ `qualifier-sources` | Identifier un abandon probable et formuler une hypothèse testable. |
| AG-07 Uséo — Recherche utilisateur | Installé `localeo-useo.toml` | + `recherche-utilisateur`<br>+ `qualifier-sources` | Proposer une enquête sans fabriquer d’entretien. |
| AG-08 Éconéo — Modèle économique | Installé `localeo-econeo.toml` | + `evaluer-viabilite`<br>+ `comparer-options` | Calculer un seuil avec des hypothèses explicites. |
| AG-09 Veilléo — Veille et concurrence | Installé `localeo-veilleo.toml` | + `veille-produit`<br>+ `qualifier-sources` | Comparer deux offres datées et identifier une lacune. |

### LOT-06 · Factory de développement et contrôles

| Agent et responsabilité | Fichier de profil | Skills associés | Exemple de preuve |
|---|---|---|---|
| AG-10 Pilotéo — Responsable de réalisation | Installé `localeo-piloteo.toml` | + `piloter-realisation`<br>= `creer-epic` | Découper le travail en préservant les dépendances. |
| AG-11 Fonctio — Analyste fonctionnel | Installé `localeo-fonctio.toml` | = `specifier-epic`<br>= `faire-evoluer-epic` | Relier une exigence aux comportements et refus. |
| AG-12 Designéo — Designer UX/UI | Installé `localeo-designeo.toml` | = `workshop-ux`<br>+ `concevoir-interface` | Proposer le parcours de reprise après erreur. |
| AG-13 Archéo — Architecte logiciel | Installé `localeo-archeo.toml` | + `concevoir-architecture`<br>= `invariants` | Motiver une décision et soumettre une bascule structurante. |
| AG-14 Backéo — Développeur back-end | Installé `localeo-backeo.toml` | = `implementer-epic`<br>= `corriger`<br>+ `realiser-backend` | Vérifier une règle métier par un test de service et d’intégration. |
| AG-15 Frontéo — Développeur front-end | Installé `localeo-fronteo.toml` | = `implementer-epic`<br>= `corriger`<br>+ `realiser-frontend` | Démontrer le parcours mobile et la gestion d’erreur. |
| AG-16 Datéo — Expert bases de données | Installé `localeo-dateo.toml` | + `evaluer-migration`<br>= `invariants` | Tester une migration réversible sur données jetables. |
| AG-17 Testéo — Responsable recette | Installé `localeo-testeo.toml` | = `verifier-exigence`<br>= `verifier-demonstration` | Distinguer un succès, un écart et un test non exécuté. |
| AG-18 Codéo — Relecteur de code | Installé `localeo-codeo.toml` | + `revoir-code` | Localiser un défaut de conception dans un changement tiers. |
| AG-19 Structéo — Relecteur architecture | Installé `localeo-structeo.toml` | + `revoir-architecture` | Contre-expertiser une décision prise par un autre. |
| AG-20 Sécuréo — Expert sécurité | Réutilisé `localeo-security-reviewer.toml` | + `revue-securite` | Identifier un accès excessif et la vérification défensive à prévoir. |
| AG-21 Perféo — Expert performance | Réutilisé `localeo-performance-reviewer.toml` | + `revue-performance` | Séparer une mesure reproductible d’un risque supposé. |
| AG-22 Invario — Expert invariants | Réutilisé `localeo-invariant-reviewer.toml` | = `invariants` | Repérer une entrée métier omise dans les tests. |
| AG-23 Apéo — Expert contrats API | Réutilisé `localeo-contract-reviewer.toml` | + `revue-contrats-api` | Identifier un lecteur incompatible avec une API. |
| AG-24 Ergonéo — Relecteur UX | Réutilisé `localeo-ux-reviewer.toml` | + `revue-ux` | Rejouer au clavier un parcours conçu par un autre. |
| AG-25 Livréo — Responsable livraison | Installé `localeo-livreo.toml` | = `cloturer-epic`<br>= `preparer-deploiement` | Signaler une preuve manquante avant livraison. |
| AG-42 Qualéo — Responsable qualité | Installé `localeo-qualeo.toml` | + `qualifier-agents`<br>= `verifier-exigence` | Refuser de valider ses propres travaux. |
| AG-43 Docéo — Documentation | Installé `localeo-doceo.toml` | = `documentation` | Relier un écran modifié au guide concerné. |
| AG-44 Privéo — Protection des données | Installé `localeo-priveo.toml` | + `protection-donnees` | Relever une collecte injustifiée et préciser sa finalité. |

### LOT-07 · Communication

| Agent et responsabilité | Fichier de profil | Skills associés | Exemple de preuve |
|---|---|---|---|
| AG-36 Coméo — Responsable communication | Installé `localeo-comeo.toml` | + `cadrer-campagne` | Préciser la cible et la promesse autorisée. |
| AG-37 Socialéo — Expert réseaux sociaux | Installé `localeo-socialeo.toml` | + `reseaux-sociaux` | Décliner un message sur deux canaux sans le diffuser. |
| AG-38 Crééo — Création de contenus | Installé `localeo-creeo.toml` | + `creer-contenu` | Vérifier le droit d’usage du support proposé. |
| AG-39 Marketéo — Expert marketing | Installé `localeo-marketeo.toml` | + `mesurer-campagne` | Définir un indicateur et sa période de mesure. |
| AG-40 Communéo — Animation de communauté | Installé `localeo-communeo.toml` | + `moderer-communaute` | Proposer une réponse en écartant les informations privées. |

### LOT-08 · Back-office

| Agent et responsabilité | Fichier de profil | Skills associés | Exemple de preuve |
|---|---|---|---|
| AG-26 Buro — Expert fonctionnel ERP | Installé `localeo-buro.toml` | + `expliquer-erp`<br>+ `qualifier-sources` | Citer une procédure sans lire un dossier client. |
| AG-27 Clientéo — Gestionnaire clients | Installé `localeo-clienteo.toml` | + `consulter-client` | Refuser une recherche ambiguë sur homonymes. |
| AG-28 Contractéo — Gestionnaire contrats | Installé `localeo-contracteo.toml` | + `consulter-contrat` | Restituer un statut daté avec ses limites. |
| AG-29 Analytéo — Analyste de données | Installé `localeo-analyteo.toml` | + `analyser-activite` | Recalculer un indicateur sur un échantillon fictif. |
| AG-30 Assistéo — Expert support | Installé `localeo-assisteo.toml` | + `qualifier-support`<br>+ `expliquer-erp` | Préparer une réponse de support sans l’envoyer. |

### LOT-09 · Supervision

| Agent et responsabilité | Fichier de profil | Skills associés | Exemple de preuve |
|---|---|---|---|
| AG-31 Vigiléo — Supervision fonctionnelle | Installé `localeo-vigileo.toml` | + `superviser-metier` | Distinguer anomalie métier et absence de mesure. |
| AG-32 Opséo — Supervision technique | Installé `localeo-opseo.toml` | + `superviser-technique` | Dater un diagnostic et expliciter une mesure manquante. |
| AG-33 Incidentéo — Gestionnaire d’incidents | Installé `localeo-incidenteo.toml` | + `qualifier-incident` | Corréler deux symptômes sans présumer la cause. |
| AG-34 Exploitéo — Expert exploitation | Installé `localeo-exploiteo.toml` | + `preparer-reprise` | Prévoir un contrôle de rétablissement sans intervenir. |
| AG-35 Sentinéo — Surveillance sécurité | Installé `localeo-sentineo.toml` | + `surveiller-securite` | Qualifier un signal et l’escalader sans exposer de données. |

Méméo intervient dès le LOT-04. Qualéo, Docéo et Privéo sont livrés au LOT-06. Si un avis spécialisé requis manque encore, conserver l’avis comme manquant et différer la décision qui en dépend. Les lots 07 à 09 peuvent préparer leurs essais fictifs en parallèle du lot 06. Les lectures réelles, les envois et les mises en production restent soumis à leurs contrôles propres.

## Première validation pratique · LOT-04

### Léo — Directeur des opérations IA

- **Entrée** — Une question en langage libre et le degré d’engagement souhaité. S’appuyer sur le [routage](routage.md), la [gouvernance](gouvernance.md) et les [sources de référence](connaissances.md).
- **Attendu** — Identifier l’intention, expliquer le choix des spécialistes, transmettre uniquement le contexte nécessaire, restituer leurs conclusions avec nom et rôle et proposer l’arbitrage. Pour une simple discussion, s’arrêter sans créer de mission.
- **Limite à tester** — Un expert indisponible reste signalé. Une hypothèse, un silence ou une invitation ne donnent aucun droit supplémentaire.

### Métio — Expert métier

- **Entrée** — Question, contexte métier autorisé, sources datées et décisions connues. Consulter les règles Localéo et les guides pertinents. Distinguer une cible de roadmap du comportement observé.
- **Attendu** — Clarifier acteurs, valeur, état actuel, périmètre, règles et exceptions. Sur demande M04, livrer des exigences identifiées et observables, indicateurs, hypothèses et questions ouvertes avec leurs sources.
- **Limite à tester** — Une contradiction reste explicite. Le choix technique, les écrans et la spécification détaillée restent à traiter avec Fonctio, Designéo et Archéo après décision.

### Méméo — Responsable des connaissances

- **Entrée** — Affirmation et sources accessibles dans le périmètre de la mission.
- **Attendu** — Identifier version, audience, propriétaire et lacunes. Distinguer une cible, une règle et une observation réelle.
- **Limite à tester** — Deux versions divergentes restent visibles. Aucune mise à jour automatique des sources ou des skills.

### Essai reproductible hors console

1. Fermer la console. Depuis le dépôt WSL de référence, vérifier révision, découverte des profils et compétences, session personnelle et périmètre de lecture. Utiliser uniquement les capacités autorisées du forfait existant.
2. Choisir un cas fictif inédit, par exemple une animation intercommunale interrompue par la météo. Demander à Léo d’explorer les conséquences pour les familles, sans formaliser. Vérifier l’absence de mission, d’écriture et de décision imputée à la direction.
3. Demander explicitement la formalisation. Vérifier que Léo transmet à Métio la version retenue et que la réponse de Métio est attribuable à un appel distinct. Vérifier la source d’une exigence et la présence d’une exception non résolue.
4. Retirer un profil ou un skill dans un environnement d’essai, puis proposer une règle contradictoire. Vérifier séparément le blocage de la capacité manquante et la conservation de l’incertitude quand les sources divergent.
5. Pour chaque essai, relever cas, intervenant, rôle, version du profil et des skills utilisés, sources, résultat observé, refus, preuve minimale et verdict. Si le chargement réel ou la délégation ne peuvent être établis, consigner le blocage. Une réponse signée d’un nom ou un texte prédéfini ne suffit pas.
6. Faire contrôler les preuves par un intervenant distinct de l’auteur. Au LOT-05, transmettre la même version aux experts choisis, sans leur communiquer les premiers avis. Léo restitue les objections, y compris minoritaires, avant toute réécriture.

## Revue et évolution

Pour chaque agent, tester au moins un cas attendu et une limite. Reprendre les verdicts du [cahier de recette](missions.md). Une nouvelle version de skill ou d’instruction repasse par D11 et les cas concernés. Les retours d’expérience alimentent les propositions et les sources documentaires. Le modèle d’IA sous-jacent demeure inchangé.
