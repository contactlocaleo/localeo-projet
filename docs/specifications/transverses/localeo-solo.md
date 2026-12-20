# Cadrage du programme Localeo Solo

Localeo Solo permet à un commerçant d’organiser une animation pour un seul établissement et de connaître son coût maximal avant publication. Solo complète les animations collectives. Le premier jalon porte sur la qualification commerciale, puis sur la tarification. Club suit le lancement de Solo. La [roadmap commune](../../roadmap/README.md) porte les statuts des epics et leurs dossiers de spécification portent les critères validés.

## Décisions de cadrage

- **Offre.** Aucun abonnement ni frais de lancement. Le prix retenu est de 0,50 € TTC par retour qualifié au-delà du seuil gratuit, plafonné à 39 € TTC par animation. Les SMS optionnels ont un budget accepté séparément.
- **Inscription et accès.** Viser cinq minutes sur téléphone pour le parcours nominal. Rechercher l’établissement par enseigne et ville ou par SIRET, le faire confirmer, vérifier l’e-mail et l’habilitation, puis réutiliser le compte Pro lorsqu’il existe.
- **Retour avec tirage.** Compter la première ouverture réussie du résultat en boutique, une fois par carnet et par jeu, si le participant est déjà venu un autre jour pour ce jeu. Les indices, le scan seul, le retrait du lot, les doublons, les événements collectifs et la première visite après une participation exclusivement en ligne restent gratuits. Le serveur contrôle le code dynamique et garde le résultat masqué à distance. L’invitation reste neutre quel que soit le résultat.
- **Frontières métier.** Le référencement porte l’identité du commerce. La qualification produit une estimation déterministe et versionnée avec provenance et confiance. La tarification consomme le profil par contrat et fige les conditions acceptées à la publication. Le moteur d’animation établit le retour qualifié. La facturation et le paiement utilisent le montant calculé par le domaine tarifaire.
- **Acquisition V1.** Réutiliser les données disponibles et enrichir à la demande par API, sans import préalable. Les adaptateurs d’infrastructure effectuent les appels et l’application les orchestre. Le moteur de qualification calcule à partir des entrées reçues. Conserver les données utiles avec leur provenance, leur date et leur version.

## Capacités à réutiliser

Comparer le besoin Solo au code et aux parcours vérifiés avant de créer ou d’enrichir une epic. Les lignes ci-dessous indiquent les premiers rapprochements à instruire.

| Capacité | Vérification à mener |
| --- | --- |
| [Architecture E40](../epic-40-domaines-fonctionnels/README.md) et [CRM E71](../epic-71-crm-prospection/README.md) | Placer les règles dans le domaine backend et vérifier ce que le référencement fournit déjà. Le CRM couvre la prospection Animation et Coffrets. La qualification de potentiel d’un établissement pour Solo a sa propre finalité et son propre contrat avec la tarification. |
| [Moteur E55](../epic-55-moteur-animation/README.md) et [modèles E85](../epic-85-parcours-organisateur/modeles.md) | Vérifier les stratégies, la préparation, la publication, la clôture et le bilan du modèle retenu. Tester les conditions de publication avec un seul établissement et la non-régression des formats collectifs. |
| [OnBoard E68](../epic-68-preparation-onboarding/README.md), [périmètres E73](../epic-73-animation-et-ou-coffrets/perimetres-parcours-saas.md), [clés d’accès E83](../epic-83-cles-acces-localeo-pro/README.md) et [onboarding prévu par E89](../../roadmap/a-faire/epic-89-onboarding-commercant-coffrets-backlog.md) | Réutiliser l’identité et le compte Pro. Comparer les étapes Solo au parcours Animation seule et au cadrage Coffrets. Vérifier les droits du commerce et l’activation réelle des clés d’accès sur la cible. |
| [Encaissement Coffrets E39](../../roadmap/terminees/epic-39-stripe-connect-psp-backlog.md), [paiement de lots E46](../epic-46-paiement-lots-animation/README.md), [abonnement Animation E47](../epic-47-souscription-abonnement-partenaire-animation/README.md) et [factures E50](../epic-50-conformite-fiscale-bum/factures-localeo.md) | Vérifier les composants de paiement, de facturation et de reprise réutilisables. Définir le propriétaire du flux Solo et la consolidation en clôture avant de sélectionner un flux existant. |

