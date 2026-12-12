# Moteur d’animation — compte rendu d’implémentation

Branche commune : `feat-moteur-animation`, dans les cinq dépôts indépendants. Source de vérité : [spécification](localeo_animation_engine_spec.md), [conception technique](conception-technique.md) et [documents d’entrée](contrats/README.md). Ce suivi distingue code local vérifié, fonctionnalités raccordées et recette avant ouverture.

## 4 décembre 2026 — E55-A04, retrait du limiteur de lectures Live

La [décision E55-A04](conception-technique.md#e55-retrait-limiteur-live-20261204)
confie le débit des quatre lectures Live au quota d’entrée. Les lectures continuent
de vérifier le jeton et l’accès à la participation. Le retrait comprend la route
et les planifications de purge, le CLI historique, ses contrats et la migration
`v355`. L’exécuteur réserve l’installation de l’ancienne politique aux révisions
qui l’utilisent. La [procédure](exploitation-moteur.md#e55-retrait-limiteur-live-20261204)
livre la révision et la migration dans une seule fenêtre.

- Les 102 tests HTTP ciblés valident notamment le `429` avant la lecture, son délai,
  le retour à l’expiration et les refus d’accès personnels. Les contrats E41/E42
  et les copies utilisées par les tests Animation et Commerçant sont alignés sur
  le producteur. [Tests du quota d’entrée](../../../../localeo-backend/tests/api/test_quota_entree_lectures_live.py)
- La campagne ordonnanceur, migration et registre de démonstration a réussi ses
  85 tests sur PostgreSQL jetable. Le scénario de retrait vérifie l’admission
  d’un autre batch pendant le passage par le schéma `v354`, puis l’absence des
  tables de quota, l’arrêt de la purge et la lecture de son historique après
  `v355`. [Tests de transition](../../../../localeo-backend/tests/integration/test_ordonnancement_e87_postgres.py)
- Sur une copie isolée du retrait et une base encore en `v354`, les 59 tests
  de transition, d’ordonnancement, de registre et de contrat ciblé réussissent.
  Les 832 contrôles d’architecture réussissent sur cette même copie.
- La recette de démonstration a produit 11 succès lors de la campagne initiale.
  Les trois scénarios repris sur la copie indexée avec un chemin temporaire
  court ont réussi. Ils couvrent les relations du jeu généré et la sauvegarde,
  la restauration et la reprise après interruption.
- Les guides utilisateur Animation et Commerçant couvrent les gestes de gestion.
  Les lectures modifiées appartiennent aux parcours publics Live. Les deux
  copies embarquées ont été comparées aux PDF canoniques.

Trois scénarios PostgreSQL voisins échouent aussi sur la référence `d507bfdf`.
Ils concernent la fin d’une commande après attente, le lieu courant sans contenu
publié et la fenêtre de recherche. La recette sur une cible Render relève de
la procédure de livraison.

<a id="e55-prompt-ancrage-20261115"></a>
## 15 novembre 2026 — complément : rechercher les lieux et contextualiser les énigmes

Évolution **E55-PROMPT-ANCRAGE-20261115**, après le premier passage 1.3 décrit
ci-dessous. La [spécification PC-06 à PC-10](localeo_animation_engine_spec.md#e55-prompt-ancrage-20261115),
la [conception](conception-technique.md#e55-prompt-ancrage-20261115) et la
[procédure opérateur](exploitation-moteur.md#e55-prompt-ancrage-20261115) sont
actualisées pour la précision utilisateur : recherche préalable sur les
lieux et commerces, énigmes propres à leurs particularités, venue justifiée.
Le statut de l’epic reste **En cours**.

Le complément implémente le gabarit **Chasse 1.4**. L’outil d’IA externe doit
consulter les sources, distinguer faits/fiction/préparatifs et fournir
`dossier-recherche.md` séparément de `chasse.json`, seul importé. Le backend
ne cherche pas sur le web et ne persiste pas ce dossier. Un prérequis absent
doit être déclaré sans produire un jeu faussement achevé. Les identités du
brief, le schéma 1.0 et les garanties PC-01/04/05 restent conservés. Les tests
portent sur le backend de base `4da7d280` et le projet de base `358ce3f`, avec
les changements locaux 1.3 puis 1.4 sur `main`.

| Contrôle propre au complément 1.4 | État et preuve attendue |
| --- | --- |
| PC-06/08/09 — recherche, provenance, livrables et limites | **Implémenté et relu** : instructions 1.4 de recherche préalable, identité des lieux, sources vérifiables et livrables distincts. Revue indépendante finale sans défaut bloquant restant ; rapport projet `.artifacts/chasse-ancrage-revue.md`. |
| PC-07/10 — lien au lieu, venue utile et personnes | **Relu indépendamment** : test de substitution, lien fait/action/réponse, faits/fiction/préparatifs et absence d’échange obligatoire. Le constat `interactionCommercant` non vide → `ASK_MERCHANT` obligatoire a été traité dans le gabarit : `null` dans les nouvelles missions, rencontre facultative seulement dans le récit ou la consigne. Rapprochement du dossier avec l’identifiant/empreinte/version du prompt lorsqu’ils sont fournis. Corrections relues dans le même rapport. |
| PC-01/04/05 — constructeur, import et domaine | **131 tests ciblés réussis**, sans skip, sur l’arbre 1.4 corrigé, par `scripts/validation/test_isolated.py`, sur les six fichiers ciblés du premier passage. Rapport backend `.artifacts/chasse-ancrage-unit-final.xml`. |
| PC-01/05 — persistance, exports et historique | **42 tests PostgreSQL réussis**, sans skip, sur l’arbre 1.4 : `tests/security/test_generation_animation_postgres.py` (34) et `tests/security/test_preparation_accompagnee_postgres.py` (8), par le lanceur isolé avec l’URL de la base jetable sur le port 55452. Historiques 1.2 et 1.3 conservés après révision explicite 1.4, contexte et empreinte persistés, exports et Passeport 1.1 inchangés. Rapport backend `.artifacts/chasse-ancrage-postgres-final.xml`, journal homonyme `.log` et manifeste `.artifacts/chasse-ancrage-postgres-manifest.json`. |
| Architecture | **734 contrôles réussis**, sans skip, sur l’arbre corrigé : `tests/architecture`, `tests/domain/test_domain_dedicated_classes.py` et `tests/application/use_cases/test_use_case_business_test_coverage.py`, avec le lanceur isolé. Rapport backend `.artifacts/chasse-ancrage-architecture-final.xml`. |
| Documentation | **Réussi** : `scripts/check_guidance.py` sur les six documents, 103 guides et 1 460 liens locaux, sans erreur ni avertissement ; rapport projet `.artifacts/chasse-ancrage-guidance-final.json`. `scripts/sync_documentation.py --check-sources` : 150 sources vérifiées. `git diff --check` réussi dans les deux dépôts. |
| Génération complète et terrain | **Non exécutés** : génération avec recherche effective, relecture du dossier et du jeu, confirmation des observations et préparatifs, puis compréhension au pilote. |

Les trois rapports XML finaux ont été relus : aucun échec, erreur ou skip.
Le cluster PostgreSQL jetable sur le port 55452 est arrêté : `pg_ctl status`
retourne 3, le fichier `postmaster.pid` est absent et la connexion est refusée
après l’arrêt. Aucun service ou jeu de données opérateur n’est utilisé.

Une recherche réelle sur quatre pages officielles à Latresne, ouvertes le
15 novembre 2026, est consignée dans le rapport projet
`.artifacts/chasse-ancrage-recherche.md`. Elle sert d’exercice éditorial,
sans injecter ces faits en dur dans le produit. La [page historique de la mairie](https://www.mairie-latresne.fr/latresne-au-fil-du-temps/)
mentionne un objet exposé à la médiathèque sans préciser les détails nécessaires
à une énigme d’observation : il faut demander un complément avant de l’écrire.
L’[annonce des Culturables publiée le 15 mai 2023](https://lisons-sous-la-pluie.fr/2023/05/15/les-culturables-patrimoine-en-scene-etang-des-sources/)
documente un événement du 3 juin 2023 associant culture et nature à l’étang des
Sources ; elle ne prouve aucune activité actuelle ni présence de personnel.
Ces recherches ne constituent ni une génération fournisseur complète ni une
confirmation terrain.

Impacts : backend et documentation centrale. Aucun contrat, écran,
client embarqué, statut métier, migration ou permission supplémentaire.
L’opérateur doit disposer d’un accès web dans son outil d’IA externe ; aucune
configuration fournisseur backend n’est ajoutée. Le générateur de démonstration
ne compose pas ces prompts et les contenus existants restent compatibles ;
aucune régénération de données n’est requise. Les anciens prompts sont conservés
à l’identique ; une révision explicite permet d’utiliser 1.4.

Les tests et la revue portent sur les instructions et leur intégration, pas
sur la qualité d’une génération réelle encore à exécuter. Le backend est
committé et poussé sur `origin/main` sous `b417e6319207f5f74268ec36196983980715cdf1`,
avec égalité du HEAD local et de la référence distante vérifiée. La documentation
est livrée dans son dépôt indépendant. Le déploiement et la recette terrain
restent à vérifier ; aucune donnée opérateur n’a été modifiée par cette tâche.

<a id="e55-prompt-clarte-20261115"></a>
## 15 novembre 2026 — récit communal et énigmes compréhensibles

Ce bilan correspond au **premier passage Chasse 1.3**, antérieur au complément
1.4 décrit ci-dessus ; ses preuves et limites conservent cette portée.

Évolution **E55-PROMPT-CLARTE-20261115**, rattachée à la
[spécification PC-01 à PC-05](localeo_animation_engine_spec.md#e55-prompt-clarte-20261115)
et à la [conception](conception-technique.md#e55-prompt-clarte-20261115).
Versions testées : backend `4da7d280` et projet `358ce3f`, avec les changements
locaux de cette évolution, sur `main`. Aucun changement d’état de l’epic.

Le gabarit **Chasse 1.3** précise l’intrigue, le rôle du joueur, l’apport de
chaque scène et la résolution finale. Il exige des consignes directes, une
source accessible, des réponses déductibles et des aides explicatives. Une
auto-vérification demande de résoudre chaque défi avant de produire le JSON.
La commune vient de `uow.villes` par l’UUID de l’opération ; elle figure dans
les messages et le contexte conservés, couverts par l’empreinte du prompt.

| Critères | Preuves locales exécutées |
| --- | --- |
| PC-01 et PC-05 — constructeur et compatibilité | **131 tests réussis**, sans skip, par `scripts/validation/test_isolated.py` : `tests/application/services/test_contenu_generation_t2.py`, `test_generation_adresse_commercant.py`, `test_verification_reponse_generation.py`, `tests/application/test_contrats_preparation_t3.py`, `tests/domain/animation_locale/test_generation_animation_dedicated.py` et `test_compilation_chasse_t3.py`. Contexte canonique malgré des adresses d’une autre commune, identité territoriale, données filtrées, déterminisme/empreinte/export, ancien import à deux missions, formats, contrôle consultatif et compilation. Rapport backend `.artifacts/chasse-prompt-unit-final.xml`. |
| PC-02 à PC-04 — consignes éditoriales | Revue indépendante en lecture seule du gabarit, des champs projetés et de la conception : aucun défaut bloquant identifié. Exercice de synopsis et d’énigme de librairie à Martignas-sur-Jalle, dans une fête fictive, avec source/action/réponse explicites et solution justifiée. Rapport projet `.artifacts/chasse-prompt-revue.md`. Cet exercice n’est pas une génération fournisseur complète. |
| PC-01 et PC-05 — worker et stockage | **41 tests PostgreSQL réussis**, sans skip : `tests/security/test_generation_animation_postgres.py` (33) et `test_preparation_accompagnee_postgres.py` (8), par le même lanceur avec `--postgres-test-url postgresql+psycopg://audit_test@127.0.0.1:55452/localeo_audit_test`. Nom canonique Martignas-sur-Jalle malgré l’adresse Latresne, contexte/empreinte conservés en SQL, exports JSON/texte exacts, ancien export inchangé après renommage, révision explicite au nouveau nom et historique 1.2 préservé. Commune absente : échec de préparation Chasse sans faux prompt ni consommation supplémentaire ; Passeport 1.1 inchangé. Rapport backend `.artifacts/chasse-prompt-postgres-final.xml`. |
| Frontières d’architecture | **734 contrôles réussis**, sans skip : `python scripts/validation/test_isolated.py tests/architecture tests/domain/test_domain_dedicated_classes.py tests/application/use_cases/test_use_case_business_test_coverage.py -q`. Rapport backend `.artifacts/chasse-prompt-architecture-final.xml`. |

La première suite ciblée donne 130 succès et un échec : une ancienne requête
de test des paramètres de préparation omettait `dotation`, déjà obligatoire.
Le même échec est reproduit sur le seul `HEAD` backend `4da7d280` dans un
worktree temporaire propre (`.artifacts/chasse-prompt-baseline.xml`), retiré
après contrôle. La fixture fournit désormais explicitement une dotation
Coffrets ; les assertions de refus et de normalisation restent identiques.
La première tentative d’architecture donne 733 succès et une erreur Windows
de duplication du handle de sortie d’un sous-processus Git. La relance avec
sorties dans des fichiers natifs réussit, sans changement du garde testé.
Les journaux des premières tentatives sont conservés, sans les assimiler à
des passages verts.

La première recette PostgreSQL donne 31 succès et deux échecs de fixture :
la suppression ORM d’une commune chargeait une relation vers une table hors
du schéma de test. La suppression SQL explicite dans les seuls cas de test
« commune absente » corrige ce montage, sans modifier le producteur. Les
rapports de cette tentative restent disponibles sous
`.artifacts/chasse-prompt-postgres-results.xml` et
`.artifacts/chasse-prompt-postgres-tests.log`.

Contrôles documentaires : `python scripts/check_guidance.py` avec les six
documents concernés, **103 guides et 1 447 liens**, aucune erreur ni
avertissement ; `python scripts/sync_documentation.py --check-sources`,
**150 sources vérifiées**. `git diff --check` réussi dans les deux dépôts.
Le cluster PostgreSQL jetable sur le port 55452 est arrêté, sans listener ni
`postmaster.pid` ; aucun service opérateur n’est touché.

Impacts : backend et documentation centrale ; aucun contrat API/JSON Schema,
écran ou client embarqué modifié. Aucune migration, permission ou configuration
fournisseur supplémentaire. Le générateur de démonstration ne compose pas
ces prompts ; ses contenus restent compatibles et ne sont pas réécrits.
Les prompts antérieurs restent exportables à l’identique ; une révision
explicite permet de bénéficier de 1.3. Le Passeport conserve son gabarit 1.1.

Limites : aucun appel à un fournisseur IA, génération d’images ou essai avec
des joueurs n’est exécuté. La qualité effective des histoires et leur
compréhension restent à relire sur les prochaines réponses puis au pilote.
Aucune mesure de capacité de production n’est déduite de ces tests ; les
conditions d’ouverture E55 restent applicables. Aucun commit, push,
déploiement ou changement de données opérateur n’est effectué pour cette évolution.

## 31 octobre 2026 — traitement ERP des demandes plus explicite

Attendu : guider l'opérateur dans le traitement d'une demande d'animation.
La console présentait déjà trois étapes mais conservait les textes techniques
au premier plan et un accès secondaire au prérequis de qualification. Le banc
de reproduction échoue avant correction sur l'absence d'action prioritaire
vers le suivi du service pour une demande `A_COMPLETER`.

Le correctif affiche **Votre prochaine action**, avec qualification ou complément
en priorité lorsqu'ils sont requis. Il propose ensuite **Générer → Importer et
contrôler → Relire et transmettre**, une étape à la fois. Le prompt complet reste
copiable sans déplier son texte ; le fichier JSON devient l'entrée principale,
le collage une alternative. Les étapes acquises viennent du serveur, une
pré-vérification conforme restant **À enregistrer**. La confirmation finale
indique **Proposition transmise**, rappelle la publication séparée et permet
de poursuivre la préparation ou de traiter une autre demande.

Le guidage est contextualisé par les droits, y compris pour une révision du
prompt interdite. Les détails techniques et actions secondaires restent
repliés. Les marges s'adaptent aux petits écrans et au zoom, sans nouveau
fichier CSS ni empilement de corrections concurrentes.

Preuves sur backend de base `41bb279` et projet `607e27c`, avec modifications
locales préservées :

- `node tests/browser/generation-erp.cjs` réussi à 1280 et 390 px : copie
  intégrale, import/collage, vérification sans écriture, versions et réponses
  tardives, dépôt, reçu sans rejeu, relecture, traitement et purge.
- `node tests/browser/generation-erp-guidance.cjs` : **261 contrôles réussis**
  à 1280/390 px et 320 px avec zoom CSS 200 %, qualification/complément,
  droits, attente, étapes acquises, confirmation finale et focus clavier.
  Captures bureau, mobile et zoom relues ; absence de défilement horizontal
  et largeur du titre suffisante pour conserver le mot « Traitement » entier.
- **54 tests Python ciblés réussis**, aucun ignoré :
  `tests/api/test_animation_console_navigation.py`,
  `tests/api/test_verification_reponse_generation_api.py`,
  `tests/application/services/test_verification_reponse_generation.py` et
  `tests/api/test_generation_animation_integration_review_t2.py`, via
  `scripts/validation/test_isolated.py`.
- **623 contrôles d'architecture et de recensement réussis** via le lanceur
  isolé. La revue indépendante ne relève aucun affaiblissement des gardes,
  commandes, versions ou reçus.

Les parcours navigateur utilisent le template et les assets ERP réels avec
API synthétique. Les doubles Python de vérification/génération étaient
identiques à HEAD mais n'exposaient plus le port de réversibilité existant ;
ils ont été adaptés aux contrats courants, sans changer les règles de production.
Le double du dépôt rend désormais la page de réponses et les résumés attendus ;
la fixture de reçu historique omet les champs optionnels récents. Les assertions
de comportement et de compatibilité sont conservées.

Documentation : `check_guidance.py` (**94 guides**, aucune erreur),
`sync_documentation.py --check-sources` (**130 documents**) et `git diff --check`
réussis dans les deux dépôts concernés.

Impacts : backend ERP et documentation canonique ; [conception T6-UX02](conception-technique.md#t6-ux02--traitement-guidé-des-demandes-dans-lerp)
et [procédure opérateur](exploitation-moteur.md#2-surveiller-la-génération)
actualisées. Aucun changement de contrat API, règle métier, persistance,
migration, variable d'exploitation ou générateur de démonstration : seuls la
présentation et ses tests changent. Animation, Live, Pro et Marketplace ne
nécessitent pas de changement pour ce correctif. Aucune opération sur une
demande réelle, recette hébergée, commit, push ou déploiement effectué.

## 1er octobre 2026 — correctif du flyer dans le kit commerçant

Le kit régénérait un flyer de mission à la place du flyer officiel téléchargé
depuis Animation. Le correctif sépare les usages : `flyer-animation.pdf` reprend
exactement les octets du PDF officiel courant, s’il est publié et diffusable
dans `APPLICATION_COMMERCANT` ; la sélection commune à Animation n’effectue
aucun repli vers un ancien PDF si le document courant n’est pas diffusable.
`support-mission.pdf` existe uniquement pour un
support public autorisé. `qr-lieu.pdf` et le mode opératoire privé sont conservés.
Le fichier historique `flyer-joueurs.pdf` n’est plus produit.

Avant publication ou sans flyer officiel disponible, le kit reste téléchargeable
et le guide explique l’absence du PDF et invite à télécharger à nouveau après
publication. Aucun aperçu privé n’est exposé. Chaque téléchargement relit la
version courante ; une archive déjà téléchargée reste inchangée.

Périmètre : backend et documentation canonique. Le contrat JSON reste inchangé,
les interfaces consomment toujours le même téléchargement ZIP : aucune
modification frontend n’est nécessaire. Aucune migration ni régénération du
jeu de démonstration n’est requise, car le correctif assemble les documents
existants à la lecture. La recette attendue est décrite dans
[l’exploitation](exploitation-moteur.md#kit-commerçant-et-suivi-de-préparation--livraison-du-24-septembre-2026)
et la [recette pilote](recette-pilote.md).

Preuves locales sur le backend de base `9c937af` avec les modifications locales
du correctif :

| Contrôle | Résultat |
| --- | --- |
| Reproduction avant correction | Échec attendu sur l’absence de `flyer-animation.pdf` dans le ZIP. |
| Tests backend ciblés | **41 réussis**. |
| Architecture et flyer | **444 réussis**, **2 contrôles QA de décodage QR ignorés**, dépendance optionnelle `zxing-cpp` absente. |
| Documentation | Guides et liens contrôlés : **956 liens**, aucune erreur ni avertissement ; **118 sources exportées** vérifiées. |
| Consommateur Commerçant | **17 tests réussis** : `npm.cmd test -- src/features/animations/components/AnimationKitSection.test.jsx src/features/animations/flyerApi.test.js`. |
| Diff backend | `git diff --check` réussi. |

Total : **485 tests backend et 17 tests frontend réussis**. Les deux contrôles
QA ignorés restent non exécutés. Aucun déploiement ni
validation sur une cible réelle n’a été réalisé au titre de ce correctif.

## 26 septembre 2026 — E55-UX-12 : supports par responsable

Évolution [E55-UX-12](conception-technique.md#e55-ux-12--supports-par-responsable-26-septembre-2026),
à partir de Backend `c7f6e6b`, Animation `c8b41b7`, Commerçant `5e0c212`
et Projet `bc78c97`, sur `feat-moteur-animation`. L’epic reste **En cours**.

Le gestionnaire ne voit que les supports des POI ; sans POI, la rubrique est
absente et le suivi des commerces demeure. À l’acceptation d’une mission Chasse,
le backend prépare son QR dans la transaction de décision. Le kit commerçant
contient `qr-lieu.pdf`, distinct du flyer d’accès au support public/inscription et
du guide privé. Les anciens accords utilisent la commande versionnée
`POST /kit/preparer` lors du téléchargement ; les GET restent sans mutation.
Un QR actif valide est réutilisé et « Je suis prêt » reste indépendant.

La jauge attribue désormais les supports commerçants à Commerces et les supports
POI à Terrain ; les contrôles inapplicables sont exclus. Les contrats OpenAPI
canonique et embarqués Animation/Commerçant sont régénérés depuis les 619 routes
du producteur isolé. Marketplace conserve le contrat de scan existant.

Preuves locales :

| Périmètre | Résultat |
| --- | --- |
| Backend ciblé | **88 tests réussis**, **24 tests PostgreSQL non exécutés** faute de cible jetable : acceptation atomique, reprise historique, refus et versions, absence de rotation silencieuse, lectures pures, QR PDF et jauge. Après stabilisation de l’horloge du test, les 14 tests de supports concernés repassent. |
| Architecture backend | **422 tests réussis**, runner isolé : architecture, classes domaine et couverture des use cases. |
| Animation | **163 tests Node réussis**, types/lint/build isolé réussis ; **254 contrôles navigateur** préparation à 1280/390 px et **108 contrôles de jauge** à 1600/390 px, dont commerce sans QR orienté vers Commerces, sans contrôle Terrain inapplicable. |
| Commerçant | **106 tests Animation réussis** (105 dans la suite puis ajout et passage du scénario de support devenu indisponible, composant 12/12), **31 contrôles de contrat API réussis**, build isolé réussi, **13 scénarios navigateur réussis**. |
| Visuel | Captures bureau/mobile des deux interfaces et `qr-lieu.pdf` synthétique examinés ; aucun débordement constaté. |
| Documentation | Contrôle des guides/liens et des 118 sources exportées réussi. |

Commandes Commerçant : Vitest local sur `src/features/animations` et
`src/lib/api/contracts.test.js` ; `node scripts/build-browser-tests.mjs` ;
Playwright sur `animation-kit.spec.js`, `hunt-missions.spec.js`,
`animations.spec.js` et `animation-flyer.spec.js`, serveur isolé sur 4173.
La perte de réponse POST est simulée dans le navigateur desktop ; le téléchargement
suivant réutilise le support sans deuxième préparation.

La revue indépendante couvre rôles, confidentialité, ordre des verrous,
atomicité et conservation des supports imprimés. Elle a demandé de vérifier la
version de définition du QR publié, en plus de l’identifiant de configuration,
et de porter au domaine le refus de recréer un QR après publication.
Ces constats sont corrigés et relus ; les assertions PostgreSQL vérifient aussi
un seul QR lors d’un rejeu concurrent et aucun QR après échec du reçu.

Commande backend : `scripts/validation/test_isolated.py` sur les tests
`application/animation_locale/test_supports_commerce_chasse.py`,
`test_kit_animation_commercant.py`, `test_avancement_preparation.py`,
`test_assemblage_sans_attestation_terrain.py`, les tests domaine
`test_supports_commerce_chasse.py` et `test_preparation_verifiee.py`, les API
`test_kit_animation_api.py`, `test_missions_commercantes_api_t3.py`,
`test_avancement_preparation_api.py`, et les scénarios sécurité PostgreSQL
`test_missions_commercantes_postgres.py`, `test_preparation_chasse_postgres.py`.

Limites de livraison : scénarios PostgreSQL non exécutés faute de cible jetable,
aucune recette physique avec téléphone ni déploiement réalisés. Les échecs de
la suite élargie documentés pour E55-UX-11 n’ont pas été réexécutés pour cette
évolution ciblée. Aucune migration ni génération de données réelle n’est requise.
Livrer backend puis Commerçant avant Animation pour préserver le parcours des
anciens accords. Aucun commit ou push réalisé au titre de cette évolution.

## 26 septembre 2026 — E55-UX-11 : Terrain simplifié

Évolution [E55-UX-11](conception-technique.md#e55-ux-11--terrain-simplifié-26-septembre-2026),
à partir de Backend `c4a0d99`, Animation `9bc47d4` et Projet `c2ff6e0` sur
`feat-moteur-animation`, avec les modifications locales de préparation Commerçant
antérieures conservées. L’epic reste **En cours**.

Terrain présente les supports QR et les déclarations de préparation des commerces.
Le guide est facultatif. Fiches de visite, vérification de chaque mission et
checklist organisateur ne sont plus proposées ni exigées pour publier. Le domaine
conserve accords et conditions confirmées, références des lieux, cohérence du
parcours, dates, QR, financement et publication explicite. La jauge retire les
trois anciens contrôles de son dénominateur (dix contrôles au maximum, Terrain
limité aux QR applicables), sans les valider artificiellement.

La revue a identifié puis fait corriger une dépendance auparavant portée par
la fiche POI : le QR doit correspondre à l’édition courante du lieu. Le helper
de domaine commun vérifie ce point avant publication et dans l’exploitation
après publication, sans nouvelle attestation. Les recontrôles spécifiques des
changements de période/capacité restent inchangés.

Preuves locales exécutées :

| Périmètre | Résultat |
| --- | --- |
| Backend ciblé | **136 tests réussis** : compilation, préparation QR, paramètres, assemblage sans attestations, jauge, catalogue Chasse/readiness, API protégée/interne, contrats de préparation et générateur de démonstration. |
| Architecture backend | **421 tests réussis**, via le runner isolé : `tests/architecture`, recensement domaine et couverture des use cases. |
| Animation | **163 tests Node réussis**, types et lint réussis, build isolé réussi. |
| Préparation intégrée navigateur | **244 contrôles réussis** à 1280/390 px : absence des anciens formulaires, QR et téléchargement, reprise réseau, jauge actualisée, suivi replié/inactif/indisponible, publication et lecture seule sans mutation. |
| Autres parcours navigateur | `hunt-progress.mjs` : **86 contrôles réussis** à 1600/390 px ; `preparation-tracking.mjs` réussi à 1280/390 px. |
| Documentation | `check_guidance.py` et `sync_documentation.py --check-sources` réussis ; 118 documents exportés vérifiés. |

Commandes frontend : `node --test tests/*.test.mjs`, `node node_modules/typescript/bin/tsc --noEmit`,
lint via ESLint local, `node scripts/build-generation-tests.mjs`, puis
`node tests/browser/hunt-preparation.mjs`, `node tests/browser/hunt-progress.mjs`
et `node tests/browser/preparation-tracking.mjs`. Captures synthétiques dans
`localeo-animation/tmp/generation-browser-captures/hunt-terrain-*.png`.

La revue indépendante a contrôlé la convergence des routes ERP/portail,
l’absence de fausses validations et les contrôles QR ; le cas applicatif
postpublication couvre aussi un QR actif d’une ancienne édition POI.
Les scénarios PostgreSQL de publication et d’édition POI sont adaptés, mais
**non exécutés** faute de base jetable fournie.

La suite backend élargie a produit **624 réussites, 7 skips et 10 échecs**.
Les dix échecs sont reproduits à l’identique sur `HEAD c4a0d99`, extrait dans une
copie indépendante (`tmp/terrain-baseline-python`) : **10 échecs et 8 réussites**
sur les quatre fichiers concernés. Journal local :
`localeo-backend/tmp/terrain-baseline-results.txt`. Dette confirmée :
`test_lot3_catalogue.py` (1), `test_missions_medias_t3.py` (2),
`test_modification_animation_en_cours.py` (3), `test_tirage_tous_lots_animation.py`
(4). Les sept skips existants concernent les repositories PostgreSQL dédiés
conservation, conversion, exploitation, exécution, paramètres et préparation,
dont la fixture exige une base jetable explicite ; aucun skip ajouté.

Les preuves nouvelles sont notamment dans `test_assemblage_sans_attestation_terrain.py`,
`test_compilation_chasse_t3.py`, `test_preparation_verifiee.py`,
`test_avancement_preparation.py` et `test_avancement_preparation_api.py`.
Elles vérifient aussi les refus à conserver, pas seulement l’absence des
anciennes erreurs de checklist. Les scénarios PostgreSQL restent une limite
d’intégration ; la suite élargie n’est pas déclarée entièrement verte.

Contrats HTTP et schémas conservés : aucune migration ni génération de faux
dossiers. Les anciennes données/API restent disponibles. Le générateur de
démonstration utilise des moteurs classiques et ne fabrique pas de telles
attestations ; aucune adaptation de données ni génération réelle demandée.
Marketplace et Commerçant restent compatibles. Livrer le backend avant Animation.
Aucun commit, push ou déploiement réalisé ; aucune recette sur une cible réelle.

## 26 septembre 2026 — préparation côté commerçant (E56-UX-01)

L’évolution du 26 septembre simplifiant la préparation dans **Localeo Commerçant**
est suivie sous [E56-UX-01](../epic-56-validation-participation-commercants-animation/README.md#e56-ux-01--préparation-commerçant-simplifiée-26-septembre-2026).
Elle conserve les règles E55 de choix de mission, les conditions confirmées,
l’accès privé au kit et la distinction acceptation/préparation terminée.

## 24 septembre 2026 — E55-UX-08 : sélections et navigation communes

Évolution [T6-UX08](conception-technique.md#t6-ux08--sélections-et-fil-dariane-communs-e55-ux-08)
de l’[epic 55](../../roadmap/en-cours/epic-55-chasse-tresor-commercante-backlog.md),
vérifiée localement sur les arbres de travail à partir d’Animation `ef5bbc7`
et Projet `b8ac7db`. Le statut de l’epic et sa recette terrain restent inchangés.

Les sélecteurs partagés remplacent les variantes de création/configuration.
Les fiches marchands s’ouvrent depuis les sélections et les prestations des
coffrets. Le catalogue marchand parcourt toutes les pages. Le fil d’Ariane
partagé reprend le Passeport sur bureau/mobile ; la Chasse conserve ses phases
de génération puis de préparation. Ses cinq premières rubriques de création
sont Modèle, Commune, Informations, Commerçants et Mission & règles, puis le
récapitulatif précède la demande explicite de proposition.

| Critères | Preuves exécutées dans `localeo-animation` | Résultat |
| --- | --- | --- |
| A, B, C | `node tests/browser/animation-selection.mjs` | Passeport à 390/1280 px : sélection clavier, inéligibilité, popins chargées à l’ouverture, erreur/réessai, focus, fiche marchand imbriquée, quantités et retours sans mutation. |
| A, B, D | `node tests/browser/animation-lots.mjs` | Tombola, détails et configuration : choix/quantités persistés, retrait des coffrets absents, concurrence paiement et verrous après paiement/publication ; mobile et bureau. |
| A, C, D | `node tests/browser/generation-preparation.mjs` | 34 contrôles à 390/1280 px ; brief guidé, réutilisation, confirmations et réconciliation préservés. |
| A, C, D | `node tests/browser/hunt-preparation.mjs` | 194 contrôles à 390/1280 px ; navigation, conservation des brouillons, commandes incertaines, financement et contrôles de préparation. |
| C, D | `node tests/browser/leo-assistant.mjs` | Trois modèles, entrée Passeport/Tombola manuelle et Chasse avec Léo, mobile/bureau. |
| D | `node --test tests/*.test.mjs` | 161 tests réussis, aucun échec ni test ignoré ; pagination, lecture seule, éligibilité, prix partiels et contrats inclus. |
| D | TypeScript, ESLint et `node scripts/build-generation-tests.mjs` | Réussis ; avertissement de bundle supérieur à 500 ko déjà présent avant cette évolution. |

Les captures de sélection, détail et navigation ont été inspectées aux deux
tailles. La revue indépendante de l’intégration a relevé un message vide
ambigu en consultation ; corrigé pour distinguer catalogue vide et absence
de sélection. Deux attentes anciennes de la recette lots ont été actualisées :
les sélections sont désormais des cases natives et une animation publiée
propose les paramètres d’exploitation, sans bouton de modification des lots.
Le réessai de deux fiches marchands attend chaque résultat avant le suivant.

Contrôles documentaires réussis : `check_guidance.py` et
`sync_documentation.py --check-sources` (117 sources). Dépôts modifiés :
`localeo-animation` et `localeo-projet`. Aucun contrat de commande, schéma,
permission, migration ou générateur modifié ; les autres applications sont
sans impact. Ces recettes utilisent des API simulées et ne constituent pas
une recette sur environnement déployé. Aucun commit, push ou déploiement
réalisé pour cette évolution.

### Complément E55-UX-08 — agencement des pages et fiche commerçant

Sur la base Animation `0d9f95c`, le passage à Commune dans la Chasse déplaçait
le fil d’Ariane sous l’aide Léo et dans une colonne plus étroite. Reproduction
navigateur avant correction à 1280 px : ordonnée 267 px au lieu de 149 px,
largeur 915 px au lieu de 1070 px ; le pied de navigation commun était absent.

`AnimationCreationLayout` est désormais utilisé par Passeport, Tombola et
Chasse : même en-tête, navigation immédiatement dessous, contenu centré et
défilant, commandes en bas. L’aide Léo et le quota sont dans le contenu. Le
formulaire Chasse reste associé à ses boutons de soumission par son ID natif,
avec validations et commandes explicites inchangées. La demande complémentaire
retire l’affichage et la saisie « Activité et particularités » lors de la
sélection ; adresse, popins et faits déjà enregistrés sont conservés.

La recette `leo-assistant.mjs` compare les positions et dimensions de la
navigation et du pied de page avant/après le choix de Chasse puis à l’étape
suivante, à 390/1280 px. Elle échouait avant le correctif et passe après.
`generation-preparation.mjs` passe 38 contrôles incluant l’absence du champ et
de textarea à la sélection, la génération et la révision. Les recettes
Passeport et lots/Tombola, les types, le lint et le build isolé vérifient les
parcours voisins. Captures mobile/bureau inspectées. API simulées, sans preuve
de déploiement. Impacts limités à Animation et documentation ; contrats,
permissions, migrations et générateur sans modification car seuls la
présentation et le champ de saisie local changent.

## État des lots

| Lot | État | Résultat et reste à faire |
| --- | --- | --- |
| T1 — Socle et contrats | Livré et vérifié localement | Registre des trois moteurs, modèles fermés et exports consommés, coordination SQL, exécutions, transaction commune des commandes historiques. Détails ci-dessous. |
| T2 — Générer et préparer | Livré et vérifié localement | Brouillon et quota atomiques, workflow manuel et worker, import complet/médias, ERP et préparation guidée. |
| T3 — Confirmer les missions | Livré et vérifié localement | Accords par mission, préparation vérifiée, QR, compilation et publication atomique ; interfaces Animation, Commerçant et ERP. |
| T4 — Jouer et reprendre | Livré et vérifié localement | Définition publiée, inscription adulte, projections filtrées, commandes/reçus, trois rendus Live, cinq activités et attestations commerçantes. |
| T5 — Exploiter et clôturer | Livré et vérifié localement | Retrait avec aperçu, continuité, correction des preuves, qualification effective, gel et indicateurs ; interfaces Animation, Live et ERP. |
| T6 — Conserver et ouvrir | Code livré et vérifié localement ; ouverture à effectuer | Conversion, conservation, paramètres publiés, recette transversale et procédure. Restent la conversion sur cible, le pilote humain et le déploiement. |

## T1 — Socle et contrats

### Réalisé

- Registre métier explicite `(type, contractVersion)` pour Passeport, Tombola et Chasse ; aucune substitution pour une version inconnue. Le domaine reste indépendant des frameworks.
- Modèles Pydantic fermés pour brief, génération, préparation, définition, commandes/reçus et quatre audiences. Export hors bootstrap de 13 schémas et d’un manifeste SHA-256, consommés et contrôlés dans les trois frontends.
- Validation des cinq activités, normalisations, chaîne linéaire, rôles départ/finale, références et règles de qualification. Fixture Latresne portée vers des UUID de lieux déterministes avec refus des correspondances inconnues.
- Migration additive `v235` : coordinations rétroremplies, exécution par participation, métadonnées et références de configuration ; clés étrangères interdisant le croisement d’animations.
- Coordination partagée pour les actions individuelles, exclusive pour les changements globaux ; verrou participant et relecture après attente. Le batch de statuts conserve `SKIP LOCKED`. Capacité calculée sous verrou, reprise d’un inscrit existant préservée.
- Service de commandes idempotentes : reçu, effets, audit et outbox partagent la transaction. Les services historiques rejoignent explicitement l’UoW ; leurs commits internes sont différés. Dix entrées HTTP sont raccordées, y compris la clôture.
- Adaptateur des permissions moteur aux sessions Animation/ERP et au périmètre de commune. Les permissions de génération de base sont dérivées des droits de création/modification existants.
- Contrat OpenAPI réellement exporté pour l’application Commerçant (494 routes), dossier créé par son exporteur ; guides du consommateur corrigés.

### Vérifications

Les tests backend passent par `scripts/validation/test_isolated.py`, sans `.env` opérateur, bootstrap, scheduler ni sortie réseau. PostgreSQL 18 tourne dans un cluster jetable local, avec schémas propres aux tests ; aucune base d’exploitation n’est utilisée.

- Commandes idempotentes et habilitations : 12 tests réussis ; la régression étendue donne 373 réussites et un échec préexistant sur le libellé accentué « Passeport commerçant ».
- Contrats et domaine moteur : 58 tests réussis, dont fixture Latresne et export CLI hors bootstrap.
- Persistance et concurrence : 77 tests ciblés réussis, dont 13 nouveaux tests PostgreSQL, deux anciens tests PostgreSQL exécutés et huit tests du domaine. Migration exécutée avec le helper officiel dans un schéma jetable, rétroremplissage vérifié.
- Architecture et recensements : 365 réussites ; seuls les deux échecs de recensement préexistants subsistent, sans nouvelle classe manquante.
- PostgreSQL : dernière place d’inscription, actions concurrentes sur des participations distinctes, attente/relecture, barrière de clôture, batch non bloquant, refus d’upgrade, reçu/effets atomiques, rollback et réconciliation.
- Animation : 3 tests de registre/manifeste, typecheck et ESLint ciblé réussis.
- Commerçant : 103 tests réussis (11 fichiers), dont consommateur OpenAPI et registres.
- Marketplace : 3 tests de registre/manifeste réussis.
- Exporteur `--check` : 14 fichiers conformes dans chacun des trois consommateurs.

### Limites et suite

Ce socle n’active pas encore un parcours de chasse. Les registres frontend seront raccordés aux projections versionnées en T4 ; aucun fallback sur les anciens DTO n’a été ajouté. Le décodage des WebP, le contrôle du document complet et le stockage privé appartiennent à T2 ; les engagements et le compilateur de publication à T3 ; les projections filtrées et la persistance du jeu à T4.

Les deux contrôles de recensement de tests ont une [dette identifiée avant cette évolution](../../architecture/general/controle-architecture.md#validation-du-18-septembre-2026). Aucune exclusion ni assertion affaiblie n’est ajoutée. La génération historique de flyer pendant la publication sera sortie de la transaction dans le raccordement T3 ; T1 assure son verrouillage et son reçu, pas encore cette séparation.

## T2 — Générer et préparer

### Réalisé

- Création atomique du brouillon et réservation du quota mensuel partenaire ; rejouer la demande retrouve le même brouillon. Dépôt, acceptation, révision, reprise, affectation et annulation disposent de versions et de reçus.
- Workflow manuel persistant, worker PostgreSQL avec claim/bail/CAS et reprises techniques ; les attentes humaines ne consomment ni tentative ni bail. Batch supervisé et planifié, deux tâches au maximum par processus.
- Prompt court, déterministe et exportable avec schéma contextualisé ; aucune invocation automatique d’un fournisseur IA en V1.
- Import JSON fidèle et borné, contrôle des cinq défis, décodage réel WebP, dimensions/poids/empreintes/références contrôlés. Brut et médias privés, base64 absent des JSONB ; export autonome réassemblé pour relecture.
- Bibliothèque POI avec éditions immuables ; snapshots autorisés, contexte périmé détecté. Templates acceptés privés, réutilisables dans la même commune sans quota, avec provenance et références protégées.
- Édition de préparation conservant les identités de missions/exigences, minimum de commerçants obligatoire pour Chasse et recontrôle des contenus/médias.
- Interface Animation guidée : brief, lieux, quota, opérations, édition des cinq activités, réconciliation, bibliothèque. ERP : file paginée, filtres, export/dépôt, relecture explicite, rapports, reprise, affectation et quota administrateur.
- Catalogue Chasse explicite, invitations implicites désactivées ; publication bloquée jusqu’aux contrôles et à la compilation T3. Migrations additives v236, v237 et v238.
- 39 fichiers de contrats générés, identiques dans les trois consommateurs ; OpenAPI réel de 546 routes, contrats documentaires EPIC 41/42 actualisés.

### Vérifications

- Contenus/catalogue et régressions associées : **118 tests réussis**.
- Workflow/persistance : **15 tests domaine et 22 tests PostgreSQL réussis** ; groupe élargi antérieur de **427 tests réussis**, incluant architecture et concurrence T1/T2.
- Raccordements root : **45 tests réussis** (API, POI, idempotence, ordonnanceur, budgets SQL et migrations v237/v238). Migration v236 exécutée par le helper officiel dans le groupe persistance. Une diagnostic Windows WMI a été émis durant une collecte, sans interruption de la suite ; le résultat pytest est 45 réussites, code 0.
- Revue indépendante API/ERP : **6 tests réussis** avec les services/projections réels, incluant UTC, export exact, scope et CSRF.
- Animation : **126 tests Node**, types, lint et build isolé réussis ; **20 contrôles navigateur** sur 1280/390 px. API simulée dans le navigateur, complétée par les tests de contrats HTTP réels. Le build conserve un avertissement de taille de chunk.
- ERP : parcours navigateur à 1280/390 px, relecture obligatoire, référence exacte de tentative, perte de réponse et reçu sans second POST ; absence de débordement et captures vérifiées. Harness `tests/browser/generation-erp.cjs` dans le backend, Playwright du workspace, API simulée.
- Marketplace : **3 tests** registre/manifeste réussis. Commerçant : **46 tests ciblés réussis** de contrats et registre après synchronisation.
- Recensements : **deux échecs préexistants**, huit anciennes classes et trois anciens use cases ; aucune nouvelle classe manquante. Aucun skip ni affaiblissement d’assertion ajouté. Le test d’ordonnanceur a été adapté explicitement au nouveau job couvert.

### Limites et suite

T3 complétera les accords, la checklist/les vérifications POI, le compilateur et la publication, ainsi que la modification de la configuration commune Chasse (nom/dates/coffrets/règlement) et l’ajout/suppression de positions dans l’éditeur. T2 permet la modification du contenu, des réponses et de l’ordre. Les images réelles de la fixture Latresne sont vérifiées ; aucun nouveau service IA distant n’est appelé.

Les écritures de stockage sont hors transaction SQL. Un échec ou rejeu peut laisser un objet privé non référencé ; la collecte de ces orphelins appartient à T6. Les objets attachés ont des parents et références explicites. Les vérifications locales ne constituent ni un déploiement ni le pilote humain.


## T3 — Confirmer les missions et publier

### Réalisé

- Missions alternatives privées par commerce, choix unique et confirmation exacte des exigences. Décisions, invitations, relances et annulations portent leurs versions et reçus ; une retouche propre à A conserve l’accord de B. Les listes ne contiennent aucun contenu de mission ni média.
- Relecture explicite de la préparation avant invitation, minimum choisi et échéance contrôlée. Aucun refus ne supprime automatiquement une position ; une demande envoyée encore en attente doit être traitée explicitement avant publication.
- Dossier organisateur versionné et audité : cinq rubriques de checklist, mise en place de chaque mission, vérification POI datée/responsable/emplacement/observations et photo privée facultative. Les contrôles périmés ne permettent pas la publication.
- QR préparés pour les commerces et POI, supports accessibles aux seuls organisateurs autorisés, token opaque signé et condensat persistant. Activation atomique avec la version publiée ; QR de lieu distinct du QR personnel et de l’attestation commerçante.
- Compilateur déterministe : une mission acceptée par commerce, identités stables, chaîne linéaire, cinq activités, présentation héritée, médias retenus et définition privée typée avec empreinte. L’édition POI est verrouillée pendant le figement ; provenance et liens conservés par FK.
- Publication avec recontrôle des accords, checklist, période, financement et abonnement sous coordination exclusive. Flyer rendu/stocké hors transaction, source comparée avant rattachement ; configuration, QR, reçu, quota, audit et notifications en base sont atomiques. Régénération de flyer avec version documentaire immuable.
- Migrations additives v239 (engagements) et v240 (dossier, vérifications et QR). Contrats fermés et projections séparées conservés.

### Vérifications

Les vérifications backend utilisent le runner isolé et PostgreSQL jetable. Aucun envoi réel ni déploiement n’est effectué. Les tests de navigateur utilisent une API simulée ; ils complètent les tests HTTP et SQL, sans se présenter comme une recette sur environnement déployé.

- Dossier, QR et bridge : 10 tests PostgreSQL réussis ; groupe dossier/API : 26 tests réussis. Complément domaine/bridge et édition T2 : 15 tests réussis. Ce dernier lancement a émis un diagnostic Windows WMI `0x8007000e` pendant la collecte, puis terminé avec code 0.
- Missions et frontières : 126 tests ciblés réussis, dont 14 PostgreSQL, 27 HTTP et deux preuves d’hydratation de médias après fermeture de la transaction.
- Régression backend élargie : 911 réussites au premier passage ; cinq fixtures/appels affectés par les nouveaux contrats ont été corrigés puis retestés. L’échec antérieur du titre « Passeport commerçant » accentué reste distingué.

Vérification finale ciblée : **151 tests backend réussis**, incluant domaine, contrats, API, migrations, dépôts PostgreSQL, missions, compilation, publication et flyer. Les groupes précédents se recoupent et ne s’additionnent pas.

- Architecture : **385 tests réussis**. Les recensements restent limités aux huit anciennes classes et trois anciens use cases documentés ; le nouveau port de préparation est couvert par des preuves SQL dédiées, sans exclusion.
- Animation : **132 tests Node réussis**, typecheck, lint et build isolé réussis ; **22 contrôles navigateur à 1280/390 px**, captures vérifiées. Sept contrôles de contrats et manifeste repassés après export. Avertissement de taille de chunk conservé.
- ERP : parcours ADMIN et lecture seule à 1280/390 px ; QR, mission, checklist, réponse perdue et réponse `202` réconciliés sans deuxième écriture. Captures vérifiées, aucun débordement ; harness `tests/browser/preparation-erp.cjs`.
- Commerçant : **54 tests ciblés réussis** après export ; parcours navigateur à 1280/390 px, choix de mission au clavier, confirmations et réponse perdue vérifiés pendant le lot.
- Marketplace : **3 tests** registre/manifeste réussis.
- **61 fichiers de contrats** identiques dans les trois consommateurs ; OpenAPI réel de **572 routes**, projections documentaires EPIC 41/42 synchronisées.

### Limites et suite

Le jeu, ses projections joueur et les trois rendus Live relèvent de T4 ; les retraits après publication passent par la neutralisation T5. L’ancien retrait Chasse est fermé jusqu’à ce raccordement. Les anciennes créations/régénérations internes de modèles historiques qui ne passent pas par la publication restent à aligner avant ouverture.

Les objets PDF/PNG préparés avant une transaction peuvent rester sans rattachement si celle-ci échoue. Leur collecte T6 doit vérifier l’absence de référence et attendre un âge minimal ; une réponse perdue ne justifie jamais une suppression immédiate. Les objets IA orphelins suivent la même obligation de réconciliation dans leur stockage propre.

Le contrôle automatique d’approbation a refusé l’octroi proposé du droit de publication d’événement aux comptes ERP ADMIN, faute d’autorisation explicitement établie. Aucun droit n’a été ajouté. La publication reste utilisable par le portail Animation avec sa permission existante ; l’ERP conserve préparation et publication du résultat IA selon ses droits actuels. Cette limite ne bloque pas le parcours de publication de l’événement.


## T4 — Jouer et reprendre

### Réalisé

- Publication des trois moteurs sur une définition figée ; accès, inscription et récupération utilisent sa configuration explicite. Déclaration adulte et version du règlement vérifiées pour Chasse, sans données enfant.
- Commandes joueur fermées, versions, clé stable, reçu et traces atomiques. Une mauvaise réponse valide compte comme tentative ; un payload invalide ne compte pas. Normalisation du mot/code et des associations pour l’empreinte, ordre conservé pour la remise en ordre.
- Migration v241 : état structuré des étapes, dates/ordres persistés, tentatives privées et effets uniques ; FK du reçu différée et contraintes de portée des preuves. Les GET n’initialisent aucun état en base.
- Projections par moteur construites avec des champs autorisés : contenu et image du défi après accès au lieu, résultats déjà ouverts uniquement, aucune solution ou destination future. Médias WebP hydratés hors transaction, budgets vérifiés avant publication et à la lecture.
- QR de lieu signé distinct de l’attestation personnelle ; rotation de signature contrôlée. Indice et aide après première erreur, sans preuve fictive. Une correction de preuve conserve les acquis ; sa régularisation reste explicite.
- Attestations commerçantes réautorisées et versionnées, limitées à leur étape actuelle ou passée à régulariser. Lecture de reçu, reprise explicite et résultat minimal ; mission/consigne du commerce issues de la définition publiée.
- Live : trois rendus, cinq activités au clavier, mobile et ordinateur, QR/caméra ou saisie, aides, progression et qualification distinctes. Les liens personnels par e-mail utilisent le même composant. Aucun calcul de réponse ou d’éligibilité dans le navigateur.
- Carnet IndexedDB limité aux accès/résumés autorisés ; nettoyage à la lecture et à l’import. Saisie temporaire de l’onglet sur 24 h, aucun envoi automatique ; QR de lieu seulement en mémoire. Images en BlobURL révoquées et service worker limité au shell.
- Reçus de préparation et génération T2/T3 décrits par des réponses typées dans OpenAPI, vérification des modèles à la réconciliation ; téléchargements privés décrits comme fichiers.

### Vérifications

Les scénarios SQL utilisent PostgreSQL jetable ; les navigateurs simulent les API. Les nombres des groupes se recoupent et ne s’additionnent pas.

- Runtime et frontières : **70 tests réussis**, dont PostgreSQL, deux appareils, même clé concurrente, rotation du QR/token, délai après verrou, rollback d’audit, perte de réponse, aide sans preuve et hydratation WebP hors transaction. Les cinq contrôles HTTP ont ensuite repassé après fermeture du DTO de réconciliation.
- Persistance : **13 tests PostgreSQL réussis**, migration v241, contraintes de portée, unicité des effets/tentatives et ordres/dates immuables.
- Attestations/publication classiques : groupes ciblés **38**, puis **17** réussites et un rejeu après correction/révocation vérifié. La suite élargie finale a réussi 120 tests et révélé quatre écarts, corrigés ensuite : fixture de récupération, identifiant d’étape et réponses OpenAPI non typées.
- Commerçant : **24 tests Vitest** et **7 tests Chromium** réussis, sortie 0 ; mobile 390 px et bureau 1280 px, réponse perdue, 202/404, reprise, conflit et anomalie. Capture mobile inspectée.
- Animation : **7 tests** registre/manifeste et contrats HTTP réussis après export.

- Couverture publique : **27 tests réussis**, dont WebP réel lu/décodé hors SQL, refus des références absentes et configuration publiée conservée malgré un brouillon plus récent. Le catalogue ne révèle aucun commerce futur et n’utilise que la couverture déclarée.
- Vérification finale contrats/ERP/architecture : **446 réussites**, les deux seuls échecs restant les recensements des huit classes et trois use cases préexistants. Les régressions de récupération, d’identifiant et d’OpenAPI ont été corrigées et revérifiées. Aucun skip ajouté.
- Live : **24 tests Node réussis** (dont vraie IndexedDB), lint et build isolé réussis. Navigateur : **14/14**, puis **8/8** après correction de l’enregistrement du contact, soit **19 scénarios distincts**, sorties 0 ; captures 390/1280 inspectées. La configuration alternative documentée sépare le serveur du runner pour éviter le blocage de fermeture Playwright Windows observé auparavant.
- **70 fichiers de contrats** identiques dans les trois consommateurs ; OpenAPI réel et projections documentaires EPIC 41/42 synchronisés. Les consoles ERP à périmètre sont disponibles sous `/internal/erp/animations/generations` et `/internal/erp/animations/preparation` ; les alias SQLAdmin restent ADMIN.
- Des démarrages Python ont émis le diagnostic WMI Windows `0x8007000e` puis poursuivi. Les résultats de sortie des groupes concernés sont indiqués séparément de ce diagnostic.


### Limites et suite

T5 complète le retrait global, les corrections après gel, les indicateurs et la clôture depuis les faits du moteur. T6 couvre la conservation et la conversion avant ouverture. La caméra réelle sur appareils et le pilote humain ne sont pas revendiqués par les simulations navigateur. Aucun envoi réel, déploiement ou ouverture publique n’est effectué.

## T5 — Exploiter et clôturer

### Réalisé

- Neutralisation globale d'une étape physique, avec aperçu calculé depuis les faits, empreinte, versions, motif et confirmation. Recontrôle sous barrière exclusive ; décision, révision, audit, notifications génériques Live et reçu atomiques. La dernière étape requise reste protégée.
- Dépendances de continuité préparées et compilées : objets et informations liés aux UUID stables des positions, consommateurs ultérieurs, contrôle des références. L'éditeur réutilise les seuls médias contrôlés. L'exécution fournit les éléments acquis/dispensés avec provenance sans divulguer le futur ; Live affiche le parcours adapté.
- Correction des preuves sous permission explicite, aperçu et verrou de participation. Annulation avant gel avec narration/objets conservés ; nouvelle attestation reliée à la preuve annulée. Après gel, anomalie séparée sans modification de la preuve, de la population ni du gain.
- Acceptation d'un retrait commerçant publiée dans la même transaction que la neutralisation. Aperçu lié à la demande, permissions cumulatives, reçu consultable. Le refus possède également un reçu consultable sans nouveau POST.
- Clôture commune versionnée, y compris l'ancien endpoint. Recalcul depuis définition publiée, résolution, preuves et dispenses ; matérialisation des parcours réellement changés ; population de tirage existante figée avec provenance et FK de protection. Exclusion des participants anonymisés conforme aux invariants existants.
- Liste organisateur recalculée avant filtre/pagination, sans écriture lors d'un GET ; après gel, lecture de la provenance figée. Faits groupés par animation, sans réponses privées. Métriques calculées depuis les traces structurées, y compris après purge future des essais détaillés.
- Interfaces Animation pour exploitation, correction, retrait et continuité ; console ERP `/internal/erp/animations/exploitation`. Actions conditionnées aux droits serveur, aucune extension des droits de clôture ERP. Réconciliation 200/202/404, renvoi explicite identique et nouvel aperçu après conflit.
- Migration additive `v242`, sans modification des historiques SQL. **82 fichiers de contrats** générés et identiques dans les trois consommateurs ; OpenAPI backend **597 chemins**, projection documentaire Live **45 chemins**.

### Vérifications

- Exploitation/continuité : **30 tests réussis** dans la suite finale (domaine/DTO, PostgreSQL et port), plus le scénario PostgreSQL d'édition de préparation. Qualification anonyme, filtres avant pagination, provenance du gel et rollback vérifiés. Les faits de **101 participants** sont chargés en trois requêtes sans lire les tentatives privées.
- Correction/retrait : **30 tests distincts réussis**, dont courses, replay, rollback, droits, empreintes, FK de régularisation, refus réconcilié et conservation du gel. Le correctif de l'aperçu anonymisé est couvert par la dernière exécution ciblée.
- HTTP et console ERP : **20 tests distincts réussis**, session/CSRF, commune, contrats fermés, confirmation booléenne exacte, corps borné, réconciliation et clôture historique raccordée.
- Contrats, réponses OpenAPI et architecture : **432 tests réussis**. Les diagnostics Windows WMI `0x8007000e` observés pendant certains imports n'ont pas empêché les suites correspondantes d'atteindre un résultat pytest vert, code 0.
- Console ERP : **6 scénarios Chromium** à 390/1280 px, avec API simulée, aperçu, permissions, correction après gel, réponse perdue, 404 puis renvoi identique et conflit d'aperçu. Captures mobile et ordinateur inspectées, aucun débordement horizontal.
- Retrait Animation : **8 scénarios Chromium** à 390/1280 px, navigation clavier, perte avant/après commit simulé, aperçu périmé et refus selon permissions ; types, lint et build isolé réussis.

- Animation : **137 tests Node réussis**, TypeScript, ESLint et build isolé réussis. Deux parcours navigateur complets à 390/1280 px couvrent exploitation, droits, correction, gel, trois moteurs et édition de la continuité ; captures inspectées.
- Marketplace Live : **8 tests Node** (jeu, carnet et contrats) et **9 scénarios Chromium** réussis, incluant les deux nouveaux scénarios de continuité et la régression des cinq activités ; ESLint réussi, captures inspectées. Les serveurs de recette ont été arrêtés après les contrôles.
- Commerçant : **44 tests de contrats réussis**. Une ancienne fixture d'attestation a été complétée avec les versions déjà transmises par les deux écrans réels ; aucune assertion n'a été supprimée.
- Documentation : **76 guides, 747 liens locaux, aucune erreur ni avertissement ; 117 sources exportées vérifiées**.

### Limites et suite

Les tests de navigateur emploient une API simulée, complétée par les tests HTTP et PostgreSQL réels isolés. La charge vérifiée localement ne vaut pas mesure de production. Les corrections ne constituent jamais une dispense individuelle ; les résultats du tirage et les gains ne sont pas recalculés après gel. Le lot T6 reste consacré à la conservation, à la conversion et aux contrôles d'ouverture ; aucun environnement réel n'a été déployé ni purgé.

## T6 — Conservation, conversion et recette transversale

### Réalisé

- Conversion avant ouverture par CLI à cible explicite : simulation paginée de 50, manifeste fermé avec empreintes, une transaction par animation, application/rejeu contrôlés, journal et contrôle global de disponibilité. Les brouillons incomplets restent éditables ; une correction exige une nouvelle simulation. Toute publication détectée bloque la conversion. Aucun quota, génération, publication ou envoi n’est déclenché.
- Conservation quotidienne par catégories, simulations requises avant exécution, lots reprenables, curseurs, baux et exclusion des références utiles/gels. Les fichiers sont marqués avant suppression hors transaction ; une erreur laisse une reprise durable. Le registre des fichiers préparés couvre aussi un crash avant rattachement. Aucun inventaire global du stockage ni suppression de fichier inconnu.
- Échéances des contenus inutilisés, essais, accès et identités ; mois calendaires calculés en UTC. Archives nominatives réservées aux besoins encore actifs, tirages/substitutions tardifs depuis les preuves conservées, sans recréer de qualification ni envoyer au pseudonyme. Le besoin est réévalué jusqu’à suppression de l’archive ; la durée des preuves ne prolonge pas automatiquement les coordonnées.
- Batch `animations.conserver` à 03:30 UTC, simulation par défaut, supervision commune et signalement des erreurs/retards. Console ERP ADMIN de rapports et gels avec motifs, confirmation de levée et réconciliation. Le menu, les API bornées, le CSRF et les reçus sont raccordés ; aucun bouton de purge réelle.
- [Complément technique du registre interne](../../juridique/interne/registre-interne-moteur-animation-2026-09-19.md) : catégories, échéances, références utiles, archives, gels, reprises et sauvegardes. Les PDF juridiques restent les références documentaires existantes ; le complément décrit le code local vérifié et les contrôles avant activation.
- Paramètres opérationnels après publication : début/fin/fermeture/capacité séparés du DSL, historique append-only, CAS sur animation/définition/exploitation et audit des anciennes/nouvelles valeurs. Un résolveur commun alimente jeu, scan, inscription/reprise, catalogues/listes, calendrier, clôture, flyers et conservation. La prolongation réaligne les accès et reçus utiles sans réactiver les accès révoqués.
- Interfaces des paramètres dans Animation et ERP : horaires Europe/Paris, contrôles affectés, champs omis/null, motif, réouverture explicite et annonce des supports à rééditer. Les sessions ERP actuelles restent en lecture seule pour ces paramètres, car aucun droit `animation:modifier` n’a été ajouté.
- Recette PostgreSQL des services réels : préparation → accords → publication et QR → inscription → jeu et attestation → retrait/continuité → correction/régularisation → prolongation → clôture/gel → tirage → anomalie après gel → purge. Les preuves, acquis, compteurs, reçus utiles, population et gains restent inchangés par la purge.
- Correction des écarts révélés par cette recette : publication fondée sur les missions structurées choisies, application de la fin effective, échéances UTC, fichiers préparés avant transactions finales, lectures de contenus purgés et enveloppes d’erreurs conformes à l’OpenAPI. L’ancienne configuration publiée mène désormais aux paramètres du Live. Le retrait classique est pris en compte par les commerces autorisés effectifs, sans modification de la définition publiée ni suppression des preuves historiques.
- Migrations additives `v243`, `v244`, `v245`. **97 fichiers JSON** (96 schémas et manifeste) générés et identiques dans les trois consommateurs ; **608 chemins OpenAPI**, dont **45** dans la projection documentaire Live.

### Vérifications

Les commandes utilisent le lanceur backend isolé et PostgreSQL jetable local. Les recettes navigateur bloquent les accès externes et simulent les API ; elles complètent la recette transactionnelle, sans la remplacer.

Les groupes ci-dessous se recouvrent parfois ; leurs nombres ne constituent pas un total de tests distincts de l’EPIC.

- Conversion : **23 contrôles réussis**, domaine/CLI/PostgreSQL, manifeste, correction puis nouvelle simulation, concurrence et absence d’effets externes.
- Conservation : **54 contrôles distincts réussis** sur ce périmètre, dont migration réelle, pagination, gels, courses, incident SQL, suppression reprise après panne, écriture tardive, réimport et archives nécessaires aux gains.
- Paramètres et lecteurs : groupe final **22/22 réussi**, incluant filtre de dates sur la configuration publiée, support régénéré et retrait effectif dans les projections SQL ; **42/42 régressions des lecteurs réussies**. Expiration après prolongation, UTC, capacité, CAS, rollback et contrôles métier vérifiés.
- Recette transversale et publication : **68 cas backend distincts vérifiés** dans ce périmètre ; dernier groupe **11/11 réussi**, dont prolongation avec purge à la nouvelle fin +90 jours et conservation des preuves, de la population et des gains.
- Retrait classique : **6/6 nouveaux cas PostgreSQL**, puis **10/10 régressions après injection de l’adaptateur de flyer**. Seuil/minimum, population gelée, concurrence scan/retrait, preuves historiques, reçus réautorisés et qualification contrôlés. **33/33 contrôles existants** supplémentaires réussis sur API retrait, compilation/publication classiques et attestations T4.
- HTTP, erreurs et ordonnanceur : groupe **59/59 réussi** ; vérification complémentaire contrats/projections/OpenAPI/sécurité **79/79 réussie**, incluant refus CSRF sur l’ancienne purge et erreurs sans contenu privé.
- Architecture et recensements : exécution finale **414 réussites, 2 échecs préexistants**. Les huit anciennes classes et trois anciens use cases manquants sont inchangés ; aucune classe nouvelle non couverte. Un premier lancement a rencontré un refus d’accès au répertoire temporaire Windows ; relancé avec un répertoire temporaire propre du workspace, il ne conserve que cette dette antérieure. Aucun skip ni assertion affaiblie.
- Animation : **22 tests Node ciblés réussis**, TypeScript, ESLint et build isolé réussis. Recette navigateur à **390 et 1280 px** : entrée depuis la configuration publiée, capacité, CSRF, réponse perdue, réconciliation 202/404, renvoi identique, conflit, prolongation, réouverture et lecture seule. Captures inspectées, aucun débordement. Avertissement de taille du bundle conservé.
- ERP : **6 scénarios conservation, 6 paramètres et 6 régressions exploitation** réussis ; parcours génération à **390/1280 px** incluant le brut purgé. Les paramètres sont aussi testés avec fuseau navigateur Montréal. Captures inspectées ; permissions simulées distinguées des droits ERP réels.
- Commerçant : **47 tests de contrats réussis** et build isolé réussi. Marketplace/Live : **13 tests ciblés réussis**, ESLint et build isolé réussis ; fichiers publics de configuration inchangés.
- Contrats : régénération de référence hors bootstrap comparée en lecture seule, **97 fichiers conformes dans chaque consommateur**, OpenAPI **608/608/608/45 chemins** concordants pour Animation, Commerçant et les deux projections documentaires.
- Documentation : contrôles du projet central `check_guidance.py` et `sync_documentation.py --check-sources` ; les liens du complément de registre ont également été contrôlés avec l’index juridique et la procédure d’exploitation (38 liens locaux).

Certains imports Python ont émis le diagnostic WMI Windows `0x8007000e` puis poursuivi. Les résultats ci-dessus proviennent des sorties finales des lanceurs, et non des seules traces de démarrage.

### Décisions tracées

La [conception](conception-technique.md) porte les précisions CV01–CV06 (conversion), R01–R11 (conservation et documents), E01–E08 (exposition, planification et présentation) et QA01–QA03 (écarts de recette). Les contrôles opérationnels restent hors du prompt IA. Aucune évolution de droit ERP n’est implicite.

### Non exécuté ou non livré dans ce périmètre

- Déploiement, migrations/conversion sur une cible d’exploitation, activation d’une purge réelle et ouverture publique : procédures documentées, aucune exécution sur un environnement réel.
- Pilote humain, scans caméra sur appareils réels, validation du trajet et essai avec des familles : [fiche de recette préparée](recette-pilote.md), à exécuter sur la commune et la période retenues.
- Appel automatisé à un fournisseur IA : laissé au traitement manuel comme prévu pour la V1. Comparaison opérationnelle des fournisseurs non réalisée ici ; intégration après pilote, rallye à ordre libre et adaptation intercommunes restent les évolutions prévues.
- Élargissement du droit de publication ERP : non appliqué. La revue automatique d’approbation a refusé cet élargissement pendant T3, faute d’autorisation suffisamment explicite ; la publication reste accessible au rôle Animation qui possède déjà ce droit. Les droits de modification et de clôture ERP restent également inchangés.
- Dette de tests préexistante : deux contrôles de recensement restent en échec ; ils sont distingués des tests fonctionnels du moteur et des nouvelles classes couvertes.

La [procédure d’exploitation](exploitation-moteur.md) décrit les contrôles à réaliser avant ouverture. Les commits locaux ne constituent ni un push ni un déploiement.

## Correctif après T6 — Navigation ERP (19 septembre 2026)

- **Constat sur `cd4bb07` :** l’entrée des demandes de création n’était exposée que dans SQLAdmin, pas dans le workspace ERP principal. De plus, la route générique `/internal/erp/{page}/{identifiant}` interceptait les quatre consoles du moteur et renvoyait 404. Le nouveau test reproduisait neuf échecs sur dix avant correction.
- **Correction backend `09d1c11` :** lien **Animation → Demandes de création** dans le menu principal et sur la page Animation ; composition des routes précises des consoles avant les routes génériques du workspace. Décision tracée en **T6-QA04** dans la [conception](conception-technique.md). Les sessions, rôles et périmètres restent inchangés, avec conservation réservée à ADMIN. Aucun contrat métier ni migration supplémentaire.
- **Vérifications :** 35 tests HTTP ciblés réussis, dont les dix nouveaux cas de navigation, priorité des quatre consoles et refus d’accès. Recette Chromium `tests/browser/generation-erp.cjs` réussie à 390 et 1280 px depuis le menu principal, avec assets réels et API simulée ; lien de la page Animation, relecture, réponse perdue et réconciliation également vérifiés. Captures inspectées, aucun débordement horizontal.
- **Architecture :** 414 réussites et les deux échecs de recensement préexistants, concernant les mêmes huit anciennes classes et trois anciens use cases. Aucune assertion affaiblie ni exclusion ajoutée.
- **Contrats :** comparaison hors bootstrap des 97 fichiers embarqués dans chacun des trois consommateurs et des projections OpenAPI (608/608/608/45 chemins) ; contrats inchangés, hors métadonnée de version contenant le SHA du build.
- **Livraison :** commit local sur `feat-moteur-animation`, à pousser et déployer sur le backend. Cette correction ne réalise aucun déploiement ni opération sur une base. L’accès ADMIN historique `/admin/animations-generations` reste disponible dans le code antérieur.

## Correctif après T6 — Catalogue des trois types V1 (19 septembre 2026)

- **Constat vérifié sur la base de test :** le catalogue persistant ne contenait que `CHASSE_TRESOR_COMMERCANTE`. Passeport et Tombola étaient absents, sans suppression de leurs parcours dans Localeo Animation. La cause historique de l’absence de ces références n’est pas déterminée ; v238 ajoute seulement la Chasse et ne supprime aucun modèle.
- **Correction backend `2bb92b1` :** migration additive `v246_retablir_catalogue_animation.sql`, conforme à **T6-QA05** dans la [conception](conception-technique.md). Elle insère uniquement les deux fiches manquantes, avec les valeurs v187 et les corrections exactes v230. Les fiches existantes, y compris personnalisées ou désactivées, restent intactes. Aucun changement de règle, d’habilitation, de contrat API ou de code frontend.
- **Tests :** huit tests backend réussis via le lanceur isolé, dont trois scénarios PostgreSQL jetables : catalogue réduit à la Chasse, rejeu sans modification, conservation d’une fiche personnalisée désactivée. Six parcours de sélection vérifiés en Chromium à 390/1280 px dans le bundle local Animation, avec les références restaurées et une API simulée : Passeport/Tombola ouvrent le parcours manuel, Chasse ouvre la préparation guidée, l’option IA reste proposée pour Passeport. Captures inspectées ; aucune création réelle effectuée par cette recette.
- **Exécution sur test :** v246 appliquée par le lanceur officiel après sauvegarde locale des seules fiches du catalogue. Contrôle après application : les trois modèles sont actifs, la fiche Chasse est inchangée et aucune migration ne reste en attente. Compte rendu privé `v246-catalogue.json` dans le dossier de sauvegarde local de l’opérateur. Aucune animation, invitation, participation ou donnée personnelle modifiée.
- **Disponibilité :** recharger **Modèles** ou **Nouvelle animation** suffit sur l’environnement de test ; aucun redéploiement frontend nécessaire. Le commit local doit être poussé pour conserver le correctif dans l’historique distant et le diffuser aux autres environnements selon leur procédure. Aucun déploiement ni changement de production réalisé.

## Correctif après T6 — Retrait des cartes « Prochainement » (19 septembre 2026)

- À la demande utilisateur, suppression des deux cartes statiques « Chasse au trésor » et « Défi commerçants » sur **Modèles** et **Nouvelle animation**. Les trois modèles du catalogue backend restent proposés selon leur disponibilité. Décision **T6-QA06** ; commit Animation `07cd846`.
- TypeScript et ESLint réussis ; build isolé sans configuration opérateur réussi, avec l’avertissement préexistant de taille du bundle. Vérification Chromium des deux écrans à 390/1280 px : aucune carte « Prochainement », trois types disponibles, six parcours de sélection réussis avec API simulée. Captures relues. Aucun changement de contrat ou de base.
- Commit local sur `feat-moteur-animation`, à pousser puis déployer sur le frontend Animation. Aucun déploiement effectué. L’utilisateur confirme séparément que l’erreur « Modèle d’animation introuvable » ne se reproduit plus.

## Évolution après T6 — Léo, assistant de préparation (19 septembre 2026)

- **Animation `ed290d5` :** suppression du bouton « Préparer avec l’IA », badge « Assisté par Léo » sur la carte Chasse dans Modèles et Nouvelle animation, entrée dans le brief par Continuer. Icône SVG réutilisable : bulle souriante bleue et étincelle orange ; présentation explicite « Léo, votre assistant IA » au début du brief. Persona et portée tracés en **T6-UX01** dans la [conception](conception-technique.md).
- **Parcours conservés :** Passeport manuel par défaut, avec choix « Avec Léo, assistant IA » puis Continuer ; Tombola manuelle ; Chasse guidée. La sélection des modèles utilise des radios accessibles au clavier avec focus visible. Le badge ne déclenche aucune commande et les disponibilités viennent toujours du serveur. Les formulaires et traitements existants portent l’assistance ; aucune conversation ni intégration fournisseur supplémentaire.
- **Validation :** TypeScript, ESLint et build isolé réussis (avertissement de taille du bundle existant). Dix tests Node préparation/contrats réussis ; vingt contrôles de la recette génération réussis après adaptation de son entrée. Nouvelle recette `tests/browser/leo-assistant.mjs` réussie à 390/1280 px : badge, absence de l’ancien bouton, clavier, brief, Passeport manuel/assisté, Tombola et indisponibilité serveur. API simulées, captures inspectées, aucune création réelle.
- **Livraison :** README avec composants et commande de recette ; commit local sur `feat-moteur-animation`, à pousser et déployer sur Animation. Aucun changement backend, contrat, migration ou déploiement effectué.

## Décisions d’implémentation

Les précisions T1-D01 à T1-D04 sont inscrites dans la [conception technique, section 9.3](conception-technique.md#93-précisions-dimplémentation-t1--19-septembre-2026) : clés JSON, composition explicite des transactions, commits par dépôt concerné et noms du DSL. Les précisions T2-D01 à T2-D14 sont inscrites en section 9.4 de la conception : routes/reçus, interface, stockage privé/provenance, faits de lieux, import fidèle, images, templates, conservation, catalogue, ordonnanceur, identités et dépendances. Les précisions T3-D01 à T3-D10 sont inscrites en section 9.5 : engagements, compilation, dossier/QR, contrôles, publication et limites ERP. Les précisions T4-D01 à T4-D10 sont inscrites en section 9.6 : projections, traces, présentation, reçus, consentement et frontières de données. Aucun arbitrage fonctionnel n’est remplacé par ce compte rendu.

## Commits

Aucun push ni déploiement n’est inclus. Le commit documentaire central de chaque lot est identifiable par son message dans son historique ; il ne peut contenir sa propre empreinte.

| Lot | Backend | Animation | Commerçant | Marketplace/Live | Documentation centrale |
| --- | --- | --- | --- | --- | --- |
| T1 | `96bb488` | `d813be8` | `e57cbcd` | `5190106` | `docs(animation): documenter la livraison du socle T1` |

| T2 | `43f7495` | `58a34d2` | `cd2277d` | `6d05e35` | `docs(animation): documenter la livraison du lot T2` |

| T3 | `0655811` | `90ddcb9` | `baffe0e` | `9c3e568` | `docs(animation): documenter la livraison du lot T3` |

| T4 | `acee4dd` | `6792e26` | `d274260` | `16e4653` | `docs(animation): documenter la livraison du lot T4` |
| T5 | `4e7b1fc` | `81acd10` | `ea710ce` | `f92780c` | `docs(animation): documenter la livraison du lot T5` |
| T6 | `cd4bb07` | `cd03903` | `166a5f4` | `9f28154` | `docs(animation): documenter la livraison du lot T6` |

Contrôles documentaires T4 : 76 guides, 740 liens locaux, aucune erreur ni avertissement ; 117 sources exportées vérifiées.

Contrôles documentaires T3 : 79 guides, 751 liens locaux, aucune erreur ni avertissement ; 117 sources exportées vérifiées.

Contrôles documentaires T2 : 76 guides, 734 liens locaux, aucune erreur ni avertissement ; 117 sources exportées vérifiées.

[Retour au dossier moteur](README.md).


## Correctif après T6 — Préparation du prompt bloquée dans l’ERP (19 septembre 2026)

- **Cause vérifiée :** demande de test en `PREPARATION_PROMPT`, aucun prompt et aucun claim ; ordonnanceur actif avec cron chaque minute, mais aucune exécution `animations.generer`. La pile HTTP réelle reproduit un `401 Admin session required` même avec une clé batch valide : le middleware de session interceptait les batchs moteur avant leur authentification par clé.
- **Correction T6-QA07, backend `3b893d4` :** exception limitée aux deux couples POST/chemin des batchs génération et conservation, avec contrôle existant de clé active `internal:batch`. Aucune extension des droits ERP. OpenAPI et ses quatre exports sont synchronisés ; pas de changement de DTO ou de migration. L’ERP explique l’attente technique et l’actualisation ; les actions restent fournies par le backend.
- **Preuves :** nouveau test HTTP passant par l’application complète, contrôle réel des clés sur SQLite isolée et doubles des traitements : 10 échecs reproduits avant correction, puis 17 cas réussis. Ensemble ciblé authentification/CSRF/session : **73 réussis**. Recette Chromium 390/1280 px : attente sans export/dépôt, actualisation vers les deux exports et le dépôt, relecture, reçu après réponse perdue et purge réussis. Contrôles architecture : **414 réussis, 2 échecs de recensement préexistants**, mêmes huit classes et trois use cases que le bilan précédent ; aucun affaiblissement.
- **Intervention test :** reprise ponctuelle du seul prompt en attente via `BatchRunner` et `WorkerGenerationAnimation` (`limit=1`), sans appel IA, dépôt, invitation ni publication. Le moteur a détecté un brouillon passé de version 1 à 2 après la demande et l’a placée en `OBSOLETE` (« Contexte à actualiser »), sans enregistrer de prompt. La demande reste à réviser dans l’ERP avec le brief relu ; cette intervention ne constitue pas une génération réussie.
- **Mise en service :** correctif local à pousser et déployer sur le backend. Après déploiement, créer la révision dans le détail de la demande puis actualiser après le passage du batch. Aucun déploiement réalisé et aucun résultat IA déposé pendant l’intervention. Les exports Animation/Commerçant reflètent seulement le contrat d’authentification ; leurs interfaces applicatives ne changent pas.

Contrats vérifiés : 97 DTO identiques dans chacun des trois consommateurs ; exports OpenAPI conformes (608 chemins Backend/Animation/Commerçant, 45 Live). Documentation : 76 guides et 755 liens contrôlés sans erreur, 117 sources exportables vérifiées.


## Évolution après T6 — Parcours ERP copier, vérifier, traiter (20 septembre 2026)

- **Backend `d1c3744` :** console réorganisée en liste de demandes nommées et détail en trois étapes. Prompt complet affiché et copiable avec son schéma ; contexte du gestionnaire lisible ; collage JSON ou import fichier ; rapport de conformité et aperçu des textes, missions commerçantes, consignes, défis, réponses attendues et médias. Enregistrement distinct puis relecture de la tentative serveur et bouton **Traiter la demande**. Les actions secondaires restent repliées. Décision utilisateur et portée tracées en **T6-UX02**, également intégrée à la section 8.7 de la spécification fonctionnelle et au guide d'exploitation.
- **Pré-vérification sans effet métier :** nouvel endpoint ERP `POST /operations/{id}/reponses/verifier`, avec les mêmes droits de dépôt, session/CSRF, périmètres, versions, prompt courant, purge et dépendances. Validateur réel hors transaction ; contexte relu après validation. Aucun fichier, tentative, consommation de quota, reçu ou transition. Messages de schéma fixes et explicites sans recopier de valeur saisie. Le dépôt et l'acceptation conservent leurs contrôles, reçus et commandes séparées.
- **Saisie et concurrence :** JSON original transmis sans effacer les clés dupliquées ; invalidation du rapport après changement de texte, version ou sélection. Saisie conservée lors de l'actualisation de la même demande, avertissement avant abandon au changement de demande, contenu uniquement en mémoire. Réponses tardives ignorées ; commandes incertaines réconciliées sans rejeu automatique. Actualisation des phases techniques bornée à deux minutes, suspendue dans un onglet masqué. Téléchargements, affectation, révision, annulation, historique et plafond conservés.
- **Contrats :** `animationName` ajouté aux projections courantes ; nullable par défaut pour relire les anciens reçus sans réécriture. 97 DTO conformes dans chacun des trois consommateurs ; OpenAPI 609 chemins complets et 45 chemins Live conformes. Commits de synchronisation : Animation `25ba394`, Commerçant `af55f9b`, Marketplace `1f0000c` ; aucune interface de ces applications n'a changé.
- **Tests backend :** **90 réussis** avec `scripts/validation/test_isolated.py` sur `tests/application/services/test_contenu_generation_t2.py`, `tests/application/services/test_verification_reponse_generation.py`, `tests/api/test_generation_animation_api_t2.py`, `tests/api/test_generation_animation_integration_review_t2.py`, `tests/api/test_verification_reponse_generation_api.py`. Cas réels de schéma/médias, absence d'écriture, versions/prompt révisés, droits/tenant, CSRF, doublons, nombres non finis, profondeur, compression, taille et anciens reçus. Contrôles d'architecture : **414 réussis, 2 échecs de recensement préexistants**, inchangés.
- **Recette UI :** `node tests/browser/generation-erp.cjs` réussi en Chromium 1280/390 px avec API simulée. Navigation depuis ERP, prompt en attente puis copie intégrale, contexte, collage/fichier, erreurs, aperçu des missions et réponses, rapport sans écriture, invalidation texte/version/sélection, réponses tardives, dépôt et reçu après réponse perdue, confirmation de relecture, traitement et purge. Captures relues, aucun débordement ni erreur JavaScript. Tests de contrats consommateurs : 10 Animation, 26 Commerçant et 3 Marketplace réussis. Guides/sources vérifiés ; aucune recette sur base d'exploitation ni opération sur la demande de test pendant cette évolution.
- **Livraison :** commits locaux sur `feat-moteur-animation`, à pousser. Déployer le backend `d1c3744` pour l'écran ERP et son endpoint ; aucune migration nécessaire. Pas de déploiement ni publication réalisés. Les anciennes demandes continuent d'utiliser leurs versions et phases existantes ; un contexte obsolète doit toujours être révisé par l'opérateur.


## Correction après T6 — Passeport manuel dans Localeo Animation (20 septembre 2026)

- **Animation `8d9436f` :** suppression du choix « Je prépare moi-même / Avec Léo, assistant IA » pour Passeport. Continuer ouvre directement sa création manuelle. Retrait du panneau de génération dans son onglet Configuration ; les formulaires métier existants restent disponibles. Léo conserve son badge et son parcours sur la Chasse. Décision utilisateur tracée en **T6-UX03**, qui remplace la présentation Passeport initiale de T6-UX01/T2-D02 dans Localeo Animation.
- **Portée :** interface Animation, README exécutable et documentation centrale. Aucun contrat, migration, historique de génération ni donnée de demande modifié. Les capacités backend historiques ne sont pas supprimées par cette correction d'interface.
- **Validation :** TypeScript (`tsc --noEmit`) et ESLint (`eslint src vite.config.ts`) réussis ; build isolé sans environnement opérateur via `node scripts/build-generation-tests.mjs` réussi, avertissement de bundle >500 Ko préexistant. Recette `node tests/browser/leo-assistant.mjs` réussie à 390/1280 px : absence des deux choix Passeport, ouverture manuelle, Léo Chasse, clavier, Tombola et modèle indisponible. Capture mobile relue, aucun débordement ni erreur JavaScript. Guides et sources exportables vérifiés sans erreur.
- **Livraison :** commit local sur `feat-moteur-animation`, à pousser puis déployer sur Localeo Animation ; aucune migration ou intervention backend nécessaire. Aucun déploiement réalisé.


## Corrections après T6 — Consultation des brouillons (20 septembre 2026)

- **Participants, backend `475d992` :** lecture autorisée d’une liste réellement vide en BROUILLON/CONFIGUREE sans définition publiée. Compteur réel contrôlé après les habilitations. Les routes par animation et la liste globale filtrée partagent le correctif. Données incohérentes, inscription, jeu, validations et exploitation restent soumis aux contrôles existants.
- **Configuration, Animation `07f4f3d` :** le dossier de vérifications n’est demandé qu’après la lecture réussie du parcours ; son absence affiche « Enregistrez d’abord le parcours pour préparer sa vérification ». Le brief, les dates, le règlement et les lots restent consultables. Les autres erreurs restent affichées. La préparation devient consultable à la lecture suivant son acceptation par l’ERP.
- **Validations et Live, Animation `07f4f3d` :** avant publication, affichage explicatif avec accès à Configuration. Aucun appel d’exploitation prématuré. Les écrans publiés gardent leurs contrôles et actions. Précision tracée en **T6-UX04**, sans contrat ou migration supplémentaire.
- **Preuves :** `tests/api/test_participants_brouillon.py` : **18 tests réussis**, dont les trois types d’animation, filtres/pagination, permissions/périmètres et refus des usages du jeu. Suite ciblée initiale participants/exploitation : 38 réussis avant ajout du dix-huitième cas. Architecture : 414 réussis et les 2 échecs de recensement préexistants déjà décrits. TypeScript, ESLint et build isolé réussis ; avertissement de bundle >500 Ko préexistant. `tests/browser/hunt-preparation.mjs` : **30 contrôles réussis** sur 1280/390 px, brouillon sans parcours puis génération acceptée, préparation, invitations, QR, vérifications et publication. `tests/browser/exploitation.mjs` réussi sur les deux tailles, correction/gel, droits, continuité et trois moteurs. Capture mobile relue.
- **Mise en service :** déployer ensemble les corrections backend et Animation. Aucun déploiement ni intervention sur base d’exploitation effectués pendant cette correction.

## Correction après T6 — Reçu unique des lots (20 septembre 2026)

- **Demande utilisateur T6-FIN01 :** un seul reçu de paiement pour l’ensemble des lots d’une commande d’animation. Mise à jour de la règle canonique EPIC 50, fonction 5, qui remplace l’affichage antérieur du consolidé accompagné de reçus par achat.
- **Correction backend `cceca57` :** la matérialisation ne génère plus de reçu par type de coffret. La liste et le téléchargement de la commande proposent le reçu consolidé avec toutes les lignes, quantités, montants et total. Les anciens reçus unitaires restent archivés et sont exclus de ce parcours ; les autres documents historiques restent accessibles. Snapshots BUM conservés. Les achats hors animation gardent leur fonctionnement et la confirmation email reste unique en cas de rejeu. La déclaration d’encodage du PDF est corrigée pour préserver les noms accentués des coffrets.
- **Preuves : 68 tests ciblés réussis.** 21 tests sur le reçu unique, PDF réel, archives, téléchargement, commandes impayées/autre animation, snapshots, rejeu et traitement de la commande ; 47 tests sur le paiement hors animation et la préparation des emails. Nouveau fichier : `tests/application/animation_locale/test_recu_unique_commande_lots.py`. `git diff --check` réussi. Aucun contrat API ni migration modifié. Le rendu détaillé du financement crédit/Stripe n’a pas été étendu par ce correctif.
- **Mise en service :** déployer le backend ; le filtrage s’applique aussi aux commandes déjà payées, sans supprimer de fichier ni régénérer leurs acquisitions. Aucun email réel, paiement réel ou déploiement effectué pendant les tests.


## Évolution transverse — Adresse postale du commerce (20 septembre 2026)

La demande utilisateur est implémentée selon la [spécification commune de
l’adresse](../transverses/espace-commercant/adresse-postale.md). Les décisions de périmètre
sont tracées : France, adresse de l’établissement distincte de l’adresse fiscale,
absence historique conservée sans valeur inventée, pas de validation externe de
l’existence du lieu ni de révocation des comptes actifs.

### Livraison

| Dépôt | Éléments livrés |
| --- | --- |
| Backend | Objet-valeur `AdressePostale`, normalisation postale, migration additive v247, persistance et projections ; modification de sa propre adresse avec version ; ERP, backoffice SQLAdmin et Onboard lisent et modifient la même fiche. |
| Backend — Onboard | Contrôle obligatoire `POSTAL_ADDRESS_COMPLETE` ; validation, revalidation et clôture bloquées sans adresse complète ; saisie en création et édition, conservation si champ omis, effacement explicite refusé. |
| Animation | Suppression de la saisie d’adresse propre à l’animation. Brief entrant `{id, faits}` par commerçant ; nom et adresse résolus côté serveur. Affichage de l’adresse de la fiche et blocage explicite si elle manque. Révision dans l’ERP adaptée. |
| Commerçant | Formulaire d’adresse dans le profil, disponible en préparation du compte ; enregistrement versionné, erreurs, conflit et relecture après réponse incertaine. |
| Marketplace / Live | Contrats du moteur régénérés. La projection backend du Passeport expose l’adresse canonique quand elle existe. Aucun changement du rendu ou stockage navigateur. |
| Projet central | Règle canonique, contrats API, Onboard, T2-D04 et T2-D14 mis à jour ; OpenAPI documentaire régénéré. |

Les snapshots historiques restent lisibles. Les prompts, résultats et parcours
déjà publiés conservent leur contenu ; un changement d’adresse pendant une
génération en attente est détecté comme contexte obsolète. Les nouveaux prompts
portent la provenance `FICHE_COMMERCANT`. Le schéma de réponse créative du LLM
reste inchangé.

### Preuves exécutées

Les tests Python utilisent `python scripts/validation/test_isolated.py`, sans
configuration opérateur. Les tests navigateur utilisent des API simulées et
des builds isolés. Les commandes sont exécutées à la racine du dépôt concerné.

| Vérification | Résultat |
| --- | --- |
| Backend : objet-valeur, use case, API, persistance et référencement (`test_adresse_postale_dedicated.py`, `test_mettre_a_jour_adresse_postale_commercant.py`, `test_adresse_postale_commercant_api.py`, `test_adresse_postale_commercant.py`, `test_referencement_use_cases.py`) | 63 tests réussis : normalisation, limites postales, droits, version et écritures concurrentes, null historique, refus d’effacement. |
| Backend : Onboard, ERP, droits et backoffice | Ensemble ciblé : 99 réussites ; fichier `tests/application/conformite_fiscale_bum/test_adresse_onboard_erp.py` : 22 réussites après deux preuves supplémentaires (rejet du null ERP et formulaire SQLAdmin réel). |
| Backend : génération et contrats | 112 tests réussis ; projection Live/Passeport : 6 réussites. Adresse serveur, refus d’adresse client ou manquante, changement de contexte et conservation du snapshot vérifiés. |
| PostgreSQL jetable | Migration v247 : 2 réussites. Suite `test_generation_animation_postgres.py` : 23 réussites puis dernier scénario de chasse illustrée réussi après adaptation de sa fixture au brief par références (24 scénarios couverts). |
| Architecture | 416 réussites ; les deux contrôles de recensement préexistants restent en échec, sur les mêmes huit classes et trois use cases documentés le 18 septembre. L’objet-valeur et le use case ajoutés possèdent leurs tests dédiés. Aucune exclusion ni assertion affaiblie. |
| Animation | `node --test tests/animation-engine-registry.test.mjs tests/generation-http-contracts.test.mjs tests/generation-preparation.test.mjs` : 13 réussites ; types, lint et build isolé réussis. Avertissement de taille de bundle supérieur à 500 ko déjà présent. |
| Animation / ERP — génération | Recette `tests/browser/generation-preparation.mjs` : 26 contrôles à 390/1280 px ; `tests/browser/generation-erp.cjs` réussi aux deux tailles. Révision sans adresse client vérifiée. |
| Commerçant | Vitest : contrats API et formulaire d’adresse, 34 réussites ; formulaire d’adresse et section contrat, 12 réussites. Playwright `tests/e2e/merchant-address.spec.js tests/e2e/workspaces.spec.js --workers=1` : 3 réussites, dont saisie à 390/1280 px. |
| ERP / Onboard | `node tests/browser/adresse-commercant-erp-onboard.cjs` réussi à 390/1280 px : création, édition, absence historique, invalidité, non-effacement et protections de session/version. Pagination JavaScript : 2 réussites. Formulaire SQLAdmin structuré réellement généré et contrôlé. |
| Commerçant | Vitest kit, pages et contrats API ; build isolé `node scripts/build-browser-tests.mjs` ; `tests/e2e/animation-kit.spec.js` | **36 tests ciblés** et **23 tests de régression** réussis (groupes se recouvrant), build réussi, **2 scénarios navigateur** à 390/1280 px |
| Marketplace | `node --test tests/security/animation-engine-registry.test.cjs tests/security/live-game.test.cjs` : 9 réussites. |
| Exports | 97 fichiers du moteur vérifiés dans chacun des trois consommateurs. OpenAPI Animation, Commerçant et EPIC 41 : 610 chemins conformes ; projection Live EPIC 42 : 45. Comparaison avec la génération backend isolée, hors métadonnée SHA de build. |

Captures des formulaires et de la préparation Animation inspectées sur mobile et
bureau. La suite métier complète et la CI distante ne sont pas annoncées comme
exécutées. Aucun message, email ou paiement réel n’a été envoyé par ces recettes.

### Mise en service

Appliquer **v247**, puis déployer le backend et les frontends correspondants.
Onboard, ERP et backoffice font partie du déploiement backend. Les nouveaux
frontends exigent le contrat mis à jour ; coordonner leur livraison.
Compléter les fiches historiques avant validation de leur onboarding ou nouvelle
génération qui les utilise. Aucun remplissage automatique n’est prévu.

Un commit local par dépôt modifié, sur `feat-moteur-animation`. Cette livraison
ne comprend ni push ni déploiement, et la migration n’a été exécutée que sur la
base de test jetable locale.


## Correctif — lecture de la préparation absente (20 septembre 2026)

Signalement : `GET /protected/animation-locale/animations/{id}/preparation`
retournait 404 pour un brouillon existant sans parcours enregistré. La projection
`PreparationPayload` prévoyait déjà un contenu nul, mais le service rejetait
cet état avant de construire la réponse. La précision est tracée en **T6-UX04**
dans la [conception technique](conception-technique.md#t6-ux04--consultation-dune-animation-en-preparation).

- **Backend :** consultation autorisée sans parcours en 200 (`revision: 0`,
  `sourceOperationId: null`, `preparation: null`). Vérification du partenaire,
  de la commune et de la permission avant cette réponse. Les commandes restent
  conditionnées à l'existence du parcours ; aucune donnée n'est créée par le GET.
- **Localeo Animation :** les vérifications attendent une préparation non nulle.
  Le brief et les paramètres restent consultables ; une nouvelle lecture après
  acceptation charge le parcours et ses contrôles habituels.
- **Contrats :** même DTO et mêmes schémas embarqués, sans migration. Livrer
  l'interface Animation avant le backend pour qu'elle gère la réponse vide.

Vérifications locales :

| Contrôle | Résultat |
| --- | --- |
| API : `test_preparation_animation_lecture.py`, `test_generation_animation_api_t2.py`, `test_generation_animation_integration_review_t2.py` avec le lanceur isolé | 36 réussites : lecture répétée sans parcours, parcours existant, inconnue, autre partenaire/commune, absence de permission, édition refusée sans parcours. Ports mémoire, aucune base distante. |
| Architecture et recensement | 416 réussites ; deux échecs préexistants de recensement des classes du domaine et des use cases, déjà documentés dans le contrôle d'architecture. Aucun changement de ces classes ni de ces contrôles. |
| Animation : TypeScript, ESLint, `scripts/build-generation-tests.mjs` | Réussis ; avertissement existant sur la taille du bundle supérieur à 500 ko. Build sans environnement opérateur. |
| Animation : `tests/browser/hunt-preparation.mjs` | 30 contrôles réussis, API simulée à 390/1280 px : brouillon sans alerte ni vérification prématurée, parcours accepté, invitations, QR, vérifications et publication. |
| Documentation | Liens et sources exportées vérifiés. |

Livraison sur `feat-moteur-animation` ; déployer Localeo Animation avant le backend. Le push Git ne constitue pas une vérification du déploiement.
Le 500 précédemment signalé sur `validation-publication` n'a pas été reproduit
dans le diagnostic métier ; ce correctif du 404 ne constitue pas une résolution
confirmée de ce second incident.


## Correctif — validation du brouillon sans lots (20 septembre 2026)

La trace complémentaire du 500 `validation-publication` identifie
`KeyError: 'lots'`. Un brouillon créé par `ServiceGenerationAnimation._parametres`
ne contient pas encore cette clé. Quand aucune commande ne couvre les lots,
`ServicePublicationAnimation.valider` appelle le contrôle d'éligibilité qui
accédait directement à `config["lots"]`. Ce scénario a été reproduit par la route
HTTP avec les paramètres issus du générateur.

Le backend lit désormais la sélection facultative avec `config.get("lots") or []`,
comme les autres contrôles de financement et d'éligibilité des lots. La lecture
retourne le rapport **200**, avec `valide: false` et les blocages existants.
Les coffrets et commerçants sélectionnés restent contrôlés ; la commande de
publication reste refusée en **422** sur cette route historique tant que la
configuration est incomplète. Aucun état, lot, paiement ou parcours n'est créé
par cette correction. La précision est intégrée à **T6-UX04**.

Vérifications avec le lanceur isolé, sans base distante ni configuration opérateur :

- `tests/api/test_validation_publication_brouillon.py` : huit scénarios couvrent
  lots absents, nuls ou vides, deux consultations successives sans mutation,
  publication refusée, sélections inéligibles et refus d'accès hors droits ou
  périmètre. Route réelle, services de validation/financement réels et ports
  mémoire ; authentification injectée et droit d'abonnement simulé.
- Avec `tests/api/test_publication_api_t3.py` et
  `tests/application/animation_locale/test_financement_lots_animation.py` :
  **25 tests réussis**.
- Architecture et recensement : **416 réussites, deux échecs préexistants**
  des contrôles de recensement, déjà documentés. Aucun ajout de skip ni exclusion.
- Guide et sources documentaires : vérifiés.

Livraison sur `feat-moteur-animation` par commits séparés dans `localeo-backend`
et `localeo-projet`, sans nouveau schéma, contrat frontend ni migration. Le
backend de test répondait encore `1.0.0+0cb250c` pendant le diagnostic : il doit
recevoir ce correctif pour que la résolution soit effective à distance. Le push
ne constitue pas une vérification du déploiement ; aucune recette distante de ce
correctif n’a été effectuée.


## Optimisation — requêtes de configuration partagées (20 septembre 2026)

Plusieurs composants du même écran chargeaient indépendamment les modèles,
les commerçants éligibles et la préparation. La mutualisation des GET simultanés
du transport ne supprimait pas les lectures lancées après la fin de la première.
La décision est tracée en **T6-UX05**.

- Le détail Animation fournit son modèle au formulaire de configuration.
- Le bloc financier de la Chasse ne consulte plus les commerçants, qui restent
  chargés par le brief.
- L'éditeur transmet sa lecture du parcours aux vérifications. La sauvegarde
  confirmée partage aussi une seule relecture. Une actualisation explicite
  consulte le serveur ; les changements des paramètres communs relancent les
  contrôles concernés. Les erreurs, reprises et saisies en cours sont conservées.
- État en mémoire limité à l'écran, invalidation de session/commune du transport
  conservée et réponses tardives écartées. Aucun cache persistant, changement de
  contrat API, répétition automatique de commande ou migration.

Preuves locales, sans configuration opérateur ni backend distant :

| Vérification | Résultat |
| --- | --- |
| `tests/browser/hunt-preparation.mjs` | 60 contrôles à 390/1280 px : un GET par endpoint ciblé à l'ouverture, relecture unique après sauvegarde, actualisation, erreur/reprise et échec initial ; invitations, QR, checklist et publication conservés. |
| `tests/browser/generation-preparation.mjs` | 26 contrôles à 390/1280 px : création et préparation avec Léo, composant également utilisé hors de l'écran partagé. |
| Tests Node ciblés : `http-context`, `hunt-preparation`, `generation-preparation`, `generation-http-contracts` | 18 réussites ; contexte périmé, déconnexion, contrats et commandes idempotentes. |
| TypeScript, ESLint, build navigateur isolé | Réussis ; avertissement existant de taille du bundle supérieur à 500 ko. |

Une exécution navigateur a été interrompue par `ERR_NETWORK_IO_SUSPENDED` sur
le serveur local ; la recette finale a ensuite abouti. Les attentes réseau et
d'affichage du test sont explicites, sans masquer les erreurs ni assouplir les
compteurs de requêtes.

Livraison sur `feat-moteur-animation` par commits séparés dans
`localeo-animation` et `localeo-projet`. Le correctif backend `KeyError: 'lots'`
est livré dans son propre commit. Déployer le frontend pour appliquer
l'optimisation sur l'environnement de test ; le push ne constitue pas une
vérification du déploiement et aucune recette distante n’a été effectuée.

## 23 septembre 2026 — T6-UX06 : préparation guidée et traitement ERP

Défaut signalé : après réception de la proposition, le gestionnaire ne sait pas
où il en est ni quelle action réaliser dans la configuration. Le code local
empilait parcours, paramètres, terrain, financement et publication. Dans l'ERP,
les trois blocs restaient affichés ensemble malgré le repère d'étapes.
La version distante signalée n'a pas été consultée. Base locale : Animation
`45100bb`, backend `94f33bb`, projet `7c085fa`, avec les changements de ce correctif.

Correction décrite par T6-UX06 dans la [conception](conception-technique.md) et
le [guide d'usage](exploitation-moteur.md) :

- Animation : six étapes navigables, une visible à la fois, état du parcours,
  action attendue, aide et retour aux rubriques. Les invitations sont intégrées.
- Les formulaires déjà ouverts restent montés pour conserver leurs saisies.
  Une visite ne vaut pas validation. Les modifications non enregistrées du
  parcours, des paramètres et du terrain sont signalées et empêchent de publier.
- Les commandes incertaines conservent leur résolution visible ; la navigation
  ne provoque aucune écriture. Le retour de paiement ouvre le suivi financier
  tout en conservant la lecture partagée du parcours.
- La relecture des conditions de publication invalide immédiatement toute
  confirmation précédente, y compris si la nouvelle lecture échoue.
- ERP : **Générer → Importer → Valider**, dépôt par texte ou fichier visible,
  reprise et actualisation du contexte accessibles près du blocage. La
  pré-vérification, l'enregistrement et la transmission après relecture restent
  explicites ; la transmission complète le brouillon et ne le publie pas.

Preuves locales avec données synthétiques et API simulées pour le navigateur :

| Vérification | Résultat |
| --- | --- |
| Reproduction avant correction | Le test exigeant la navigation « Étapes de configuration » échoue sur l'interface antérieure, qui ne la contient pas. |
| `node --test tests/*.test.mjs` dans Animation | 143 tests réussis, aucun échec ni test ignoré. |
| Types TypeScript et ESLint Animation | Réussis. |
| `node scripts/build-generation-tests.mjs` | Build isolé réussi ; avertissement de taille du bundle supérieur à 500 ko, également observé avant modification. |
| `node tests/browser/hunt-preparation.mjs` | 106 contrôles à 1280/390 px : étapes, lecture seule, saisies conservées, absence d'écriture de navigation, lectures partagées, invitations, QR, contrôles terrain, reçus perdus, publication, erreur/reprise, retour de paiement et saisies non enregistrées. |
| `node tests/browser/generation-preparation.mjs` | 26 contrôles à 1280/390 px. L'attente de relecture cible désormais le titre de l'aperçu chargé ; l'ancien sélecteur pouvait prendre le titre de phase avant la fin du GET. |
| `node tests/browser/exploitation.mjs` | Réussi à 1280/390 px : exploitation, correction/gel, droits, continuité et trois moteurs. |
| `node tests/browser/generation-erp.cjs` dans le backend | Réussi à 1280/390 px : panneaux exclusifs, saisie conservée, reprise visible, validation sans écriture, dépôt, réconciliation et relecture obligatoire. |
| Lanceur backend isolé : `test_generation_animation_api_t2.py`, `test_verification_reponse_generation_api.py`, `test_generation_animation_integration_review_t2.py` | 29 tests réussis. |
| Captures mobile et bureau | Inspectées ; aucun débordement horizontal dans les recettes. |
| Revue indépendante | Droits, saisies, retours de paiement et confirmations relus ; les risques identifiés de retour financier masqué et de confirmation périmée ont été corrigés. |

Impacts : aucune modification de contrat API, de règle métier backend, de schéma
persistant ou de générateur de démonstration. Les fixtures conservent leurs
données ; les parcours navigateur sont adaptés à la nouvelle navigation. Aucune
génération sur environnement réel, migration, réparation de données ni opération
de paiement réelle n'a été exécutée. Les sources canoniques d'usage et de
conception sont mises à jour. `check_guidance.py` contrôle 85 documents et 831
liens sans erreur ni avertissement ; `sync_documentation.py --check-sources`
valide les 117 sources exportées. Les vérifications `git diff --check` passent
dans les trois dépôts modifiés.

Ces preuves locales ne constituent ni une recette humaine sur le terrain ni
une vérification des environnements déployés. Commit, push et déploiement restent
des opérations distinctes de cette correction.

## 24 septembre 2026 — T6-UX07 : configuration visuelle du parcours de Chasse

Défaut signalé : l'éditeur imbriqué rend difficile la lecture de l'enchaînement
et la configuration d'une étape. Reproduction locale sur la base Animation
`92da72f` : la recette exigeant la navigation « Étapes du parcours » échoue,
car l'éditeur précédent ne la propose pas. Base documentaire : `ad704a1`.

La correction décrite dans la [conception](conception-technique.md) remplace
l'édition générique des étapes par une liste ordonnée et le détail de l'étape
sélectionnée. Le [guide d'usage](exploitation-moteur.md) explique la navigation,
l'édition des activités, les missions alternatives et l'aperçu joueur.

- Les déplacements conservent l'étape sélectionnée et le focus clavier.
- Les champs joueur, l'activité et les préparatifs privés sont regroupés.
- Les corrections se configurent à partir des libellés des réponses.
- Les suppressions d'étapes ou de missions et les remplacements d'activités
  nécessitent une confirmation explicite.
- Les cinq types d'activité disposent d'un aperçu interactif local, accessible
  aussi en lecture seule. L'indice et la correction sont ouverts à la demande.
- Les IDs, champs non édités et médias partagés restent conservés ; les essais
  et la mission consultée ne deviennent ni réponses ni choix métier enregistrés.

La revue indépendante a identifié un état d'aperçu conservé après suppression
d'une étape virtuelle suivie d'une activité identique. La réinitialisation de
l'essai a été corrigée. Les recettes ont également révélé des noms accessibles
de menus contenant le texte de leurs options ; les libellés ont été explicités.

Preuves locales :

| Vérification | Résultat |
| --- | --- |
| `node --test tests/*.test.mjs` | 153 tests réussis, aucun échec ni test ignoré ; déplacement, sélection, IDs et références des activités couverts. |
| Types TypeScript et ESLint Animation | Réussis. |
| `node scripts/build-generation-tests.mjs` | Build isolé réussi ; avertissement préexistant de bundle supérieur à 500 ko. |
| `node tests/browser/hunt-preparation.mjs` | 194 contrôles réussis à 1280/390 px : sélection et déplacement, alternatives, cinq aperçus, ajout/retrait d'association, confirmation de retrait, sauvegarde des IDs, lecture seule et réinitialisation après suppression de deux activités identiques. Les contrôles existants de préparation et de publication restent actifs. |
| `node tests/browser/generation-preparation.mjs` | 30 contrôles réussis à 1280/390 px ; le test ouvre explicitement la présentation globale avant son édition. |
| `node tests/browser/exploitation.mjs` | Réussi à 1280/390 px : exploitation, correction/gel, droits, continuité et trois moteurs. |
| Captures mobile et bureau | Navigation, édition bureau, aperçu et lecture seule inspectés ; absence de débordement horizontal contrôlée. Les captures supplémentaires des champs sur mobile sont prévues par le script mais n'ont pas été exécutées. |
| Revue indépendante | Identités, médias, alternatives, lecture seule et préservation des corrections relus ; défaut de réinitialisation d'aperçu corrigé. |

Les contrôles documentaires `check_guidance.py` et
`sync_documentation.py --check-sources` vérifient respectivement 85 guides,
833 liens locaux et 117 sources exportées. `git diff --check` passe dans les
deux dépôts modifiés.

Impacts : `localeo-animation` et les sources canoniques `localeo-projet`.
Aucun changement d'API, de domaine backend, de schéma persistant ou de données
de démonstration. Aucun environnement distant n'a été modifié. Les preuves
navigateur utilisent des données synthétiques et une API simulée ; elles ne
valident pas le rendu de Localeo Live ni une recette terrain. Commit, push et
déploiement restent distincts de cette correction.

## E55-KIT / E55-SUIVI — 24 septembre 2026

Évolution demandée après T1–T6 : proposition unique par commerce, support joueur
par QR sur flyer illustré, kit privé commerçant et suivi facultatif de préparation.
Référence : [critères et matrice](conception-technique.md#évolution-du-24-septembre-2026--kit-commerçant-et-préparation-du-démarrage).

### Comportement implémenté

Le prompt Chasse `1.2` demande une mission, y compris dans son schéma exporté.
Les anciens imports à deux alternatives restent acceptés et les prompts déjà
persistés restent immuables. `supportAccessibleParQr: true` autorise explicitement
le support joueur ; absence et false conservent les anciens supports privés.
À cette date, le ZIP contient un mode opératoire HTML imprimable privé et un flyer PDF public,
aux couleurs et illustration de la mission. Sans illustration narrative, le
visuel Localeo existant est utilisé. L'application commerçant propose le kit dans
les détails d'animation et d'invitation acceptée, Chasse comprise. Le correctif
du 1er octobre 2026 décrit plus haut remplace ce flyer du kit par le PDF officiel
et sépare le support de mission.

La page publique limite son contenu au titre, texte autorisé et illustration de
l'étape, sans créer de preuve de passage. Elle refuse les lectures avant
publication, hors période, après retrait ou neutralisation et pendant le blocage
de préparation. Les erreurs attendues affichent une page HTML générique.

Les trois modèles proposent le suivi à la création, désactivé par défaut.
L'onglet Préparation terrain affiche les déclarations datées des participants.
Le commerçant accepté confirme « Je suis prêt » ; une notification in-app informe
le gestionnaire. Le domaine porte la barrière appliquée au démarrage automatique,
au jeu, aux scans et attestations. Le forçage exige permission de publication,
motif et version attendue ; il conserve les déclarations réelles et respecte
les dates et la publication. Coordination, reçus d'idempotence et audit sont
réutilisés.

### Dépôts, contrats et données

Bases Git : projet `a998042`, backend `0dec6aa`, Animation `4e310f4`, Commerçant
`566d7c5`, Marketplace `dc73def`, avec modifications locales. Marketplace change
seulement ses contrats ; Live continue de présenter les décisions du backend.
OpenAPI EPIC 41/42 et contrats embarqués Animation/Commerçant régénérés hors ligne,
97 contrats moteur et manifestes alignés dans les trois consommateurs.
Les exemples Latresne à deux alternatives sont identifiés comme historiques.

Migration additive `v248_suivi_preparation_animation.sql` : dates/auteurs/motif du
forçage et acquittement de l'invitation, colonnes nullables. Les configurations
sans option conservent le suivi désactivé. Aucune nouvelle table ni permission.
Le générateur de démonstration reste compatible : tables déjà recensées,
colonnes optionnelles, contrôles animations et registre réussis. Aucune
génération réelle, restauration complète, action fournisseur ou ouverture
publique n'est réalisée par cette évolution locale.

### Preuves locales

Tests Python via `scripts/validation/test_isolated.py`, sans dotenv opérateur ni
services réels. Python 3.14, Node 24 et PostgreSQL 18 jetable propre à la recette,
arrêté après les contrôles. Les décomptes ci-dessous se recouvrent partiellement.

| Périmètre | Commande / artefact | Résultat |
| --- | --- | --- |
| Architecture et règles finales | `tests/architecture tests/domain/test_domain_dedicated_classes.py tests/application/use_cases/test_use_case_business_test_coverage.py tests/domain/animation_locale/test_suivi_preparation.py tests/application/animation_locale/test_suivi_preparation_animation.py tests/application/animation_locale/test_kit_animation_commercant.py tests/api/test_suivi_preparation_animation_api.py tests/api/test_kit_animation_api.py -q` | **457 réussis**, aucun skip |
| Prompt et contrats | `tests/application/services/test_contenu_generation_t2.py tests/application/test_contrats_moteur_t1.py -q` | **60 réussis**, proposition unique demandée et compatibilité historique |
| Suivi, accès et invitations | `tests/domain/animation_locale/test_suivi_preparation.py tests/application/animation_locale/test_suivi_preparation_animation.py tests/api/test_suivi_preparation_animation_api.py tests/security/test_merchant_animation_scan.py tests/application/services/test_contact_expediteur_participation.py -q` | **35 réussis**, refus, répétition, notification et gardes Live/scan |
| PostgreSQL | `tests/security/test_suivi_preparation_postgres.py --postgres-test-url postgresql+psycopg://audit_test@127.0.0.1:55458/localeo_audit_test -q` | **4 réussis**, migration littérale, persistance, dernier prêt, rollback et concurrence avec forçage/clôture |
| Démonstration | Architecture et `tests/unit/test_demonstration_animations.py tests/unit/test_demonstration_registry.py -q` | **433 réussis** au contrôle intermédiaire ; pas de génération/restauration d'un jeu complet |
| Animation | `node --test tests/*.test.mjs`, types, lint, build isolé | **163 réussis**, types/lint/build réussis ; avertissement de taille de chunk |
| Parcours Animation | `node tests/browser/preparation-tracking.mjs` et `node tests/browser/generation-preparation.mjs`, après build isolé | Réussis à 390/1280 px : option des trois modèles, suivi, forçage, refus et perte de réponse ; 38 contrôles de génération |
| Marketplace | `node --test --test-concurrency=1 tests/security/animation-engine-registry.test.cjs tests/security/live-game.test.cjs` | **9 réussis**, manifeste et consommation Live |
| Flyer final | Backend `tmp/kit-qa/flyer.pdf` et rendu `flyer-pdf.png`, outils QA pypdfium2/zxing-cpp dans tmp uniquement | PDF rasterisé, QR décodé vers l'URL exacte, rendu inspecté sans troncature |

La revue indépendante du suivi n'a pas identifié de contournement. Celle du kit
a confirmé projection limitée, opt-in historique, média sélectionné et refus
retrait/neutralisation ; elle a demandé de distinguer refus 409 certain et
réponse réseau incertaine dans l'interface commerçante. Les contrôles ne peuvent
pas déterminer si un texte volontairement marqué public par un rédacteur contient
lui-même une solution : sa relecture éditoriale reste nécessaire.

Le parcours Chasse existant a aussi passé **194 contrôles** (`node tests/browser/hunt-preparation.mjs`), dont conservation des anciennes alternatives et opt-in QR après édition. La confirmation commerçante couvre une réponse tardive après changement de session, le renvoi explicite identique après réponse réseau perdue, et un nouvel intent après refus 409/relecture. Un test de page commerçante a dépassé son délai de cinq secondes lors du passage concurrent ; la relance ciblée séquentielle a réussi sans modifier délai ni assertion. Les serveurs de recette et PostgreSQL ont été arrêtés.

Les recettes navigateur utilisent des API simulées ; elles ne prouvent ni un
parcours connecté déployé, ni une impression physique. Ordre de livraison et
contrôles sur cible dans [l'exploitation](exploitation-moteur.md#kit-commerçant-et-suivi-de-préparation--livraison-du-24-septembre-2026).

Bilan : E55-KIT-01 à 03 et E55-SUIVI-01 à 04 implémentés et vérifiés localement. Les guides, liens et sources exportées ont été contrôlés ; aucun commit, push ni déploiement ne fait partie de cette demande.

### Application de v248 en environnement de test — 24 septembre 2026

À la demande explicite de l'utilisateur, `v248_suivi_preparation_animation.sql`
a été appliquée à la base Render désignée par `localeo-backend/.env.test`, distincte
de la production. Le précontrôle a confirmé un historique à v247 et v248 seule
en attente. Exécution avec verrou et transaction du runner officiel, sans autre
migration. Vérification après commit sur une nouvelle connexion : enregistrement
v248, empreinte conforme et cinq colonnes nullables présentes avec les types
attendus. SHA-256 : `d08b9a74b514b1f558adffc8ef5aad2b3c0d8422599b92f8d887fee0912d1d53`.
Aucun déploiement applicatif ni redémarrage n'a été réalisé par cette opération.

## E55-UX-09 — Préparation simplifiée (25 septembre 2026)

Lot d'interface livré dans `localeo-animation`, documentation dans
`localeo-projet`, sur les SHAs de départ relevés dans la
[conception](conception-technique.md#e55-ux-09--préparation-centrée-sur-le-parcours-25-septembre-2026)
avec modifications locales non committées. Les modifications utilisateur des
guides et skills sont conservées. Backend, Marketplace et Commerçant ne sont
pas modifiés ; ni contrat, ni migration, ni données générées ne changent.

Le gestionnaire demande une proposition puis consulte directement le parcours
transmis par l'ERP. Les outils opérateur disparaissent de son interface même
avec des permissions élargies. Le parcours illustré occupe l'espace disponible,
avec aperçu initial à la sélection, inspecteur réglable au clavier sur grand
écran et retour au parcours sur mobile. Les rubriques de préparation restent
dans le même espace, les lots et leur financement sont regroupés. La validation
du parcours ouvre Commerces seulement après enregistrement confirmé ; la
sélection groupée ne déclenche aucun envoi. Les accords, vérifications, quorum
et publication restent contrôlés par le serveur.

### Résultats locaux

Node 24.14.0, navigateurs Chromium avec API synthétiques et réseau externe
bloqué ; aucun envoi, paiement, génération IA ou publication réels. Les tests
documentaires utilisent Python 3.14 installé hors PATH.

| Critères | Commande / preuve | Résultat |
| --- | --- | --- |
| A, D, E | `node tests/browser/generation-preparation.mjs` après build isolé | **50 contrôles**, 1280/390 px : réception ERP par lecture, absence outils techniques, contexte inactif, conflit/reprise et sauvegarde avant navigation |
| B, E | `node tests/browser/hunt-route-visual.mjs` (build autonome sans environnement opérateur) | **70 contrôles**, 1600/1280/390 px : cinq activités, alternatives, clavier, sélection après déplacement, largeur réelle 750 px, inspecteur réglable, images invalides/limites, révocation blobs, absence d'écriture en aperçu |
| C, D, E | `node tests/browser/hunt-preparation.mjs` après build isolé | **210 contrôles**, 1280/390 px : brouillons, sauvegarde, sélection groupée, réponse perdue, QR/terrain, publication, retour paiement et exclusion des actions financières concurrentes |
| A, E | `node tests/browser/leo-assistant.mjs` et `node tests/browser/preparation-tracking.mjs` | Réussis : catalogue/brief et suivi des trois modèles à 1280/390 px |
| C, E | `node tests/browser/animation-lots.mjs` | Réussi : création/paiement, commandes interrompues, concurrence, lots indisponibles et verrous après paiement/publication |
| Transverse frontend | `node --test tests/*.test.mjs` | **163 réussis**, aucun échec ni skip |
| Types / lint | `node node_modules/typescript/bin/tsc --noEmit` ; `node node_modules/eslint/bin/eslint.js src vite.config.ts` | Réussis |
| Build navigateur | `node scripts/build-generation-tests.mjs` | Réussi, aucun fichier d'environnement lu |
| Build configuration réelle et PWA | API Vite avec `vite.config.ts`, `envDir:false`, mode `test`, cible staging explicite et origine `https://api.test.invalid` ; cwd temporaire vide pour `loadEnv`, sortie `tmp/production-check-dist` | Réussi, `sw.js` généré ; avertissement de chunk principal >500 kB (environ 812 kB minifié) |
| Documentation | `scripts/check_guidance.py` et `scripts/sync_documentation.py --check-sources` | Réussis ; contrôle des documents ciblés complété avec le bilan |

Les captures du composant dans `tmp/hunt-route-visual/` et du parcours intégré
dans `tmp/generation-browser-captures/` ont été inspectées. Les illustrations
de la recette isolée sont synthétiques ; en usage réel, seuls les médias de la
préparation sont affichés. Cette recette ne remplace pas un essai connecté ou
le pilote terrain.

La revue indépendante a identifié puis fait corriger deux risques liés aux
panneaux côte à côte : modification de demande depuis le panneau inactif et
annulation financière pendant une sauvegarde des paramètres. Les blocages de
présentation sont distincts des permissions et des commandes en cours : ils
n'empêchent pas la confirmation ou la résolution de la propre action financière.
Les nouvelles assertions navigateur passent après correction ; la relecture
finale n'a relevé aucun nouveau défaut concret.

**Bilan : E55-UX-09-A à E couverts localement.** Remplacement des attestations
métier et prévision détaillée des accords invalidés avant sauvegarde restent
hors de ce lot, à spécifier. Le générateur de démonstration conserve les mêmes
schémas, permissions et états ; seuls les scénarios navigateur sont adaptés.
Livraison : bundle Animation, aucune migration ni ordre coordonné nouveau ; le
traitement ERP existant reste nécessaire pour recevoir les propositions.
Aucun commit, push ou déploiement réalisé ; les travaux d'ouverture de l'EPIC 55
restent ouverts.

## Correctif du 26 septembre 2026 — liste des participations avec suivi actif

La trace Render fournie signale `AttributeError: 'str' object has no attribute
'value'` à la lecture des participations d'une animation. Le SHA distant n'est
pas fourni. Le défaut est reproduit localement sur le backend `d106f27` : le
chargement groupé transmet un `AnimationOrm` au suivi de préparation, qui attend
une entité `Animation` avec son statut typé et ses méthodes de domaine.

Le chargement passe désormais par `AnimationRepository.obtenir_par_ids` et le
mapper existant, en une requête groupée. Les listes gestionnaire, commerçant et
ERP, ainsi que les accords du parcours de préparation de chasse, bénéficient
de la correction. Les règles de participation, droits, dates et acquittement
restent inchangés. La revue indépendante du diff n'a relevé aucun défaut concret.

Preuves sur `d106f27` avec le correctif local, Python 3.14, via
`scripts/validation/test_isolated.py` :

- Reproduction avant correction : échec avec la même exception et la même chaîne
  d'appels dans `test_projection_preparation_participations.py`.
- **90 tests réussis** : projections des trois listes (huit situations chacune),
  résumés d'invitation, repository, suivi de préparation domaine/application/API
  et contact expéditeur. Les trois tests de résumé échouaient déjà avant le
  correctif sur leurs doubles incomplets ; leurs fixtures utilisent maintenant
  des entités métier et une configuration explicite, sans affaiblir les assertions.
- **421 tests réussis** : `tests/architecture`,
  `tests/domain/test_domain_dedicated_classes.py` et
  `tests/application/use_cases/test_use_case_business_test_coverage.py`.

Seuls le backend et ce suivi documentaire changent pour cette anomalie. Aucun
contrat HTTP, frontend, schéma, migration ou donnée de démonstration ne change :
le défaut concerne la conversion à la lecture, pas les données stockées.
Le générateur et les procédures d'exploitation restent compatibles. Tests
isolés sans base distante ; aucune recette PostgreSQL ni vérification sur Render
n'est réalisée pour ce correctif. Aucun commit, push ou déploiement effectué.

## Correctif du 26 septembre 2026 — retour visuel et protection des actions

Dans Localeo Animation, les actions cliquables présentent maintenant un curseur
de lien et les contrôles désactivés un curseur d'indisponibilité. Une action
asynchrone affiche un indicateur tournant, un curseur d'attente et un état
accessible pendant son traitement. Le réglage de réduction des animations
conserve l'indicateur mais arrête sa rotation. Les interactions locales
synchrones, comme ouvrir une étape, restent immédiates.

`ActionButton` et `ActionForm` mutualisent ce comportement dans les écrans de
l'application. Un verrou synchrone empêche une deuxième activation avant même
le rendu React suivant ; il reste actif jusqu'au règlement de la promesse.
Les soumissions clavier et la validation native des champs sont conservées.
Les callbacks retournent leur promesse ; les boutons extérieurs à un formulaire
utilisent son état de chargement. Les permissions, conflits, résultats incertains
et clés d'idempotence restent gérés par les parcours existants, sans répétition
automatique d'écriture. Le lien de téléchargement juridique conserve sa nature
de lien avec un verrou et un indicateur d'attente.

La publication d'une actualité conserve aussi son état occupé entre
l'enregistrement du brouillon et la réponse de publication : les commandes
et la fermeture ne se réactivent plus entre les deux requêtes.

Preuves locales sur Animation `7dc3551` avec modifications locales :

- `node tests/browser/action-feedback.mjs` : **80 contrôles** à 1280/390 px,
  incluant clics rapprochés, clavier, erreur puis reprise, validation des champs,
  boutons externes au formulaire et réduction des animations ; captures dans
  `tmp/action-feedback/`.
- `node tests/browser/news-action-feedback.mjs` : **82 contrôles** à 1280/390 px,
  publication réellement traversée depuis le composant avec API simulée : une
  création et une publication malgré les clics répétés, maintien du verrou entre
  les requêtes, erreur visible puis reprise avec le même brouillon et la même clé
  d'idempotence. Captures dans `tmp/news-action-feedback/`.
- `node --test tests/*.test.mjs` : **163 tests réussis** ; le chargeur de test
  résout maintenant les dépendances TSX pour tester les vrais composants partagés.
- `node tests/browser/generation-preparation.mjs` : **50 contrôles réussis** ;
  `node tests/browser/hunt-preparation.mjs` : **210 contrôles réussis**.
- `node tests/browser/animation-lots.mjs` et
  `node tests/browser/preparation-tracking.mjs` : réussis à 1280/390 px,
  incluant refus, reprise d'erreur et protections de paiement.
- TypeScript, lint et build isolé `scripts/build-generation-tests.mjs` réussis.
  Le build signale toujours un bundle principal supérieur à 500 Ko.

Périmètre : interface Animation et documentation centrale. Aucun contrat API,
changement métier backend, migration, donnée ou générateur de démonstration
n'est modifié pour ce correctif. Les contrôles navigateur utilisent des données
synthétiques et bloquent les services externes ; aucune vérification sur
l'environnement déployé, aucun commit, push ou déploiement effectué.

## E55-UX-10 — avancement de la préparation, 26 septembre 2026

La jauge globale occupe la droite de l'en-tête sur bureau et s'adapte au mobile.
Elle présente les points validés dans Parcours, Organisation et lots, Commerces
et Terrain. Son détail indique les actions restantes et leurs prérequis,
identifie les étapes et rubriques de checklist concernées, et permet d'ouvrir
la rubrique ou le bilan de publication sans écriture.

La nouvelle lecture privée `preparation/avancement` réutilise les contrôles
d'assemblage, de participation, de financement et de publication. Les points
non évalués restent à vérifier ; les contrôles non applicables sont exclus.
Le client affiche les données enregistrées, signale les brouillons, masque le
bilan pendant un chargement ou une action bloquante et ignore les réponses
d'un ancien contexte. Cent pour cent ne publie rien ; les blocages généraux et
le contrôle final de publication restent distincts. Aucun polling humain ajouté.

Preuves frontend exécutées :

- `node tests/browser/hunt-progress.mjs` : **86 contrôles réussis** à 1600/390 px,
  dont clavier, navigation sans écriture, erreurs/réessai, données inconnues,
  brouillons, actions bloquantes et réponse tardive. Captures finales inspectées
  dans `tmp/hunt-progress/`.
- `node tests/browser/hunt-preparation.mjs` : **216 contrôles réussis** à
  1280/390 px, incluant la jauge intégrée et l'ouverture des commerces sans
  mutation. Captures inspectées dans `tmp/generation-browser-captures/`.
- `node --test tests/*.test.mjs` : **163 tests réussis**. Après ajout de la
  vérification de la nouvelle route et synchronisation des contrats, les
  suites registre/génération/préparation ont été rejouées : **15 tests réussis**.
- Types, lint et build isolé réussis ; avertissement de taille du bundle
  principal (environ 817 Ko) conservé.

Preuves backend : la suite isolée a validé **528 tests**, dont **421 contrôles
d'architecture** et **107 tests ciblés** du moteur, de la publication et des
contrats. Les cas couvrent notamment la préparation absente, les accords
manquants, les confirmations obsolètes, le financement, les permissions et
l'isolation du tenant. L'export moteur comprend **98 fichiers conformes** ;
OpenAPI canonique et embarqué exposent **618 routes**.
Après les derniers ajustements des libellés, du `sourceIndex` et des données
malformées, les **26 tests** des fichiers
`tests/application/animation_locale/test_avancement_preparation.py` et
`tests/api/test_avancement_preparation_api.py` ont été rejoués avec succès via
`scripts/validation/test_isolated.py`. Les contrôles documentaires réussissent :
**84 guides, 833 liens, zéro erreur/avertissement et 117 sources exportées**.

Revue indépendante du contrat : droits et tenant vérifiés avant calcul,
contrôles interrompus non validés implicitement, publication existante
conservée. Les messages initialement génériques ont été contextualisés ;
l'association des étapes utilise leur `sourceIndex` même si les positions
sont réordonnées.

Périmètre : Backend, Animation et documentation centrale. Contrat JSON,
manifest et OpenAPI canonique/embarqué synchronisés. Aucune migration ni
modification du générateur de démonstration, car aucun état stocké n'est ajouté.
Marketplace et Commerçant ne consomment pas cette nouvelle lecture. Livrer le
backend avant le frontend. Les tests utilisent des données synthétiques ;
aucune recette PostgreSQL ou vérification sur un environnement déployé,
aucun commit, push ou déploiement effectué pour cette évolution.

## Correctif du 26 septembre 2026 — publication Passeport et Tombola

Signalement en test : `RequestValidationError` sur `POST
/protected/animation-locale/animations/{animation_id}/publier`, corrélation
`LOC-60cd645b-65ca-42f0-8f3f-bbf346a79fae`. La trace seule ne détaille pas les
champs invalides ni le SHA déployé. La reproduction locale démontre que le
consommateur classique envoyait un corps absent alors que T3-D07 impose
`{expectedVersion}` et une clé d’idempotence explicite.

Correction conforme à T3-D07 : le détail privé expose `animation.version`
(version d’agrégat, distincte de `configuration_version`). Le bloc classique
relit cette version, les permissions et les prérequis avant confirmation.
Le POST conserve sa clé et son corps ; une réponse perdue ou `EN_COURS` se
réconcilie par GET du reçu. Un reçu absent permet uniquement un renvoi
explicite identique. Un conflit exige relecture et nouvelle confirmation.
Les refus du domaine, les accords commerçants et les contrôles de financement
restent inchangés. Le même bloc sert au Passeport et à la Tombola.

Preuves sur Backend `7049de7` et Animation `f9de3ab` avec modifications locales :

- Reproduction frontend : échec attendu avant correctif (`undefined` au lieu
  de `{expectedVersion: 7}`), puis succès du test de contrat consommateur.
- Reproduction backend : trois échecs sur version absente avant correction,
  puis **37 tests ciblés réussis**, dont `test_animation_publication_version.py`
  (trois modèles, version d’agrégat 7 et de configuration 3),
  `test_publication_api_t3.py`, `test_animation_locale_openapi_responses.py`,
  `test_validation_publication_brouillon.py` et `test_catalogue_chasse_t2.py`.
- **422 contrôles backend réussis** : architecture, classes de domaine et
  couverture des use cases, via `scripts/validation/test_isolated.py`.
- **164 tests Node réussis**, types et lint réussis ; pnpm absent du PATH,
  commandes équivalentes exécutées via les binaires Node déjà installés.
- `tests/browser/passport-publication.mjs` : **158 contrôles réussis** à
  1280/390 px, transport réel vers API simulée, doubles clics, droits, version
  absente, prérequis refusés, erreur de lecture, conflit, perte de réponse,
  reçu confirmé/en cours/absent et rejeu identique. Captures relues.
- `tests/browser/animation-lots.mjs` : recette intégrée réussie ; fixture
  adaptée au contrat détail et aux droits de publication, assertions conservées.
- Build isolé `scripts/build-generation-tests.mjs` réussi ; avertissement de
  taille du bundle principal (environ 813 Ko). Aucun fichier opérateur chargé.
- Revue indépendante du contrat et du consommateur : aucun écart bloquant.

Impacts : Backend, Animation et documentation centrale. OpenAPI canonique
EPIC 41 et embarqué Animation régénérés hors ligne (619 routes). Aucun état
persisté ou règle métier nouveau : pas de migration, réparation de données,
adaptation du générateur de démonstration ni modification de Marketplace ou
Commerçant. **Livrer le backend avant Animation**, car l’interface refuse une
publication si la version d’agrégat manque. Le parcours métier reste identique ;
les consignes de reprise sont visibles dans l’écran et le README Animation.
Les recettes utilisent des données synthétiques ; la conservation d’une
tentative après fermeture/rechargement de l’application n’est pas couverte.
Aucun test PostgreSQL, commit, push ou déploiement effectué pour ce correctif.
La résolution sur l’environnement de test reste à vérifier après livraison.

## Correctif du 11 octobre 2026 — raccourcis de clôture Animation

Signalement : le bouton « Clôturer » de « Test animation » en test semble sans
effet. Cause reproduite localement : les boutons d’en-tête et de workflow
sélectionnaient seulement Live ; aucune confirmation n’était ouverte, notamment
lorsque cet onglet était déjà sélectionné. Le test navigateur échoue avant
correction sur l’attente de la confirmation.

Les raccourcis demandent maintenant l’ouverture de la confirmation, son défilement
dans la zone visible et son focus. Une annulation permet une nouvelle ouverture.
Les droits `allowedActions` du serveur restent déterminants ; un refus affiche
un message au lieu d’une navigation silencieuse. La case de confirmation reste
obligatoire ; aucune commande n’est envoyée à l’ouverture. Versions, idempotence,
gel de population et reprise après résultat incertain restent inchangés.

Vérifications : types et lint réussis via les scripts npm (pnpm absent du PATH,
aucune installation ni modification du verrou) ; **171 tests Node réussis** ;
build isolé `scripts/build-generation-tests.mjs` réussi avec avertissement de
taille du bundle. Recette navigateur avec `EXPLOITATION_CASE=cloture` : réussie
à **1280 et 390 px**, depuis workflow et Live, réouverture, droits retirés,
confirmation explicite, perte de réponse et relecture du reçu. Capture mobile
de confirmation relue. Le scénario complet a également été tenté : il s’arrête
ensuite dans la préparation sur l’ancien libellé « Enregistrer et valider la
préparation », remplacé dans ce parcours par « Valider le parcours et continuer ».
Ce scénario de préparation reste non validé ; ses assertions ne sont pas supprimées.

Impacts limités à Localeo Animation et à la documentation. Aucun contrat, règle
métier, schéma ou jeu de démonstration modifié ; Backend, Pro et Marketplace sans
impact applicatif. Pas de migration, d’action sur l’animation réelle, de commit,
de push ou de déploiement. Le comportement sur la cible reste à vérifier après
livraison.

<a id="e55-audit-20261113"></a>
## 13 novembre 2026 — audit puis préparation de l'évolution des parcours

Demande : analyser E55 pour organisateur, gestionnaire Localeo et habitant,
puis intégrer le rapport à l'epic. Le [backlog](../../roadmap/en-cours/epic-55-chasse-tresor-commercante-backlog.md#e55-audit-20261113)
conserve les repères **E55-A01 à A14**, six axes **E55-OPT-01 à OPT-06** et
quatre lots. Le [complément fonctionnel](localeo_animation_engine_spec.md#e55-audit-20261113),
la [conception](conception-technique.md#e55-audit-20261113) et la
[recette prévue](recette-pilote.md#e55-audit-20261113) forment leur source
canonique. Statut **En cours** conservé ; aucune correction applicative livrée
par cette préparation documentaire.

### Référence observée et portée

Audit local sur les branches `main` : projet `c28bbed351a0`, backend/ERP
`d4ca2788448e`, Animation `7104f9be04fa`, Live `afe7139c8b12`.
Modifications E73/E74 présentes et préservées : 14 fichiers projet, quatre tests
backend et deux fichiers Animation. Les sorties d'audit restent ignorées,
notamment `.artifacts/codex/e55-audit/rapport.md`, `localeo-backend/tmp/e55-audit-*`,
`localeo-animation/tmp/e55-audit-*` et les rapports visuels Live cités ci-dessous.
Le présent bilan conserve les faits utiles indépendamment de ces sorties locales.

| Constats | Preuve obtenue lors de l'audit | Limite / suite |
| --- | --- | --- |
| A01 | IndexedDB refusé à 390 px : formulaire de nouvelle inscription absent, garde de récupération affiché | API simulée ; corriger aussi l'accès après inscription (`AddAnimation`), puis vérifier serveur et autres moteurs |
| A02 | À 320/1280 px, décision traitée avec réponse perdue puis reçu confirmé ; décision suivante bloquée avant POST | Défaut d'intégration des deux états `pending` ERP, pas de double écriture serveur démontrée |
| A03 | Thème écrasé par Actualiser dans Animation ; brief perdu au changement de demande ERP sans dialogue, à 1280/390 px | Perte de saisie non enregistrée, pas de suppression des données déjà persistées |
| A04 | Deux routes GET, chacune 61 UUID différents à IP constante/Bearer invalide : 61 refus 404 et 61 écritures du limiteur avant autorisation, aucun 429 | Vrai routeur/limiteur/service avec repository mémoire et refus simulé ; SQL confirmé par code, charge déployée/WAF inconnus, aucune fuite prouvée |
| A05 | Chargement de toute la population, exécutions et preuves avant découpe de page ; métriques/retrait/gel partagent ce chemin | Risque de capacité établi par le code ; test existant 101 participants/3 requêtes, pas de saturation chiffrée mesurée |
| A06/A08 | Quota 500 empêche la lecture du parcours ; invitations en panne présentées aussi comme vides, puis alerte conservée après succès | Reproduit à 1280/390 ; distinguer inconnu/erreur/vide/succès et lectures indépendantes |
| A07 | Recherche ERP annonce absent un dossier d'une page suivante ; Charger plus le fait apparaître | Reproduit sans POST à 1280/390 ; pagination SQL existante correcte, filtre de recherche limité au tableau client |
| A09 | Démarrage hors du premier écran à 320/390 ; à 1280×900 son centre touche Mes lots dans la barre basse | Scénario avec résultat du tirage indisponible ; ne prouve pas l'impossibilité de démarrer après défilement |
| A10 | Agrégats présents dans compilation/ProjectionPublique, absents du catalogue public effectif et du rendu | Évolution requise du producteur `AnimationPubliquePayload` et de Live, pas uniquement du schéma moteur |
| A11/A13/A14 | Association en doublon sans explication ; focus sur BODY après déplacement en première position ; racine 16→32 px mais réponses 15 px/statut 14 px inchangés | Reproductions Chromium ; aucune certification générale d'accessibilité ni recette lecteur d'écran humain |
| A12 | Six tests PostgreSQL et plusieurs recettes historiques échouent sur leurs fixtures/attentes ; scénario ERP A02 révèle un vrai défaut | Réaligner les doublures et contrats sans affaiblir les assertions ; la chaîne complète actuelle reste non validée |

### Exécutions de l'audit, non réexécutées pour la spécification

| Ensemble | Résultat réel et références |
| --- | --- |
| API génération/vérification/préparation/navigation | **71 réussis**, `tmp/e55-audit-api.xml` ; suites API T2/T3, vérification de réponse et console Animation via `scripts/validation/test_isolated.py` |
| Projections/jeu API/contenu/autorisations/compilation/génération | **103 réussis**, `tmp/e55-audit-invariants.xml`, même lanceur isolé |
| PostgreSQL jetable | **59 réussis, 6 échoués**, `tmp/e55-audit-postgres.xml` ; `test_generation_animation_postgres.py`, `test_preparation_chasse_postgres.py`, `test_jeu_animation_postgres.py`, `test_exploitation_moteur_postgres.py`, `test_parcours_moteur_epic_postgres.py` |
| Cause des six échecs SQL | Cinq `SimpleNamespace` sans port `reversibilite`, un sans `apercus_dotation_publique` ; ports présents dans le vrai UoW. Dette de fixtures, pas six bugs de production établis |
| Limiteur GET | Deux tests de caractérisation réussis confirmant A04 ; ne pas les compter comme sécurité validée |
| ERP guidage | `node tests/browser/generation-erp-guidance.cjs` : **261 contrôles réussis** à 1280/390/320 et texte agrandi |
| ERP recettes historiques | `generation-erp.cjs` : whitelist sans `travail.js` ; `epic73-preparations-service.cjs` : échec A02 confirmé par diagnostic 320/1280 |
| Animation | Build isolé réussi, **41 tests Node réussis** ; génération avec sélecteur adapté en mémoire : **82 contrôles** ; invitations **8**, quota/UI **16**. Ces diagnostics confirment les défauts, pas leur correction |
| Animation chaîne complète | Fixture `contact-public` absente puis ancienne attente participants ; chaîne non validée. Une instabilité intermédiaire de focus reste à qualifier |
| Live | **6 tests Node réussis** ; **53 succès / 2 échecs sur 55** dans le run `2026-11-13T13-22-01-515Z-8uXrlH`, échecs A09 à 320/390 |
| Live compléments | Run `2026-11-13T13-29-05-665Z-BpMz0e` : 5 observations réussies et 2 défauts d'attente du banc ; rejeu ciblé `2026-11-13T13-30-33-431Z-IdKsKf` : 2 réussites, `exitCode:0` du runner |

Total des trois groupes Python métier/API/SQL : **233 réussites et six échecs**,
hors caractérisations du limiteur. Les contrôles navigateur ne s'additionnent
pas à ce total. Les preuves positives couvrent notamment les cinq activités,
les projections privées, la reprise avant/après commit, correction/gel et
revalidation des accès sensibles. Les scénarios frontend utilisent Chromium
et des API simulées ; pas de preuve de déploiement, caméra réelle, pilote de
familles, charge importante ou audit de sécurité exhaustif. PostgreSQL jetable
et serveurs de recette ont été arrêtés à la fin de l'audit.

### Résultat de la préparation documentaire

Les critères distinguent correctifs, extensions de contrat et études ; les
lots gardent leurs dépendances. La revue indépendante des contrats a confirmé
les maillons inscription → ajout → jeu et le producteur public réel. Elle a
fait corriger la description de l'ordre SQL historique en **ASC/ASC** ; les
nouveaux champs publics restent facultatifs et mappés explicitement.

À l'issue de cette première intégration, les choix de stockage/calibrage du
limiteur, index/projections et budgets de capacité restaient à fermer dans
leurs lots avant activation/acceptation ; la phase de spécification ci-dessous
précise désormais les décisions techniques.
Ils n'empêchent pas les correctifs indépendants. OPT-02 est une étude d'aperçu
des accords, OPT-04/05 des mesures préalables à optimisation ; aucune nouvelle
règle d'invalidation ou architecture de cache n'est supposée décidée.

Seul `localeo-projet` est modifié pour cette phase : backlog, spécifications,
matrice d'impacts, recette, exploitation, README et index. Les contrats générés,
code, migrations et générateur restent inchangés. Les tests applicatifs n'ont
pas été relancés pour ces seuls ajouts ; leurs résultats d'audit conservent
la portée ci-dessus. Aucun commit, push, déploiement ou envoi externe.

Contrôles documentaires exécutés après intégration :
`python scripts/check_guidance.py` — **97 guides, 1 245 liens locaux, aucune
erreur ni avertissement** ; `python scripts/sync_documentation.py --check-sources`
— **150 documents vérifiés** ; `git diff --check` sans erreur de whitespace.
Le contrôle complété avec les neuf documents modifiés via `--document` vérifie
**104 guides et 1 473 liens locaux**, sans erreur ni avertissement. Les empreintes
des modifications antérieures hors fichiers partagés, leurs ajouts dans les
fichiers partagés et les statuts des quatre applications ont été préservés.
Ces contrôles ne valident ni les futurs contrats générés ni les correctifs.

### Spécification détaillée — 13 novembre 2026

À la demande `localeo-specifier-epic`, la conception existante a été complétée
sans modifier les critères A01–A14 ni créer une documentation concurrente.
Deux explorations en lecture seule ont couvert le limiteur et la capacité ;
la revue indépendante des contrats contrôle producteurs et consommateurs réels.

Décisions précisées : jeu temporaire en mémoire après confirmation serveur,
résolution du reçu exact dans les deux états ERP, limiteur PostgreSQL à capacité
bornée avec purge/ordre de verrous, projection Chasse synchrone et reconstruction
versionnée, retrait/gel atomiques par lots et ports d'en-tête sans relecture
exhaustive des membres. Les budgets de recette sont fixés avant mesure.

Le lecteur principal est celui des lectures globales E73 ; les anciennes routes
de participants ne sont pas les listes actuellement affichées. Le contrat
hybride conserve les autres moteurs et ajoute un mode sans synthèse, avec
adaptation explicite des consommateurs. La Tombola publique garde ses routes.
La revue a fait distinguer la négociation des moteurs dans les listes (filtrage
éventuellement vide) du refus de capacité des lectures ciblées ; la conception
ne crée donc pas de nouveau refus implicite sur la liste globale.
Le chargement complet des noms dans Tirage est à remplacer par les résultats
affichés ; le coût du tirage reste distinct de celui du gel. La recherche ERP
réutilise la normalisation sans accents et les index v276 existants. Le
catalogue public projette les scalaires de la configuration publiée.

Les migrations, la reconstruction, les contrats à générer et les cas de refus,
concurrence, rollback et compatibilité sont reliés à la recette. Les seules
validations encore dépendantes de l'environnement sont calibrage/mesures sur
cible et pilote humain ; les études OPT-02/04/05 conservent leur livrable de
décision préalable. Les lots indépendants sont spécifiés pour implémentation,
aucun n'est déclaré implémenté par ce travail.

Cette phase modifie six documents de `localeo-projet` : backlog, conception,
complément fonctionnel, recette, exploitation et présent suivi. Les modifications
antérieures E73/E74 et celles des quatre applications sont préservées : contrôle
des HEAD, statuts, empreintes des fichiers hors périmètre et sections historiques
des six documents partagés contre l'état initial de cette phase.
Aucun test applicatif relancé, contrat généré, migration exécutée, serveur,
base ou envoi externe ; aucun commit/push/déploiement.

Contrôles documentaires après spécification : **104 guides, 1 473 liens locaux,
zéro erreur/avertissement** avec les neuf documents du dossier/index explicités ;
**150 sources exportées vérifiées** ; `git diff --check` réussi (avertissements
CRLF préexistants des fichiers E74). La revue de contrats en lecture seule
est intégrée ; ces contrôles ne prouvent ni la future implémentation ni les
budgets de capacité. Prochain geste : implémenter les critères indépendants
L1/L2, puis les producteurs et la reconstruction A05 avant ses lecteurs.

<a id="e55-audit-20261113-implementation"></a>
### Implémentation locale de l'évolution du 13 novembre 2026

La demande `localeo-implementer-epic` a engagé les correctifs et extensions
spécifiés. Le bilan ci-dessous complète les phases d'audit et de spécification,
sans convertir leurs résultats en preuves de la nouvelle version. L'epic reste
**En cours** : capacité sur cible, parcours humain et conditions d'ouverture L4
ne sont pas validés par les essais locaux.

**Périmètre livré.** Live permet le jeu temporaire après inscription confirmée
si le carnet échoue, conserve une action de démarrage accessible et présente
l'effort publié. Animation protège les brouillons, isole le quota indisponible,
page les invitations et distingue leurs états. L'ERP rapproche le reçu exact de
la commande incertaine et recherche dans toute la file autorisée ; un brouillon
conserve aussi sa version d'origine, afin de détecter une modification concurrente.

Le backend limite les lectures Live avant autorisation avec des compteurs
PostgreSQL bornés, puis applique la limite personnelle à un accès autorisé.
La Chasse dispose de projections de qualification synchrones, de lectures
paginées et de traitements par lots. Les compteurs de participation restent
exacts ; les statistiques descriptives différées affichent leur date dans
Animation et l'ERP. Les études accords, médias et chargement sont consignées
dans la conception ; aucun aperçu d'accords ni cache supplémentaire n'est
annoncé implémenté.

| Critères | Comportement et preuves locales | Portée et limites |
| --- | --- | --- |
| A01/A09/A10/A11/A13/A14 | Live : 17 tests Node ciblés et campagne finale de 16 scénarios navigateur réussis ; jeu temporaire sans second POST, refus/reprise, informations facultatives, action non recouverte, association sans tentative, focus et texte 200 % | Chromium et API simulées ; pas de caméra ni lecteur d'écran humain |
| A02 | `erp-travail-recu.test.cjs` : 8 tests réussis ; recette `epic73-preparations-service.cjs` réussie à 320/1280 px. Reçu absent, étranger, ancienne session, réponse mal formée et échec de lecture après reçu ne libèrent ni ne rebloquent incorrectement une commande | Réconciliation explicite ; aucune deuxième décision automatique |
| A03/A07 | Recette `generation-erp.cjs` réussie à 1280/390 px, avec conflit entre version du brouillon et version rafraîchie ; guidance 261 contrôles réussis. Deux suites API génération : 30 tests réussis. Recherche PostgreSQL : 3 tests réussis | Recherche normalisée et curseur lié aux filtres/droits ; N/10N local, sans charge cible |
| A03/A06/A08, OPT-01/03 | Animation : 329 tests Node réussis ; génération finale 90 contrôles, T3 296, lecteur global 72. Complément invitations : 54 contrôles réussis à 1280/320 px et texte 200 %, cible tactile de 44 px, sélection de la seule page courante | Campagnes distinctes ; ne pas additionner ces résultats en un passage unique |
| A05 — présentation | Recettes métriques Animation 1280/390 et ERP 1280/390 réussies : fuseau Europe/Paris, date/source des statistiques, séparation des compteurs exacts, compatibilité des anciens payloads | La recette visuelle ne prouve pas le coût SQL |
| OPT-02 | Étude de l'empreinte d'engagements et de l'aperçu sélectif ; 19 tests de domaine missions réussis | Conception et décision livrées ; future interface d'aperçu non implémentée |
| OPT-04/05 | Mesures backend et navigateur des médias, trois accès froids/chauds Animation avant/après ; protocoles et décisions dans la conception | Pas de gain démontré du chargement ; pas de cache ajouté ; stockage distant non mesuré |
| OPT-06 | Référence des blocages observés et vérification des comportements après correction | Temps de travail et taux d'abandon humains non mesurés ; critère partiel |

Les tests Live ajoutés ont d'abord reproduit les défauts. La campagne élargie
intermédiaire (49 succès/50) a révélé une attente du banc qui focalisait un bouton
encore désactivé ; l'attente de validation a été corrigée et la reprise ciblée
est réussie. Côté ERP, la revue a fait ajouter un conflit réellement reproduit
avant correction (version envoyée 4 au lieu de 3), puis rejouer tout le parcours.
Les rapports intermédiaires restent conservés, sans atténuation d'assertion métier.

**A04 — disponibilité.** Le limiteur utilise deux tables sans identité en clair,
une politique versionnée explicite, une transaction courte et des capacités
distinctes pour origines et accès personnels. Un refus d'origine conserve le
décompte global ; un UUID non autorisé ne crée pas de compteur personnel.
La purge opportuniste est bornée à 64 entrées, le batch minute à 500.
L'absence de politique ou une panne retourne 503 ; la saturation retourne 429
avec `Retry-After`. Les valeurs de recette ne sont pas des valeurs de production.

Les onze cas PostgreSQL fonctionnels passent. Deux campagnes initiales ont
dépassé les budgets p95/p99 (80/194 puis 104/249 ms), pendant d'autres activités
locales. La reprise instrumentée isolée, huit processus et 400 lectures à
50/s, obtient p95 **12,50 ms**, p99 **53,57 ms** pour 400 accès autorisés : les
budgets de 30/100 ms sont respectés dans cette seule campagne. Le rapport
`tmp/e55-impl-limiteur-charge/679a7aacf516461aa353ff26589cca64-recette.json`
conserve le détail des connexions, verrous et commits. Cela ne certifie pas
le proxy, le NAT réel ni la capacité de la cible de déploiement.

La validation API/domaine/batch a obtenu 66 succès et un échec de registre
scheduler : le test attendait encore 35 identifiants après ajout du 36e job.
L'attente et la présence explicite du nouveau job sont alignées ; la reprise
du module scheduler donne **5 succès**. Ces deux passages restent distincts.

La revue des contrats a ensuite trouvé un défaut d'intégration : le middleware
de l'application complète exigeait encore une session ERP pour le nouveau batch.
Le test avec une clé interne réelle et un stockage simulé a reproduit le 401,
puis l'ajout du seul couple POST/route dans la liste contrôlée a rétabli l'accès.
Absence de clé, clé invalide/inactive, mauvais scope et méthode GET restent
refusés. Le contrôle final regroupant architecture, classes de domaine, couverture
des use cases et API du limiteur obtient **737 succès**, sans échec ni skip
(`tmp/e55-impl-root-architecture-final.xml`). La première campagne architecture
avait 713 succès et un défaut de référencement des trois nouvelles classes de
domaine ; leurs tests dédiés significatifs sont désormais recensés.
Après explicitation du batch technique sans lancement manuel ERP, la reprise
API du limiteur et scheduler obtient **24 succès**
(`tmp/e55-impl-root-batch-final.xml`), y compris refus du mode manuel et accès
par clé sans cookie. La purge opérateur reste disponible par CLI.
Après stabilisation du CHECK de la migration `v317` pour dump/restauration,
les **10 tests PostgreSQL fonctionnels** du limiteur repassent ; les deux profils
de charge sont exclus de ce passage et conservent leurs mesures séparées
(`tmp/e55-impl-root-limiteur-sql-final.xml`).

L'intégration HTTP A10 traverse maintenant le vrai catalogue et PostgreSQL :
liste et détail d'une chasse enrichie, ancienne chasse et Passeport ; le
brouillon à 120 minutes ne remplace pas les 45 minutes publiées et les lieux
futurs restent absents. **Un test réussi** après ajout à la fixture des tables
de compteurs déjà requises par le catalogue (`tmp/e55-impl-root-effort-http-reprise.xml`).
Le premier échec de fixture est conservé dans le rapport sans suffixe.

**A05 — projections et capacité.** La revue indépendante a fait corriger quatre
cas : renvoi de lien réécrasant le statut calculé après retrait, chasse publiée
vide sans ligne de statistiques, anomalie post-gel sans invalidation de ses
statistiques, et suppression d'un non-éligible figé passant le garde métier.
Les tests relisent statut/filtre, métriques/actions à zéro, compteur d'anomalies
sans changement de provenance et refus de suppression sans effacement.
La relecture finale confirme ces corrections. La reconstruction vérifie aussi
les agrégats avant `PRET`, couvre une reprise entre lots avec inscription
intercalaire et une population gelée puis anonymisée. Ces intercalages
séquentiels ne prouvent pas une course réelle entre jeu et reconstruction.
Une preuve concurrente complémentaire passe ensuite sur PostgreSQL :
reconstruction déjà initialisée face à `START_GAME`, sans interblocage, progression
récente conservée et couverture `PRET` (`e55-impl-capacite-reconstruction-concurrente-attempt1.xml`,
un succès). Elle ne couvre pas toutes les courses avec correction/retrait ni
une campagne de charge mixte.

La campagne dédiée `tmp/e55-impl-capacite-pg-attempt6.xml` obtient **15 succès**
en 67,60 s. Sur les fixtures exploratoires de 10 000 participants et huit étapes,
elle mesure reconstruction **2,58 s**, aperçu **2,61 s**, confirmation du retrait
**5,34 s**, gel **6,55 s**, pages **16–25 ms**. Le pic RSS du processus est
240,9 Mo ; le maximum d'augmentation pendant une phase est 1,94 Mo, échantillonné
toutes les 10 ms. À 1 000 participants et 100 étapes, le pic est 248,6 Mo et
l'augmentation au gel 7 Mo. Avec 100 puis 1 000 animations autorisées et autant
d'étrangères, pages et filtres prennent 17–69 ms ; les plans SQL sont conservés.

Ces mesures sont des observations séquentielles, **pas des p95/p99 certifiés**.
La confirmation à 5,34 s dépasse l'objectif p95 de 5 s ; les fixtures mesurées
ne couvrent pas le poids de toutes les preuves ni le trafic mixte de référence.
Les campagnes antérieures, notamment retrait 19,36 s/gel 13,37 s puis
retrait 41,13 s/gel 51,41 s, restent conservées. Les écritures groupées par
instruction et insertions typées par lots JSONB de 500 réduisent les coûts ;
aucun seuil n'a été augmenté. A05 reste **partiellement vérifié**, et sa capacité
ne peut pas être acceptée pour L4 sur ces seuls résultats.

Le rattrapage des statistiques descriptives rend les lignes âgées de cinq
minutes candidates au batch ; il ne garantit pas une fraîcheur maximale de cinq
minutes si d'autres réconciliations restent prioritaires. La date affichée est
donc nécessaire. Qualification, population gelée et compteurs exacts ne dépendent
pas de ce délai.

**A12 — chaîne et fixtures.** Le premier rejeu des cinq suites PostgreSQL de
l'audit reproduit exactement **59 succès et six échecs**. Les doublures UoW
manquaient de réversibilité, d'aperçu de dotation et de leurs tables ; la suite
transversale nécessitait aussi les ports ordinaires de validation, récompenses
et planning. Les repositories et données réels ont été raccordés, sans retirer
d'assertion de qualification, d'idempotence ou de conservation.

Le passage consolidé final donne **107 succès**, cinq profils de performance
volontairement non sélectionnés et un avertissement du plugin JUnit sur
`record_property`, en 144,67 s (`tmp/e55-impl-capacite-a12-final.xml`). Il inclut
génération, préparation, jeu, exploitation, parcours complet jusqu'à conservation,
publication sans inscrit, projections, correction, paramètres, réconciliation
et détail API. Les cinq profils exclus ont leur campagne de mesure séparée ;
ils ne sont pas comptés comme réussis ici. Les **14 tests unitaires finaux**
passent dans `tmp/e55-impl-capacite-unit-final2.xml`.

**Impacts de livraison.** Les cinq dépôts indépendants sont concernés : sources
canoniques dans projet, domaine/application/persistance/API/ERP et générateur
dans backend, parcours et contrats dans Animation/Live, contrats uniquement
dans Pro. Les migrations additives `v315`, `v316`, `v317`, la reconstruction
des populations historiques et la politique du limiteur doivent précéder
l'activation des lecteurs correspondants. Les commandes et refus sont décrits
dans [l'exploitation](exploitation-moteur.md#e55-audit-20261113) ; aucune migration
sur TEST/production ni politique de production n'a été appliquée ici.

Le générateur traite les cinq tables de projection/statistiques selon sa
politique de remplacement ; les tables support, compteurs et statistiques
alimentées par triggers sont restaurées sans double insertion. Les deux tables du limiteur
restent techniques et locales à la cible : aucune copie de politique ni remise
à zéro des compteurs lors du transfert. Les 30 tests unitaires finaux de registre et
d'animations passent ; la compatibilité PostgreSQL complète est distinguée
dans les résultats finaux ci-dessous.

Le premier passage complet du générateur a obtenu **trois succès et sept échecs**
en 405,19 s (`tmp/e55d-r1/results.xml`). Six échecs provenaient d'un consommateur
oublié : la préparation des gains cherchait encore `participant_ids` dans
l'en-tête de gel. Elle utilise désormais `nombre_eligibles`, sans recharger la
population. Le septième provenait du CHECK de catégorie du limiteur : PostgreSQL
réécrivait différemment ses conversions implicites lors du dump/restauration.
La conversion explicite `categorie::text` conserve les mêmes valeurs admises
et une empreinte stable. L'inventaire et ses assertions n'ont pas été assouplis.
Le rejeu ciblé du jeu complet, restauration et lecture globale paginée comprises,
obtient **un succès** en 82,99 s (`tmp/e55d-target1.xml`).

La reprise complète obtient **10 succès**, sans skip, en 599,40 s
(`tmp/e55d-r2/results.xml`) : génération, lectures produit, dump/installation,
échec de reset, restauration de l'original et contrôle de dérive du schéma.
Sept avertissements SQLAlchemy de réflexion sur `dialect_options` restent
visibles ; ils n'ont pas empêché ces contrôles.

Une vérification complémentaire a reproduit un doublon de statistiques pendant
le transfert : l'insertion des qualifications déclenche déjà leur création.
La restauration des statistiques passe désormais après les sources et conserve
leurs valeurs, leur date et leur état de fraîcheur. La preuve initiale échoue
sur l'unicité (`tmp/e55-impl-root-demo-stats-avant.xml`) ; les **30 tests unitaires**
passent après correction (`tmp/e55-impl-root-demo-unit-final.xml`). Un test
PostgreSQL supplémentaire réussit avec une Chasse, les triggers réels `v315`/`v316`
et une lecture gestionnaire inchangée (`tmp/e55-impl-root-demo-stats-pg.xml` :
**un succès**, 17 tests non sélectionnés, 6,43 s). Ce dernier ajustement est vérifié
par ces preuves ciblées ; la campagne complète précédente n'est pas présentée
comme un nouveau passage sur cette version finale du transfert.

**Contrats et consommateurs.** E41, Animation et l'export brut Pro décrivent
1 117 chemins ; E42 en décrit 82, dont la purge Live. Les réponses 429 exposent
`Retry-After` et `Cache-Control: no-store` ; le code d'erreur stable facultatif
est présent dans le schéma commun, et le batch décrit uniquement sa clé interne.
Les quatre champs d'effort et les statistiques datées restent facultatifs.
Le mode sans synthèse et la recherche `q` sont vérifiés dans les snapshots.

La campagne finale obtient **27 tests backend, 14 Animation et 34 Pro réussis** ;
Live obtient **5 succès** sur le DSL inchangé depuis son passage. Les manifestes
et toutes leurs empreintes concordent : 239 entrées/quatre types dans Animation
et Live, 199 entrées/trois types dans Pro. Le générateur accepte une sélection
explicite `--types` pour conserver le périmètre Pro. Le rattrapage des exports
Pro inclut des dérives antérieures (E74, conservation, dotation et détail de
préparation) sans activer de nouveau moteur dans son registre. Le détail et
les commandes sont dans `tmp/e55-impl-contracts/rapport.md` du backend.

Un premier passage de la nouvelle assertion de sécurité avait obtenu 26 succès
et un échec : la valeur par défaut autorisait le lancement manuel du batch dans
l'ERP. Le nouveau batch technique est explicitement automatique, sa purge
opérateur utilise le CLI. La reprise de 27 tests et les exports finaux ont été
rejoués avec cette décision, sans assouplir les contrôles d'authentification.

**Contrôles documentaires et préservation.** `check_guidance.py` avec les dix
documents fonctionnels/ops explicités vérifie **106 guides et 1 484 liens locaux**,
sans erreur ni avertissement ; `sync_documentation.py --check-sources` vérifie
**150 documents**. `git diff --check` réussit dans les cinq dépôts. Les cinq HEAD
sont inchangés ; les quatre tests backend et deux fichiers Animation modifiés
avant cette phase restent identiques octet pour octet à la baseline. Les ajouts
historiques des documents partagés sont conservés. Les rapports de préservation
restent dans les artefacts locaux de cette phase.

Le lint ciblé Live réussit. Son lint global est empêché par un ancien répertoire
de travail inaccessible (`output/bum-politique/pytest-approval-1`, erreur EPERM) ;
aucune suppression ni modification de ce répertoire n'a été effectuée. Les
contrôles TypeScript/lint et builds production/PWA Animation passent ;
l'avertissement de taille du module initial reste visible et ne vaut pas, à lui
seul, preuve de lenteur.

**Traçabilité.** Baseline des cinq HEAD, statuts et contenus modifiés avant ce
travail dans `.artifacts/codex/e55-implementation/baseline.json`. Les modifications
antérieures E73/E74 sont conservées. Les preuves de cette phase sont dans les
répertoires ignorés `tmp/e55-impl-*` du backend/Animation, Live
`tmp/e55-impl-live/proof.json` et son run visuel
`2026-11-13T15-03-39-455Z-q4ZtGY`. Ces fichiers ne sont pas des exports à déployer.
Pas de commit, push, déploiement, génération réelle ni envoi externe.

<a id="e55-evol-traitement-20261113"></a>
## 13 novembre 2026 — Traitement ERP dans un dossier unique

Évolution [E55-EVOL-TRAITEMENT-20261113](localeo_animation_engine_spec.md#e55-evol-traitement-20261113),
sur les baselines backend `76d5dee9` et projet `14fdc14`, avec modifications
locales. Le statut global de l’E55 et le bilan historique de l’E73 sont conservés.

La console réutilise les commandes E55/E73 dans quatre étapes : examiner la
demande, récupérer le prompt, importer le résultat et valider le traitement.
Le refus initial conserve son motif et clôture les deux suivis existants. La
vérification consultative et le dépôt du JSON conforme forment un seul geste ;
l’acceptation après relecture reste explicite. L’état final attend la réelle
application par le worker : l’interface n’annonce pas la fin au simple dépôt
ou à l’acceptation. La publication et la vérification terrain restent séparées.

Les anciennes préparations accompagnées gardent calendrier, compléments et
historique, avec un lien visible **Traiter la demande**. Le dossier peut être
rouvert par `operation_id`, sans parcourir toute la file. Le retour des consoles
terrain vérifie origine, identité, droits, cible et entrée de navigation réelle.
Les [guides opérateur](../../exploitation/operations-metier/animation/preparer-chasse-accompagnee.md)
et [prise en main ERP](../../produit/formation/backend/guide-prise-en-main-erp.md)
décrivent le même parcours.

### Vérifications et revue

Les tests Python s’exécutent avec `scripts/validation/test_isolated.py` dans le
backend, sans configuration opérateur ni base distante. Les recettes Chromium
interceptent les API et ne déclenchent aucun traitement réel.

| Contrôle | Résultat vérifié |
| --- | --- |
| Domaine génération et préparation accompagnée ; services/API de vérification JSON et commandes E55/E73 ; accès aux préparations ERP | **88 succès**, `tmp/erp-workflow-contracts-final.xml` |
| Architecture, classes de domaine, couverture des cas d’usage | **720 succès**, aucun skip |
| Navigation réelle du menu partagé | **4 tests Node réussis**, administrateur et BACKOFFICE ; liens des deux entrées conservés |
| Préparations historiques | Recette `epic73-preparations-service.cjs` réussie à 320/1280 ; liens liste/fiche, motif saisi, refus de sortie et résultat incertain conservés |
| Retour depuis une console terrain | **4 parcours réussis**, 320/1280 × interne/admin : reprise après rechargement, parent hostile, identité/droits incompatibles, expiration et second retour après sortie annulée |
| Dossier unifié | `generation-erp-workflow.cjs` : **115 contrôles réussis**, dont qualification/refus, motif obligatoire, complément, refus de sortie, conflit de version, reçus incertains, fichiers concurrents, arrivée directe, reprise et purge |
| Guidance et rendu | `generation-erp-guidance.cjs` : **388 contrôles réussis** à 1280/390/320 et texte 200 % ; étapes, états, import, relecture, fin et disposition des champs |
| Génération existante | `generation-erp.cjs` : **2 parcours réussis**, 1280/390, après adaptation au geste d’import unique |
| Distribution HTTP intégrée | **40 succès**, dont imports transitifs réels, protection de session et refus des fichiers inconnus ; `tmp/erp-assets-integrated.xml` |
| Documentation et intégration | `check_guidance.py` : **105 guides, 1 413 liens**, aucune erreur ni avertissement ; `sync_documentation.py --check-sources` : **150 documents** ; `git diff --check` réussi dans les deux dépôts |

| Critères | Preuves de cette évolution |
| --- | --- |
| DG-01, DG-04, DG-10 | Guidance et génération : quatre étapes, prompt complet, actions lisibles, états d’attente et fin ; 18 captures relues indépendamment |
| DG-02, DG-03 | Workflow et contrats E73 : version du service, qualification/refus dans la fiche, motif et clôture retrouvés après rechargement, annulation de saisie sans commande |
| DG-05, DG-06 | Workflow et vérification JSON : contrôle puis dépôt du même corps, document non conforme non déposé, fichier tardif rejeté ; relecture obligatoire et aucune fin avant `TERMINEE` |
| DG-07 | Workflow et navigation : arrivée directe hors page sans collecte des pages, reprise du résultat enregistré, filtres structurés liés aux droits, retour au dossier et focus |
| DG-08, DG-09 | Contrats, génération et workflow : complément, reprise autorisée, refus/conflit conservant la saisie, une intention pendante, reçu du bon espace, expiration et réponse tardive sans résidu privé |

Le premier passage des contrats obtient 87 succès et un échec d’assertion du
menu historique dans le HTML statique. Les sources de ce shell, de son bootstrap
et du test étaient inchangées depuis la baseline : la navigation est maintenant
montée par JavaScript. Le contrôle HTTP vérifie désormais la chaîne des modules
et le lien déclaré ; la recette navigateur vérifie le lien réellement rendu
pour BACKOFFICE. Les autorisations 200/403 restent vérifiées sans changement.
Le rejeu complet des 88 tests réussit avec cette adaptation.

La revue indépendante examine les versions service/opération, les espaces de
reçus et le maintien des invariants dans les services existants. Les constats
portent sur le code d’idempotence effectivement renvoyé par le serveur, la
lecture asynchrone des fichiers, l’expiration de session, le libellé de la liste
sans projection du service et les conséquences exactes d’une annulation après
consommation du quota. Ils sont corrigés et revérifiés, y compris la protection
d’une sortie pendant la lecture du fichier. La revue UX a fait corriger le badge
« À examiner » avant qualification et la disposition des filtres/fichiers à
320 px avec texte agrandi. Les deux revues ne conservent aucun écart bloquant
sur ce périmètre. Les enveloppes de reçu quota ont été rapprochées du contrat
en lecture ; aucun nouveau scénario navigateur dédié à la modification du quota
n’a été ajouté.

Les preuves de navigation restent dans `.artifacts/erp-demande-navigation/` :
service `2026-11-13T18-59-45-042Z`, consoles `2026-11-13T19-02-26-788Z`.
Les preuves finales du dossier sont figées dans
`.artifacts/erp-demande-workflow/final-20261113/`. Le journal guidance est une
transcription explicitement identifiée du dernier résultat d’exécution, sans
nouvelle exécution revendiquée. Les succès des tentatives précédentes ne sont
pas additionnés aux 115 et 388 contrôles finaux. Empreinte SHA-256 du HTML vérifié :
`62358b0c4795ab4817b8ee88f4ca0c4d07756e80e8ebe28888ea8fe4948b695d`.

### Impacts et limites

Deux dépôts sont concernés : backend pour l’ERP et ses tests, projet pour les
sources canoniques. Les contrats métier, schémas persistants, clients Live,
Animation et Pro sont inchangés. Aucune migration, configuration ou génération
de démonstration n’est nécessaire ; les fixtures couvrent les états existants.
Le correctif distinct des modules ERP non distribués est décrit dans le
[suivi UX E60](../epic-60-vision-360-commercialisation/ux-productivite.md#correctif-du-13-novembre-2026--chargement-des-modules-erp).

La recherche libre reste privée en mémoire et n’est pas restaurée après un
rechargement complet. Sans Navigation API, le retour canonique rouvre le dossier,
sans garantie de retrouver les filtres. Une fin de traitement dépend toujours
du batch existant ; un contexte obsolète après acceptation peut exiger une
intervention au-delà de la reprise simple. Les tests locaux ne prouvent ni la
disponibilité de TEST ni un gain chiffré de productivité. Aucun commit, push,
déploiement, migration, traitement réel ou envoi externe n’a été effectué.

La recette visuelle utilise Chromium et des données synthétiques ; le texte
agrandi ne constitue pas un essai sur appareil physique ou lecteur d’écran.
Une coupure mineure du libellé « Rubriques ERP » subsiste dans le menu partagé
à 200 %, hors des fichiers de présentation de cette évolution.
