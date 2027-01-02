# Utiliser Codex dans le workspace Localeo

Ce guide décrit le fonctionnement local des cinq dépôts. Les [règles transverses](../../AGENTS.md) restent la référence ; les états produit viennent de la [roadmap](../roadmap/README.md). L'[audit du 18 septembre 2026](../comptes-rendus/audits/codex/audit-contexte-codex-2026-09-18.md) conserve les constats et les validations de cette mise en place.

L’[audit du 17 novembre 2026](../comptes-rendus/audits/codex/audit-contexte-codex-2026-11-17.md) réévalue les instructions, skills, mémoire, hooks, outils et délégation. Il conserve les preuves et limites de l’examen ; sa [mise en œuvre](../comptes-rendus/audits/codex/audit-contexte-codex-2026-11-17.md#11-mise-en-œuvre-des-recommandations) distingue les changements réalisés des vérifications natives et comparatives restantes.

Commencer par le [guide d'usage développement et correctif](utiliser-workflows-codex.md) pour les demandes types, les résultats attendus et la reprise d'une tâche. Le [cycle d'epic](cycle-epic.md), le [cycle de correctif](cycle-correctif.md) et la [préparation de livraison](../exploitation/deploiement/preparer-livraison.md) décrivent les critères de passage et les preuves.

## Charger le contexte utile

Codex découvre les `AGENTS.md` depuis la racine du dépôt jusqu'au répertoire courant. Un dossier voisin du workspace n'est pas un parent : lire son guide lorsqu'il entre dans le périmètre. Les `AGENT.md` locaux sont des compléments explicitement liés, pas un nom de découverte supposé. Un guide automatique doit rester court ; les catalogues de fonctionnalités et les résultats datés vivent dans leurs documents. [Découverte officielle](https://learn.chatgpt.com/docs/agent-configuration/agents-md).

| Tâche | Lire ensuite | Preuve attendue |
| --- | --- | --- |
| Règle métier ou transition | Spécification concernée, guide backend, [matrice d'architecture](../architecture/general/controle-architecture.md) | Invariant, propriétaire métier, cas nominal/refus et entrées affectées. |
| API partagée | [Conventions API](../architecture/general/conventions-api-openapi.md), producteur et consommateurs réels | Contrat, accès et comportement des consommateurs ; génération distincte du déploiement. |
| Interface/PWA | Sections utiles du README et guide local, parcours de la spécification | Test ciblé et, si le rendu change, contrôle visuel ; session/cache/permissions selon le périmètre. |
| Déplacement/fusion de documents | [Index des spécifications](../specifications/INDEX.md), roadmap, [exports et lecteurs](../exploitation/deploiement/reference-documentation-centralisee.md) | Source canonique unique, liens entrants/sortants, contrat d'export et lecteurs préservés. |
| Exploitation/démonstration | Procédure de l'environnement et guide local des scripts | Cible explicite, effets de la commande connus et vérification propre à l'opération. |
| Dates/horaires | [Affichage des dates](../architecture/general/affichage-dates.md) | Instants et dates civiles distingués, heure de Paris et transitions saisonnières selon le parcours. |
| Identité d’en-tête | [Identité des applications](../architecture/general/identite-entetes-applications.md) | Symbole, nom et actions lisibles sur mobile, clavier et texte agrandi. |
| Retouche rédactionnelle | Document et voisins utiles | Liens et exactitude du texte ; pas de batterie métier sans rapport. |

Lire d'abord `git status` et le diff du périmètre ; rechercher les symboles/chemins ciblés avec `rg`. Ne pas injecter tout le corpus, les contrats OpenAPI complets, les logs ni les secrets dans le contexte. Une affirmation de recette ou de déploiement exige une preuve distincte d'un build local.

## Skills locaux, chargés selon la tâche

Les guides utilisateur **Commerçant** et **Animation** se maintiennent avec
chaque évolution qui affecte leurs parcours. La [procédure commune](maintenance-guides-utilisateurs.md)
identifie sources, captures, PDF, copies embarquées et contrôles. Vérifier les
deux guides à chaque changement, puis actualiser ceux qui sont affectés ou
justifier l’absence d’impact ; les skills de correction, d’évolution,
d’implémentation et de clôture rappellent cette exigence.

| Skill | Usage | Exemple |
| --- | --- | --- |
| [localeo-documentation](../../.agents/skills/localeo-documentation/SKILL.md) | Migration, consolidation et audit documentaire avec consommateurs | « Utilise $localeo-documentation pour consolider les documents de cet epic. » |
| [localeo-workshop-ux](../../.agents/skills/localeo-workshop-ux/SKILL.md) | Préparation et simulation d’un atelier métier, UX ou technique à partir du thème, de la population, du résultat et des intrants | « Prépare un atelier UX sur la reprise du scan dans Localeo Pro, avec des commerçants, pour comparer deux pistes. Utilise les captures et le compte rendu fournis. » |
| [localeo-invariants](../../.agents/skills/localeo-invariants/SKILL.md) | Règle métier, transition ou contrat partagé | « Utilise $localeo-invariants pour vérifier cette évolution avant de la coder. » |
| [localeo-creer-epic](../../.agents/skills/localeo-creer-epic/SKILL.md) | Cadrer un besoin en vérifiant la roadmap existante | « Crée ou enrichis l'epic correspondant à ce besoin. » |
| [localeo-specifier-epic](../../.agents/skills/localeo-specifier-epic/SKILL.md) | Décrire le fonctionnel ou concevoir le lot à partir du fonctionnel validé | « Spécifie le fonctionnel de cette epic et soumets-le à validation. » |
| [localeo-implementer-epic](../../.agents/skills/localeo-implementer-epic/SKILL.md) | Réaliser une spécification avec preuves et documentation | « Implémente ces critères et vérifie leurs consommateurs. » |
| [localeo-cloturer-epic](../../.agents/skills/localeo-cloturer-epic/SKILL.md) | Vérifier l'acceptation, clôturer la roadmap, préparer le commit et la configuration de livraison | « Clôture cette epic si les documents, le code et les tests le permettent. » |
| [localeo-faire-evoluer-epic](../../.agents/skills/localeo-faire-evoluer-epic/SKILL.md) | Faire évoluer une epic existante avec traçabilité, compatibilité et non-régression | « Fais évoluer cette epic ; actualise la spécification, implémente et vérifie les impacts. » |
| [localeo-corriger](../../.agents/skills/localeo-corriger/SKILL.md) | Reproduire, diagnostiquer et corriger une anomalie | « Corrige cette erreur avec une preuve de non-régression. » |
| [localeo-verifier-exigence](../../.agents/skills/localeo-verifier-exigence/SKILL.md) | Vérifier la couverture d'une exigence, des sources aux preuves de comportement | « Vérifie cette exigence dans les spécifications, le code et les tests ; expose les écarts. » |
| [localeo-verifier-demonstration](../../.agents/skills/localeo-verifier-demonstration/SKILL.md) | Vérification de compatibilité ou adaptation demandée du générateur | « Vérifie le générateur après cette migration. » |
| [localeo-preparer-deploiement](../../.agents/skills/localeo-preparer-deploiement/SKILL.md) | Promouvoir les branches, préparer la note et publier le dossier de release | « Prépare la release DEMO et donne-moi les valeurs du formulaire. » |
| [localeo-deployer](../../.agents/skills/localeo-deployer/SKILL.md) | Invocation explicite uniquement ; plan Render en lecture seule, sans exécuteur | « Utilise $localeo-deployer en mode plan pour préparer le déploiement sur test. » |

Ils sont versionnables dans `.agents/skills` de **localeo-projet**. Leur nom et description permettent une sélection implicite, sauf `localeo-deployer`, dont `agents/openai.yaml` impose `allow_implicit_invocation: false` ; le corps n'est chargé qu'à l'utilisation. Les dépôts applicatifs voisins ne les découvrent pas automatiquement. Pour une tâche transverse, démarrer dans `localeo-projet` avec accès aux dépôts concernés ; sinon lire explicitement la fiche par son chemin. Aucun skill global ni copie applicative n'est installé. [Découverte et portée des skills](https://learn.chatgpt.com/docs/build-skills).

Le pilote Render livre un diagnostic en lecture seule et des artefacts locaux ignorés. TEST suit le déploiement direct dans Render. Pour DEMO ou PROD, le parcours opérateur utilise le dossier publié et le workflow GitHub Actions. [Mode plan](../exploitation/deploiement/piloter-deploiement-render.md) · [Parcours de déploiement](../exploitation/deploiement/deployer-localeo-github-actions.md)

## Équipe de Léo

Démarrer une nouvelle session Codex CLI depuis la racine de `localeo-projet` avec la délégation disponible et les droits en lecture seule pour les essais. Le [registre versionné](equipe-agentique/agents.json) relie les 44 profils locaux à 52 skills. Le [plan](equipe-agentique/plan-agents.md) précise les affectations et les [contrôles hors ligne](equipe-agentique/installation-44.md) vérifient leur cohérence. Les exemples `example` sont fictifs. Garder les critères `expected` séparés des questions pour la revue des réponses.

La [première équipe approuvée](equipe-agentique/validation-equipe-initiale.md) réunit `localeo-leo`, `localeo-metio`, `localeo-memeo`, `localeo-prodeo`, `localeo-animeo`, `localeo-bizeo` et `localeo-conso`. Les skills associés précisent la méthode. Leur présence dans la session ne prouve pas qu’un agent a été sollicité.

Exemple de demande pour tester l’indépendance sans créer de mission métier.

> Confie à Léo (localeo-leo) le cadrage d’une remise à retirer dans une boutique différente après une animation fictive. Recueille les avis de Bizéo (localeo-bizeo) et Conso (localeo-conso) séparément sur le même besoin. Restitue les deux positions avant la synthèse de Léo. Signale tout appel impossible. Aucun fichier à modifier.

## Profil d’implémentation

[localeo-software-developer](../../.codex/agents/localeo-software-developer.toml) réalise un lot validé et ses tests dans le périmètre attribué. Il applique le skill d’implémentation ou de correction selon la mission. L’agent principal attribue les ressources, intègre le diff et coordonne les revues. [Exemple de délégation](utiliser-workflows-codex.md#déléguer-limplémentation-dun-lot)

Démarrer dans `localeo-projet` avec une session autorisant l’écriture dans les dépôts concernés. Le profil hérite du modèle, de l’effort et des permissions de la session parente. Recharger la configuration pour découvrir un profil ajouté. [Configuration et droits des sous-agents](https://learn.chatgpt.com/docs/agent-configuration/subagents#approvals-and-sandbox-controls)

## Profils de revue

- [localeo-invariant-reviewer](../../.codex/agents/localeo-invariant-reviewer.toml) : placement des règles, contournements par les points d'entrée, preuves comportementales.
- [localeo-contract-reviewer](../../.codex/agents/localeo-contract-reviewer.toml) : sources, générateurs, schémas, lecteurs et compatibilité entre dépôts.
- [localeo-ux-reviewer](../../.codex/agents/localeo-ux-reviewer.toml) : parcours, actions, retours, états de chargement/refus et accessibilité des interfaces ; revue ciblée avec preuves de code ou captures.
- [localeo-security-reviewer](../../.codex/agents/localeo-security-reviewer.toml) examine le code en lecture seule et signale les failles étayées et les risques à confirmer. Le solliciter pour un audit défensif ou une évolution sensible concernant les accès, l'exposition d'une route, les données, les entrées externes, les secrets ou les dépendances.
- [localeo-performance-reviewer](../../.codex/agents/localeo-performance-reviewer.toml) audite le coût d'une opération dès la conception ou la revue du code. Il évalue le travail par exécution, puis les effets du volume de données et de la concurrence selon le périmètre. Il sépare coûts déduits, risques à confirmer et dégradations mesurées. [Convention performance](../architecture/general/performance-volumetrie.md)

Les profils sont locaux à `localeo-projet`. Le suffixe `-reviewer` désigne une mission de revue en lecture seule avec modèle et effort hérités. Le champ `sandbox_mode` de ces profils est une convention contrôlée par le validateur local. Pour imposer la lecture seule aux outils, sélectionner ce mode dans la session qui délègue la revue et vérifier les capacités des outils disponibles. [Permissions des sous-agents](https://learn.chatgpt.com/docs/agent-configuration/subagents#approvals-and-sandbox-controls)

Confier une question indépendante, le diff ou la révision et les fichiers à lire. Le relecteur indique les sources réellement examinées, ses constats et les limites de ses preuves. Une revue sur résumé donne un avis préliminaire. Le parent intègre les résultats et attribue des fichiers et ressources de recette distincts aux agents qui exécutent des travaux en parallèle.

> Délègue à `localeo-security-reviewer` une revue défensive du diff courant de `localeo-backend`. Alerte-moi sur les failles étayées et les risques à confirmer, avec leur gravité et les corrections recommandées.

> Délègue à `localeo-performance-reviewer` l'audit du design de cette recherche. Identifie le coût d'une exécution, le travail évitable et les choix à améliorer. Examine ensuite les effets de dix fois plus de données et de la concurrence si ces risques concernent le parcours.

## Hooks et contrôles

Le [hook Codex SessionStart](../../.codex/hooks.json) appelle [codex_context.cjs](../../scripts/codex_context.cjs) au démarrage, à la reprise, à l'effacement, au fork et après compaction. Il indique les dépôts absents, modifiés ou non vérifiables, puis rappelle les sources et la séparation commit/push/déploiement. Il lit le statut Git, sans contenu des fichiers, réseau ni écriture. Git et Node doivent être disponibles dans le PATH ; chaque commande Git a un délai limité.

Vérifier l’état de la définition courante dans `/hooks` (CLI) ou **Réglages → Hooks** (application). Examiner la source, les événements et leur état de confiance ; approuver seulement une définition nouvelle ou modifiée qui nécessite cet examen. Une empreinte enregistrée dans la configuration personnelle ne prouve pas que l’événement s’est exécuté dans cette session. Distinguer confiance du projet, confiance du hook exact et observation de son exécution native ; un appel manuel du script ne prouve que son fonctionnement isolé. Aucun contournement de confiance n’est requis. [Règles officielles des hooks](https://learn.chatgpt.com/docs/hooks).

Le hook `Stop` appelle [codex_finish.cjs](../../scripts/codex_finish.cjs). Si un dépôt est modifié, absent ou non vérifiable, il rappelle d'exposer les preuves et les impacts ; il ne bloque pas la fin du tour, ne relance pas automatiquement l'agent et ne déduit aucun succès des messages. Les deux hooks sont en lecture seule et leurs sorties restent courtes. La confiance doit porter sur la définition actuelle contenant ces deux événements.

Le [contrôleur de guides](../../scripts/check_guidance.py) vérifie hors réseau les liens de `AGENTS.md`, `AGENT.md`, `README.md` et des skills locaux dans les cinq dépôts :

```console
python scripts/check_guidance.py --document docs/organisation/codex.md
python scripts/check_guidance.py --changed
python scripts/check_guidance.py --repo . --staged
python scripts/sync_documentation.py --check-sources
python -m unittest discover -s tests -p test_guidance.py
node --test tests/test_codex_context.cjs
```

`--staged` lit le contenu de l'index et vérifie les cibles du même dépôt dans l'index, y compris une cible supprimée ; les cibles voisines sont vérifiées sur disque. `--changed` inclut les guides renvoyant vers les fichiers supprimés. `--document` ajoute un Markdown au contrôle. Les dépôts voisins absents sont signalés ; un `--repo` explicitement demandé et absent est une erreur. Ce contrôle ne valide pas les ancres, les URL externes ni la justesse métier du texte.

Le [hook Git local](../../.githooks/pre-commit) utilise le contrôle de l'index de `localeo-projet`, y compris lorsqu'une suppression touche une cible sans modifier un README. Il est distinct des hooks Codex. Installer avec le Python à utiliser pour ses contrôles :

```console
python scripts/install_hooks.py --install
python scripts/install_hooks.py
```

Commencer par la commande sans option pour lire l’état effectif. Lors d’une maintenance autorisée, `--install` réinstalle le chemin relatif si l’ancien chemin absolu désigne les mêmes hooks ; il conserve les autres gestionnaires actifs. L’état d’un poste n’est pas un prérequis universel.

L'installateur configure uniquement `core.hooksPath=.githooks` et `localeo.python` dans ce dépôt. Le chemin relatif est résolu depuis chaque worktree : les hooks restent disponibles si les fichiers du checkout initial disparaissent. Le montage supporté place chaque worktree Projet auprès des quatre dépôts applicatifs, avec le même Python durable disponible pour tous ; un environnement Python situé dans un checkout supprimable ne convient pas à cette configuration partagée. Il refuse de remplacer un gestionnaire contenant des hooks actifs ; aucun réglage global ni applicatif voisin n'est modifié. Node doit être disponible. Si le chemin de Python change, relancer l'installation. La [configuration pre-commit](../../.pre-commit-config.yaml) reste une alternative pour un environnement utilisant déjà ce gestionnaire ; ne pas installer les deux séparément. Le vérificateur ne stage aucun fichier et ne crée aucun commit.

Le hook utilise `--staged --changed --all-markdown` pour contrôler les spécifications et procédures modifiées ainsi que les liens entrants vers une cible supprimée. Une modification d'un guide Codex, d'un skill, d'un profil ou d'un hook concerné déclenche aussi la validation de la configuration sur **l'index Git**. Lorsque le code d'un contrôleur diffère entre l'index et le disque, les deux installations de pré-commit demandent d'indexer la version complète de ce contrôleur.

## Contrôles et preuves reproductibles

[repositories.json](../../repositories.json) conserve les profils et commandes du [runner qualité](../../scripts/quality.py). `plan` décrit les commandes ; `run` les exécute et rapporte leurs résultats, les versions Git et les contrôles non exécutés dans un dossier unique de `.artifacts/quality/` par tentative. Le rapport est écrit atomiquement avant et après les contrôles ; une interruption conserve les résultats acquis et son état explicite. Un processus tué brutalement peut laisser un rapport `running`, jamais assimilé à un succès. Le profil `documentation-local` fonctionne sans applications voisines ; `documentation-workspace` contrôle aussi leurs liens. Les profils applicatifs utilisent leurs outils locaux et le profil `demonstration` exige explicitement les bases PostgreSQL jetables. Un profil ne prouve pas des contrôles absents de sa sélection.

```console
python scripts/quality.py plan --profile workspace
python scripts/quality.py run --profile documentation-workspace
python scripts/check_codex_workflows.py
```

`quality.py check-epic` lit la fiche du lot et contrôle le passage vers l'implémentation, TEST ou le dossier. Il rapproche les versions candidates, les preuves et les validations consignées. [Fiche du lot et commandes](utiliser-workflows-codex.md#tenir-et-vérifier-la-fiche-du-lot)

Le chemin du rapport est affiché à l'exécution. `--output` choisit un chemin
inexistant ; un fichier déjà présent est refusé sans écrasement. Pour relier une
nouvelle tentative de même profil, ajouter `--retry-of <ancien-rapport.json>` :
l'ancien rapport et son empreinte sont référencés, mais tous les contrôles de
la nouvelle tentative sont exécutés à nouveau. Les preuves de livraison continuent
de refuser versions périmées, arbres modifiés et contrôles incomplets.

Les recettes UI Marketplace utilisent le lanceur versionné de l'application,
avec build et rapports séparés par exécution ; voir son
[guide de recette](../../../localeo-marketplace/README.md).
Il évite les copies de configuration Playwright dans `tmp/`. Conserver les
rapports de toutes les tentatives et indiquer exactement quels scénarios ont
été rejoués après correction.

Le validateur contrôle le bloc de découverte des skills Localeo. Il attend les champs `name` et `description` sous forme de chaînes simples, sur une ligne chacun. Les budgets locaux sont de 8 000 octets pour le guide automatique, 14 000 octets par skill et 1 800 jetons de contexte pour le hook de début. Le contrôle détecte aussi les profils et skills référencés absents et les ancres Markdown internes des guides Codex et skills. `check_guidance.py` vérifie les chemins de liens du corpus. [Validateur de configuration](../../scripts/check_codex_workflows.py)

Les fichiers optionnels `.agents/skills/*/agents/openai.yaml` actuellement maintenus sont contrôlés : une section `interface`, trois chaînes non vides entre guillemets doubles (`display_name`, `short_description`, `default_prompt`), description courte de 25 à 64 caractères et référence au bon `$skill`. Les autres constructions YAML ne sont pas prises en charge et sont refusées ; aucun fichier optionnel n'est imposé aux autres skills.

Les profils de revue et la couverture des cinq sources de démarrage sont aussi
vérifiés. `--staged` permet le même contrôle sur les fichiers indexés ;
`--staged --changed` le déclenche uniquement si un chemin de configuration
concerné est indexé, y compris une suppression. Le script ne modifie pas l'index
et ne remplace pas la confiance native des hooks. Les deux installations de
pré-commit appliquent ce contrôle conditionnel.

La [CI documentaire](../../.github/workflows/documentation.yml) distingue les outils locaux et la validation des cinq dépôts à des références immuables. L'accès privé et les règles de branche doivent être configurés dans GitHub. Le [guide de livraison](../exploitation/deploiement/preparer-livraison.md) décrit les preuves nécessaires ; ni une CI partielle ni l'existence d'un workflow ne prouvent la recette d'un environnement.

## Entretenir les règles d'exécution personnelles

Les fichiers `.rules` pilotent les autorisations de commandes ; les décisions
de workflow restent dans les skills et guides. Avant une maintenance demandée,
sauvegarder le fichier utilisateur, examiner chaque règle ponctuelle et préserver
les préfixes utiles. Ne retirer une règle temporaire qu'après vérification de
son obsolescence dans le périmètre concerné ; ne pas remplacer des commandes
précises par une autorisation globale de leur shell.

Pour les règles réutilisées, ajouter une justification et des exemples `match`
et `not_match`, puis vérifier avec `codex execpolicy check --rules <fichier> -- <commande>`.
Cette commande évalue la politique sans exécuter la commande testée. Garder les
règles et leurs sauvegardes dans la configuration personnelle, hors des dépôts
applicatifs ; une modification de règle ne donne aucune autorisation produit
supplémentaire. [Référence officielle](https://learn.chatgpt.com/docs/agent-configuration/rules).

## Exécuter et interpréter les validations

Depuis l'environnement Python activé, utiliser `python` ; depuis l'environnement Node, utiliser le gestionnaire et le verrou du README applicatif. Les scripts de contrôle documentaire utilisent la bibliothèque standard Python. Le hook de contexte utilise seulement Node et Git.

Les contrôles métier et de frontières existants sont décrits dans la [matrice d'architecture](../architecture/general/controle-architecture.md). Ils restent nécessaires lorsqu'une règle change. Les skills, profils et rappels du hook orientent le travail ; ils ne prouvent pas qu'un invariant est respecté.

`python scripts/check_workspace.py` vérifie les cinq racines Git actuelles.
Ajouter `--historical-migration` pour examiner les destinations du manifeste du
18 septembre ; les retraits ultérieurs ne sont pas des défauts du workspace
courant. `--links-report` utilise le même corpus Git et parseur que
`check_guidance.py`. La suite complète `unittest discover -s tests` inclut les
procédures opératoires et le catalogue juridique ; ces contrôles font désormais
partie du profil CI documentaire local.

Le profil `browser-critical` sélectionne le socle Chromium Animation et le
pilote ERP autonome. Les commandes reçoivent un dossier d'artefacts unique par
contrôle (`LOCALEO_QUALITY_ARTIFACT_DIR`) ; le rapport référence les fichiers par
chemins relatifs, tailles et SHA-256. Copier le dossier complet de la tentative
pour transporter les preuves ; la préparation de livraison refuse une pièce
manquante ou modifiée. Les diagnostics Pro sont conservés dans sa CI avec les
résultats JSON/HTML, traces et captures. Le contrôle `consumer-contracts` compare
les opérations des périmètres déclarés et leurs schémas transitifs, en ignorant
les annotations et les opérations extérieures. Son périmètre est explicite dans
`check_consumed_contracts.py` ; il ne remplace pas les tests des appels réels.

Le runner qualité termine ses descendants sur interruption et timeout : Job
Object Windows attribué avant le lancement du contrôle, groupe de processus
séparé sous POSIX. Un échec de nettoyage empêche de passer au contrôle suivant.
Les preuves locales Windows et les jobs Linux restent distincts.


Pour une session parallèle, éviter deux builds qui écrivent le même répertoire de sortie. Reporter les tests réussis, les échecs, les contrôles non exécutés et les limites d'environnement séparément. Ne pas présenter une suite interrompue au nettoyage comme un succès complet.
