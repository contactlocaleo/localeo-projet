# EPIC 88 — Domaine, accès et contrat privé

[Spécification et parcours](README.md) · [Matrice de recette](recette-livraison.md)

## Domaine et invariants

Le domaine **Tâches internes**, dans `app/domaine/taches`, porte la racine `TacheInterne`. Identité et accès fournit les faits d’habilitation et de vérification d’adresse. Le processus de notification consomme les événements de Tâches par un port. Les vues PWA et les routes sont des consommateurs des mêmes commandes et projections. [ADR domaine d’abord](../../architecture/decisions/ADR-2026-08-28-domaine-avant-services-applicatifs.md)

| Règle | Propriétaire et comportement |
| --- | --- |
| Créer et modifier | La tâche a un ID, un créateur, un responsable unique et une priorité `NORMALE` ou `HAUTE`. Le titre, après suppression des espaces périphériques, contient 1 à 200 caractères. La description et l’échéance sont facultatives. La racine contrôle la validité de ces faits à chaque modification. |
| Affecter | À la création ou au changement de responsable, le candidat doit être un compte nominatif actif habilité à gérer les tâches. L’application charge le fait d’autorisation courant qu’utilise le domaine. Une perte de droit ultérieure laisse l’affectation visible avec le repère **À réattribuer**. Les autres membres habilités peuvent reprendre ou terminer la tâche. |
| Terminer | La création donne l’état `OUVERTE`. La transition `OUVERTE → TERMINEE` enregistre l’auteur et l’instant de clôture et rend la tâche inéligible aux futures alertes. En état terminal les champs de la tâche sont en lecture seule. Le retrait d’une pièce reste autorisé pour protéger les documents joints. |
| Rattacher des pièces | Une pièce appartient à une seule tâche. La racine contrôle le nombre de pièces confirmées et de places réservées, au plus cinq. Le téléchargement requiert une pièce disponible et l’habilitation courante. [Cycle d’une pièce](pieces-jointes.md#dépôt-et-retrait) |
| Interpréter les dates | Une échéance est une date civile. Un objet-valeur de calendrier prend la date et l’instant courant en entrée et définit les fenêtres de lecture et l’instant de rappel. Le port de lecture traduit ces bornes en prédicats SQL. [Convention dates](../../architecture/transverse/affichage-dates.md) |
| Émettre une alerte | Le domaine distingue l’événement d’affectation et la révision de rappel déclenchés par le changement courant. La préparation et la remise appliquent la même règle d’éligibilité sur les faits relus. [Événements et garde](notifications.md) |

La création, la modification, la réattribution et la clôture écrivent la tâche, l’audit et les événements associés dans la même transaction. Une écriture de tâche valide incrémente `version` si les faits changent. Les opérations sur les pièces disposent de leurs propres reçus et n’incrémentent pas la version du formulaire. Revalider l’acteur et, pour l’affectation, le responsable candidat dans la transaction. Prendre les verrous de comptes nécessaires dans l’ordre des UUID avant la session de l’acteur, puis la tâche, puis les lignes enfants. Conserver l’ordre compte/session E69. Une lecture récente de l’interface sert uniquement à présenter les possibilités.

```mermaid
flowchart LR
    CRM[Localeo CRM] <--> PWA[Localeo Tâches]
    PWA --> API[API privée E88]
    API --> A[Cas d'usage Tâches]
    ERP[Localeo ERP] --> PWA
    ERP --> I[Identité et accès]
    A --> I
    A --> D[Domaine Tâches internes]
    A --> DB[(Tâches et événements PostgreSQL)]
    A --> S[Stockage documentaire privé]
    W[Passage périodique] --> A
    A --> T[E-mail et WebPush]
```

## Accès, shell et navigation

- Ajouter l’autorisation interne globale `taches.gerer` au catalogue E69. Elle peut être attribuée à un compte nominatif `LECTEUR`, `BACKOFFICE` ou `FINANCE` par le parcours E69 d’administration des comptes. Le support des comptes affiche **Localeo Tâches**, avec l’accès à toutes les tâches et aux actions de gestion décrit au moment de l’enregistrement. La session de l’administrateur historique lui permet d’administrer ces comptes, mais l’identité nominative est nécessaire pour utiliser la PWA.
- Livrer ensemble la déclaration dans le domaine E69, le DTO des autorisations, le formulaire ERP et la contrainte SQL additive. Présenter le champ dans le groupe des applications, près des autres accès dédiés. Tester l’ajout, le retrait et la conservation des autres champs, ainsi que la restitution des refus et du résultat. [Comptes internes](../epic-69-acces-internes/README.md) · [Checklist UX ERP](../../architecture/transverse/conventions-backoffice.md#ux-des-pages-de-gestion-erp)
- Servir la PWA sous `/internal/taches/` sur les hôtes HTTPS de l’environnement pris en charge par le CRM, dont les hôtes historiques maintenus. Le lien relatif conserve l’origine de la session et tous ces hôtes lisent les mêmes tâches. `CRM_PUBLIC_ORIGIN` désigne l’origine canonique utilisée pour les liens e-mail. Le manifeste a son propre `id`, `start_url`, `scope` et son propre worker sous ce préfixe. Déclarer le nom et les ressources dans le registre de cycle de vie PWA. Les ressources publiques se limitent aux métadonnées neutres, icônes, version et worker nécessaires à l’installation et à la mise à jour. Les pages privées, réponses d’API et pièces utilisent `Cache-Control: no-store`. Le worker gère ses seules fenêtres et affiche l’état hors ligne générique. [Origines CRM](../epic-71-crm-prospection/exploitation.md#domaine-dédié)
- Ajouter `applications.taches { disponible, url }` au contexte ERP déjà chargé par les deux interfaces. Le serveur calcule `disponible` avec l’activation de Tâches, le caractère nominatif du compte et le droit `taches.gerer`. L’URL ERP publiée est `CRM_PUBLIC_ORIGIN` suivi de `/internal/taches/` si l’origine est configurée. Le chemin relatif sert de repli sur l’hôte back-office pris en charge. Les clients affichent le lien lorsque `disponible` vaut `true`. Une réponse antérieure qui omet la propriété indique une destination indisponible, tout comme `disponible: false`. L’URL vaut alors `null` dans le nouveau contrat.
- Dans l’ERP, ajouter **Localeo Tâches** au menu **Applications** et aux cartes de l’accueil **Applications et pilotage** près du CRM. Utiliser le bloc d’applications commun, accessible aux profils qui n’ont pas `metier.consulter`. Filtrer le chemin local via `lienPermis(context, '/internal/taches/')` et la disponibilité avant d’utiliser l’URL publiée comme destination. Tâches est accessible depuis l’ERP avec son habilitation propre lorsque le CRM est désactivé. Les cartes et le menu restent utilisables au clavier et sur mobile. [Menu Applications ERP](../../../../localeo-backend/app/infrastructure/erp/app-header.js) · [Conventions ERP](../../architecture/transverse/conventions-backoffice.md#ux-des-pages-de-gestion-erp)
- Dans le CRM, l’entrée **Tâches** est visible avec `applications.taches.disponible`, dans le menu sur ordinateur et dans **Plus** sur mobile. Le lien relatif `/internal/taches/` sort du routeur commercial et garde l’origine de session. Dans Tâches, le contexte privé expose `applications.crm { disponible, url }` selon la politique CRM existante, avec `/internal/crm/` comme lien de retour sur l’origine courante si disponible et `null` sinon. Si l’en-tête partagé affiche ces destinations dans les PWA, il utilise les mêmes chemins relatifs pour l’aller-retour. L’ouverture de chaque destination contrôle encore ses propres droits. Les tâches de prospection sont accessibles dans **Rappels** sous `/internal/crm/`.
- Fermer les destinations de retour aux pages `/internal/taches/`, `/internal/taches/liste`, `/internal/taches/preferences` et `/internal/taches/fiche/{id}` avec UUID valide. L’interface peut rétablir ses filtres après une lecture locale. Les retours d’authentification réutilisent uniquement le chemin autorisé. Déclarer les routes dans le middleware back-office, le canal de retour de connexion serveur et son client. L’anonyme obtient la redirection HTML `303` ou un `401` JSON suivant le type de route. Une session valide dépourvue du droit reçoit `403`. Une révocation qui invalide la session déclenche le parcours de reconnexion. [Middleware backend](../../../../localeo-backend/app/main.py) · [Connexion interne](../../../../localeo-backend/app/api/comptes_internes_api.py)

| Compte sur un environnement où les surfaces sont activées | ERP, menu et accueil | Dans Localeo CRM | Dans Localeo Tâches |
| --- | --- | --- | --- |
| Nominatif habilité aux deux | Entrées **Localeo CRM** et **Localeo Tâches** | Lien **Tâches** | Lien **Localeo CRM** |
| Nominatif habilité à Tâches uniquement | Entrée **Localeo Tâches** | Accès refusé au CRM | Accueil Tâches |
| Nominatif habilité au CRM uniquement | Entrée **Localeo CRM** | Navigation commerciale | Accès refusé à Tâches |
| Administrateur historique | Entrée **Localeo CRM** selon la politique CRM, administration des habilitations Tâches | Navigation commerciale | Accès avec un compte nominatif habilité |

## Représentation de la description

Le contrat utilise une description JSON structurée. Un paragraphe contient une suite de segments. Une liste contient un booléen `ordonnee` et des éléments, chacun formé d’une suite de segments. Les types de bloc sont `paragraphe` et `liste`. Un segment comporte `texte` et peut porter `gras`, `italique` et `lien`. Le format autorise des retours à la ligne dans le texte. Exemple de valeur.

```json
[
  {
    "type": "paragraphe",
    "contenu": [
      { "texte": "Préparer le bilan " },
      { "texte": "avant vendredi", "gras": true }
    ]
  },
  {
    "type": "liste",
    "ordonnee": false,
    "elements": [
      [{ "texte": "Vérifier les chiffres du tableur" }],
      [{ "texte": "Préparer les points à discuter" }]
    ]
  }
]
```

L’éditeur visuel convertit le collage en blocs admis, puis le serveur valide et normalise toute description reçue. La normalisation préserve les espaces entre les segments, les sauts de ligne et la mise en forme autorisée. Les liens sont limités aux URL absolues HTTP et HTTPS sans identifiant intégré, sur 2 048 caractères au plus. Un lien rejeté laisse le texte et les autres marques du segment lisibles. Les attributs supplémentaires et structures inconnues donnent `422`. Limites cumulées de 10 000 caractères de texte, 100 paragraphes et éléments de liste au total, 1 000 segments et 128 Kio pour une commande JSON de tâche. Une description vide a la valeur `null`. L’UI construit des nœuds de texte et des liens contrôlés à partir de la représentation. La base stocke les données structurées. L’audit se limite aux identifiants et résultats.

## API proposée

Le producteur est Localeo Backend. La PWA appelle des routes de même origine sous le préfixe `/internal/taches/api`. L’ERP et le CRM consomment l’extension additive de leur contexte commun pour les points d’entrée Tâches. Le contexte privé Tâches renseigne le lien vers le CRM. Le traitement des rappels utilise les ports du domaine et son entrée de batch séparée. Les mutations utilisateur vérifient le cookie nominatif, l’origine et `X-CSRF-Token`. Elles utilisent l’en-tête `Idempotency-Key` (8 à 128 caractères) lié à l’acteur, à l’opération, à la ressource et à l’empreinte canonique de la demande. Relire l’habilitation avant restitution d’un reçu. Pendant la fenêtre de réessai de 24 heures, réutiliser la réponse pour la même demande et retourner `409 CLE_REUTILISEE` pour une charge différente. Les fichiers ont un reçu durable pendant leur rattachement et leur retrait technique car leur transfert franchit la transaction PostgreSQL.

| Méthode et route relative | Entrée et sortie |
| --- | --- |
| `GET /contexte` | `principal { type, id, nom, authorizationVersion }`, `csrfToken` et `applications.crm { disponible, url }`. La version d’autorité est celle du compte E69 courant. |
| `GET /accueil` | `jour_paris` (`AAAA-MM-JJ`) et objet `groupes` contenant toujours `RETARD`, `JOUR` et `A_VENIR`. Chaque groupe renvoie `items` (au plus cinq résumés) et `has_more`. |
| `GET /taches` | `portee=MOI\|EQUIPE` (défaut `MOI`), `statut=OUVERTE\|TERMINEE` (défaut `OUVERTE`), `fenetre=TOUTES\|RETARD\|JOUR\|A_VENIR` (défaut `TOUTES`), `responsable_id` en équipe, `limit`, `cursor`, `avec_total`. Renvoie `items`, `has_more`, `next_cursor`, `jour_paris` et le `total` quand demandé. Une fenêtre datée s’applique aux tâches ouvertes. |
| `GET /responsables` | Recherche par préfixe de nom normalisé `q` (100 caractères au plus), `limit` et `cursor`. Renvoie `items` de forme `{ id, nom }`, `has_more` et `next_cursor`. Les comptes nominativement habilités sont triés par nom normalisé puis ID. |
| `POST /taches` | `titre` obligatoire, `description`, `responsable_id`, `echeance` et `priorite` facultatifs. Responsable absent = auteur, priorité absente = `NORMALE`. Renvoie `201` et le détail. |
| `GET /taches/{id}` | Renvoie le résumé, la description normalisée, la date de clôture éventuelle et les métadonnées des pièces disponibles. |
| `PATCH /taches/{id}` | `expected_version` et champs à modifier. Champ absent = conserver. `description: null` ou `echeance: null` efface la valeur. Le titre, la priorité et le responsable sont non nuls. Renvoie le détail courant après écriture. |
| `POST /taches/{id}/terminer` | `expected_version`. Renvoie le détail terminé. |
| `POST /taches/{id}/pieces` | Multipart avec une seule partie `fichier`. Renvoie `201` et les métadonnées de la pièce. [Contrat de dépôt](pieces-jointes.md#contrat-http) |
| `GET /taches/{id}/pieces/{piece_id}` | Restitue le binaire d’une pièce active de cette tâche sous forme de téléchargement. |
| `DELETE /taches/{id}/pieces/{piece_id}` | Rend la pièce inaccessible et engage son retrait du stockage. Renvoie `204`. |
| `GET /preferences` et `PATCH /preferences` | Projection de la préférence e-mail et de sa disponibilité, du support WebPush et de l’état des appareils. Le PATCH applique `email_actif` avec `expected_version` à la personne courante. |
| `POST /abonnements-push` et `DELETE /abonnements-push/{id}` | Crée ou actualise l’abonnement WebPush de cette PWA après consentement, puis permet de le désactiver avec `expected_version`. Propriétaire imposé par la session. [Préférences et abonnements](notifications.md#préférences-et-abonnements) |

Le résumé contient `id`, `titre`, `responsable { id, nom, a_reaffecter }`, `priorite`, `echeance`, `statut` et `version`. Les identifiants d’objet sont des UUID, la version est un entier positif. L’échéance est une date civile `AAAA-MM-JJ` ou `null`. Le détail ajoute les champs `description` (blocs ou `null`), `terminee_le` (instant UTC explicite ou `null`) et `pieces` (tableau de métadonnées, vide si aucune pièce). Les données de détail et les pièces binaires sont chargées à la demande.

Les collections paginent par clé (`limit` 25 par défaut, maximum 100). Pour les ouvertes, ordre total par échéance croissante avec nulles à la fin, priorité **Haute** puis ID. Pour les terminées, ordre décroissant par instant de clôture puis ID. Le curseur opaque lie version du contrat, filtres, ordre, jour de Paris pour les fenêtres datées et contexte d’autorité. Un filtre modifié ou un jour changé repart de la première page. La navigation vit avec les modifications. Le total filtré est demandé au début de la navigation et lors d’une actualisation pertinente, avec les mêmes filtres que la page. Le client conserve les curseurs précédents pour ses actions de pagination. [Conventions des API](../../architecture/transverse/conventions-api-openapi.md) · [Pagination et charge](../../architecture/transverse/performance-volumetrie.md#p02--pagination-côté-serveur-et-curseurs-stables)

Les erreurs JSON suivent `ApiErrorResponse` avec le message ou la liste de validation dans `detail`, le code métier stable éventuel à la racine dans `code` et les identifiants de corrélation communs. Appliquer cette enveloppe aux refus E88 du middleware, dont la limite de corps, autant qu’aux réponses des routes. Utiliser `401` pour une session absente ou invalide, `403` pour les droits ou la protection d’origine, `404` pour une tâche inconnue ou une pièce indisponible dans la tâche demandée, `409` pour `VERSION_OBSOLETE`, `TACHE_TERMINEE`, `CLE_REUTILISEE` ou le quota en concurrence et `422` pour entrée ou curseur invalide et responsable inéligible. À `VERSION_OBSOLETE`, l’UI relit le détail et laisse la décision de reprendre l’édition au collaborateur. [Modèle d’erreur backend](../../../../localeo-backend/app/api/error_models.py)

## Persistance et compatibilité

- Prévoir des migrations additives dans Localeo Backend pour les tâches, pièces et tentatives de dépôt, reçus de commandes, événements et remises, préférences et abonnements. Les comptes E69 reçoivent la nouvelle capacité et la révision d’accès Tâches, initiale à 1. L’état et le type sont contraints en base en plus du contrôle métier. La description est stockée sous forme JSON structurée. Les binaires restent dans le stockage documentaire privé.
- Indexer les listes personnelles par état, responsable et clé de tri et les listes d’équipe par état et clé de tri. Les pièces se lisent par tâche et état. Les révisions et reçus comportent leur unicité métier. [Index des événements et remises](notifications.md#préparation-et-remise)
- Les contrats actuels du CRM, d’Animation, de Pro et de Marketplace gardent leurs producteurs et consommateurs historiques. La migration installe le socle E88 vide. Les comptes E69 conservent leurs autorisations jusqu’à attribution explicite de Tâches. Tous les lecteurs E69 doivent reconnaître `taches.gerer` avant la première attribution. Une version antérieure refuserait le droit inconnu au chargement d’un compte.
- Ce document fixe le contrat de conception. Lors de l’implémentation, déclarer le domaine Tâches dans le registre de tags du backend, puis produire l’OpenAPI interne à partir des routes FastAPI. Un générateur hors ligne extrait la vue après réécriture des tags `internal` et `taches` et vérifie ses erreurs. Le JSON documentaire canonique ira dans ce dossier. La PWA backend consomme cette API sur la même origine. Le générateur E71 reste dédié à la prospection. [Générateurs de documentation backend](../../../../localeo-backend/scripts/documentation) · [Production des contrats](../../architecture/transverse/conventions-api-openapi.md)