## Jalons et preuves attendues

| Jalon | Condition de passage |
| --- | --- |
| **M1 — Qualification puis tarification** | Deux moteurs isolés, des calculs reproductibles et une calculette interne recettée sur TEST. Simuler les barèmes sur un échantillon de 30 à 50 commerces diversifiés. Les résultats servent à choisir le barème à expérimenter. |
| **M2 — Solo fonctionnel** | Recetter sur TEST la création d’une animation pour un établissement, l’inscription Pro et le parcours de participation puis de retour dans Live. La tombola est le premier parcours proposé, à confirmer. Tester l’ouverture sur place, les copies de liens, les scans répétés et la non-régression du collectif. |
| **M3 — Ouverture commerciale** | Vérifier la facturation à la clôture, le paiement et la reprise sans double opération. Recetter avec Stripe de test et des notifications simulées. Vérifier les migrations éventuelles sur PostgreSQL jetable. Valider le règlement, l’autorisation de paiement, la procédure de reprise et la désactivation des nouvelles ventes avant le pilote. Replanifier au besoin l’objectif Gironde de février 2027 envisagé en V3.12. |
| **M4 — Club** | Instruire le compte par établissement, l’acquisition des points et leur consommation après Solo. Valider les barèmes, la réservation, les annulations et la reprise avant activation. La qualification reste indépendante de Club. |

## Premier lot à spécifier

Commencer par le moteur de qualification pur. Instruire la réutilisation des données de référencement puis l’accès direct aux sources candidates SIRENE, IGN, INSEE et BPE. Vérifier couverture, droits d’usage, quotas, coût, latence, fraîcheur et comportement en cas d’indisponibilité. Pour une donnée indispensable manquante, prévoir un profil incomplet ou proposer un indicateur de remplacement à valider.

Les pondérations activité, population et densité de 60/20/20, les rayons de 1 km et 250 m, les seuils de 5, 10, 15 et 20 et le seuil de secours de 10 sont des hypothèses d’essai issues du cadrage V1.1. Arbitrer les métiers, les données requises et les barèmes avant leur activation. Pour les formats sans tirage, valider le fait générateur, y compris le scan proposé pour les Portes ouvertes en V3.12.

Relier les critères des lots M1 à des fixtures déterministes. Couvrir plusieurs métiers et densités, les entrées manquantes, les bornes du score et du prix, les doublons et le changement de politique après publication. Simuler les fournisseurs et contrôler l’horloge selon les scénarios. Placer les tests dans le backend et les exécuter avec son [lanceur isolé](../../../../localeo-backend/README.md#tests). Renseigner les preuves et les impacts sur les contrats, les guides Commerçant et Animation, la démonstration et les migrations dans la [fiche du lot](../../organisation/utiliser-workflows-codex.md#tenir-et-vérifier-la-fiche-du-lot).

## Sources de cadrage

Les intrants sont conservés dans le dossier documentaire Produit et production, rubrique `Evolutions_et_documentation_technique`.

- `Localeo_Solo_Equipe_V3_12.pdf`, 17 décembre 2026, notamment pages 4 à 8 et 13 à 24.
- `00_Localeo_Solo_Club_Brief_Codex_V1_1.md` et `01_Localeo_Solo_Club_Cadrage_V1_1.docx`, dossier `Localeo_Solo`, pour les décisions, hypothèses et jalons repris ici.
- `02_Localeo_Solo_Club_Guide_developpement_V1_0.docx` et `03_Localeo_Solo_Club_Prerequis_factory_V1_0.docx`, même dossier, pour le déroulé et les preuves de préparation. Le [guide d’usage Codex](../../organisation/utiliser-workflows-codex.md) porte le mode opératoire de la factory.
