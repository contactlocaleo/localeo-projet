# EPIC 88 — Recette, capacité et livraison

[Spécification](README.md) · [Critères du backlog](../../roadmap/terminees/epic-88-localeo-taches-backlog.md#critères-dacceptation)

Cette matrice fixe les preuves attendues. La vérification datée précise les résultats effectivement obtenus et les essais restant à mener sur la cible. [Matrice du cycle d’epic](../../organisation/cycle-epic.md#matrice-de-traçabilité)

## Traçabilité des critères

| Critère | Comportement et propriétaire | Preuve prévue | Documentation et contrat | Démonstration et fixtures | Exploitation et livraison |
| --- | --- | --- | --- | --- | --- |
| E88-CA-01 | Identité E69, lancement ERP, navigation CRM ↔ Tâches et installation | Navigateur sur ordinateur et mobile. Adresse directe, icône, menu et carte ERP, aller-retour CRM ↔ Tâches sur origine canonique et hôte historique maintenu. Tester l’ouverture depuis l’ERP avec et sans session sur l’origine cible, les deux workers, la mise à jour et le retour à une destination autorisée. | Aide Tâches, guides des applications ERP et CRM, contextes ERP et Tâches | Compte avec CRM et Tâches, compte avec Tâches seul | Origines HTTPS, adresse publiée, activation par environnement |
| E88-CA-02 | Création et valeurs par défaut, domaine Tâches | Domaine, API et UI. Enregistrer avec seul titre, retrouver la tâche, puis fixer échéance, priorité haute et collègue. Tester titre vide, clé rejouée et responsable inéligible. | Formulaire dans l’aide Tâches, contrat privé | Tâche sans date et deux responsables habilités | Migration et contrôle de disponibilité du schéma |
| E88-CA-03 | Collaboration et transition terminale, domaine Tâches | Deux éditeurs, un troisième membre reprend une tâche, conflit sur version périmée, puis clôture. Vérifier la présence dans les terminées et la reprise de la saisie en cas de conflit. | Fiche et liste, versions et conflit API | Trois membres, tâches ouvertes et terminées | Audit de modification et clôture |
| E88-CA-04 | Fenêtres civiles, calendrier Tâches et projections | Horloge figée à 23:59 puis 00:01 Paris, appareils dans un autre fuseau et cas été/hiver. Tester J à J+8, absence de date, état terminé, listes personnelles et d’équipe, pages et filtres. | Accueil, pagination et types dates | Échéances relatives au jour Paris | Index, plans et budget des projections |
| E88-CA-05 | Description normalisée, contrat Tâches et éditeur | Contrat et navigateur. Saisie, collage, édition et restitution des styles, espaces et sauts de ligne. Tester la conservation du texte et des marques après écart d’un lien, format inconnu, bornes, caractères Unicode et navigation clavier à 320/390 px et sur bureau. | Description et aide à la mise en forme | Description synthétique formatée | Borne de commande JSON, audit sans contenu |
| E88-CA-06 | Rattachement et retrait, domaine Tâches et stockage | API et stockage jetable. Ajouter les six formats sur des tâches de recette, restituer octets et nom, retirer puis relire ancien lien. Vérifier le contrôle du rattachement avec un ID de pièce d’une autre tâche. | Ajout, lecture et retrait dans l’aide, contrat multipart et réponse binaire | Pièces synthétiques validées sur tâches ouvertes et terminées | Préfixe privé, sauvegarde et restauration |
| E88-CA-07 | Quota de la tâche et contrôles d’adaptateur | Tester 10 Mio et 10 Mio + 1 octet, corps fragmenté, enveloppe, format incohérent, documents à macros, analyse indisponible, sixième pièce et deux réservations concurrentes de la dernière place. Tester le 413 au plafond usuel sur une autre route et le 503 avant lecture du corps au troisième dépôt concurrent. | Formats, limites et erreurs de fichier | Fixtures inertes par cas de contrôle | Budget HTTP, analyse et pression mémoire |
| E88-CA-08 | Reprise idempotente, application et dépôt | Simuler refus certain avec réessai immédiat, PUT sans confirmation, réponse perdue après confirmation, bail expiré, purge interrompue et objet apparu après un premier retrait d’issue incertaine. Tester retrait, purge et rejeu avec même clé, avec même charge puis avec une autre. Le réessai individuel maintient la fiche, la pièce déjà confirmée et un seul effet d’affectation. | Réessai ciblé et clé d’idempotence | Stockage simulé et fichiers distincts | Baux, nettoyage reprenable et alertes de purge |
| E88-CA-09 | Habilitation courante, Identité et accès | Contrat, navigateur et PostgreSQL. Jouer la matrice des comptes, y compris administrateur historique, et une ancienne réponse de contexte ERP. Tester retrait en session et pendant dépôt, refus sur URL directe, affectation à un compte inéligible, enveloppe JSON des refus et du 413 et résultat dans le formulaire ERP. | Administration E69, visibilité des accès, retours 401/403 | Nominatif CRM seul, Tâches seul et profil révoqué | Migration de la capacité et compatibilité des lecteurs E69 |
| E88-CA-10 | Affectation et canaux choisis, domaine et remise | Transport simulé pour e-mail seul, push seul, deux canaux, aucun canal, réattribution et auto-affectation. Vérifier l’adresse vérifiée, le clic, la désactivation et le push sur appareil compatible. | Préférences, accès à la fiche depuis une alerte | Comptes à préférences distinctes et abonnement fictif dans les tests seulement | Transports, VAPID, source e-mail et suivi de remise |
| E88-CA-11 | Créneau du rappel, calendrier Tâches | Horloge figée avant et après 9 h la veille. Tester date civile en été, en hiver et autour d’un changement d’heure, absence d’échéance, création tardive et activation du canal entre création et rappel ou après le créneau. Vérifier l’instant de première éligibilité, puis la cadence du passage. | Échéances et rappel dans l’aide | Trois tâches à dates de référence | Passage d’une minute et âge de file |
| E88-CA-12 | Garde, révisions et tentative, domaine Tâches et application | PostgreSQL et faux transports. Rejouer deux workers, report, réattribution, clôture, révocation suivie d’un réoctroi, échec certain, issue incertaine et retour après expiration de la fenêtre. Vérifier l’unicité par événement et cible. | Remise et reprise dans la procédure opérateur | Horloge, révisions et réponses de transport simulées | Vue Ops, diagnostic de reprise et compatibilité E87 |

Dans l’ERP, vérifier le lancement depuis le menu **Applications** et l’accueil sur mobile et au clavier. Reprendre la recette existante des applications de l’accueil avec un membre `FINANCE` qui dispose du seul droit Tâches parmi les deux PWA. Vérifier aussi que le lancement reste possible lorsque le CRM est désactivé. Dans le formulaire E69, vérifier la visibilité du compte et de son état, du nouveau droit, de l’action d’enregistrement et de son résultat. Vérifier le focus, les erreurs locales, la sélection conservée et l’accès au clavier selon les règles ERP-UX-02, 03, 07, 08, 09, 10 et 12. Les parcours de gestion Tâches appliquent la convention de recherche et d’actualisation ciblée. [Recette navigateur de l’accueil ERP](../../../../localeo-backend/tests/browser/erp-home-applications.cjs) · [Checklist des pages de gestion](../../architecture/general/conventions-backoffice.md#ux-des-pages-de-gestion-erp)

## Jeux et contrôles à produire

- Dans le backend, prévoir des tests de domaine purs pour les transitions, le calendrier, le quota de pièces et la garde d’envoi. Tester les ports et cas d’usage avec le lanceur isolé. Compléter par les contrôles d’architecture et les cas PostgreSQL contre une base locale jetable construite avec les migrations. Les scénarios E88 ont leurs propres preuves de concurrence et de restauration. [Tests backend](../../../../localeo-backend/README.md#tests) · [Matrice de contrôles](../../architecture/general/controle-architecture.md)
- Adapter le générateur de démonstration dans le backend par ses entrées normales. Partir d’au moins trois comptes nominatifs autorisés, de tâches attribuées à plusieurs personnes, de dates représentatives et de pièces fictives. Le jeu de démonstration initialise les canaux inactifs et aucun abonnement réel. Tester génération et restauration sur cible jetable, avec PostgreSQL et objets privés cohérents. [Règles du générateur](../../../../localeo-backend/scripts/demonstration/AGENTS.md) · [Exploitation des jeux](../../exploitation/demonstration/exploitation.md)
- Pour la non-régression, reprendre les contrôles PWA et connexion CRM existants, le catalogue d’accès, la protection CSRF et l’exclusion dans le batch e-mail générique. La recette locale utilise une horloge, des abonnements et des transports simulés. Sur TEST, l’installation, l’ouverture depuis une notification et l’état hors ligne demandent aussi une vérification sur appareil. [Cycle de vie PWA](../transverses/installation-mise-a-jour-pwa.md#preuves-et-limites)

## Enveloppe initiale et mesures

Le profil de recette propose **N = 2 000 tâches et 20 comptes**, puis **10N = 20 000 tâches et 200 comptes** à trafic comparable. Préparer un mélange d’états, de dates et de responsables. Jouer ensuite des paliers de 1, 5 puis 20 sessions avec fichiers et worker. Ces valeurs servent à dimensionner le test, y compris la charge des services qui partagent le backend. Les mesures et la capacité de l’environnement seront consignées avant activation. [Performance et volumétrie](../../architecture/general/performance-volumetrie.md) · [Cibles E59](../epic-59-tests-performance-api/conception-technique.md)

| Parcours | Bornes et accès attendus | Budget initial et preuve |
| --- | --- | --- |
| Accueil, listes, détail | Trois projections de 5 lignes pour l’accueil. Pages 25/100 sur index personnels ou équipe, détail avec au plus 5 métadonnées. Calculer le total filtré à la demande et mesurer son coût séparément. Lire des champs de résumé, avec responsables groupés. | Cible p95 ≤ 1 s, p99 ≤ 2 s, jusqu’à 8 requêtes SQL par lecture avec autorisation et total demandé. Mesurer plans, lignes lues, mémoire et paliers d’activité. |
| Sélecteur et contexte | Sélecteur borné par clé sur nom normalisé et ID, habilitation filtrée avant limite. Contexte E88 réduit aux faits d’identité et de session. | Même cible interactive, contrôle du nombre de requêtes à 25/100 et avec un profil CRM. |
| Pièces et reprise | Deux dépôts et deux téléchargements au plus en cours par processus backend, limite portant aussi sur le tampon de requête. À saturation, indiquer un réessai, avec un résultat `503`. DB verrouillée uniquement lors de la réservation ou confirmation, stockage hors transaction. | Mesurer le pic de RSS, le débit de dépôt/retrait et la saturation avec des pièces de 10 Mio et des images proches de leur plafond. Comparer à la marge mémoire mesurée sur la cible, en comptant le parsing, les copies et l’analyse. Observer les appels ordinaires en parallèle. |
| Notifications et nettoyage | Lots de 100 événements ou remises, 20 appareils au plus par compte. Prise de bail courte et index de disponibilité, 2 exécuteurs de notifications au plus. Nettoyage des objets par lots de 100. | Sous charge nominale, viser une première prise dans les deux minutes suivant le premier créneau horaire éligible pour 99 % des événements dus, hors indisponibilité du transport. Tester la pointe de 9 h, l’ancienneté du lot lors d’une panne, les verrous et les reprises. Vérifier les budgets des parcours interactifs en charge mixte. [Cadence horaire du 4 décembre 2026](notifications.md#passage-périodique). |

## Livraison et exploitation

1. Appliquer la migration additive sur la cible et vérifier droits, index, états et accès au stockage privé. Les anciens lecteurs E69 rencontrent les nouvelles colonnes et contraintes additives tant qu’aucune autorisation Tâches n’est attribuée.
2. Déployer les lecteurs E69 compatibles sur toutes les instances. Activer la surface via `LOCALEO_FEATURE_TACHES_ENABLED`, puis attribuer `taches.gerer` à l’équipe concernée. Vérifier les accès direct, ERP et CRM, l’adresse publiée dans l’ERP, l’aller-retour sur chaque origine CRM desservie, la cohabitation des workers et le retrait d’un droit.
3. Préparer les contrôles documentaires, le préfixe d’objets et les limites spécifiques de dépôt. Prévoir un passage `taches.pieces.nettoyer` toutes les cinq minutes pour les retraits et tentatives échues. Contrôler le statut du stockage et de l’analyse dans le diagnostic de dépôt. La liste de tâches dépend de PostgreSQL, tandis que les actions sur les fichiers rendent leur propre indisponibilité.
4. Activer séparément les remises via `LOCALEO_FEATURE_TACHES_NOTIFICATIONS_ENABLED`, avec les transports e-mail et WebPush configurés sur la cible. Renseigner l’origine HTTPS des liens, une configuration VAPID Tâches et la source de déclenchement unique. Vérifier sur TEST la preuve e-mail et WebPush sur appareil, la remise bornée, l’arrêt, la reprise et le diagnostic dans Ops. [Passage et compatibilité E87](notifications.md#passage-périodique)

Le repli coupe l’accès ou les remises par configuration et conserve le lecteur E69 compatible et les données. Une rétrogradation vers un lecteur qui ne connaît pas `taches.gerer` demande de traiter au préalable les droits attribués par les opérations E69. La restauration coordonne les métadonnées et le préfixe d’objets. Les pièces disponibles suivent leur tâche, y compris terminée. Les objets retirés et ceux des tentatives interrompues suivent le nettoyage prévu.

## Documentation à livrer

Préparer une aide interne Tâches avec les accès direct, ERP et CRM, la création, les échéances, le réessai d’une pièce et les préférences. À la livraison, ajouter le lancement depuis l’ERP au guide des applications du back-office et le raccourci Tâches à **Ouvrir votre espace** dans le guide CRM. Si Localeo Backend sert l’aide à l’exécution, déclarer son export dans le manifeste commun et vérifier son lecteur et ses empreintes. Ajouter la configuration, les opérations de reprise et le contrat OpenAPI généré depuis les routes au moment de la réalisation. [Guide des applications du back-office](../../produit/formation/backend/guide-applications-backoffice.md) · [Guide utilisateur CRM](../epic-71-crm-prospection/guide-utilisateur.md#1-ouvrir-votre-espace) · [Documentation servie par le backend](../../exploitation/deploiement/reference-documentation-centralisee.md)

Les guides Commerçant et Animation documentent les gestes des clients dans leurs applications. Le parcours Tâches utilise exclusivement les comptes nominatifs de l’équipe interne et son propre accès. Pour ces deux guides, l’analyse conclut à une absence d’impact. [Guide Commerçant](../../produit/formation/commercant/guide-quotidien-commercant.md) · [Guide Animation](../../produit/formation/animation/guide-quotidien-animation.md)

## Ordre de réalisation

| Lot | Livrable et dépendance | Preuve attendue avant raccordement |
| --- | --- | --- |
| Comptes et navigation | Socle additif E69, contexte privé, PWA et points d’entrée direct, ERP et CRM. | Visibilité par profil, installation, reconnexion et indépendance des sessions par origine. E88-CA-01 et E88-CA-09 pour la partie accès. |
| Tâches et pièces | Domaine, parcours, API privée, description, stockage et persistance des événements métier. Utilise les comptes et la PWA du socle. | Création et collaboration, dates à Paris, éditeur mobile et bureau, formats, quotas, concurrence et reprise des pièces. E88-CA-02 à E88-CA-09. |
| Notifications et recette de l’ensemble | Branche les événements de tâches et leurs deux canaux au passage périodique. Le catalogue actuel sert à la première livraison, avec le mode intervalle à la bascule E87. | Cas horodatés, choix de canaux, réaffectation, révocation et remise sur appareil. E88-CA-10 à E88-CA-12, puis parcours complet et mesures de charge. |

Les vérifications techniques comprennent la compatibilité de l’éditeur visuel sur mobile, l’inspection Office et la marge mémoire des traitements. Les profils de recette ci-dessus cadrent les mesures à produire avant activation.

## Vérification locale du 29 novembre 2026

La réalisation couvre les trois lots dans `localeo-backend`. Les migrations v340 à v343 sont additives. L’aide et le contrat suivent le lecteur et le générateur documentaires existants. [Aide](guide-utilisateur.md) · [Contrat généré](openapi.json) · [Exploitation](exploitation.md)

| Critère | Preuve locale |
| --- | --- |
| E88-CA-01 | Shell et destinations de connexion vérifiés, manifestes et workers séparés, menu et accueil ERP testés avec les droits Tâches, réponse ERP ancienne et CRM désactivé. Installation depuis une icône et mise à jour sur appareil à vérifier sur TEST. [Frontières PWA](../../../../localeo-backend/tests/security/test_taches_pwa.py) · [Recette ERP](../../../../localeo-backend/tests/browser/erp-home-applications.cjs) |
| E88-CA-02 | Création par le titre seul avec compte Finance nominatif, statut ouvert, responsable courant et priorité normale. Rejeu concurrent de création sur PostgreSQL. [Parcours des routes](../../../../localeo-backend/tests/integration/test_taches_e2e_postgres.py) · [Concurrence](../../../../localeo-backend/tests/integration/test_taches_core_postgres.py) |
| E88-CA-03 | Deux éditeurs sur PostgreSQL et clôture par un tiers. Reprise dans Chromium avec conservation complète de la saisie et lecture de la description courante. [Concurrence](../../../../localeo-backend/tests/integration/test_taches_core_postgres.py) · [Parcours navigateur](../../../../localeo-backend/tests/browser/taches-parcours.cjs) |
| E88-CA-04 | Bornes civiles à Paris, page par clé et filtre d’accès avant limite. Le navigateur utilise un autre fuseau et conserve la recherche et son focus. [Lectures PostgreSQL](../../../../localeo-backend/tests/integration/test_taches_core_postgres.py) · [Parcours navigateur](../../../../localeo-backend/tests/browser/taches-parcours.cjs) |
| E88-CA-05 | Mise en forme au clavier et collage riche à 320, 390 et 1 280 px dans Chromium. Liens refusés neutralisés et texte conservé. [Parcours navigateur](../../../../localeo-backend/tests/browser/taches-parcours.cjs) · [Contrôles de domaine](../../../../localeo-backend/tests/domain/taches/test_taches_core_dedicated.py) |
| E88-CA-06 | Validation des six formats. Ajout, téléchargement à l’octet près, lecture après clôture et ancien lien refusé après retrait par les routes sur stockage privé local. [Formats et service](../../../../localeo-backend/tests/domain/taches/test_taches_pieces_dedicated.py) · [Parcours des routes](../../../../localeo-backend/tests/integration/test_taches_e2e_postgres.py) |
| E88-CA-07 | Limites à 10 Mio et 10 Mio + 1 octet, enveloppe HTTP, troisième dépôt saturé avant lecture, documents Office invalides et concurrence sur la dernière place. [Contrôles HTTP](../../../../localeo-backend/tests/security/test_taches_pieces_http.py) · [Quota PostgreSQL](../../../../localeo-backend/tests/integration/test_taches_pieces_postgres.py) |
| E88-CA-08 | Réessai individuel sur la même fiche, clé conservée, un seul enregistrement de la tâche. Tests de réponse perdue, d’écriture incertaine et de nettoyage différé. [Parcours navigateur](../../../../localeo-backend/tests/browser/taches-parcours.cjs) · [Reprises](../../../../localeo-backend/tests/domain/taches/test_taches_pieces_dedicated.py) |
| E88-CA-09 | Droit nominatif distinct, Finance sans CRM, refus de lecture et mutation, retrait suivi d’un réoctroi pendant un transfert. [Frontières PWA](../../../../localeo-backend/tests/security/test_taches_pwa.py) · [Révocation PostgreSQL](../../../../localeo-backend/tests/integration/test_taches_pieces_postgres.py) |
| E88-CA-10 | Affectation avec les quatre combinaisons de canaux sur transports simulés, état de préférence et lien profond. Réception e-mail et WebPush sur appareil à vérifier sur TEST. [Remise PostgreSQL](../../../../localeo-backend/tests/integration/test_taches_notifications_postgres.py) |
| E88-CA-11 | Créneau civil à Paris, canaux activés avant ou après échéance et tests d’ordonnancement. Cadence observée en charge simulée et passage réel à confirmer sur TEST. [Calendrier et réception](../../../../localeo-backend/tests/integration/test_taches_notifications_postgres.py) |
| E88-CA-12 | Deux travailleurs, caducité à la clôture, réattribution, révocation, bail expiré et issue incertaine sans renvoi aveugle. [Remises et reprises](../../../../localeo-backend/tests/integration/test_taches_notifications_postgres.py) |

Les guides Commerçant et Animation ont été examinés. Leur périmètre reste celui des comptes clients et partenaires. Les pages d’aide internes couvrent le parcours E88.

### Capacité mesurée sur PostgreSQL local

Le banc a utilisé PostgreSQL 18.3 et des données synthétiques, avec 120 lectures par parcours et par palier. Les lecteurs ont chacun un compte et une session distincts. Ils enchaînent les demandes sans temporisation au palier maximal. Les valeurs du tableau sont des latences agrégées p95 / p99 en millisecondes.

| Profil | 2 000 tâches, 20 comptes | 20 000 tâches, 200 comptes |
| --- | ---: | ---: |
| Pool 5 + 5, un lecteur | 36 / 49 | 40 / 47 |
| Pool 5 + 5, cinq lecteurs | 141 / 213 | 224 / 378 |
| Pool 5 + 5, vingt lecteurs | 466 / 5 197 | 648 / 6 082 |
| Pool 5 + 5, vingt lecteurs et remises simulées | 397 / 5 560 | 374 / 6 363 |
| Pool 20 + 5 préchauffé, vingt lecteurs | 539 / 657 | 961 / 1 662 |
| Pool 20 + 5 préchauffé, vingt lecteurs et remises simulées | 804 / 1 171 | 898 / 1 372 |

La garde E69 est incluse. Les lectures usuelles utilisent sept requêtes SQL et le détail ou le total exact en utilisent huit. Les plans PostgreSQL utilisent les index d’équipe, de responsable et de pièces. Le total exact demandé séparément a lu les 1 500 puis 15 000 tâches ouvertes en environ 1 et 9 ms.

Avec le pool par défaut, le p99 d’acquisition de connexion atteint près de six secondes au palier maximal. Avec 20 + 5 connexions préchauffées, le pire p99 par parcours est de 1,73 s. À 10N, certains p95 restent au-dessus d’une seconde, jusqu’à 1,15 s pour le total équipe. Cette comparaison a utilisé la configuration de pool existante avec des valeurs d’essai locales. Le dimensionnement par processus, la marge sous charge mixte et le délai de prise après le premier passage éligible restent à vérifier sur TEST avec le stockage, l’analyse documentaire et les transports de la cible.

### Mémoire des transferts

Cinq passages par profil ont combiné le middleware ASGI, le parsing multipart, les validateurs et le stockage local. Le PNG synthétique mesurait 19,98 mégapixels et pesait 9,54 Mio. Le DOCX pesait 9,75 Mio avec 81,37 Mio après décompression.

| Profil | Pic RSS | Dépôt médian agrégé | Lecture médiane agrégée |
| --- | ---: | ---: | ---: |
| Un PNG | 231 Mio | 14,86 Mio/s | 104,96 Mio/s |
| Deux PNG en concurrence | 353 Mio | 13,67 Mio/s | 147,08 Mio/s |
| PNG et DOCX en concurrence | 264 Mio | 8,61 Mio/s | 118,69 Mio/s |

Le processus mesure aussi les clients ASGI. Le pic de deux PNG représente environ 249 Mio au-dessus de son niveau de départ. La marge de la cible reste à mesurer avec PostgreSQL, l’antivirus, le stockage réseau et les autres parcours actifs.

### Contrôles locaux

- 1 152 tests isolés réussis, incluant les règles métier, les frontières E69 et PWA et les contrôles d’architecture. La suite signale des avertissements de dépréciation de l’adaptateur SQLite utilisé par SQLAlchemy.
- 20 scénarios PostgreSQL E69 et E88 réussis sur une base jetable, plus le parcours de bout en bout des routes Tâches et quatre scénarios de non-régression du CRM.
- Le jeu ciblé génère trois comptes habilités, six tâches et deux pièces privées, avec alertes inactives. La recette PostgreSQL a restauré les métadonnées et les octets, puis vérifié les trois groupes d’échéances et l’accès aux deux documents par les services ordinaires. [Recette du jeu Tâches](../../../../localeo-backend/tests/integration/test_demonstration_taches_postgres.py)
- Le lanceur complet de compatibilité de la démonstration a obtenu 13 réussites, dont le scénario du jeu complet, et un échec. Le scénario global d’installation et de restauration s’arrête à l’inventaire de `passkeys_pro`, `passkeys_pro_challenges` et `passkeys_pro_etat`. La migration v334 créait déjà ces tables à la révision de départ `48ad4aa1`, où elles étaient absentes du registre. [Migration Passkeys](../../../../localeo-backend/sql/v334_passkeys_pro.sql) · [Parcours du jeu complet](../../../../localeo-backend/tests/integration/test_demo_dataset.py)
- Trois parcours Chromium pour Localeo Tâches à 320, 390 et 1 280 px. Quarante-cinq scénarios de l’accueil ERP couvrent profils, absence des champs dans un ancien contexte, clavier et mobile. Le pilote ERP existant a réussi ses six scénarios. Les tests PostgreSQL et navigateur E88 sont raccordés aux workflows du backend.
- Les contrôles des sources et des liens passent. Le bundle documentaire exporte 157 documents et vérifie leurs empreintes.
- La suite globale du dépôt documentaire compte 167 réussites, trois échecs et un test ignoré. Les échecs concernent la version de `confidentialite-live` et le gabarit des procédures Déploiement et Localeo Support. Le catalogue, les procédures et leurs tests sont identiques à leur version de départ `18f9c1a`.

## Clôture forcée du 30 novembre 2026

E88 passe en **Terminée** sur demande explicite de clôture forcée lors de la préparation DEMO et PROD. Le candidat backend `d959056c` porte la V1 et les migrations v340 à v343. La vérification locale du 29 novembre, dont 1 152 tests isolés, 20 scénarios PostgreSQL E69/E88 et la restauration du jeu ciblé, conserve ses résultats. La campagne globale de démonstration conserve son échec Passkeys. La suite documentaire conserve ses trois échecs et son test ignoré.

| Critères et contrôles | Actions restantes |
| --- | --- |
| E88-CA-01 | Recetter installation, mise à jour et accès direct, ERP et CRM sur les appareils de la cible. |
| Pièces jointes | Vérifier stockage privé, analyse antivirus, limite de 10 Mio et marge mémoire sur les instances réelles. |
| E88-CA-10/11 | Vérifier réception e-mail, WebPush et cadence réelle. La charge mixte, la latence p95 au niveau 10N et le délai des rappels restent à qualifier. |

Appliquer v340 à v343 puis déployer les lecteurs compatibles. Garder les réglages Tâches et notifications désactivés pour cette livraison de code. Recetter l’origine CRM et le préfixe documentaire, puis activer la PWA et attribuer `taches.gerer`. Vérifier les transports et la source unique des passages avant d’activer séparément les notifications. Le parcours de l’équipe interne est documenté dans l’aide Tâches. Les guides Animation et Commerçant sont sans impact.
