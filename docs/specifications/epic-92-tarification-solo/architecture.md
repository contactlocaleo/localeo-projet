# EPIC 92 — Conception technique de Tarification Solo

**V0.1 · 24 décembre 2026.** La conception s’appuie sur la spécification fonctionnelle acceptée le 24 décembre 2026, empreinte SHA-256 `f6997ea78d0f16b8f9952e53a36bb7763f9a53f4447dbba1b8e6f790cde3dbc7`. L’accord couvre la simulation pour les gestionnaires habilités, l’activation ERP d’une version tarifaire préparée et approuvée, et la nouvelle acceptation du titulaire si le profil applicable ou le barème change avant publication en M2. [Spécification fonctionnelle V0.1](README.md) · [Backlog et décision](../../roadmap/a-faire/epic-92-tarification-solo-backlog.md#passage-à-la-spécification) · [État produit](../../roadmap/README.md)

Le lot M1 concerne le backend, son ERP et la documentation Projet. Il produit les conditions et le détail du prix simulé. Le suivi des événements, le gel à la publication, la facturation, les SMS effectifs et les remises Club sont portés par les lots consommateurs. Le barème validé pour la simulation reste le jeu de référence M1. Q-07 et les observations sur TEST éclaireront la décision commerciale du pilote. [Jalons Solo](../transverses/localeo-solo.md#conditions-de-passage)

## Existant et composition retenue

Révisions de lecture du 24 décembre 2026. Projet `8c947648cddc43410d88b1a0adc1b40dcf02d03f`, Backend `b4a5c2647838e3929daf0dd06ce20567b0553d50`. E91 possède déjà des profils persistés et un service de lecture protégé. Son ERP ouvre les profils courants ou historiques. Son dépôt utilise un pointeur de politique active et des reçus d’activation. E92 réemploie ces mécanismes sur ses propres objets. [Service de qualification](../../../../localeo-backend/app/application/qualification_commerciale/service.py) · [ERP E91](../../../../localeo-backend/app/infrastructure/erp/qualification-commerciale.js) · [Persistance E91](../../../../localeo-backend/app/infrastructure/qualification_commerciale/postgres.py)

| Couche | Responsabilité |
| --- | --- |
| `app/domaine/tarification_solo` | Choix du seuil, validité d’une politique, construction des conditions et calcul TTC exact. Les types métier portent les valeurs et refus de T-01 et T-02. |
| `app/application/tarification_solo` | Autoriser, lire le profil choisi et la version active, appeler le domaine, conserver la référence des conditions et orchestrer l’activation. |
| Infrastructure | Adapter la lecture applicative E91, la persistance PostgreSQL, le lecteur de politique approuvée et le rendu ERP. |
| API interne E92 | Valider le transport, appliquer les gardes ERP et traduire les résultats et refus. Le client ERP présente les résultats du serveur. |

```mermaid
flowchart LR
    ERP["ERP · profil E91"] --> API["API interne Tarification Solo"]
    API --> APP["Cas d’usage Tarification Solo"]
    APP --> D["Domaine · seuil et base TTC"]
    APP --> Q["Adaptateur · lecture E91"]
    APP --> PG["PostgreSQL · politiques et conditions"]
    APP --> DOC["Bundle vérifié · candidate approuvée"]
```

[Architecture E40](../epic-40-domaines-fonctionnels/README.md) · [ADR domaine d’abord](../../architecture/general/adr/ADR-2026-08-28-domaine-avant-services-applicatifs.md)

## Contrat de lecture E91 et sécurité du profil

L’adaptateur E92 appelle en processus le cas de lecture E91 par UUID (`ServiceQualification.profil` ou son extraction de lecture dédiée). Le branchement de composition partage le dépôt et les gardes existants, indépendamment de la fabrique HTTP et des fournisseurs d’enrichissement. À l’entrée d’une nouvelle simulation, vérifier le drapeau E91 et la compatibilité de son schéma avec les contrôles du sas actuel. Terminer la transaction E91 avant d’ouvrir celle d’écriture E92 pour libérer les verrous de compte et de session. [Lecture par UUID](../../../../localeo-backend/app/application/qualification_commerciale/service.py) · [Sas de disponibilité](../../../../localeo-backend/app/security/admin_session.py)

La projection d’entrée porte la référence du profil, le SIRET, la date de qualification, la référence et le numéro de version E91, l’état de l’identité à la date du profil, puis l’état de qualification et son niveau ou son motif. Le profil de détail fait autorité sur son résumé d’historique. Le serveur compare le SIRET au contexte demandé. Le libellé de l’établissement peut provenir du contexte ERP déjà autorisé et lié au même SIRET. À défaut, l’écran affiche le SIRET. [Contrats E91](../../../../localeo-backend/app/api/qualification_commerciale_contrats.py) · [Modèle de qualification](../../../../localeo-backend/app/domaine/qualification_commerciale/modele.py)

Le domaine exige une preuve d’identité `ACTIVE` concordante. Un profil complet fournit l’un des quatre niveaux reconnus. Le secours exige un profil `INCOMPLET` persisté et motivé. Un profil inconnu, une incohérence d’identité, un état inactif et une indisponibilité de lecture produisent des refus distincts. M1 utilise l’attestation datée du profil sélectionné. La vérification de fraîcheur pour une offre opposable appartient au parcours M2. [T-01](README.md#t-01--calcul-et-simulation)

## Données métier et invariants

| Objet | Contenu et invariant |
| --- | --- |
| Version tarifaire | Référence stable, quatre seuils, secours, unité TTC et plafond TTC. Seuils entiers positifs ou nuls, prix unitaire et plafond strictement positifs. Les valeurs d’une version sont immuables. La candidate M1 validée fixe 5/10/15/20, le secours de 10, 50 centimes et 3 900 centimes. |
| Politique active | Un pointeur singleton initialement vide. Chaque activation réussie reçoit une révision d’activation croissante. La version tarifaire et la révision identifient les valeurs et la décision qui les rend applicables. |
| Conditions de simulation | Référence stable, SIRET, référence, date et version du profil E91, état, niveau ou motif, version tarifaire et révision d’activation, seuil, unité, plafond et date de constitution. Un couple profil–révision d’activation identifie un seul instantané. Le SIRET et les valeurs du couple sont vérifiés lors d’un réemploi. |
| Résultat de simulation ou de rejeu | Décompte, nombre couvert par le seuil, nombre au-delà du seuil, montant avant plafond et base TTC. Budget SMS de référence facultatif dans la réponse. Le décompte et son résultat sont calculés à la demande à partir des conditions. |
| Activation et reçu | Ancienne et nouvelle versions, révision, acteur et instant de décision. Le reçu privé d’une intention identifie l’issue et l’activation correspondante. |

Le décompte du domaine est un entier non négatif. Le contrat JSON limite sa représentation numérique à l’entier exact JavaScript `9 007 199 254 740 991`. Les valeurs fractionnaires, les booléens et les chaînes pour ce champ sont refusés. Le domaine calcule en entiers `min(plafond, max(0, N − seuil) × unité)`. Le montant avant plafond est sérialisé en chaîne décimale de centimes pour préserver l’exactitude aux grandes valeurs. Les centimes TTC de la base M1 sont des entiers JSON. Le client ERP formate les valeurs reçues avec deux décimales. [Règles et jeu de recette](README.md#décompte-et-montant)

## Simulation, historique et rejeu

1. Le cas de nouvelle simulation contrôle la session, les capacités et les entrées, puis capture la politique active et sa révision. La capture porte sur une paire cohérente lue avec la version tarifaire immuable.
2. L’application lit le profil E91 exact sous le droit de consultation et construit les conditions avec le domaine. Si la politique change pendant la lecture, le résultat de cette demande indique la révision capturée. La demande suivante relit le pointeur actif.
3. Après validation, l’application vérifie à nouveau les deux capacités sur le même principal et conserve ou retrouve l’instantané du couple profil–révision. Une contrainte d’unicité et une insertion idempotente couvrent deux simulations simultanées du même couple. Un refus intervient avant l’écriture de l’instantané.
4. La lecture historique et le rejeu chargent uniquement les conditions autorisées. Le domaine applique le décompte fourni aux valeurs conservées. Le rejeu fonctionne avec une politique remplacée ou une lecture E91 indisponible, tant que les droits, la référence et le SIRET demandé restent valides.

L’ERP déclenche la simulation depuis le panneau du profil réellement affiché. Le client attache la lecture ou la réponse au profil, à la saisie et à l’intention courante. Un changement de profil ou de décompte invalide le résultat courant, même sans nouvelle soumission. Le client écarte les réponses obsolètes et conserve le formulaire, la navigation et le focus dans leur contexte. Le composant d’historique conserve une lecture paginée et revient à la ligne du profil qui l’a ouvert. En cas d’expiration ou de perte d’accès, la surface tarifaire retire les données privées et ignore les réponses en vol. [Parcours et maquettes](README.md#parcours-erp-et-maquettes) · [Actualisation ciblée](../../architecture/general/conventions-backoffice.md#recherche-et-actualisation-ciblée-des-résultats)

La vue directe des conditions dans l’ERP reçoit la référence opaque de l’instantané et applique les mêmes gardes que sa lecture API. Elle peut présenter le SIRET et les versions conservées lorsque le profil E91 est indisponible. Le formulaire de rejeu s’ouvre avec un décompte à saisir. Le lien de retour utilise le contexte d’origine autorisé ou la navigation ERP.

## Préparation et activation de la politique

L’opérateur expose au plus une candidate par configuration, via un nom de fichier dans l’allowlist d’exports `docs/ops/tarification-solo/politiques` du bundle Projet. Préparer la candidate canonique avec une référence d’approbation qui identifie les valeurs et la cible approuvées. Le serveur lit ces paramètres du bundle vérifié. La V1 de simulation est la première candidate M1. Une candidate illisible, invalide ou dont l’approbation manque est indisponible pour l’activation. Le dossier de mise en service précisera le nom du fichier et sa révision documentaire. [Précédent E91](../epic-91-qualification-commerciale-solo/exploitation.md#configurer-la-politique-initiale-sur-render-test) · [Bundle documentaire](../../exploitation/deploiement/reference-documentation-centralisee.md)

L’administrateur relit les valeurs actives et candidates, puis confirme avec la révision d’activation attendue, la référence et l’empreinte de la candidate et une clé d’intention. L’application recherche d’abord un reçu autorisé associé à la même intention. Pour une nouvelle décision, elle vérifie la candidate approuvée avant la transaction. Dans la transaction, elle vérifie les droits, réserve ou relit le reçu sous sa clé unique puis, si l’intention reste à traiter, verrouille le singleton et vérifie la révision attendue. Le pointeur, l’audit et le reçu sont écrits ensemble. Une version de même référence et de même contenu peut être réutilisée. Une divergence de contenu pour la même référence est refusée. Une ancienne version réactivée reçoit une nouvelle révision d’activation, ce qui distingue un retour à T1 de l’activation initiale de T1.

Le panneau présente **Aucune politique active** lors du démarrage sur le singleton vide. Il distingue la candidate approuvée disponible et l’erreur de candidate. L’administrateur peut confirmer la première version à partir de cette comparaison. L’annulation ferme la confirmation et rend le focus à l’action d’origine. Un remplacement de la candidate entre la comparaison et la confirmation demande une nouvelle lecture et une nouvelle décision.

Une reprise avec la même intention, le même acteur et les mêmes paramètres retrouve l’issue après vérification des droits, même après un changement de candidate. Une autre demande fondée sur une révision périmée donne un conflit. L’ERP conserve la comparaison en cours, relit les valeurs effectives et demande une nouvelle confirmation. Une réponse incertaine se résout par le reçu corrélé à l’intention d’origine. La version active reste une information de contexte. Le reçu privé et l’audit associent l’acteur, la décision, les références et l’instant. Les traces techniques consignent les identifiants de décision et les codes de résultat. [Précédent d’activation E91](../../../../localeo-backend/app/application/qualification_commerciale/service.py) · [Parcours d’activation accepté](README.md#politique-versionnée-et-activation)

## Habilitations et contrat ERP

La capacité dédiée `tarification_solo.simuler` est nominative pour les comptes BACKOFFICE retenus et se cumule avec `qualification_commerciale.consulter`, y compris pour l’historique et le rejeu. M1 s’appuie sur la portée globale du modèle E69, réservée à cette cohorte interne. À chaque entrée, le serveur revalide la session et contrôle la correspondance entre le SIRET autorisé dans le contexte, le profil et les conditions. La navigation passée, l’identifiant d’une condition et le curseur restent de simples références. Une éventuelle restriction territoriale ou par établissement exige une source d’appartenance autoritaire distincte. [Modèle E69](../epic-69-acces-internes/README.md) · [Garde ERP](../../../../localeo-backend/app/security/erp.py)

L’activation suit le précédent du contrôle `ADMIN` historique vérifié et `comptes.administrer`, avec la capacité E92 `tarification_solo.administrer`. Elle dispose d’une entrée **Catalogue et commerçants → Politique tarifaire Solo**, autorisée indépendamment de la consultation E91 et du profil affiché. Les seules routes E92 admises au middleware interne sont celles classifiées par capacité. La session ERP et l’origine attendue sont vérifiées. Les POST, y compris les lectures portant un SIRET, utilisent le jeton CSRF ERP existant. Les gardes sont réévaluées aux frontières de lecture et avant une mutation sensible. Le client masque les actions indisponibles et affiche le refus si la session ou la capacité a changé. [Classification des routes](../../../../localeo-backend/app/security/capacites_routes.py) · [Navigation ERP](../../../../localeo-backend/app/infrastructure/erp/erp-navigation.js)

| Opération sous `/internal/tarification-solo` | Contrat prévu |
| --- | --- |
| `POST /simulations` | Profil UUID, SIRET, décompte strict, budget SMS de simulation facultatif en centimes. Réponse avec référence des conditions, versions et détail TTC. |
| `POST /historiques` | Profil et SIRET autorisés, limite et curseur. Page de conditions, ordonnée par date décroissante puis UUID décroissant. |
| `GET /conditions/{id}` et `POST /conditions/{id}/rejouer` | Détail ou calcul sur l’instantané dans la portée autorisée. Le rejeu reçoit le SIRET de contrôle, le décompte et le budget de référence facultatif. |
| `GET /politiques/activation` | Pour l’administrateur habilité, comparaison de la politique active et de la candidate avec ses références et son état de validation. |
| `POST /activations` et `GET /activations/recu` | Confirmation sur la révision attendue et la candidate approuvée. Lecture privée du reçu de l’intention en cours par son auteur habilité. La clé d’intention voyage en en-tête. |

L’enveloppe d’erreur distingue `401` session expirée, `403` capacité absente, `404` profil ou conditions introuvables dans le périmètre, `409` conflit de version ou dossier incompatible, `422` données invalides et `503` lecture, politique ou schéma indisponible. Le message ERP est spécifique lorsque le compte est déjà autorisé sur le contexte. Les références hors portée reçoivent le refus de lecture commun. Les réponses privées utilisent les en-têtes ERP de non-mise en cache. [Conventions API et OpenAPI](../../architecture/general/conventions-api-openapi.md)

Le backend produit le contrat E92, exporté hors ligne dans `docs/specifications/epic-92-tarification-solo/openapi.json` au moment de l’implémentation. Le générateur et les tests restent au backend. Le préfixe E92 est distinct. Étendre la composition OpenAPI pour préserver les tags `internal` et `tarification_solo`, les schémas de refus et la combinaison cookie ERP avec CSRF sur les POST. Contrôler que l’export E91 conserve ses routes et sa sécurité. Le consommateur M1 est le module ERP, sans contrat à embarquer dans Pro, Live ou Animation à ce stade. [Composition OpenAPI](../../../../localeo-backend/app/main.py) · [Générateur de référence E91](../../../../localeo-backend/scripts/documentation/generate_epic91_openapi.py)

## Consommateurs à venir

La référence E92 permet à Publication et à Pro de comparer le profil applicable et la révision tarifaire avant publication. M2 demande une nouvelle proposition et une nouvelle acceptation du titulaire lorsque les références applicables changent. La publication porte une copie des valeurs acceptées, la version de règle d’éligibilité et la référence d’accord SMS. Après l’arrêté, Animation fournit l’identifiant et la version du décompte et le nombre d’événements éligibles. Tarification calcule alors la même base pour le bilan et le relevé M3. Club consommera la base plafonnée en M4. La durée éventuelle d’utilisation d’une offre avant publication est un choix M2. [Domaines du programme](../transverses/localeo-solo.md#domaines-et-contrats-proposés)

## Données, persistance et migration

Le plan couvre l’ajout des objets E92 et de la capacité nominative, l’état initial sans politique active, les profils E91 existants, les couples code–schéma, le repli et les preuves PostgreSQL. [Plan de migration E92](migration.md)

Les fixtures couvrent les quatre niveaux, le profil incomplet motivé, les refus d’identité, T1 et T2, une réponse perdue et les cas de plafonnement. Le générateur de démonstration garde ses parcours actuels. Si une démonstration ERP E92 est retenue, produire les données via les cas d’usage normaux et vérifier génération, restauration et rejeu sur des cibles jetables. [Règles du générateur](../../../../localeo-backend/scripts/demonstration/AGENTS.md)

## Performance et preuves E59

Les valeurs suivantes sont des budgets initiaux à vérifier sur la recette isolée. Les latences incluent les gardes et l’attente de connexion. Le comptage distingue les accès métier, les vérifications de droits et les bornages transactionnels. Le montage nominatif E91 actuel peut atteindre 16 instructions SQL pour un profil trouvé avant middleware et transactions, dont deux lectures de données qui hydratent les JSON du profil et de la politique. Mesurer les octets hydratés. Une projection E91 plus étroite est le premier levier si le coût observé le justifie. [Persistance et projection E91](../../../../localeo-backend/app/infrastructure/qualification_commerciale/postgres.py) · [Garde nominative](../../../../localeo-backend/app/infrastructure/persistence/comptes_internes.py)

| Parcours | Accès et bornes | Budget initial et preuve |
| --- | --- | --- |
| Nouvelle simulation | Une lecture de la paire active, au plus deux lectures E91 par clé via le service actuel et jusqu’à deux opérations E92 pour insérer ou retrouver l’instantané. Aucun parcours d’acquisition fournisseur ni verrou de politique pendant la lecture E91. | p95 ≤ 500 ms et p99 ≤ 1 s. Mesurer profil complet, incomplet et refus, à froid et à chaud, avec nouvelle condition et réemploi. |
| Historique, détail et rejeu | Une lecture métier par page ou par référence. Filtre SIRET et profil avant pagination par `(constitue_le, id)`. Limite 25, maximum 100, avec une ligne sentinelle. Index aligné sur cet ordre, clé primaire pour le détail et le rejeu. | p95 ≤ 300 ms et p99 ≤ 750 ms. Vérifier plans et compteurs à 10 000 puis 100 000 conditions, puis faire varier séparément l’historique du profil de 100 à 1 000 conditions. Tester les limites 25/100, la première page, une page profonde et l’absence de résultat. |
| Activation et reçu | Validation de candidate avant le verrou. Un singleton et une clé d’intention verrouillés dans un ordre stable, avec contrôles d’accès et écritures atomiques. Le reçu se lit par la paire acteur–clé. | p95 ≤ 700 ms et p99 ≤ 1,2 s hors conflit. Mesurer les attentes de verrou et les conflits avec deux confirmations concurrentes, ainsi que l’effet sur les lectures. |

Mesurer un palier E92 à 2 puis 10 demandes par seconde avec 60 % de lectures ou rejeux, 30 % de simulations sur des conditions déjà constituées et 10 % de nouveaux couples. Tester une même session, puis plusieurs acteurs, un pic et le retour à la normale. En charge mixte, ajouter les témoins E91 de recherche, historique et qualification sur fournisseurs simulés à 6 puis 12 qualifications par minute. Ventiler le temps de garde, l’attente de verrou et l’attente du pool E91, actuellement de deux connexions par processus avec 250 ms maximum d’attente. Fixer une échéance murale E92 de recette de 2 s et propager son solde aux bornes d’accès SQL, avec un résultat de reprise si un commit reste incertain. Documenter topologie, erreurs, débit, mémoire et mesures à froid et à chaud.

Pour E59, rejouer les témoins communs sur référence et candidat dans des conditions comparables. Mesurer les nouvelles routes sur leurs budgets absolus, puis l’effet de leur charge sur les témoins communs. Fixer les tolérances avant mesure. Le dernier bilan E91 signale une tolérance dépassée à 12 qualifications par minute sur un témoin Référencement, à vérifier sur la référence retenue. [Convention performance](../../architecture/general/performance-volumetrie.md) · [Procédure E59](../../exploitation/recette/executer-campagne-tests-performance-api.md) · [Bilan E91](../epic-91-qualification-commerciale-solo/bilan-implementation.md)

### Qualification de la recette TEST fermée

Le périmètre retenu le 27 décembre 2026 couvre une recette pilotée à **2 demandes Solo par seconde au total**, pour des gestionnaires ERP nommés. Le palier de 10 demandes par seconde reste le scénario de montée en charge à qualifier avant élargissement de l’ouverture. Les écarts observés à cette cadence restent dans le bilan. [Bilan et limites de charge](bilan-implementation.md) · [Ouverture sur une cible de recette](exploitation.md#ouvrir-m1-sur-une-cible-de-recette)

Sur la cible éphémère locale, comparer le backend de référence, le candidat seul et le candidat sous charge Solo avec le même jeu synthétique, les gardes effectives, les mêmes pools et la même latence du fournisseur simulé. Distinguer le générateur et l’API par processus. Exécuter trois fenêtres de 4 minutes à 6 cycles E91 par minute. Les cinq témoins sont Référencement, recherche, qualification, historique et détail E91. Chaque témoin fournit 24 mesures par série. Le mixte envoie 480 demandes E92 selon la répartition 60 % lectures ou rejeux, 30 % simulations sur conditions constituées et 10 % nouveaux couples. Consigner les départs, admissions, erreurs, p95/p99 et écarts relatifs. Une interruption qui déforme la cadence donne lieu à un relevé distinct de l’essai comparable.

| Critère fixé avant le tir | Budget de cette recette |
| --- | --- |
| Référencement, recherche, historique et détail E91 | p95 ≤ 1 000 ms |
| Qualification E91 | p95 ≤ 3 000 ms |
| Réponse d’un témoin E91 | Maximum 5 000 ms |
| Lecture et rejeu E92 | p95 ≤ 300 ms et p99 ≤ 750 ms |
| Simulation E92 | p95 ≤ 500 ms et p99 ≤ 1 000 ms |
| Réponse E92 | Maximum 2 000 ms |
| Statut ou corps de réponse inattendu | 0 |

Les plafonds E91 reprennent ceux du plan local E91 du 23 décembre 2026. Les budgets E92 sont ceux de la conception M1. La comparaison chiffre les écarts entre les séries et conserve la marge historique de 20 % + 20 ms comme signal de diagnostic local. Le verdict de la recette fermée s’appuie sur les budgets du tableau, les résultats des gardes, la comparabilité des séries et les révisions effectivement mesurées. Rapports précédents dans `localeo-backend/.artifacts/e91-v02/performance/plan-local.md` et `localeo-backend/.artifacts/e92-e59-isole/plan-local.md`.

## Preuves et impacts documentaires

| Critère | Propriétaire et résultat | Preuves prévues | Impacts à traiter |
| --- | --- | --- | --- |
| T-01 | Domaine E92 pour profil, secours et centimes, application pour l’autorisation et la lecture, ERP pour l’expression du prix. | Tests purs des bornes et types, orchestration avec profils E91 de référence, contrat HTTP et refus, absence d’appel fournisseur, test du montant avant plafond à la borne de transport et budget SMS inchangé. Recette de simulation ERP sur bureau, 320/390 px, zoom 200 %, clavier, erreur locale et réponse tardive. | Contrat canonique E92 et lecteur ERP. Préparer les fixtures T-01 et le cas incomplet réel en jonction E91 sur TEST. |
| T-02 | Conditions immuables du domaine et transactions de création/activation. | Sur PostgreSQL jetable, capture P1/T1 puis activation T2 pendant la lecture, absence de doublon à l’insertion, rejeu après recalcul E91, même intention avec réponse perdue puis nouvelle activation tierce, deux décisions concurrentes et retour T1→T2→T1. En navigateur, recetter P1 et P2 du même SIRET avec réponses inversées, l’arrivée directe C1 lorsque E91 est indisponible, la première activation, l’annulation, le remplacement de candidate et le reçu corrélé. Vérifier les droits, le focus, le clavier et le rendu à 320/390 px avec texte à 200 %. | Migration et reçus, preuves de coexistence E91, plans et charge. Jonction TEST et gel réel en M2 selon la spécification. |

En reprise de C1, vérifier 10,00 € TTC pour 30 événements puis 10,50 € TTC pour 31, avec profil et barème d’origine. Après capture de T1 suspendue pendant la lecture E91, activer T2 et obtenir 10,00 € TTC en T1 pour P1, puis 9,00 € en T2 dans une nouvelle simulation avec P1. En recette de qualification, exécuter les contrôles d’architecture, les tests ciblés via le lanceur isolé, les tests PostgreSQL et de contrat, puis le navigateur. Les assertions portent sur le domaine et ses entrées réelles. [Scénarios fonctionnels](README.md#critères-et-jeux-de-recette) · [Contrôles du backend](../../../../localeo-backend/AGENT.md#vérifier-et-rendre-compte)

La documentation d’exploitation décrira le montage de la candidate approuvée, l’ouverture du lot, les contrôles de readiness, le diagnostic par référence et la reprise d’une activation. L’ERP porte les nouveaux gestes M1. Le guide Commerçant couvre les actions dans Pro et le guide Animation la gestion des animations collectives. Les deux seront réexaminés lors de l’évolution de leurs parcours. [Impacts fonctionnels et guides](README.md#échanges-fonctionnels-et-impacts)

## Revues et prochains arbitrages

- **Invariants.** Les constats sur l’identité datée, les entiers stricts, la capture de T1, le rejeu et la bascule avec reçu ont été intégrés au modèle et aux preuves T-01 et T-02.
- **Contrats.** La revue identifie la différence entre le résumé historique E91 et le profil complet, la garde E91 au point de jonction et la composition OpenAPI à vérifier. Le contrat E91 continue d’être vérifié par ses témoins.
- **Accès.** La revue a vérifié la portée globale E69, l’admission des routes internes et la vérification d’une intention d’activation. La cohorte habilitée, la provenance de la candidate et les refus font partie de la recette.
- **Performance.** La revue du brouillon a vérifié le coût de la projection E91, la contention du pool et les index. Les scénarios chiffrés couvrent la volumétrie, les sessions simultanées et la charge mixte.
- **UX.** La revue du brouillon a distingué l’entrée d’administration du panneau E91 et ajouté la vérification du reçu après une réponse perdue, y compris lorsqu’une activation tierce intervient.

La durée d’utilisation d’une offre et le barème commercial du pilote restent à décider aux jalons consommateurs. Les preuves applicatives, PostgreSQL, E59 et navigateur sont à produire lors de la qualification, puis la jonction doit être vérifiée sur les SHA réellement servis par TEST. [Traçabilité fonctionnelle](README.md#matrice-de-traçabilité-et-preuves-à-produire)

L’ordre de réalisation prévu commence par le calcul de domaine et la projection E91, puis ajoute la persistance, le catalogue d’accès et l’activation. Les cas d’usage, l’API et l’ERP sont raccordés sur les mêmes fixtures avant les comparaisons de charge et la recette de jonction.
