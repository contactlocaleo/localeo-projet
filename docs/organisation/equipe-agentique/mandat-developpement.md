# Mandat de développement de la direction

[Programme](README.md) · [LOT-06](backlog.md#lot-06) · [Rôles](roles.md) · [Gouvernance](gouvernance.md) · [Routage des cas](routage.md) · [Sources sous Ubuntu](../sources-wsl.md)

**Décision du 2 janvier 2027.** La direction autorise une fois un mandat délimité. Elle intervient ensuite pour un choix structurant. Un mandat peut couvrir un correctif, une évolution, une refonte, une épique ou plusieurs épiques cohérentes. Un audit reste en lecture seule. La console personnelle de `localeo-ai` met en œuvre cette décision. Le présent lot concerne le moyen de réaliser ces travaux. La roadmap Solo et Club reste à la disposition de la direction pour un futur essai.

## Donner le mandat

Depuis la copie Ubuntu partagée, lancer `python3 -B ../localeo-ai/app.py --personnel` dans `localeo-projet`. Ouvrir le fichier privé `var/personnel/ouvrir.html` dans `localeo-ai`. Le compte Ubuntu et la session ChatGPT restent réservés à la direction. Le guide de démarrage et les prérequis se trouvent dans le README de la console.

1. Ouvrir **Développement → Nouveau mandat**, ou reprendre la proposition depuis l’onglet **Mandat** d’une mission. Le lien avec la mission conserve son origine. La réalisation dispose de sa propre autorisation.
2. Donner un titre, le besoin, les objectifs ordonnés, les critères vérifiables et les exclusions. Indiquer les dépendances entre épiques. Joindre si utile jusqu’à six références Markdown de `localeo-projet`. Écarter les données de clients, de production et les secrets.
3. Sélectionner les dépôts, les chemins exacts à modifier ou à créer et les fichiers de contexte distincts. Préserver les tests de référence en lecture seule. Cocher la réalisation parallèle uniquement si les travaux peuvent partir du même contrat sans attendre une intégration.
4. Choisir le point d’arrêt. **Examiner le plan** affiche la version, les branches, les révisions, le périmètre, l’équipe et le plafond d’appels sans lancer de modèle. **Autoriser et lancer** vaut accord pour ce plan. Le serveur compare les empreintes des sources, des profils et des compétences au départ puis au fil des travaux.
5. Suivre la demande dans **Tous les mandats**. Le journal attribue les interventions par nom et rôle et conserve les preuves. Les résultats distinguent contrôles, avis, différences, commits et liens distants. La synthèse de Léo précède la livraison. Seul un reçu Git confirme un envoi.

| Choix | Résultat maximum |
|---|---|
| Audit en lecture seule | Constats et restitution, aucune branche de travail |
| Revue locale | Modifications dans les worktrees, contrôles et avis, sans commit |
| Commits locaux | Un commit contrôlé par dépôt |
| Push sur les branches | Création des seules branches dédiées sur GitHub |
| Pull requests en brouillon | Une PR brouillon par dépôt vers `main` |

Les fichiers sélectionnés et les instructions applicables peuvent être transmis à Codex CLI. Chaque consultation utilise le forfait ChatGPT personnel après vérification. Le plafond affiché limite le nombre d’appels. Il ne garantit ni un volume de jetons ni une réservation de capacité. Aucune clé API de repli et aucun achat. L’ancien parcours de remplacement manuel d’un extrait reste disponible séparément.

## Qui intervient et quand

| Responsable | Remise et règle de passage |
|---|---|
| Métio — Expert métier, puis Fonctio — Analyste fonctionnel | Sur évolution, épique et ensemble d’épiques, cas limites, exigences et critères observables. Le correctif suit le cycle court. Une refonte passe par Fonctio. |
| Designéo — Designer UX/UI | Pour une réalisation côté interface, parcours, erreurs, accessibilité et incidence sur les guides, y compris un constat d’absence d’impact. |
| Archéo — Architecte logiciel | Contrats, compatibilités et choix courants délégués. Signale les changements structurants. |
| Pilotéo — Responsable de réalisation | Pour plusieurs dépôts ou une planification d’épiques, établit l’ordre et les dépendances. La console exécute les dépôts dans l’ordre du mandat ou par groupes de deux au maximum. |
| Backéo — Développeur back-end, Frontéo — Développeur front-end, Docéo — Documentation | Chacun propose les modifications exactes des cibles de son dépôt. Le serveur vérifie et applique les remplacements uniques. Les agents ne disposent pas de commande libre. |
| Codéo — Relecteur de code, Sécuréo — Expert sécurité, Perféo — Expert performance | Consultations distinctes sur la même version, avec le contrat, le contexte, la différence et les preuves locales, sans les conclusions des pairs. |
| Testéo — Responsable recette | Relie les critères applicables aux preuves, écarts et non-exécutés. Relecture indépendante de chaque dépôt. |
| Léo — Directeur des opérations IA | Synthétise les résultats et les réserves. Le serveur conditionne le dernier acte aux contrôles et aux avis. |

L’équipe réutilise les profils et les skills du [registre](agents.json) de `localeo-projet`. La délégation D11 limitée à ce lot n’a nécessité aucune modification de profil ou de skill. Les consignes d’étape et le schéma de réponse se trouvent dans `factory_calls.py`, le choix des profils dans `factory_scope.py` et la conduite du mandat dans `factory_flow.py`. Les consultations sont isolées. Les différents rôles utilisent le même service de modèle et leurs avis restent à apprécier comme tels.

## Décider et reprendre

| Événement | Suite |
|---|---|
| Choix courant couvert par le mandat | Archéo tranche. L’équipe poursuit sans demander une validation intermédiaire. |
| Rupture de contrat, droits, dépendance majeure, migration irréversible, coût ou extension signalés | Suspension des nouvelles étapes. Les travaux déjà engagés peuvent finir. La direction examine les options dans **À examiner**, puis transmet sa décision. Les réponses accompagnent les consultations suivantes. |
| Nouvelle cible, révision, compétence, portée ou décision invalidant un travail achevé | Préparer un nouveau mandat. Une réponse textuelle ne modifie aucun droit. Les travaux précédents sont conservés. |
| Contrôle négatif ou revue demandant une correction | Une correction au plus par dépôt. Nouveau contrôle et ensemble complet de revues sur la nouvelle version. Un second échec bloque la livraison. |
| Pause, interruption ou quota indisponible | Contrôler le dernier tour, puis reprendre explicitement si la reprise est offerte. Les étapes achevées ne sont pas rejouées. Le redémarrage du serveur ne lance aucun appel. |
| Écriture ou envoi incertain | Toute reprise est bloquée. Examiner le journal, le worktree, la branche et GitHub. Attester le constat pour clore sans répétition. Toute nouvelle tentative demande un nouveau mandat. |

La reconnaissance d’un choix structurant dépend du signal de l’agent. Les interdictions techniques s’appliquent séparément. Un incident, une source modifiée ou un quota indisponible peuvent arrêter le travail indépendamment d’un arbitrage. Le suivi se fait dans la console. L’alerte par courriel et la reprise autonome H24 relèvent du LOT-15.

## Frontières techniques et livraison

- Un mandat actif par console. Une branche `feat/factory-<id>` et un dossier `Localeo-worktrees/factory-<id>/<dépôt>` par dépôt, à partir de la révision Git validée. La branche de la copie partagée reste en place. Chaque dépôt rassemble ses objectifs dans une seule proposition. Le mode « ensemble d’épiques » ne lance pas une suite ouverte de mandats dépendants.
- Cinq dépôts disponibles. Python sous `app/` et `tests/` du backend, fichiers sources et tests des interfaces Commerçant, Animation et Marketplace, documents admis sous `docs/` de `localeo-projet`. Par dépôt, jusqu’à 20 cibles et 10 fichiers de contexte. Les instructions locales applicables aux cibles sont lues. Les changements de gouvernance, fichiers de consignes, migrations, secrets, suppressions et configurations de déploiement sont hors périmètre.
- Le serveur confronte le worktree au contenu prévu, vérifie les empreintes de la copie éphémère puis contrôle de nouveau la source. Il lance les suites prévues par type de dépôt sous Linux isolé sans réseau. Les dépendances doivent être disponibles localement. Un environnement incompatible bloque la livraison. Les sorties brutes ne constituent pas le journal.
- Avant les commits, toutes les réalisations doivent être acceptées. Avant le premier envoi, tous les commits doivent être enregistrés. La publication contrôle l’origine GitHub `contactlocaleo`, la base distante `main` et l’absence de la branche cible. Les envois sont successifs. Une livraison partielle reste visible et ne déclenche aucun retour en arrière automatique.
- Aucune fusion, aucun push direct sur `main` et aucun déploiement. La CI et la recette sur TEST constituent des preuves distinctes. Seuls les changements intégrés sur `main` suivent le circuit de TEST. Les règles DEMO et PROD sont inchangées.
- Les plans, versions, preuves, réponses, réservations d’effets et historiques restent dans la table SQLite privée `factory_jobs`. Le serveur ne nettoie pas automatiquement les worktrees. Le poste doit rester sous le contrôle de la direction.

## Procès-verbal du 2 janvier 2027

Les deux parcours ci-dessous ont utilisé Codex CLI `0.180.0` sur le forfait ChatGPT, avec le registre `4e693856`. Dépôts éphémères Python et JavaScript, Git et tests locaux réels. Les envois et les PR ont utilisé un transport simulé. Les identifiants de commits fictifs servent à rapprocher les preuves privées, ils ne sont pas publiés.

| Parcours | Console | Appels et durée | Preuves |
|---|---|---|---|
| Correctif de places restantes | `76c0d89` | 14 appels, environ 123 s | 3 cas par dépôt. Une capacité dépassée rend zéro. Commits de recette `f790583017` et `c261851cd3`. |
| Évolution avec réserve facultative | `8451e79` | 16 appels, 135 s | 5 cas par dépôt, dont les trois précédents. Préservation des appels à deux arguments et ajout de la réserve. Commits de recette `02b8e2f26b` et `0a89d0a2f1`. |

Les deux journaux privés dans `var/qualification/mandats/` portent les identifiants `664688d0b0ad0c3819d3` et `ea1a4f3fd91b6c481650`. Les compteurs retournés par le CLI totalisent 359 735 jetons en entrée dont 6 656 déclarés en cache et 9 908 en sortie. Ils n’indiquent pas un coût API. La seconde recette inclut la vérification des empreintes des copies et le rapprochement des quatre avis avec leur candidat. Les changements ultérieurs d’affichage, de documentation et de protection des consignes ont été contrôlés hors quota.

| Critère | Preuve et portée |
|---|---|
| CA-06.1 · M05 et M06 | Spécification, contrat, cas et procès-verbal de Testéo sur les deux dépôts. Les entrées `(7,3)`, `(4,4)` et `(2,5)` donnent 4, 0 et 0. Les entrées `(7,3,1)` et `(7,3,5)` donnent 3 et 0. Deux worktrees concurrents sur le même dépôt fictif conservent leurs contenus et leur parent commun sans changement de la copie partagée. Aucune fusion testée. |
| CA-06.2 · M07 | Les avis indépendants concernent les versions `bc9e2e820` et `167e55664` de l’évolution. La demande de correction, la nouvelle recette et la seconde revue intégrale ont aussi été testées avec des avis simulés. Le double refus bloque toute livraison. |
| CA-06.3 · M05 et M06 | Passage réel de Métio à Fonctio, Designéo, Archéo, Pilotéo, Backéo et Frontéo, puis contrôles, quatre avis par dépôt et restitution par Léo. L’évolution témoin n’avait pas d’écran à modifier. |
| M20 · Livraison | Les tests refusent fusion, déploiement, branche distante occupée, révision divergente et reçu incohérent. Une coupure après un envoi suspend définitivement la répétition de l’effet. Le premier reçu reste consultable lors d’une remise partielle. L’ouverture réelle d’une PR et sa CI restent à éprouver. |

La [console livrée](https://github.com/contactlocaleo/localeo-ai/tree/2dd0bb2a92db147d80df37a071dcf71604dda10a) passe 175 tests automatisés. Le parcours de préparation, de confirmation et de consultation du résultat a aussi été vérifié dans Edge avec un serveur temporaire et des avis simulés, sur ordinateur et à largeur de téléphone. Les contrôles ont utilisé des données fictives. Aucun accès client, test d’application réelle, déploiement, test de charge ou validation sur TEST.

**Impact documentaire et applicatif.** La console ajoute les routes personnelles `/factory` et `/api/factory`, les composants d’exécution et la table de suivi. Les parcours, libellés, règles et écrans des applications Commerçant et Animation sont inchangés. Leurs guides, PDF et captures restent valables. Aucun contrat d’application, consommateur, migration métier ni générateur n’est modifié.

**Pour le premier essai produit.** Choisir une tranche vérifiable et des chemins précis, puis démarrer en **Revue locale** si la direction souhaite examiner les différences avant toute publication. La présence d’une roadmap dans les références ne donne aucun droit sur ses autres épiques. Les validations des applications, des dépendances réelles, de GitHub et de la CI restent à établir séparément.
