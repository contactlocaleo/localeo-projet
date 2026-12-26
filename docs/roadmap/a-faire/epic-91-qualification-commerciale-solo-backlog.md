# EPIC 91 — Qualification commerciale Localeo Solo

## Références et état

- **À faire · Cadrage validé.** `EPIC-91` est le premier lot autonome de M1 du programme Solo validé. [Roadmap commune](../README.md) · [Programme Localeo Solo et Club](../../specifications/transverses/localeo-solo.md#roadmap-dimplémentation-proposée)
- Le § 11 de la V1.4 reprend les critères Q-01 à Q-07. Le complément confirme les appels à la demande et les règles de versionnement des poids. [Cadrage V1.4](https://docs.google.com/document/d/1ZsGvrWzd5YD9jjDjNCAP0YEFjgZ68Qjy/edit?rtpof=true) · [Complément du 22 décembre, § 2 et § 8](https://docs.google.com/document/d/1qx8ARxeV52-ailRqn3e1i8WQf2jRvgXL/edit?rtpof=true)
- L’EPIC 40 fixe le découpage backend. L’EPIC 71 apporte des lectures de fournisseurs et des pratiques de rapprochement à examiner pour le réemploi. Son niveau commercial répond à la priorisation des prospects. [Architecture E40](../../specifications/epic-40-domaines-fonctionnels/README.md) · [Qualification CRM E71](../../specifications/epic-71-crm-prospection/niveau-qualification.md)

## Problème et résultat attendu

Le gestionnaire habilité dans l’ERP doit pouvoir estimer le potentiel commercial d’un établissement pour Solo à partir de faits vérifiables. L’administrateur habilité active les versions de pondération. Le gestionnaire peut retrouver la version et les faits qui expliquent chaque qualification.

Dans l’ERP, le gestionnaire recherche par enseigne et ville ou par SIRET, confirme l’établissement, puis lance la qualification. La calculette indique le score et le niveau, la contribution de chaque indicateur et la version des poids appliquée. Si une donnée indispensable manque, elle montre un profil incomplet et le motif. Par exemple, avec des notes d’activité, de population et de densité de 90, 25 et 50, les poids candidats de 60/20/20 donnent 69/100. Ce calcul est un exemple de simulation.

## Réemploi du Référencement et architecture E40

L’analyse du code backend porte sur la révision `d304be33`. E40 fournit les frontières de couches, E84 un rapprochement local par SIRET et E71 des adaptateurs et cas de rapprochement à réutiliser selon leurs contrats.

| Capacité | Constat dans les sources locales | Usage pour Solo |
| --- | --- | --- |
| Identité et recherche | Le commerçant porte le nom, la commune, l’adresse postale et le statut Localeo. La lecture par SIRET rapproche les références de l’onboarding, des profils de facturation actifs et de la fiche Animation. Le rapprochement local par nom et commune de la préparation des imports sait signaler l’ambiguïté. [Modèle commerçant](../../../../localeo-backend/app/infrastructure/persistence/models.py) · [Lecture SIRET](../../../../localeo-backend/app/infrastructure/persistence/repositories/lecture_siret_commercant.py) · [Rapprochement](../../../../localeo-backend/app/infrastructure/persistence/repositories/preparation_import_commercant_repository.py) | Réutiliser la lecture ou la règle de rapprochement hors du flux d’import. Confirmer le SIRET de l’établissement exact en séparant son état administratif du statut de sa fiche Localeo. Traiter les homonymes, les succursales et les identifiants contradictoires. |
| Données publiques | L’adaptateur CRM interroge Recherche d’entreprises pour un SIRET ou SIREN connu et peut projeter le NAF de l’établissement exact avec sa provenance. Son intégration actuelle reste à compléter pour la recherche externe enseigne/ville, l’adresse et l’état administratif du SIRET. Les données communales et le référentiel régional E71 servent aux agrégats territoriaux. [Adaptateur E71](../../../../localeo-backend/app/infrastructure/prospection/fournisseurs_actualisation.py) · [Référentiels E71](../../specifications/epic-71-crm-prospection/referentiels-qualification.md) | Réutiliser la vérification d’identité et les adaptateurs pertinents. Compléter le géocodage d’adresse et éprouver les indicateurs locaux par appels directs. Un centre de commune fournit une information territoriale, insuffisante pour calculer un rayon autour d’un magasin. |
| Qualification CRM | E71 classe des dossiers de prospection avec des faits de potentiel territorial, maturité et fiabilité. Ses règles de priorité et ses référentiels préparés servent le CRM. [Domaine E71](../../../../localeo-backend/app/domaine/prospection/priorite.py) · [Actualisation E71](../../specifications/epic-71-crm-prospection/actualisation-qualification.md) | Le moteur Solo doit évaluer le potentiel d’un SIRET confirmé à partir de l’activité, de la population de proximité et de la densité commerciale. Les critères de priorité de prospection restent propres à E71. |
| ERP | La recherche ERP accepte un SIRET exact. La Vision 360 commerçant propose une recherche puis une fiche dans Référencement et délègue ses lectures aux cas d’usage backend. [Route ERP](../../../../localeo-backend/app/api/erp_api.py) · [Vue Vision 360](../../../../localeo-backend/app/infrastructure/admin/admin.py) · [Cas d’usage](../../../../localeo-backend/app/application/referencement/use_cases/vision_360_commercant_backoffice.py) | Réutiliser les repères de recherche et d’accès à la fiche. Prévoir une action pour enrichir et calculer, et une gestion des poids réservée aux profils habilités. |

### Responsabilités selon E40

- **Référencement** fournit l’identité canonique du commerçant et les faits rattachés au SIRET. Un résultat public ambigu reste à confirmer.
- **Domaine Qualification commerciale.** Le module proposé `app/domaine/qualification_commerciale` possède les règles de complétude, la validité des poids, le calcul du score et l’attribution du niveau. Le calcul est pur. Avec les mêmes faits normalisés et la même version de politique, il rend le même résultat explicable.
- **Application.** Les cas d’usage proposés dans `app/application/qualification_commerciale` vérifient les droits, coordonnent la résolution dans le Référencement, acquièrent les faits via des ports, appellent le domaine et conservent le profil et ses versions.
- **Infrastructure.** Les adaptateurs transverses portent les appels HTTP, la traduction des réponses des fournisseurs et la persistance des profils et versions. Le réemploi d’un adaptateur E71 se fait au niveau de la lecture et des faits utiles.
- **ERP.** La calculette appelle les cas d’usage pour calculer, consulter l’historique ou activer une version des poids. Le backend porte les invariants et les autorisations. [E40](../../specifications/epic-40-domaines-fonctionnels/README.md) · [ADR domaine d’abord](../../architecture/general/adr/ADR-2026-08-28-domaine-avant-services-applicatifs.md) · [Matrice des preuves d’architecture](../../architecture/general/controle-architecture.md)

## Périmètre

- **Enrichissement à la demande.** Partir des faits disponibles dans Localeo puis interroger les sources nécessaires. Les candidats repris par la V1.4 sont Recherche d’entreprises ou Sirene pour l’identité et le géocodage IGN en complément si nécessaire. Pour la population dans un rayon de 1 km et les commerces à 250 m, tester la faisabilité d’INSEE et de la BPE par API et documenter les indicateurs de remplacement. Pour la densité, dédupliquer par SIRET et exclure l’établissement évalué.
- **Moteur de qualification.** Produire un profil explicable avec état de complétude, score et niveau lorsque les entrées le permettent, et indications de confiance. Utiliser des faits normalisés et une politique de qualification identifiée.
- **Pondérations.** Démarrer les simulations avec les poids candidats de 60 % pour l’activité, 20 % pour la population et 20 % pour la densité. L’administrateur habilité peut changer les poids par configuration, sans modification de code ni redéploiement. Chaque configuration valide est datée et versionnée. Les poids sont compris entre 0 et 100 % et leur somme vaut exactement 100 %.
- **Traçabilité.** Rattacher chaque calcul au SIRET confirmé, à sa date, aux faits utiles et à la version de politique appliquée, dont celle des poids. Garder la provenance, la date ou le millésime de chaque fait, la précision géographique pertinente, les contributions et les motifs d’incomplétude. Un recalcul produit un profil daté. Rejouer un profil historique utilise ses faits et sa version d’origine.
- **Calculette ERP.** Rechercher et confirmer un établissement, calculer ou actualiser son profil, consulter ses faits et leur provenance, comprendre les contributions et retrouver la version appliquée. La recherche et les réessais actualisent les résultats localement, conservent le formulaire, les filtres, la navigation et le focus, et écartent les réponses obsolètes. Afficher l’absence de correspondance, l’ambiguïté et le profil incomplet avec une action adaptée. Prévoir la gestion des poids selon les droits effectifs. [Règles UX ERP et checklist de recette](../../architecture/general/conventions-backoffice.md#ux-des-pages-de-gestion-erp)

**Dépendances d’entrée** — identité et lecture du Référencement, droits ERP existants à préciser et accès direct aux fournisseurs pour la preuve Q-07. Les doubles de fournisseurs permettent une recette ERP et backend reproductible.

**Hors périmètre** — imports de référentiels et ETL ou synchronisation préalables, tarification et seuil de secours tarifaire, Club, inscription Solo, parcours Pro et Live, publication d’animations, facturation et paiement.

## Critères d’acceptation

| Critère | Résultat observable | Preuve d’intégration à produire dans l’EPIC 91 |
| --- | --- | --- |
| **Q-01** | Le gestionnaire recherche par SIRET ou par enseigne et ville, confirme un établissement actif et obtient un profil enrichi par API. La calculette affiche l’établissement et ses sources. Le parcours réutilise la fiche Localeo lorsqu’elle existe et s’exécute sans import préalable ni saisie géographique. | Recetter le parcours depuis l’ERP avec le Référencement et des fournisseurs simulés, sur des données de test sans référentiel préparé. Vérifier le SIRET exact d’une succursale lorsque la réponse contient aussi celui du siège, le lien vers la fiche connue et les appels nécessaires. |
| **Q-02** | Deux calculs à faits normalisés et politique identiques donnent la même complétude, les mêmes contributions, le même score et le même niveau lorsqu’ils sont calculables. L’ERP explique le résultat avec la provenance, les dates, la confiance et la version. | Vérifier le calcul pur sur des faits fixes, puis passer par le cas d’usage deux fois. Relire le profil après persistance et comparer ses valeurs métier, ses faits sources et sa version à la restitution ERP. |
| **Q-03** | Une source secondaire requise indisponible rend le profil incomplet, avec le motif et un score absent. Si le SIRET reste non résolu, la qualification est bloquée et la recherche ne crée aucun établissement. | Simuler un délai dépassé, un quota atteint ou une panne sur une source requise. Vérifier le profil incomplet affiché et conservé, puis vérifier le refus et l’absence de création dans le Référencement lors d’une recherche non résolue. |
| **Q-04** | Un administrateur habilité active des poids valides. Une nouvelle version datée est utilisable sans redéploiement et le calcul sur les mêmes faits restitue les contributions de cette version. | Activer les poids depuis la commande ERP, recalculer sur les mêmes faits et vérifier la version effectivement utilisée et conservée. Vérifier côté serveur le refus d’activation pour un gestionnaire sans ce droit. |
| **Q-05** | Les poids négatifs, supérieurs à 100 % ou dont la somme diffère de 100 % sont refusés avec un motif. Les calculs continuent avec la version active. | Couvrir les bornes dans le domaine et soumettre chaque configuration invalide au cas d’usage via l’ERP. Contrôler le refus, l’état de la version active et un calcul suivant. |
| **Q-06** | Après activation de nouveaux poids, le résultat historique reste explicable et reproductible avec les faits, la date et la politique d’origine. | Enregistrer un profil, activer une nouvelle version et qualifier de nouveau le même SIRET. Relire les deux résultats avec leurs références puis rejouer le calcul historique avec les faits et la version conservés. |
| **Q-07** | Les appels directs sont éprouvés sur 30 à 50 établissements diversifiés. Le bilan documente résolution exacte, précision, couverture, fraîcheur et stabilité des résultats, droits d’usage, quotas, nombre d’appels, coûts et latences. Il permet d’arbitrer les sources et les proxys avant le pilote. | Produire un bilan d’essais réels sur les API candidates, avec cas incomplets et limites observées. Identifier séparément les pannes et quotas simulés dans la recette reproductible. Joindre l’échantillon et les résultats par source, y compris les accès ou mesures indisponibles. |

### Preuves transverses ultérieures

- **Q-03 · Tarification.** Son lot vérifiera la traduction d’un profil incomplet en conditions de secours à partir du contrat de lecture du profil. L’EPIC 91 fournit l’état et le motif d’incomplétude.
- **Q-06 · Tarification et publication Solo.** Lors de l’intégration, publier une animation avec des conditions issues d’un profil versionné, puis activer de nouveaux poids et recalculer. La recette vérifie que les conditions acceptées de l’animation publiée gardent leur version et leurs valeurs. [Dépendances du programme](../../specifications/transverses/localeo-solo.md#dépendances-entre-lots)

### Critère de sortie autonome

La recette autonome couvre le calcul du domaine, le parcours ERP sur les cas d’usage et la persistance du backend, puis le bilan d’appels directs Q-07. Elle s’appuie sur la checklist UX pour les cas de recherche et de réessai. Le résultat attendu est un profil daté et versionné, dont les faits et l’historique sont consultables dans l’ERP, et une gestion vérifiable des poids. Les preuves attendues ci-dessus seront produites lors de la réalisation et de la recette du lot. [Checklist ERP](../../architecture/general/conventions-backoffice.md#erp-ux-12--vérifier-les-parcours-et-entretenir-les-références)

## Impacts à instruire

| Sujet | Impact initial |
| --- | --- |
| Applications et propriétaire | **Concerné.** Backend et ERP internes. Le domaine Qualification commerciale porte le calcul et les poids. Le Référencement fournit l’identité. Vérifier les droits de calcul et d’administration avec les capacités ERP existantes. [Accès internes E69](../../specifications/epic-69-acces-internes/guide-backoffice.md) |
| API et consommateurs | **À examiner.** Projection interne du profil pour l’ERP et contrats avec les fournisseurs. Les faits renvoyés par Qualification prépareront le contrat de lecture du futur consommateur Tarification. |
| Persistance, migrations et données existantes | **À examiner.** Conservation des faits de calcul, de la provenance, des résultats et des versions datées. Qualifier la coexistence avec les fiches héritées, la reprise et la conservation des données. Prévoir les contrôles de migration selon le schéma retenu. |
| Démonstration, générateur et fixtures | **À examiner.** Prévoir des faits reproductibles pour un SIRET actif, un profil incomplet, une recherche ambiguë et deux versions de poids. Revoir le générateur et la restauration si la démonstration dépend de nouvelles données persistées. |
| Documentation fonctionnelle | **Concerné.** Documenter le geste ERP, les règles de qualification et la gestion des versions. **Guides Commerçant et Animation sans impact pour ce lot**, la calculette et son paramétrage sont réservés aux agents ERP. [Guide Commerçant](../../produit/formation/commercant/guide-quotidien-commercant.md) · [Guide Animation](../../produit/formation/animation/guide-quotidien-animation.md) |
| Exploitation et déploiement | **À examiner.** Droits d’accès aux sources, budgets d’appels, délais, gestion des quotas et des indisponibilités, suivi des échecs par source, conservation et diagnostic des versions. La validation expérimentale des indicateurs exige le bilan Q-07. |

## Arbitrages ouverts

| Décision attendue | Options et conséquence |
| --- | --- |
| **Identité évaluable** | Décider si tout SIRET actif confirmé peut être évalué dans la calculette ou si une fiche Localeo est requise. Préciser le traitement des correspondances multiples, des établissements fermés ou non diffusés et des conflits avec les faits locaux. Ce choix borne la résolution et ses refus. |
| **Activités, niveaux et barème** | Valider les métiers éligibles, les correspondances APE avec leur version de nomenclature et le traitement d’une activité inconnue. Utiliser les poids 60/20/20 et les bornes de niveau 30, 50 et 75 comme hypothèses pour la simulation. La politique de pilote dépend de la distribution des résultats. |
| **Mesures de proximité et complétude** | Choisir les sources et rayons qui satisfont le test direct. Examiner un indicateur communal pour la population et la recherche géographique d’établissements comme proxys si nécessaire. Fixer la précision du géocodage, les données indispensables, la fraîcheur, le traitement d’un poids nul et les conditions d’usage d’un proxy. Distinguer une valeur nulle d’un indicateur indisponible. [Options documentées](../../specifications/transverses/localeo-solo.md#faisabilité-des-données-de-qualification) |
| **Requalification et calculette** | Choisir l’entrée dans l’ERP, les rôles qui calculent et qui activent une version, la précision des poids, l’utilité de simuler des poids en brouillon avant activation et les conditions de réemploi des faits déjà collectés. |
| **Seuils de preuve Q-07** | Fixer la composition de l’échantillon, les niveaux acceptables de couverture, précision, stabilité, latence et coût. Ce sont les critères pour retenir les indicateurs du pilote et dimensionner les limites d’appels. |

## Créer une catégorie pour un nouveau code APE

L’éditeur APE initial propose les catégories déjà notées. L’évolution du 24 décembre 2026 permet à l’administrateur ERP de saisir une nouvelle catégorie et sa note, puis de l’activer avec au moins une association APE. Q-04 couvre l’activation et le calcul avec la nouvelle note, Q-05 les refus avant activation et Q-06 la conservation des profils historiques. [Conception et critères de vérification](../../specifications/epic-91-qualification-commerciale-solo/architecture-revue.md#créer-une-catégorie-avec-ses-premiers-codes-ape)

## Passage à la spécification

**Accord de cadrage du 23 décembre 2026.** Le périmètre validé couvre le domaine autonome de qualification, l’enrichissement à la demande, les pondérations versionnées, la traçabilité et la calculette dans l’ERP. Il comprend les critères Q-01 à Q-07 et leur recette autonome. Les arbitrages ouverts sur l’éligibilité, les indicateurs de proximité et les modalités d’activation des poids seront précisés en spécification. [Cycle d’epic](../../organisation/cycle-epic.md#cadrer)

**Accord fonctionnel du 23 décembre 2026.** La spécification fonctionnelle V0.1 et les jeux de recette de Q-01 à Q-07 sont validés. [Accord fonctionnel de l’EPIC 91](../../specifications/epic-91-qualification-commerciale-solo/README.md#accord-fonctionnel)

La conception détaillée V0.1 décrit les responsabilités, les contrats ERP, les migrations et les lots de réalisation. La fiche de passage du lot est dans `.artifacts/codex/epic-91-qualification-commerciale-solo/lot.json`. [Conception technique](../../specifications/epic-91-qualification-commerciale-solo/architecture.md) · [Faisabilité des sources et preuve Q-07](../../specifications/epic-91-qualification-commerciale-solo/faisabilite-sources.md)

Le bilan de réalisation locale relie les preuves du moteur, du Référencement et de l’ERP aux critères Q-01 à Q-07. [Bilan et traçabilité](../../specifications/epic-91-qualification-commerciale-solo/bilan-implementation.md)

**Évolution du 24 décembre 2026.** Les lectures géographiques se poursuivent jusqu’à la couverture annoncée par la source ou à l’échéance globale paramétrable. Q-02 et Q-03 couvrent le calcul sur plusieurs pages et l’indisponibilité à l’échéance. La recette Q-07 reste à compléter sur données réelles avec le délai choisi pour le pilote. [Conception et critères de vérification](../../specifications/epic-91-qualification-commerciale-solo/architecture-revue.md#évolution-du-délai-global-du-24-décembre-2026)

La revue indépendante précise les corrections de conception, les preuves à rattacher au candidat TEST et l’arbitrage sur les mesures du pilote. [Conception revue V0.2](../../specifications/epic-91-qualification-commerciale-solo/architecture-revue.md)
