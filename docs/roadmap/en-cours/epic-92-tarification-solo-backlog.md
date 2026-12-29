# EPIC 92 — Tarification Solo

## Références et état

- **En cours.** `EPIC-92` est le second lot de M1 du programme Solo. Le cadrage et le barème de simulation ont été validés le 24 décembre 2026. Le backend et la migration v366 sont sur TEST depuis le 29 décembre. T-01 et T-02 sont vérifiés en local. La recette de jonction avec E91 reste à jouer sur TEST. [Roadmap commune](../README.md) · [Bilan d’implémentation](../../specifications/epic-92-tarification-solo/bilan-implementation.md) · [Programme Solo et Club](../../specifications/transverses/localeo-solo.md#roadmap-dimplémentation-proposée)
- Les critères T-01 et T-02 et la formule de l’annexe V1.4 guident le lot. [Base tarifaire du programme](../../specifications/transverses/localeo-solo.md#base-tarifaire-solo) · [Cadrage V1.4](https://docs.google.com/document/d/1ZsGvrWzd5YD9jjDjNCAP0YEFjgZ68Qjy/edit?rtpof=true)
- L’EPIC 91 produit la qualification d’un établissement. Le moteur E92 lit le profil E91 conservé par identifiant. Le branchement a été vérifié localement. [Backlog EPIC 91](epic-91-qualification-commerciale-solo-backlog.md) · [Contrat de lecture E91](../../specifications/epic-92-tarification-solo/architecture.md#contrat-de-lecture-e91-et-sécurité-du-profil) · [Architecture E40](../../specifications/epic-40-domaines-fonctionnels/README.md)

## Problème et résultat attendu

Le gestionnaire commercial doit pouvoir estimer le coût d’une animation Solo pour un établissement confirmé et retrouver les conditions qui expliquent le montant. Dans l’ERP, il sélectionne un profil daté, saisit un nombre d’événements éligibles de simulation et obtient la base TTC, le seuil gratuit, le prix unitaire, le plafond et la version tarifaire. Par exemple, avec le seuil de simulation `MEDIUM` de 10 et 11 événements éligibles, la base Solo vaut 0,50 € TTC. Le commerçant prendra connaissance des conditions et les acceptera dans le parcours M2.

## Périmètre

- **Conditions tarifaires.** Construire une proposition pour un SIRET actif confirmé à partir d’un profil E91 identifié et d’une politique tarifaire versionnée. Conserver la référence du profil, sa version de qualification, la version tarifaire et les valeurs appliquées pour pouvoir relire et rejouer les conditions. La proposition indique quand le seuil de secours est utilisé et pour quel motif d’incomplétude.
- **Montant TTC.** Le domaine Tarification possède le calcul en centimes entiers. Pour un décompte `N` entier positif ou nul, la base vaut `min(3900, max(0, N − seuil) × 50)`. L’offre est sans abonnement ni frais de lancement. La remise Club vaut zéro dans la recette M1. Les SMS optionnels relèvent d’un budget distinct, hors plafond Solo, auquel le contrat de publication pourra faire référence.
- **Simulation ERP.** Le point d’entrée proposé est une action depuis le profil E91 sélectionné. L’application contrôle les droits, lit le profil et appelle le domaine. L’ERP présente les valeurs et les causes de refus, avec actualisation ciblée du résultat et conservation de la saisie et du focus. Une nouvelle version de politique s’applique aux nouvelles propositions. Une activation concurrente fondée sur une version périmée est refusée. [Calculette ERP E91](../../specifications/epic-91-qualification-commerciale-solo/exploitation.md#calculette-erp) · [Règles UX ERP](../../architecture/general/conventions-backoffice.md#ux-des-pages-de-gestion-erp)

Le lot prépare le contrat d’offre pour M2. La publication réelle, le gel des conditions acceptées, le décompte des événements éligibles et les parcours d’inscription, Pro et Live relèvent de M2. La facturation et le paiement relèvent de M3. La cagnotte, les réservations et le calcul de la remise Club relèvent de M4. [Dépendances du programme](../../specifications/transverses/localeo-solo.md#dépendances-entre-lots)

### Seuils de simulation

| État du profil E91 pour le SIRET confirmé | Seuil de simulation |
| --- | ---: |
| `LOW` | 5 |
| `MEDIUM` | 10 |
| `HIGH` | 15 |
| `VERY_HIGH` | 20 |
| `INCOMPLET` | 10, seuil de secours de la simulation |

Un SIRET non résolu bloque l’établissement de l’offre. Une incohérence entre le SIRET et le profil, un profil introuvable ou une lecture indisponible donnent un refus explicite. Le secours s’applique à un profil `INCOMPLET` rattaché à un SIRET confirmé.

## Critères d’acceptation

| Critère | Acteur et préconditions | Action | Résultat observable |
| --- | --- | --- | --- |
| **T-01 — Calcul et simulation** | Gestionnaire habilité, profils et décomptes de référence | Simuler les quatre niveaux et le profil incomplet. Pour un seuil de 10, simuler 0, 10, 11, 68, 87, 88 et 200 événements. Tester un budget SMS de référence, les décomptes négatifs ou fractionnaires et les refus de lecture du profil. | L’ERP rend les mêmes bases que le domaine, soit 0, 0, 50, 2 900, 3 850, 3 900 et 3 900 centimes pour la série au seuil de 10. La simulation affiche le budget SMS à part et donne la même base. L’ERP explique le secours pour le profil incomplet confirmé et indique la cause des refus. |
| **T-02 — Versionnement et rejeu** | Gestionnaire habilité et administrateur autorisé. Un profil et des conditions de référence sont identifiés. | Activer une autre version tarifaire, recalculer la qualification, puis relire et rejouer les conditions initiales avec le même décompte. Simuler avec les nouvelles références. Tester l’accès restreint et l’activation concurrente. | Les conditions initiales rendent les mêmes valeurs, références et montant. La nouvelle proposition indique la politique applicable et le profil utilisé. Chaque action requiert son habilitation. Une tentative d’activation fondée sur une version tarifaire périmée produit un conflit avec la version active. |

- **Recette autonome M1.** Exercer le domaine sur les profils et décomptes de référence, puis vérifier leur restitution et les refus dans l’ERP avec la checklist UX du parcours. Relever les références de qualification et de tarification utilisées.
- **Jonction sur TEST.** Relever les SHA réellement servis. Vérifier la lecture d’un profil E91 complet et d’un profil incomplet sur un SIRET confirmé, le seuil proposé et ses références, ainsi que le refus pour un SIRET non résolu. Documenter les données et le barème employés. Le bilan Q-07 contribue au choix des méthodes et des seuils du pilote. [Conséquences Q-07 pour le pilote](../../specifications/epic-91-qualification-commerciale-solo/bilan-sources-q07.md#conséquence-pour-le-pilote)
- **Intégration M2.** Publier avec des conditions acceptées, les relire après activation d’une politique et recalcul du profil, puis vérifier que le moteur et le bilan appliquent les valeurs figées. Le relevé de facturation reprendra la même base en M3. [Conditions de passage du programme](../../specifications/transverses/localeo-solo.md#conditions-de-passage)

## Impacts à instruire

| Sujet | Impact initial et source à examiner |
| --- | --- |
| Applications et domaine propriétaire | **Concerné.** `localeo-backend` pour le domaine Tarification, l’orchestration et l’ERP. `localeo-projet` porte les règles, critères et contrats canoniques. Pro devient consommateur lors de son parcours Solo M2. Live et Animation interviennent dans les recettes du programme portant sur leurs parcours. |
| API et consommateurs | **Concerné.** Définir la projection minimale E91 par référence stable et préciser les cas de refus. Préparer les conditions pour Publication et Pro, puis le montant pour Facturation et la base plafonnée pour Club. Examiner l’exposition ERP et la génération OpenAPI si le contrat HTTP évolue. |
| Persistance, migrations et données existantes | **À examiner.** Préciser le stockage des politiques, leur activation et la conservation des références historiques. Évaluer les migrations additives et vérifier la compatibilité avec les profils E91 déjà conservés. L’instance publiée portera ses conditions en M2. |
| Générateur de démonstration et fixtures | **Concerné pour les fixtures.** Fournir des profils complets, incomplets et des cas bloqués, des décomptes et deux politiques de référence. **À examiner pour le générateur.** Un jeu de démonstration ERP dépend des scénarios retenus pour une livraison DEMO. |
| Documentation fonctionnelle | **Concerné.** Décrire la simulation ERP, le secours, la lecture historique et le passage des conditions à la publication. |
| Guides utilisateurs | **Sans impact M1.** La simulation et la politique sont internes à l’ERP. Le guide Commerçant décrit les gestes de Pro et le guide Animation ceux des organisateurs. Réexaminer leurs parcours aux jalons consommateurs. [Guide Commerçant](../../produit/formation/commercant/guide-quotidien-commercant.md) · [Guide Animation](../../produit/formation/animation/guide-quotidien-animation.md) |
| Exploitation et déploiement | **Concerné.** Documenter la politique initiale, ses activations et les refus, puis vérifier la jonction E91 sur TEST. Consigner le barème de simulation et les paramètres adoptés pour le pilote. |

## Arbitrages à valider

1. **Barème pilote.** Confirmer les seuils 5, 10, 15 et 20 et le recours au seuil de secours de 10 après examen de Q-07. Ces valeurs suffisent à la recette de simulation M1.
2. **Cohorte et politique initiale.** Désigner les comptes habilités à simuler pour la recette et identifier la candidate approuvée de la cible. L’activation d’une version approuvée depuis l’ERP est validée.
3. **Durée de la proposition avant publication M2.** Déterminer sa durée d’utilisation éventuelle. Si le profil applicable ou le barème change avant la publication, une nouvelle acceptation du titulaire est requise.

## Passage à la spécification

Le porteur produit a validé la V0.1 le 24 décembre 2026, avec la simulation par gestionnaire habilité, l’activation ERP d’une politique préparée et approuvée et une nouvelle acceptation du titulaire si le profil applicable ou le barème change avant publication en M2. La conception M1 fixe les contrats et les preuves à produire. [Spécification fonctionnelle V0.1 acceptée](../../specifications/epic-92-tarification-solo/README.md) · [Conception technique V0.1](../../specifications/epic-92-tarification-solo/architecture.md) · [Plan de migration](../../specifications/epic-92-tarification-solo/migration.md)

L’implémentation et la recette locale M1 sont suivies dans le bilan. [Bilan d’implémentation](../../specifications/epic-92-tarification-solo/bilan-implementation.md)
