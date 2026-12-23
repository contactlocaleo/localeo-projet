# EPIC 91 — Qualification commerciale Localeo Solo

**Spécification fonctionnelle V0.1 · Validée le 23 décembre 2026.** Cette spécification décline dans l’ERP les critères Q-01 à Q-07 du premier lot de M1. [Cadrage validé](../../roadmap/a-faire/epic-91-qualification-commerciale-solo-backlog.md#passage-à-la-spécification) · [Cadrage Solo & Club V1.4, § 3, 4 et 11](https://docs.google.com/document/d/1ZsGvrWzd5YD9jjDjNCAP0YEFjgZ68Qjy/edit?rtpof=true) · [Complément du 22 décembre, § 2 et 8](https://docs.google.com/document/d/1qx8ARxeV52-ailRqn3e1i8WQf2jRvgXL/edit?rtpof=true)

## Résultat attendu et règles validées

Le gestionnaire habilité confirme un établissement par son SIRET dans l’ERP et obtient une estimation explicable de son potentiel commercial. Le Référencement fournit l’identité canonique et les faits disponibles. Le domaine Qualification commerciale calcule le profil à partir de faits normalisés. L’ERP restitue ce profil et son historique. La recherche ERP sait déjà rapprocher le SIRET exact et les lectures E71 donnent un point de départ pour l’activité et la provenance. [Réemploi vérifié et responsabilités E40](../../roadmap/a-faire/epic-91-qualification-commerciale-solo-backlog.md#réemploi-du-référencement-et-architecture-e40)

Sont validés l’enrichissement à la demande sans import préalable, le calcul déterministe, les pondérations modifiables sans redéploiement, l’historique versionné et une calculette interne. Un profil complet restitue un score et un niveau. Le manque d’un fait indispensable produit un profil incomplet avec motif, confiance faible et score absent.

**Hors périmètre** — tarification et seuil de secours tarifaire, Club, inscription Solo, parcours Pro et Live, publication des animations, facturation et paiement. L’économie de l’offre relève du programme Solo. Les notes d’activité, poids initiaux, rayons, tranches d’indicateurs et bornes de niveau ci-dessous sont les hypothèses de la calculette V1.4 à éprouver avant le pilote. Un profil renseigne le potentiel, dont le lien avec la fréquentation et la rentabilité reste à mesurer.

## Acteurs et parcours ERP

| Acteur | Action autorisée et résultat |
| --- | --- |
| Gestionnaire habilité | Rechercher l’établissement, vérifier et confirmer l’identité, lancer ou relancer une qualification et consulter les résultats et leur historique sur le périmètre autorisé. |
| Administrateur habilité | Consulter la version de pondération active et les versions précédentes. Modifier et activer les poids. |
| Utilisateur autorisé en consultation | Consulter les profils et leurs explications dans son périmètre. Les actions de qualification et d’activation sont réservées aux capacités correspondantes. |

1. **Rechercher.** Par enseigne et ville ou par SIRET. Les résultats présentent le nom, l’adresse, la commune, le SIRET et l’état administratif connu pour distinguer les homonymes, le siège et les succursales. L’arrivée depuis une fiche du Référencement propose l’établissement de cette fiche.
2. **Confirmer.** Le gestionnaire vérifie l’établissement exact avant la qualification. Un SIRET actif vérifié est requis. Une ambiguïté ou une contradiction sur l’identité conduit à préciser la recherche. Un SIRET actif confirmé par une source autorisée peut être qualifié même sans fiche Localeo. La calculette produit alors son profil de qualification sans créer de fiche commerçant.
3. **Qualifier.** L’action explicite lance le calcul pour l’établissement confirmé et la version de politique active au lancement. L’application réemploie les faits exploitables dans Localeo et complète les données requises par API. Le moteur calcule sur les faits ainsi réunis. Le parcours nominal ne demande pas de saisir de données géographiques, de fréquentation, de panier moyen ou de chiffre d’affaires.
4. **Lire le résultat.** La fiche affiche d’abord l’identité, la date, la complétude, le score et le niveau lorsqu’ils sont disponibles. Chaque indicateur présente sa valeur, sa note de référence, son poids, sa contribution et la provenance du fait. Les causes d’incomplétude sont visibles avec l’action utile. La version appliquée et l’historique sont consultables depuis la fiche.
5. **Actualiser ou revenir.** Une relance porte sur l’établissement affiché. Elle applique la politique active à l’ouverture du nouveau calcul et actualise les faits selon leur validité. Le retour aux résultats conserve la recherche et sa position. Le changement d’établissement invalide l’ancienne sélection et son aperçu.

La calculette combine une recherche et une fiche de qualification. L’entrée ERP est **Qualification commerciale**, avec un accès depuis la fiche du Référencement. La gestion des poids est un formulaire de décision distinct de la consultation des profils. Pendant une recherche, une pagination ou un réessai, seuls les résultats et leurs états associés sont actualisés. Formulaire, valeurs, filtres ouverts, navigation et focus sont conservés. Une réponse obsolète est écartée. Chargement, vide, ambiguïté, erreur et profil incomplet sont annoncés avec un libellé et une action adaptés. [Règles UX ERP](../../architecture/general/conventions-backoffice.md#ux-des-pages-de-gestion-erp)

## Données, complétude et refus

| Fait attendu | Acquisition et conditions d’usage |
| --- | --- |
| SIRET, adresse et état de l’établissement | Faits du Référencement puis Recherche d’entreprises ou Sirene selon le besoin. La preuve d’état actif concerne le SIRET retenu. Le statut interne de la fiche Localeo a une portée différente. |
| Activité | APE de l’établissement exact, avec la nomenclature applicable. La correspondance avec le métier de la calculette doit être connue dans la version de politique. |
| Coordonnées | Coordonnées exploitables déjà disponibles, puis candidat IGN pour compléter. La précision doit convenir au rayon utilisé. Une position au centre de la commune ne confirme pas une mesure autour du magasin. |
| Population de proximité | Candidat INSEE à 1 km. Une mesure communale ou de densité ne peut intervenir qu’avec une méthode de remplacement retenue, documentée et associée à sa propre version de politique. |
| Densité commerciale | Candidat BPE ou autre source directe à 250 m. Compter les établissements du périmètre retenu, dédupliquer par SIRET et exclure l’établissement évalué. Un décompte tronqué est signalé comme inexploitable. |

Une valeur est exploitable si elle concerne le bon établissement ou le bon périmètre, satisfait la référence de mesure et respecte les règles de fraîcheur et de précision de la politique. Une observation confirmée à zéro est une valeur. Une source muette, une réponse hors périmètre, un APE sans correspondance, un fait périmé ou une précision insuffisante laissent l’indicateur manquant ou inexploitable.

Les dimensions à poids strictement positif sont nécessaires au calcul. Une dimension à poids nul est indiquée comme inactive et sa donnée peut rester absente. La confirmation d’un SIRET actif reste obligatoire avec n’importe quelle pondération. En cas de manque sur une dimension requise, présenter les faits disponibles, les motifs et la confiance faible. Le profil incomplet n’a ni score ni niveau, et les autres poids gardent leurs valeurs.

| Situation | Résultat et action possible |
| --- | --- |
| SIRET de format invalide, aucun résultat ou candidats incompatibles | Indiquer la cause et permettre de corriger la saisie ou de préciser la recherche. Aucun profil n’est créé sur une identité non résolue. |
| Établissement fermé ou état actif invérifiable | Afficher l’état et bloquer la qualification. Si une source est temporairement indisponible, proposer un réessai ciblé de la résolution. Un calcul précédent reste historique. |
| Identité confirmée, source secondaire requise absente ou inexploitable | Afficher un profil incomplet daté avec le motif par indicateur. Proposer de relancer l’enrichissement. Un précédent résultat complet reste consultable avec sa propre date. |
| Aucune politique de qualification active | Indiquer que le calcul attend une configuration active et réserver l’action d’activation aux utilisateurs habilités. |
| Droit insuffisant, perte d’autorisation ou session expirée | Afficher un refus explicite. Une réponse tardive ne restitue pas de données après la perte d’accès. |
| Saisie de poids invalide ou version active modifiée entre l’ouverture du formulaire et la validation | Afficher les champs en erreur ou le changement de version. Conserver les valeurs saisies pour l’utilisateur toujours habilité et proposer de les revoir. Une tentative refusée ne modifie pas les poids actifs. |

## Calcul de qualification

### Barèmes de simulation V1.4

Chaque dimension attribue une note sur 100. Les notes métier sont celles de la V1.4. La correspondance précise entre code APE, version de nomenclature et métier de référence est à valider. Une activité inconnue garde cet état, sauf correspondance versionnée validée.

| Activité de référence | Note |
| --- | ---: |
| Boulangerie, supérette | 90 |
| Primeur | 75 |
| Boucherie | 70 |
| Restaurant | 65 |
| Chocolatier | 60 |
| Fleuriste, mode | 50 |
| Coiffure | 35 |
| Esthétique | 30 |
| Optique | 25 |
| Immobilier | 15 |
| Courtage | 10 |

| Population de proximité à 1 km | Note | Commerces distincts à 250 m | Note |
| --- | ---: | --- | ---: |
| De 0 à moins de 500 habitants | 10 | De 0 à 2 | 10 |
| De 500 à moins de 1 500 habitants | 25 | De 3 à 5 | 25 |
| De 1 500 à moins de 5 000 habitants | 50 | De 6 à 15 | 50 |
| De 5 000 à moins de 10 000 habitants | 75 | De 16 à 30 | 75 |
| À partir de 10 000 habitants | 100 | À partir de 31 | 100 |

Pour chaque dimension, la contribution vaut **note × poids / 100**. Le score total est la somme des contributions. Les poids de simulation valent **60 % activité, 20 % population et 20 % densité**. Pour une boulangerie notée 90, une population notée 25 et une densité notée 50, les contributions sont 54, 5 et 10, soit **69/100**.

| Score exact | Niveau candidat |
| --- | --- |
| 0 inclus à 30 exclu | Faible (`LOW`) |
| 30 inclus à 50 exclu | Moyen (`MEDIUM`) |
| 50 inclus à 75 exclu | Élevé (`HIGH`) |
| 75 inclus à 100 inclus | Très élevé (`VERY_HIGH`) |

Le niveau utilise le score exact avant tout arrondi d’affichage. La restitution conserve une précision suffisante pour expliquer un score proche d’une borne. Avec les mêmes faits et la même version de politique, complétude, contributions, score et niveau sont reproductibles. [Barèmes V1.4, § 4](https://docs.google.com/document/d/1ZsGvrWzd5YD9jjDjNCAP0YEFjgZ68Qjy/edit?rtpof=true)

### Configuration et historique

Les trois poids sont modifiables par l’administrateur habilité. Chacun est compris entre 0 % et 100 % inclus et leur somme vaut exactement 100 %. Une valeur invalide est refusée. La V1 utilise une politique active commune et une précision au centième de point de pourcentage. L’ERP compare les valeurs actives et proposées et précise l’effet sur les prochains calculs avant la confirmation. Annuler ferme l’édition et conserve la version active. Une activation réussie identifie la version, sa date et son auteur. Les calculs suivants l’utilisent sans redéploiement. L’ERP affiche la version réellement active après confirmation. Si la réponse est incertaine, relire cet état avant toute nouvelle tentative.

Chaque profil complet ou incomplet sur SIRET confirmé est rattaché à sa date de qualification, à l’établissement et à la version utilisée. Il conserve les faits utiles, leur provenance, leur date ou millésime, la précision pertinente, le barème et la version de nomenclature applicables, ainsi que les contributions et les motifs. Une nouvelle qualification ajoute un résultat à l’historique. La consultation d’un profil ancien restitue ses faits d’origine. Pour vérifier sa reproductibilité, rejouer ces faits avec les poids et règles d’origine indépendamment des données obtenues lors d’une nouvelle qualification.

## Critères d’acceptation

| Critère | Acceptation observable et responsabilité | Preuves prévues |
| --- | --- | --- |
| **Q-01** | L’ERP recherche et confirme un SIRET actif exact. L’application réutilise la fiche locale existante et acquiert à la demande les faits requis. L’ERP restitue le profil sans import préalable ni saisie géographique. | Jeu 1 avec données locales et fournisseurs simulés, puis jeu 6 sur les candidats réels. |
| **Q-02** | Le domaine produit les mêmes contributions, score, niveau et complétude pour une politique et des faits identiques. La restitution ERP permet de vérifier les faits sources, leur qualité, leur date et la version de calcul. | Jeu 2 sur les valeurs, les bornes et le calcul répété. Relire le profil depuis l’ERP après son enregistrement. |
| **Q-03** | Sous identité confirmée, le domaine rend un profil incomplet et motivé quand un fait indispensable est inexploitable. Si l’identité reste non résolue, l’application bloque le calcul et la recherche ne crée aucune fiche commerçant. | Jeux 1 et 3 avec rapprochement ambigu, défaillances simulées, données périmées, valeurs nulles observées et relance. |
| **Q-04** | L’administrateur habilité active des poids valides. Une qualification suivante sur les mêmes faits emploie la nouvelle version datée, sans redéploiement. | Jeux 4 et 5 avec deux versions, droits effectifs et observation depuis l’ERP. |
| **Q-05** | Le domaine refuse un poids négatif, supérieur à 100 % ou un total différent de 100 %. L’ERP explique le refus. Le calcul suivant utilise la version active. | Jeu 4 en calcul et au travers de l’ERP, avec valeurs hors limites, total invalide, bornes acceptées et contrôle de la version active. |
| **Q-06** | Le résultat historique garde sa date, sa version, ses faits et son explication. Une activation ou une relance ultérieure produit un résultat distinct. | Jeux 4 et 5. Consulter et reproduire le résultat initial après l’activation et le nouveau calcul. |
| **Q-07** | La recette documente la faisabilité et les limites des API directes sur 30 à 50 établissements diversifiés. Les observations réelles et les défauts simulés sont identifiables. | Jeu 6 et lien vers les situations simulées du jeu 3. |

Le secours tarifaire associé à un profil incomplet (Q-03) et le gel des conditions lors de la publication d’une animation (Q-06) auront leurs preuves dans les epics consommatrices. L’acceptation de l’EPIC 91 porte sur le profil et sa traçabilité dans l’ERP. [Preuves transverses du cadrage](../../roadmap/a-faire/epic-91-qualification-commerciale-solo-backlog.md#preuves-transverses-ultérieures)

## Jeux de recette

Les jeux 1 à 5 s’exécutent avec des établissements fictifs, des faits datés stables et des fournisseurs simulés. Le jeu 6 porte sur la faisabilité réelle des sources. Les résultats ci-dessous sont les attendus de la recette à venir.

### Jeu 1 — Recherche, confirmation et enrichissement

- Rechercher une enseigne homonyme dans une ville. Afficher des candidats distinguables, confirmer la succursale active puis qualifier. Une réponse contenant aussi le siège conserve l’APE et les faits du SIRET choisi. Une fiche Localeo connue est réutilisée.
- Rechercher le même établissement par SIRET. Vérifier la même identité et l’acquisition des données utiles selon les faits déjà disponibles. Le parcours est praticable sans référentiel importé au préalable.
- Couvrir un SIRET actif vérifié sans fiche Localeo. Le profil de qualification est rattaché au SIRET confirmé. Le registre des fiches commerçants n’est pas modifié.
- Essayer un SIRET de format invalide, un SIRET inconnu, une contradiction entre les faits locaux et la réponse d’identité, un établissement fermé et un état actif invérifiable. Chaque situation a une suite explicite. Aucun de ces essais ne crée une fiche ou un profil pour une identité non confirmée.

### Jeu 2 — Barèmes, bornes et résultat reproductible

Avec les poids 60/20/20 et les faits ci-dessous disponibles, vérifier la restitution du score exact et du niveau.

| Activité | Population | Commerces | Score attendu | Niveau |
| --- | ---: | ---: | ---: | --- |
| Boulangerie | 650 | 7 | 69 | `HIGH` |
| Courtage | 0 | 0 | 10 | `LOW` |
| Immobilier | 800 | 16 | 29 | `LOW` |
| Esthétique | 450 | 7 | 30 | `MEDIUM` |
| Restaurant | 800 | 4 | 49 | `MEDIUM` |
| Fleuriste | 800 | 16 | 50 | `HIGH` |
| Boulangerie | 1 500 | 6 | 74 | `HIGH` |
| Primeur | 5 000 | 16 | 75 | `VERY_HIGH` |

Vérifier la note de chaque activité du barème sur une correspondance connue. Tester les paires 499/500, 1 499/1 500, 4 999/5 000 et 9 999/10 000 habitants, puis 2/3, 5/6, 15/16 et 30/31 commerces. Pour le comptage, fournir un résultat contenant le commerce évalué, un doublon de SIRET et sept autres commerces distincts exploitables. Le résultat compte sept commerces. Rejouer le cas de la boulangerie et vérifier les contributions 54, 5 et 10 et la provenance après relecture dans l’ERP.

### Jeu 3 — Faits manquants et reprise

- Repartir d’un établissement dont le score complet est connu. Simuler une source secondaire indisponible, un quota atteint, un décompte tronqué, une coordonnée trop imprécise ou une donnée requise trop ancienne selon la politique. Pour chaque cas, obtenir un profil incomplet de confiance faible, avec un motif par indicateur touché et un score absent. L’ancien résultat complet reste identifiable à sa date.
- Répéter avec un APE sans correspondance alors que l’activité est nécessaire au calcul. Refaire le calcul après rétablissement du fait requis et vérifier le nouveau profil complet daté.
- Comparer une densité mesurée à zéro et un comptage indisponible avec un poids de densité non nul. Zéro donne la note prévue par le barème. Le comptage indisponible donne un profil incomplet.

### Jeu 4 — Pondérations et historique

| Action sur les poids activité, population et densité | Attendu |
| --- | --- |
| Calculer le cas de la boulangerie avec 60/20/20, puis activer 20/40/40 et recalculer sur les mêmes faits | Le second profil donne **48/100** (`MEDIUM`) avec les contributions 18, 10 et 20. Le premier profil conserve **69/100**, sa date et sa version, et peut être reproduit. |
| Activer 60/20,01/19,99 et rejouer le cas du fleuriste | Total des poids de 100 %. Le score exact est **49,995/100** (`MEDIUM`). |
| Activer 0/100/0 et calculer avec une population de 10 000 habitants, activité et densité indisponibles | Le profil est complet et le niveau est `VERY_HIGH`, score **100/100**. L’identité de l’établissement reste confirmée. |
| Essayer −1/51/50, 101/0/0, 60/20/19, 60/20/21 puis une valeur absente | Chaque modification est refusée avec un motif explicite. Vérifier la version active et la stabilité du calcul suivant. |
| Essayer 60,001/19,999/20 | Signaler la précision invalide sans arrondir les valeurs par défaut. |
| Consulter un profil historique après l’activation d’une nouvelle version et un autre calcul | Le profil historique affiche ses faits, contributions, score, date et version d’origine. La consultation laisse le dernier calcul et la politique active à leur place. |

### Jeu 5 — Droits, activation et continuité ERP

- Utiliser un profil de lecture, un gestionnaire habilité à qualifier et un administrateur habilité à activer les poids. Vérifier la visibilité des actions, le refus serveur d’une action hors droit et le retrait des informations privées à l’expiration de la session.
- Vérifier l’activation après comparaison des valeurs. Tester l’annulation, la saisie invalide, la modification de la version active par un autre administrateur entre l’ouverture et la confirmation, et la relecture de la version après une réponse incertaine. Dans les cas récupérables, vérifier la conservation des valeurs saisies sans écrasement de la version active.
- Tester une recherche suivie d’une autre, avec la première réponse reçue en dernier, puis un changement d’établissement pendant un calcul. Vérifier l’identité de la fiche consultée. Tester l’arrivée directe depuis une fiche du Référencement, le retour aux résultats et le réessai local après erreur. Vérifier formulaire, filtres, pagination si applicable, sélection et focus.
- Examiner le parcours sur bureau, à 320 et 390 px, avec un texte agrandi à 200 % et au clavier jusqu’à confirmation ou annulation. Vérifier les libellés, les annonces d’état, les erreurs au bon endroit et la lecture du profil sans dépendre de la couleur. Vérifier que les lectures restent bornées et que le calcul sollicite seulement les sources utiles. [Checklist ERP-UX-12](../../architecture/general/conventions-backoffice.md#erp-ux-12--vérifier-les-parcours-et-entretenir-les-références)

Les preuves de recherche et de restitution couvrent Q-01 à Q-03 avec ERP-UX-01, 02, 04, 08 et 09. Les preuves de paramétrage et d’historique couvrent Q-04 à Q-06 avec ERP-UX-03 et 05 à 09. Les contrôles d’accessibilité et de lectures bornées couvrent ERP-UX-10 à 12 sur les deux parcours.

### Jeu 6 — Faisabilité des sources avant pilote

Utiliser un échantillon de 30 à 50 établissements variés par métier, zone et densité, incluant des succursales, des fiches connues et des situations de données manquantes. Pour chaque source et variante de mesure, relever la résolution exacte du SIRET, la part de faits exploitables et les causes d’échec, la précision et la fraîcheur, le nombre d’appels, les latences, le coût et les conditions d’usage. Comparer les niveaux obtenus sur les mêmes établissements lorsque des indicateurs de remplacement sont examinés. Le bilan identifie les mesures réellement accessibles par API, les limites et les proxys à soumettre. [Sources candidates du programme](../transverses/localeo-solo.md#faisabilité-des-données-de-qualification)

## Impacts à instruire

| Critères | Documentation et contrats | Données et exploitation |
| --- | --- | --- |
| Q-01 à Q-03 | Nouveau geste de recherche, calcul et reprise dans la documentation ERP. Résultat de qualification et motifs lisibles par l’ERP. | Prévoir les jeux de résolution, les cas incomplets et la provenance exploitable pour le diagnostic. Examiner la coexistence des profils avec les fiches héritées. |
| Q-04 à Q-06 | Documentation ERP sur la portée d’une nouvelle version et la lecture de l’historique. Contrat de lecture futur pour la Tarification à traiter dans son lot. | Prévoir des données de démonstration datées avec deux versions de poids. Examiner la conservation des résultats, les migrations et le générateur selon la persistance retenue. |
| Q-07 | Bilan de disponibilité et des limites par source, lié aux scénarios de recette. | Mesurer quotas, coûts, latence, qualité et conditions d’accès. Les résultats éclairent la politique du pilote et le suivi d’exploitation. |

Les guides Commerçant et Animation ont été relus sur la gestion de l’établissement et du réseau. Le nouveau parcours est réservé aux agents ERP. La documentation utilisateur concernée porte sur la calculette et son paramétrage. [Guide Commerçant](../../produit/formation/commercant/guide-quotidien-commercant.md#9--mettre-à-jour-la-page-publique-de-votre-commerce) · [Guide Animation](../../produit/formation/animation/guide-quotidien-animation.md#4--ajouter-un-commerce-et-lui-ouvrir-laccès-à-pro)

## Accord fonctionnel

L’accord du 23 décembre 2026 porte sur la V0.1, ses critères Q-01 à Q-07 et ses jeux de recette.

- Un SIRET actif vérifié peut être qualifié dans l’ERP sans fiche Localeo. L’entrée **Qualification commerciale** est accessible aussi depuis le Référencement.
- Une politique active commune porte les poids au centième de point de pourcentage. Seuls les indicateurs à poids positif sont indispensables au score.

L’affectation des capacités aux profils ERP, la liste des métiers évaluables, les correspondances APE, les seuils de fraîcheur et de précision et les conditions de réemploi des faits restent à instruire. Le barème V1.4 sert à la simulation. Les paramètres du pilote et le choix des proxys dépendent des preuves Q-07. [Cycle d’epic, spécification fonctionnelle](../../organisation/cycle-epic.md#spécification-fonctionnelle)
