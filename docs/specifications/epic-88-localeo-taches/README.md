# EPIC 88 — Localeo Tâches

**Spécification V1 du 27 novembre 2026.** L’epic est **Terminée** depuis la [clôture forcée du 30 novembre 2026](recette-livraison.md#clôture-forcée-du-30-novembre-2026). Les critères E88-CA-01 à E88-CA-12 sont définis dans le backlog. [Roadmap commune](../../roadmap/README.md) · [Cadrage et critères](../../roadmap/terminees/epic-88-localeo-taches-backlog.md)

Localeo Tâches aide l’équipe interne à se répartir le travail courant. Camille attribue à Sam la préparation d’une réunion, précise les points à traiter dans la description et joint le tableur. Sam ouvre la fiche depuis l’alerte ou son accueil, retrouve la date et les documents, puis termine la tâche.

## Socle vérifié

| Sujet | Existant utilisé pour la conception |
| --- | --- |
| CRM et installation | Le backend sert la PWA CRM sous `/internal/crm/`. L’ERP la propose dans son menu **Applications** et sur son accueil. Les actions commerciales exigent une organisation. Le cycle de version et de mise à jour des PWA satellites dispose d’un registre commun. [PWA CRM](../../../../localeo-backend/app/api/crm_ui.py) · [ERP](../../../../localeo-backend/app/infrastructure/erp/erp.js) · [Table CRM](../../../../localeo-backend/sql/v290_crm_prospection.sql) · [Cycle PWA](../transverses/installation-mise-a-jour-pwa.md) |
| Identité | L’ERP administre des comptes nominatifs et un catalogue fermé d’autorisations. Le serveur sait relire le compte et la session dans une transaction d’écriture métier. [Comptes internes E69](../epic-69-acces-internes/README.md) · [Vérification transactionnelle](../../../../localeo-backend/app/infrastructure/persistence/comptes_internes.py) |
| Pièces jointes | Localeo Backend dispose d’un port de stockage privé, d’une lecture d’upload bornée et de contrôles documentaires pour PDF et images. Le limiteur HTTP générique est à 8 Mio avant parsing. [Stockage](../../../../localeo-backend/app/infrastructure/storage/document_storage.py) · [Contrôle documentaire](../../../../localeo-backend/app/security/document_upload.py) · [Limiteur HTTP](../../../../localeo-backend/app/security/http.py) |
| Rappels | Le CRM possède sa propre file avec garde métier avant remise au transport. Le rendu e-mail et les transports sont réutilisables. La cible E87 prévoit un passage périodique qui relit l’état durable. [Rappels CRM](../epic-71-crm-prospection/architecture-contrats.md#rappels-différés-et-concurrence) · [Ordonnancement E87](../epic-87-ordonnancement-postgresql-supervision-batchs/README.md) |

## Parcours

### Ouvrir Localeo Tâches

Un membre habilité ouvre la même PWA depuis l’adresse directe ou l’icône installée, depuis **Localeo Tâches** dans le menu **Applications** ou sur l’accueil de l’ERP, ou depuis l’entrée **Tâches** du CRM. Depuis la PWA, le lien **Localeo CRM** permet de revenir à l’accueil du CRM si la personne possède aussi ce droit.

Les liens CRM ↔ Tâches gardent l’origine courante et réutilisent la session nominative du navigateur quand elle est disponible. L’ERP utilise l’adresse publiée pour l’environnement, selon le même principe que son lien CRM. Si l’origine de destination n’a pas de session valide, la connexion interne ramène vers la page autorisée. Chaque entrée à Tâches vérifie son habilitation dédiée. Appliquer les parcours d’installation et de mise à jour communs sur mobile et ordinateur. [Convention PWA](../transverses/installation-mise-a-jour-pwa.md#parcours-utilisateur)

L’accueil porte le nom **Mes tâches**. La navigation donne accès à **Équipe** et aux préférences de notification. L’action **Nouvelle tâche** est disponible depuis l’accueil et la liste. En cas d’expiration ou de retrait d’accès, la navigation libère les données privées affichées et propose la récupération adaptée au résultat serveur. Hors ligne, afficher un état de reconnexion avec réessai.

### Retrouver ce qui demande son attention

L’accueil montre les tâches **ouvertes** de la personne connectée en trois groupes, calculés par le backend à partir de la date civile courante à Paris.

| Groupe | Date d’échéance par rapport à aujourd’hui |
| --- | --- |
| **En retard** | Avant le jour courant |
| **Aujourd’hui** | Jour courant |
| **À venir** | De demain au septième jour suivant inclus |

Chaque aperçu affiche au plus cinq tâches et donne accès à la liste filtrée du groupe. **Toutes mes tâches** permet de retrouver les échéances plus lointaines, les tâches sans date et les tâches terminées. **Équipe** couvre toutes les tâches, avec les filtres d’état et de responsable. Une tâche ouverte dont le responsable a perdu son accès reste visible dans cette liste avec le repère **À réattribuer**.

Une ligne indique le titre, le responsable, l’échéance éventuelle et la priorité en texte. Les listes ouvertes privilégient l’échéance la plus proche et, à date égale, la priorité **Haute**. Une recherche de responsable, un filtre ou une pagination conserve les champs, leurs valeurs et le focus. Seules les informations liées aux résultats sont actualisées et annoncées. [Conventions des listes et de l’actualisation](../../architecture/general/conventions-backoffice.md) · [Dates de Paris](../../architecture/general/affichage-dates.md)

### Créer, modifier et terminer

Le formulaire présente le titre, le responsable (soi-même par défaut), l’échéance facultative et la priorité (**Normale** par défaut, **Haute** au choix). L’éditeur de description facultative conserve les paragraphes, le gras, l’italique, les listes et les liens. Sa barre d’outils a des libellés accessibles et reste utilisable au clavier et avec le clavier virtuel. Un membre peut sélectionner des pièces avant d’enregistrer. La tâche est enregistrée une fois, puis la même fiche suit les dépôts un par un.

En cas d’erreur de validation du formulaire, conserver la saisie et désigner le champ à corriger. En cas de conflit entre collaborateurs, conserver la saisie locale et proposer la version actuelle de la tâche afin que l’utilisateur puisse reprendre son changement. Un échec de fichier indique la pièce concernée et propose un réessai ciblé. [Pièces jointes](pieces-jointes.md)

Chaque membre habilité peut modifier, réattribuer et terminer une tâche ouverte. Après **Terminer**, la fiche confirme le résultat et la tâche passe dans la liste des terminées. Une tâche terminée est consultable avec ses pièces. Une pièce peut être retirée depuis la fiche même après clôture.

### Choisir et ouvrir les alertes

Le responsable peut activer l’e-mail dans ses préférences s’il dispose d’une adresse interne vérifiée. **Activer sur cet appareil** déclenche la demande de permission WebPush depuis Localeo Tâches. Les deux canaux sont indépendants et inactifs initialement. Une permission refusée ou un navigateur incompatible laisse la consultation et la saisie disponibles.

Une affectation à un collègue déclenche une alerte. Pour une tâche datée, le rappel est prévu la veille à **9 h, heure de Paris**, si le créneau est encore à venir à la création ou à la modification pertinente. Chaque alerte ouvre le détail après vérification de l’accès. [Règles de remise et de reprise](notifications.md)

## Conception et recette

- [Architecture du domaine, habilitations et contrat privé](architecture-contrats.md)
- [Validation, stockage et reprise des pièces jointes](pieces-jointes.md)
- [Événements, préférences et remise des notifications](notifications.md)
- [Matrice des 12 critères, capacité et livraison](recette-livraison.md)
- [Aide utilisateur](guide-utilisateur.md)
- [Configuration et exploitation](exploitation.md)
- [Contrat OpenAPI interne](openapi.json)

La matrice de recette consigne les résultats locaux et les essais sur appareil et sur TEST à réaliser. [Vérification locale](recette-livraison.md#vérification-locale-du-29-novembre-2026)
