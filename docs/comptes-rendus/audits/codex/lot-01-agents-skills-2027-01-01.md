# LOT-01 · Inventaire des agents et des skills Localéo

[Programme](../../../organisation/equipe-agentique/README.md) · [Critères du lot](../../../organisation/equipe-agentique/backlog.md#lot-01) · [Catalogue cible](../../../organisation/equipe-agentique/roles.md) · [Guide Codex](../../../organisation/codex.md)

**Relevé du 1er janvier 2027 sur Ubuntu WSL · Version 1**

Référence documentaire `1f54fa311e26fae0497d96530c4750d7438567cc` · Branche `docs/organisation-agentique-localeo`. Audit statique et contrôles locaux réalisés par Codex pour les responsabilités AG-01 et AG-41. Les profils de la cible ne sont pas déclarés opérationnels par cet audit.

## Conclusion

Les six profils attendus et les treize skills du guide sont présents dans le dépôt de référence. **5 responsabilités disposent d’un profil ciblé, 26 sont partiellement couvertes et 13 sont sans méthode dédiée dans le périmètre.** Les cinq profils ciblés sont des relecteurs. Le sixième est un développeur commun aux deux côtés de la réalisation. Les 44 responsabilités peuvent être regroupées. Le nombre de fichiers à créer reste à décider.

| Priorité | Écart observé | Suite recommandée |
|---|---|---|
| Avant toute exécution de la console | Le shell non interactif testé ne trouve initialement ni Node ni Codex. L’état de connexion n’est observable qu’après chargement de l’environnement local. | LOT-11 peut avancer sur données fictives. Pour LOT-12, éprouver le démarrage du service sans terminal avec chemins maîtrisés, diagnostic de disponibilité et reprise après redémarrage. |
| Avant délégation Git | P01 remet le lot avant livraison. S12 couvre des opérations de promotion incompatibles avec une délégation ordinaire limitée à la branche de travail. | LOT-02 et LOT-06 doivent séparer réalisation, push sur branche, PR et promotion. Conserver la fusion humaine et TEST depuis main. Faire valider chaque modification de skill ou d’instruction. |
| Avant le premier atelier piloté | S01 produit un support écrit et des avis simulés. Le parcours de discussion libre doit pouvoir s’arrêter sans document et sans mission. | LOT-04, LOT-05 et LOT-13 doivent distinguer discussion, atelier et revue indépendante, avec nomination des experts et trace des désaccords. |
| Avant une livraison métier | Les cinq relecteurs couvrent des angles précis. La qualité générale du code et la contre-expertise d’architecture restent partielles. | Attribuer une revue distincte de l’auteur et contrôler la preuve sur la révision livrée. |

## OA-01.1 · Périmètre et droits déclarés

État des copies locales au relevé, sans en déduire une version déployée. Le contrôle de workspace porte sur les cinq premiers dépôts. L’exécuteur de déploiement a été vérifié séparément. Les six répertoires étaient propres à l’issue du push documentaire et avant rédaction du rapport.

| Dépôt | Branche et HEAD court | Découverte locale et portée |
|---|---|---|
| localeo-projet | docs/organisation-agentique-localeo · 1f54fa3 | Six profils, treize skills, deux événements de hook Codex. Point d’entrée transverse. |
| localeo-backend | main · 9379cea | Aucun profil ou skill local. Renvoi explicite vers le projet. AGENT.md et consignes imbriquées pour la démonstration. |
| localeo-marketplace | main · 1a9a4dd | Aucun profil ou skill local. Guides techniques et UX Live, lecture explicite de la méthode centrale. |
| localeo-commercant | main · 6215a51 | Aucun profil ou skill local. Règles de session et contrat embarqué propres à l’application. |
| localeo-animation | main · 8f10e27 | Aucun profil ou skill local. Règles de parcours, d’accès et de recette propres à l’application. |
| localeo-deploiement | main · e7db65e | Aucun profil ou skill local. Procédures DEMO et PROD distinctes, aucune permission produit implicite. |

Le relevé croise les fichiers suivis, les répertoires de configuration présents sur disque, les guides locaux et les noms des profils déclarés. Aucun doublon Localéo trouvé aux emplacements utilisateur et parent inspectés sous Ubuntu. La configuration Windows, les extensions gérées et les services tiers ne sont pas des profils versionnés du workspace. Le futur dépôt localeo-ai est absent au relevé.

Démarrer depuis localeo-projet pour les missions transverses. Depuis une application voisine, consulter explicitement le skill de la phase. La présence d’un chemin relatif ne prouve ni la découverte native ni le droit d’écriture dans un dépôt voisin. Vérifier les permissions effectives du parent et des outils lors de la délégation.

| Repère | Profil TOML | Mandat et contraintes | Cible |
|---|---|---|---|
| P01 | [localeo-software-developer](../../../../.codex/agents/localeo-software-developer.toml) | Lot validé et tests dans les fichiers confiés. Droits hérités du parent. Remet le travail avant livraison. | AG-14, AG-15 |
| P02 | [localeo-invariant-reviewer](../../../../.codex/agents/localeo-invariant-reviewer.toml) | Lecture seule. Suit la règle jusqu’au domaine et aux entrées applicatives. | AG-22 |
| P03 | [localeo-contract-reviewer](../../../../.codex/agents/localeo-contract-reviewer.toml) | Lecture seule. Relie sources, producteurs, schémas et consommateurs. | AG-23 |
| P04 | [localeo-security-reviewer](../../../../.codex/agents/localeo-security-reviewer.toml) | Lecture seule locale, constats défensifs sur preuves expurgées. Applications, plugins et demande de permissions désactivés dans le fichier. | AG-20 |
| P05 | [localeo-performance-reviewer](../../../../.codex/agents/localeo-performance-reviewer.toml) | Lecture seule locale. Distingue coût, volume et charge. Même restriction des trois fonctions que P04. Ne lance pas les mesures. | AG-21 |
| P06 | [localeo-ux-reviewer](../../../../.codex/agents/localeo-ux-reviewer.toml) | Lecture seule. Contrôle les parcours, états, règles ERP, mobile et accessibilité. | AG-24 |

Les cinq relecteurs déclarent `sandbox_mode = "read-only"`. Le développeur n’impose pas ce champ. L’absence de restriction explicite dans un profil ne démontre aucun accès. Le contrôle des paramètres n’atteste pas leur application effective en session.

## OA-01.2 · Méthodes, contrôles et correspondances

Les repères P et S sont locaux au rapport. Les regroupements PR du catalogue cible restent des hypothèses distinctes.

| Repère | Skill versionné | Usage et limite |
|---|---|---|
| S01 | [localeo-workshop-ux](../../../../.agents/skills/localeo-workshop-ux/SKILL.md) | Préparer, simuler ou reprendre un atelier. Le support et les avis simulés ne prouvent pas la présence d’experts distincts. |
| S02 | [localeo-documentation](../../../../.agents/skills/localeo-documentation/SKILL.md) | Maintenir les guides, sources, liens, exports et lecteurs autorisés. |
| S03 | [localeo-creer-epic](../../../../.agents/skills/localeo-creer-epic/SKILL.md) | Cadrer un besoin dans la roadmap une fois la formalisation demandée. |
| S04 | [localeo-specifier-epic](../../../../.agents/skills/localeo-specifier-epic/SKILL.md) | Décrire comportements ou conception technique d’une épique cadrée. |
| S05 | [localeo-invariants](../../../../.agents/skills/localeo-invariants/SKILL.md) | Identifier le propriétaire métier des règles et les contrats transverses. |
| S06 | [localeo-implementer-epic](../../../../.agents/skills/localeo-implementer-epic/SKILL.md) | Réaliser le lot validé et relier tests, critères et consommateurs. |
| S07 | [localeo-faire-evoluer-epic](../../../../.agents/skills/localeo-faire-evoluer-epic/SKILL.md) | Faire évoluer le périmètre et contrôler les régressions. |
| S08 | [localeo-corriger](../../../../.agents/skills/localeo-corriger/SKILL.md) | Reproduire, diagnostiquer et corriger une anomalie dans le mandat. |
| S09 | [localeo-verifier-demonstration](../../../../.agents/skills/localeo-verifier-demonstration/SKILL.md) | Contrôler la compatibilité du générateur ou l’adapter sur demande. |
| S10 | [localeo-verifier-exigence](../../../../.agents/skills/localeo-verifier-exigence/SKILL.md) | Tracer une exigence jusqu’aux preuves et qualifier les limites. |
| S11 | [localeo-cloturer-epic](../../../../.agents/skills/localeo-cloturer-epic/SKILL.md) | Dresser le bilan et préparer les opérations de livraison. Vérifier les autorisations distinctes. |
| S12 | [localeo-preparer-deploiement](../../../../.agents/skills/localeo-preparer-deploiement/SKILL.md) | Peut inclure des promotions et publications pour une préparation complète. Hors du mandat de développement ordinaire. |
| S13 | [localeo-deployer](../../../../.agents/skills/localeo-deployer/SKILL.md) | Sur invocation explicite uniquement, établir un plan Render en lecture seule. Aucun déploiement. |

Le guide référence les treize fiches. Cinq ont un fichier d’interface optionnel (S02, S05, S07, S11, S13). Le [paramètre de S13](../../../../.agents/skills/localeo-deployer/agents/openai.yaml) exclut son invocation implicite. Aucun de ces parcours n’a été lancé contre un environnement.

| Repère | Composant | Portée observée et limite |
|---|---|---|
| H1 | [SessionStart](../../../../scripts/codex_context.cjs) | Contexte du workspace au démarrage, à la reprise, au fork, à la réinitialisation et après compaction. Limite de contexte additionnel fixée à 1 800 dans la déclaration. |
| H2 | [Stop](../../../../scripts/codex_finish.cjs) | Rappel des preuves et impacts. Aucun ordonnancement permanent ni mécanisme de reprise autonome. |
| H3 | [Pré-commit Git](../../../../.githooks/pre-commit) | Script livré et exécutable. Chemin Git par défaut, Python de hook non configuré et aucun pré-commit exécutable au chemin par défaut. Activation locale non établie. |
| V1 | [Configuration](../../../../scripts/check_codex_workflows.py), [guides](../../../../scripts/check_guidance.py), [workspace](../../../../scripts/check_workspace.py) | Contrôles de structure, références et liens. Aucun verdict sur la qualité des réponses. |
| V2 | [Qualité](../../../../scripts/quality.py) et [contrats](../../../../scripts/check_consumed_contracts.py) | Outillage disponible pour les preuves par lot. Les parcours applicatifs et les révisions déployées sont hors de ce relevé. |

Les [deux événements Codex](../../../../.codex/hooks.json) sont distincts du hook Git. La confiance accordée aux définitions et leur exécution native par le client restent inconnues. L’exécution isolée des tests Node ne suffit pas à les établir.

### Matrice des 44 responsabilités

**Couvert** indique un profil spécialisé pour le cœur de la responsabilité. **Partiel** indique un développeur partagé, une méthode, un contrôle ou une source exploitable sans prise en charge complète. **Manquant** indique qu’aucune méthode ciblée n’a été identifiée dans les profils et skills locaux pour la mission. La présence de documentation métier seule ne rend pas une lecture opérationnelle disponible.

| ID | Nom et rôle cibles | Couverture | Appui ou constat | Suite à instruire |
|---|---|---|---|---|
| AG-01 | Orkéo — Directeur des opérations IA | Partiel | Coordination du parent, H1 et H2 | Ajouter le mandat confirmé, le portefeuille et la reprise persistante. |
| AG-02 | Prodéo — Directeur produit | Partiel | S01, S03 et roadmap | Documenter le choix entre options, le renoncement et le coût d’opportunité. |
| AG-03 | Métio — Expert métier | Partiel | S01, S03, S04 | Formaliser une expression de besoin autonome avant épique et SFD. |
| AG-04 | Animéo — Expert Animation | Partiel | S01 et guides Animation | Construire les cas de saisonnalité, dotations et organisation terrain. |
| AG-05 | Bizéo — Expert B2B | Partiel | S01 et guide Commerçant | Mesurer le coût en boutique et distinguer les segments de professionnels. |
| AG-06 | Conso — Expert B2C | Partiel | S01, P06 et principes UX Live | Éprouver les hypothèses de motivation et d’abandon des familles. |
| AG-07 | Uséo — Recherche utilisateur | Partiel | S01 et protocole UX | Organiser la recherche terrain en séparant avis simulés et observations. |
| AG-08 | Éconéo — Modèle économique | Manquant | Aucune méthode économique dédiée | Définir hypothèses, marges et seuils comparables. |
| AG-09 | Veilléo — Veille et concurrence | Manquant | Aucun processus de veille identifié | Cadrer les sources datées et le suivi de la concurrence. |
| AG-10 | Pilotéo — Responsable de réalisation | Partiel | Cycle d’épique, P01 et contrôles qualité | Relier allocations, blocages et réaffectation au portefeuille. |
| AG-11 | Fonctio — Analyste fonctionnel | Partiel | S04, S10 | Distinguer le rédacteur fonctionnel du concepteur technique et tracer la remise. |
| AG-12 | Designéo — Designer UX/UI | Partiel | S01, S04 et P06 | Spécifier la conception d’écran et la distinguer de sa revue. |
| AG-13 | Archéo — Architecte logiciel | Partiel | S04, S05 et matrice d’architecture | Déléguer les choix courants et soumettre les décisions structurantes. |
| AG-14 | Backéo — Développeur back-end | Partiel | P01, S05, S06 et S08 | Spécialiser la responsabilité serveur, les données et le contrat producteur. |
| AG-15 | Frontéo — Développeur front-end | Partiel | P01, S06, S08 et P06 | Spécialiser la responsabilité interface et les preuves par consommateur. |
| AG-16 | Datéo — Expert bases de données | Partiel | S05 et P05 | Couvrir les migrations, données héritées et essais de restauration. |
| AG-17 | Testéo — Responsable recette | Partiel | S09, S10 et contrôles qualité | Attribuer la recette indépendante et le verdict sur la combinaison exacte des versions. |
| AG-18 | Codéo — Relecteur de code | Partiel | P02, P03, P05 et conventions | Créer une revue indépendante de conception du code, lisibilité, duplication et testabilité. |
| AG-19 | Structéo — Relecteur architecture | Partiel | P02, P03, S04 | Contre-expertiser les décisions d’architecture sans participer à leur rédaction. |
| AG-20 | Sécuréo — Expert sécurité | Couvert | P04 | Confirmer la lecture seule et l’accès aux preuves expurgées en session réelle. |
| AG-21 | Perféo — Expert performance | Couvert | P05 | Faire exécuter les mesures par un autre intervenant sur cible isolée. |
| AG-22 | Invario — Expert invariants | Couvert | P02 et S05 | Vérifier sur une règle traversant API, ERP et traitements. |
| AG-23 | Apéo — Expert contrats API | Couvert | P03 et contrôle des contrats | Vérifier sur une paire de révisions producteur et consommateur. |
| AG-24 | Ergonéo — Relecteur UX | Couvert | P06 | Rapprocher code et captures d’un parcours mobile avec refus et reprise. |
| AG-25 | Livréo — Responsable livraison | Partiel | S11, S12, S13 | Séparer le dossier de livraison des actes de promotion réservés à la direction. |
| AG-26 | Buro — Expert fonctionnel ERP | Partiel | Guide du backend, P06 et S10 | Constituer un parcours de réponse ERP sourcé par version, distinct de la revue UX. |
| AG-27 | Clientéo — Gestionnaire clients | Manquant | Aucune lecture client qualifiée | Définir l’accès, les homonymes, le refus et la fraîcheur de la réponse. |
| AG-28 | Contractéo — Gestionnaire contrats | Manquant | Aucune lecture de contrat qualifiée | Séparer règle, état constaté et action contractuelle. |
| AG-29 | Analytéo — Analyste de données | Manquant | Aucune méthode de cohorte dédiée | Définir la période, le dénominateur, les doublons et les sources autorisées. |
| AG-30 | Assistéo — Expert support | Partiel | S08 et guides utilisateur | Séparer réponse de support, reproduction d’anomalie et envoi externe. |
| AG-31 | Vigiléo — Supervision fonctionnelle | Manquant | Aucun bulletin fonctionnel dédié | Relier les événements attendus aux impacts sur les utilisateurs. |
| AG-32 | Opséo — Supervision technique | Partiel | S13 et procédures d’exploitation | Passer d’un inventaire ponctuel à la surveillance datée et aux alertes hors IA. |
| AG-33 | Incidentéo — Gestionnaire d’incidents | Manquant | Aucun dispositif agentique de coordination des incidents | Définir la chronologie, les escalades et les preuves de rétablissement. |
| AG-34 | Exploitéo — Expert exploitation | Partiel | S12, S13 et procédures de livraison | Distinguer diagnostic, reprise et intervention autorisée. |
| AG-35 | Sentinéo — Surveillance sécurité | Manquant | P04 concerne la revue de code | Qualifier la surveillance des signaux et l’escalade défensive. |
| AG-36 | Coméo — Responsable communication | Manquant | Aucun circuit éditorial dédié | Définir brief, cible, promesse et remise validée à l’équipe. |
| AG-37 | Socialéo — Expert réseaux sociaux | Manquant | Aucun skill de réseau social | Prévoir des variantes par canal, en brouillon. |
| AG-38 | Crééo — Création de contenus | Manquant | S02 porte sur la documentation | Préciser charte, sources diffusables et droits sur les visuels. |
| AG-39 | Marketéo — Expert marketing | Manquant | Aucune méthode de campagne identifiée | Relier segments, calendrier et indicateurs. |
| AG-40 | Communéo — Animation de communauté | Manquant | Aucune procédure de modération agentique | Préparer réponse ou escalade sans publication. |
| AG-41 | Méméo — Responsable des connaissances | Partiel | S02, H1 et contrôle des guides | Attribuer propriétaire, audience et date de révision aux sources prioritaires. |
| AG-42 | Qualéo — Responsable qualité | Partiel | Validateur Codex, tests et S10 | Mesurer la qualité des réponses et l’indépendance sur des cas versionnés. |
| AG-43 | Docéo — Documentation | Partiel | S02, S07, S11 et contrôle des guides | Tracer l’impact documentaire par mission et les versions publiées. |
| AG-44 | Privéo — Protection des données | Partiel | P04 et règles d’accès | Couvrir finalité, minimisation, durée de conservation et destinataires pendant le cadrage. |

Sources complémentaires pour cette lecture : [règles transverses](../../../../AGENTS.md), [cycle d’épique](../../../organisation/cycle-epic.md), [cycle de correctif](../../../organisation/cycle-correctif.md), [matrice d’architecture](../../../architecture/general/controle-architecture.md), [maintenance des guides](../../../organisation/maintenance-guides-utilisateurs.md) et [usage des workflows](../../../organisation/utiliser-workflows-codex.md).

## OA-01.3 · Session et limites observables

- **Session de mesure.** Ubuntu WSL, Python 3.14.4. Dans le processus Bash non interactif initial, Node et Codex n’étaient pas résolus. Avec NVM chargé pour le processus et le répertoire utilisateur des exécutables ajouté au chemin, Node v22.24.0 et codex-cli 0.180.0 ont été trouvés. Aucune installation ni configuration permanente.
- **Connexion.** Le statut filtré de `codex login status` répond ChatGPT. Aucun identifiant personnel, jeton, fichier de session, secret ou valeur de clé collecté dans le rapport. L’identité de la personne titulaire, le forfait précis, le quota restant, la date de réinitialisation, le parallélisme et la capacité 24 h/24 restent inconnus. Aucun appel de modèle lancé depuis le CLI audité pour les mesurer.
- **Accès.** Le push Git de la V2 a été vérifié séparément par HTTPS. L’essai SSH non interactif a été refusé. Ce succès HTTPS ne confère pas d’autorisation Git aux futurs agents. Aucun accès opérationnel à l’ERP, à Render, aux messageries ou aux données clients n’a été éprouvé.
- **M01 et M12.** Analyse de couverture sur documents. Pour M01, S01 prépare une simulation écrite et la conversation éphémère reste à tester. Pour M12, les instructions de reprise existent, mais le contrôle de quota et la reprise persistante sans doublon restent à démontrer. Recette réelle des deux cas non exécutée. Aucun achat ni bascule vers l’API.

## Vérification et décision de lot

Contrôles exécutés depuis la racine du projet sur la base de référence, avant ajout de ce rapport.

| Commande ou lecture | Observation |
|---|---|
| Inventaire Git et disque, lecture des TOML, métadonnées des skills, guides, hooks et clauses ciblées | Six noms de profil concordants, treize méthodes documentées, cinq relecteurs en lecture seule déclarée. |
| `python3 -B scripts/check_codex_workflows.py` | 0 erreur de configuration. |
| `python3 -B scripts/check_workspace.py` | 5 racines Git distinctes. |
| `python3 -B scripts/check_guidance.py` | 186 guides, 2 553 liens, 0 erreur et 0 avertissement. |
| `python3 -B scripts/install_hooks.py` sans option | État lu uniquement. Aucun hook installé. |
| `python3 -B -m unittest discover -s tests -p test_codex_workflows.py` | 29 tests réussis. |
| `python3 -B -m unittest discover -s tests -p test_install_hooks.py` | 15 tests réussis. |
| `node --test tests/*codex*.cjs` | 5 tests réussis sur les deux hooks Codex. |

**CA-01.1** — Les six profils du guide sont retrouvés et leurs contraintes déclarées sont relevées par dépôt.

**CA-01.2** — Les 44 identifiants sont rapprochés des sources, méthodes ou lacunes. Les droits et quotas non observés restent explicitement inconnus.

**Revue indépendante** — Un second intervenant Codex a contrôlé les preuves transmises et le classement des 44 responsabilités. Avis favorable sur CA-01.1 et CA-01.2. Les réserves sur le chemin d’exécution, les droits, la confiance des hooks et la capacité effective sont reportées aux lots concernés. La revue a porté sur les preuves avant rédaction définitive. Elle n’a pas lancé les profils ni certifié les parcours.

Les seules modifications du lot portent sur le rapport et son référencement documentaire. Les deux guides utilisateur, les contrats, les applications, les agents, les skills, les hooks et le modèle restent inchangés. Les suites proposées relèvent des décisions de la direction.
