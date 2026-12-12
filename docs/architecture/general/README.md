# Architecture générale

Cette rubrique rassemble les principes de conception et les conventions communs aux applications Localeo.

## Choisir selon le changement

| Sujet touché | Référence à lire |
| --- | --- |
| Affichage, saisie, tri ou échéance de dates/horaires | [Affichage des dates](affichage-dates.md) |
| Logo, nom, actions ou adaptation mobile d’un en-tête | [Identité des en-têtes](identite-entetes-applications.md) |
| Icône de commande, d’état ou de jeu | [Pictogrammes communs](identite-entetes-applications.md#pictogrammes-communs--28-novembre-2026) |
| Liste de gestion, recherche ou changement de page | [Pagination des listes de gestion](conventions-backoffice.md#pagination-des-listes-de-gestion) |
| Schéma PostgreSQL, migration ou changement d’index | [Conception des index](performance-volumetrie.md#p04--index-conçus-à-partir-des-requêtes) |
| Règle, contrat, lecture ou commande | [Matrice de contrôles](controle-architecture.md) pour sélectionner les conventions et preuves |

## Documents

- Routes, domaines et contrats. [Conventions API et OpenAPI](conventions-api-openapi.md)
- Pagination en base, index, mémoire, contention et preuves de capacité. [Performance et volumétrie](performance-volumetrie.md)
- Gabarits et navigation des interfaces de gestion, recherche et actualisation ciblée des résultats, checklist des pages ERP. [Conventions back-office](conventions-backoffice.md) · [Recherche et actualisation ciblée](conventions-backoffice.md#recherche-et-actualisation-ciblée-des-résultats) · [UX des pages ERP](conventions-backoffice.md#ux-des-pages-de-gestion-erp)
- Exposition publique, protégée et interne, audit et idempotence. [Conventions de sécurité](conventions-securite.md)
- Signatures publiques et de gestion, couleurs, typographie et adaptation mobile. [Identité des en-têtes](identite-entetes-applications.md)
- Heure de Paris, dates civiles et preuves associées. [Affichage des dates](affichage-dates.md)
- Rendu, liens, QR et recette des courriels. [Charte e-mail](charte-emails-localeo.md)
- Principes applicables, preuves de revue, contrôles CI et limites. [Matrice de contrôles](controle-architecture.md)
- Propriété des invariants métier et décisions structurantes. [ADR communs](adr/README.md)
