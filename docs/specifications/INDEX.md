# Spécifications

Le dossier de chaque epic réunit les règles fonctionnelles, la conception technique, les contrats et les arbitrages. Son nom commence par l’identifiant complet de l’epic. [Convention de nommage](../organisation/cycle-epic.md#spécifier)

[Spécifications par epic](#spécifications-par-epic) · [Conceptions historiques](conceptions-historiques.md) · [Parcours transverses](transverses/README.md) · [Roadmap commune](../roadmap/README.md)

## Évolutions récentes

- **EPIC 90 — Localeo Live sur l’App Store et Google Play.** [Spécification fonctionnelle V0.2, ouverture des liens et premier essai sur TEST](epic-90-localeo-live-app-store-google-play/README.md). [Validation du 12 décembre 2026](../roadmap/a-faire/epic-90-localeo-live-app-store-google-play-backlog.md#passage-à-la-spécification).

- **E73 — Book UX Localeo Live V2.** [Conception du 8 décembre et critères](epic-73-animation-et-ou-coffrets/localeo-live-entree-unique.md#e73-evo-live-ux-v2).

- **E73 — Retrouver mes coffrets.** **Mon carnet** distingue les coffrets d’animation et ouvre directement la vue **Utilisés**. [Critères MC-01 à MC-05](epic-73-animation-et-ou-coffrets/localeo-live-entree-unique.md#e73-evo-live-mes-coffrets).

- **E73 — Accès à la participation depuis l’e-mail**, [critères AM-01 à AM-04](epic-73-animation-et-ou-coffrets/localeo-live-entree-unique.md#e73-evo-live-ajout-depuis-email) et [recette](epic-73-animation-et-ou-coffrets/verification-livraison.md#e73-evo-live-ajout-depuis-email). Le bouton du mail enregistre la participation et ouvre sa fiche dans Live.

- **E73 — Numéro de retrait des lots externes.** Le numéro personnel est affiché dans Live et vérifié lors de la remise dans Animation. [Critères NR-01 à NR-06](epic-73-animation-et-ou-coffrets/gestion-lots-remises.md#e73-evo-numero-retrait).

- **EPIC 87 — Ordonnancement PostgreSQL et supervision des batchs dans Localeo Ops**, À faire. [Architecture et recette](epic-87-ordonnancement-postgresql-supervision-batchs/README.md) · [Schémas d’architecture](epic-87-ordonnancement-postgresql-supervision-batchs/schemas-architecture.md) · [Migration par batch](epic-87-ordonnancement-postgresql-supervision-batchs/migration-par-batch.md)

- **E73 — Carnet et notifications Live**, [critères LCN-01 à LCN-05](epic-73-animation-et-ou-coffrets/localeo-live-entree-unique.md#e73-evo-live-carnet-notifications) et [recette](epic-73-animation-et-ou-coffrets/verification-livraison.md#carnet-et-notifications-live--26-novembre-2026). Masquage réversible des éléments du carnet et suppression d’une entrée de notifications sur l’installation courante.

- **EPIC 85 — Parcours organisateur dans Localeo Animation**, En cours. Du choix du modèle à la publication, au suivi, à la clôture, au tirage applicable et aux remises. [Spécification, maquettes et recette par modèle](epic-85-parcours-organisateur/README.md)

- **EPIC 83 — Clés d’accès dans Localeo Pro**, [spécification et preuves locales](epic-83-cles-acces-localeo-pro/README.md). Connexion WebAuthn et activation par environnement dans Localeo Ops.

- **EPIC 82 — Scan QR depuis l’appareil photo avec Localeo Pro**, terminée sur TEST le 24 novembre 2026. Coffret, participant Animation et bon numérique, confirmation explicite et scanner historique préservé. [Conception et bilan](epic-82-scan-qr-externe-localeo-pro/README.md)

- **EPIC 76 — Sessions support dans Localeo Pro et Animation**, [spécification](epic-76-impersonification-support-pro-animation/README.md). Accès ERP et Localeo Support, import de commerçants comme recette transverse, historique client et garde-fous de sécurité et de charge.

- **E73 — Communication communale**, [critères CC-01 à CC-06](epic-73-animation-et-ou-coffrets/modules-souscriptions-import-communication.md#e73-evo-communication-communale) et [bilan](epic-73-animation-et-ou-coffrets/verification-livraison.md#communication-communale-22-novembre-2026). Envoi immédiat aux abonnés Live de la commune et quota partagé.

**19 novembre 2026 — CRM :** [UX01–UX05 et suites de l’audit du 18 novembre](epic-71-crm-prospection/workshop-crm-20261118.md), spécification et réalisation locales ; seuils de risques 30/60 jours confirmés. [Bilan](epic-71-crm-prospection/verification-livraison.md#workshop-crm-20261118), EPIC 71 En cours.

- **E73 — workshop Live du 18 novembre 2026**, [spécification et bilan WL](epic-73-animation-et-ou-coffrets/workshop-live-20261118.md) : six orientations (B1/C1/D1/E1 P1, A1/F1 P2), programme compact, carnet vide, récupération QR et contraste ; réalisation locale, qualification humaine restant ouverte. Clôture historique conservée.

- **EPIC 80 — parcours Animation dans Localeo Pro**, [spécification](epic-80-fiabilite-parcours-localeo-pro/README.md) et [bilan des critères](epic-80-fiabilite-parcours-localeo-pro/verification-livraison.md) : corrections vérifiées du scanner, de l'ordre des notifications et des dates du guide kit ; diagnostics et recette restants distingués.

- **Réalisation E73 — 18 novembre 2026 : suites du workshop Animation**, [E73-EVO-WORKSHOP-UX-20261118](../roadmap/terminees/epic-73-animation-et-ou-coffrets-backlog.md#workshop-ux-20261118) : 11 orientations, 18 critères WA, spécification et implémentation locales ; [preuves et limites](epic-73-animation-et-ou-coffrets/verification-livraison.md#workshop-ux-20261118). Atelier prioritaire : PO-13 révisé et automatisation CAF retirée des travaux futurs. Recette humaine et déploiement non réalisés. Clôture historique conservée.

- **Extension E78 — 17 novembre 2026 : préparation guidée**, [E78-EVO-PREPARATION-UX](epic-78-jeu-des-vitrines/parcours-regles.md#évolution-du-17-novembre-2026--préparation-guidée) : section Pro et parcours en quatre étapes, attentes commerçant/organisateur explicites, contrôles Animation regroupés ; PU-01 à PU-08, contrats métier existants conservés. Résultats dans le bilan E78, état En cours conservé.

## Priorités en cours et à cadrer

- **En cours · EPIC 92 — Tarification Solo.** Conditions versionnées, calcul de la base TTC et simulation ERP à partir du profil E91. [Backlog](../roadmap/en-cours/epic-92-tarification-solo-backlog.md) · [Spécification fonctionnelle V0.1 acceptée](epic-92-tarification-solo/README.md) · [Conception technique V0.1](epic-92-tarification-solo/architecture.md) · [Plan de migration](epic-92-tarification-solo/migration.md) · [Bilan d’implémentation](epic-92-tarification-solo/bilan-implementation.md).

- **En cours · EPIC 91 — Qualification commerciale Localeo Solo.** Enrichissement à la demande, qualification d’un établissement, versions des poids et calculette ERP. [Spécification fonctionnelle V0.1 validée](epic-91-qualification-commerciale-solo/README.md) · [Conception détaillée V0.1](epic-91-qualification-commerciale-solo/architecture.md) · [Conception revue V0.2](epic-91-qualification-commerciale-solo/architecture-revue.md) · [Bilan de réalisation locale](epic-91-qualification-commerciale-solo/bilan-implementation.md) · [Backlog](../roadmap/en-cours/epic-91-qualification-commerciale-solo-backlog.md).

- **Terminée · EPIC 88 — Localeo Tâches.** PWA interne, accès direct et depuis l’ERP et le CRM, échéances, pièces jointes et alertes. [Spécification](epic-88-localeo-taches/README.md) · [Clôture forcée et recette restante](epic-88-localeo-taches/recette-livraison.md#clôture-forcée-du-30-novembre-2026).

- **Terminée · EPIC 81 — Clarté des parcours publics Marketplace.** Les orientations du workshop et la refonte du 29 novembre couvrent les critères E81-CA-01 à CA-15. Les réserves de catalogue, Stripe et essais utilisateurs figurent au bilan. [Spécification](epic-81-parcours-ux-marketplace/README.md) · [Clôture forcée](epic-81-parcours-ux-marketplace/bilan-realisation.md#clôture-forcée-du-30-novembre-2026).

- **Extension E73 — 17 novembre 2026 : parcours organisateur**, [E73-EVO-PARCOURS-ORGANISATEUR](epic-73-animation-et-ou-coffrets/parcours-organisateur.md) : six améliorations réalisées localement après audit et contre-expertise ; PO-01 à PO-30 et CU existants, contrats synchronisés et preuves synthétiques consignées. Qualification humaine/physique et mesures restant ouvertes, clôture historique conservée.

- **Extension E73 — 17 novembre 2026 : création homogène des animations**, [E73-EVO-CREATION-UX-COMMUNE](epic-73-animation-et-ou-coffrets/perimetres-parcours-saas.md#règle-du-17-novembre-2026--création-homogène-des-animations) : mêmes conventions UX pour tous les modèles et supports, contenu adapté au modèle ; CU-01 à CU-06 réalisés avec les lots PO, recette exhaustive et humaine restant ouverte. Clôture historique conservée.

- **Extension E73 — 15 novembre 2026 : gestion centralisée des lots et remises**, [E73-EVO-GESTION-LOTS](epic-73-animation-et-ou-coffrets/gestion-lots-remises.md) : entrée Suivre l’activité, lots externes/bons/coffrets gagnés, compteurs et actions directes, rappels e-mail/WebPush ; GL-01 à GL-18 et trois lots. Coffrets gagnés uniquement, rappels manuels individuels/groupés, après fin/archivage avec 48 heures minimum : choix confirmés. Trois lots implémentés, vérifications locales réalisées ; GL-16 partiel (budget de synthèse dépassé avec croissance étrangère). Clôture historique inchangée.

- **Extension E73 — 13 novembre 2026 : cloner une animation**, [E73-EVO-CLONAGE](epic-73-animation-et-ou-coffrets/clonage-animation.md) : accès liste/archives/fiche au mécanisme Nouvelle édition, fidélité des sections et brouillon indépendant dans la même commune ; trois lots implémentés, vérifications locales réalisées, CL-11 partiel (budgets concurrents dépassés) ; clôture historique inchangée.

- **Extension E73 — 12 novembre 2026 : productivité quotidienne de l’organisateur**, [E73-EVO-ANIMATION-PRODUCTIVITE](epic-73-animation-et-ou-coffrets/ux-productivite-organisateur.md) : audit Animation bureau/mobile, sept lots et AP-01 à AP-22 ; recommandations fiables, continuité, listes bornées, accessibilité, préparation, gains/fin et comparaison. Sept lots implémentés, preuves locales et migration TEST v313 ; validation AP-22 partielle, clôture historique inchangée.

- **Extension E73 — clôture programmée.** L’arbitrage E73-WA-DEC-03 du 18 novembre retire la clôture automatique à échéance des travaux futurs. Le report de fin et le rapport aux responsables restent à recadrer séparément. [Décision et règles actuelles](epic-73-animation-et-ou-coffrets/fin-animation-archives.md#évolution-du-12-novembre-2026--clôture-automatique-et-report-de-fin) · [Critères CAF et lots historiques](epic-73-animation-et-ou-coffrets/archives/cloture-programmee-caf.md)

- **Extension E73 — 11 novembre 2026 : profil d'activité communale**, [E73-EVO-DYNAMISME-COMMUNE](epic-73-animation-et-ou-coffrets/perimetres-parcours-saas.md#évolution-du-11-novembre-2026--dynamisme-de-la-commune) : quatre axes et tendances sans score, pour l'organisation dans sa commune active. Critères DY-01 à DY-06 ; clôture historique E73 inchangée.

- **Extension E73 — 10 novembre 2026 : iconographie et respiration**, [E73-EVO-LIVE-ICONOGRAPHIE](epic-73-animation-et-ou-coffrets/localeo-live-entree-unique.md#évolution-du-10-novembre-2026--iconographie-et-respiration-e73-evo-live-iconographie) : dix critères IA, [conception §14](epic-73-animation-et-ou-coffrets/localeo-live-adhesion-conception.md#14-iconographie-et-respiration--e73-evo-live-iconographie), spécification et implémentation locale réalisées ; résultats au [bilan IA](epic-73-animation-et-ou-coffrets/verification-livraison.md#évolution--e73-evo-live-iconographie-10-novembre-2026). Clôture historique et autres réserves conservées.

- **Extension E73 — 10 novembre 2026 : parcours mobiles**, [E73-EVO-LIVE-PARCOURS-MOBILE](epic-73-animation-et-ou-coffrets/localeo-live-entree-unique.md#évolution-du-10-novembre-2026--parcours-mobiles-e73-evo-live-parcours-mobile) : neuf critères PM, [conception §13](epic-73-animation-et-ou-coffrets/localeo-live-adhesion-conception.md#13-parcours-mobiles--e73-evo-live-parcours-mobile) et [preuves/reste à traiter](epic-73-animation-et-ou-coffrets/verification-livraison.md#évolution--e73-evo-live-parcours-mobile-10-novembre-2026). Rapport mobile et référence Pro intégrés ; corrections poussées `b9fb30d`, recettes complémentaires et correctif P1 participation ouverts. Consolidation documentaire, clôture historique inchangée.

- **Extension E73 — 9 novembre 2026 : carnet personnel unifié**, [E73-EVO-LIVE-CARNET](epic-73-animation-et-ou-coffrets/localeo-live-entree-unique.md#évolution-du-9-novembre-2026--carnet-personnel-unifié-e73-evo-live-carnet) : cinq sections de l’audit PDF, 17 critères CN, [conception §10](epic-73-animation-et-ou-coffrets/localeo-live-adhesion-conception.md#10-carnet-personnel-unifié--e73-evo-live-carnet). Spécification puis implémentation demandées ; récupération participations/lots et téléphone obligatoire arbitrés, preuves propres au bilan, clôture historique E73 conservée.

- **Extension E73 — 9 novembre 2026 : fiche animation immersive**, [E73-EVO-LIVE-FICHE](epic-73-animation-et-ou-coffrets/localeo-live-entree-unique.md#évolution-du-9-novembre-2026--fiche-animation-immersive-e73-evo-live-fiche) : 12 axes de l’audit visuel en 12 critères FD ; [conception §9](epic-73-animation-et-ou-coffrets/localeo-live-adhesion-conception.md#9-fiche-animation-immersive--e73-evo-live-fiche), composition, conditions avant inscription, accès ciblés, états et tests. Contrats existants conservés ; réalisation locale Marketplace/Live et preuves au bilan, clôture historique et réserves LP/LA-16 inchangées.

- **Extension E73 — 8 novembre 2026 : performance des lectures Live**, [E73-EVO-LIVE-PERFORMANCE](epic-73-animation-et-ou-coffrets/localeo-live-entree-unique.md#évolution-du-8-novembre-2026--performance-des-lectures-live-e73-evo-live-performance) : tous les constats API-01 à API-08 et LIVE-01 à LIVE-03 de l’audit, 18 critères LP-01 à LP-18 ; [conception §8](epic-73-animation-et-ou-coffrets/localeo-live-adhesion-conception.md#8-performance-des-lectures--e73-evo-live-performance), contrats compatibles, SQL groupé, chargement progressif, budgets et qualification isolée. Spécifié, non implémenté ; clôture historique et réserve LA-16 conservées.

- **Extension E73 — 8 novembre 2026 : hiérarchie et fluidité Live**, [E73-EVO-LIVE-HIERARCHIE](epic-73-animation-et-ou-coffrets/localeo-live-entree-unique.md#évolution-du-8-novembre-2026--hiérarchie-et-fluidité-e73-evo-live-hierarchie) : huit recommandations, 12 critères LH-01 à LH-12 ; [conception §7](epic-73-animation-et-ou-coffrets/localeo-live-adhesion-conception.md#7-hiérarchie-et-fluidité--e73-evo-live-hierarchie), états, bornes et recette. Implémentation locale Marketplace/Live, preuves et limites au bilan ; clôture historique et réserve LA-16 inchangées.

- **Extension E73 — 7 novembre 2026 : adhésion habitant Live**, [E73-EVO-LIVE-ADHESION](epic-73-animation-et-ou-coffrets/localeo-live-entree-unique.md#évolution-du-7-novembre-2026--adhésion-habitant-e73-evo-live-adhesion) : 13 recommandations de l’audit, trois lots et 17 critères ajoutés ; parcours, UI, continuité et retour utile. [Conception détaillée](epic-73-animation-et-ou-coffrets/localeo-live-adhesion-conception.md) avec contrats, permissions, migration, budgets et recette ; trois lots implémentés localement, qualification de charge LA-16 encore partielle ; preuves au bilan. E73 conserve sa clôture historique.

- **À faire : EPIC 79**, [Escape Game assisté par l’IA — cadrage](../roadmap/a-faire/epic-79-escape-game-assiste-ia-backlog.md) du 6 novembre : 7 US, 18 critères cibles ; préparation IA et validation avant publication selon le processus de la chasse E55, parcours terrain commune/commerces guidé par Live, un téléphone seul/en famille confirmés. Quatre arbitrages résolus, quatre ouverts ; spécification détaillée à rédiger.

- **En cours : EPIC 78**, [Le jeu des vitrines — spécification](epic-78-jeu-des-vitrines/README.md) du 15 novembre : 6 US, 16 critères ; QCM à réponse unique, préparation Pro et contrôle organisateur, qualification comme le Juste Prix local, forfait standard. Sept arbitrages résolus ; implémentation locale, contrats et [preuves de réalisation](epic-78-jeu-des-vitrines/bilan-realisation.md), modèle inactif.

- **En cours : EPIC 77**, [Le Juste Prix Local](epic-77-juste-prix-local/README.md), spécification V1 du 13 novembre : 8 US, 20 critères cibles ; produit/prix proposé dans Pro puis approuvé, estimation définitive, tolérance commune, seuil pour le tirage et passages paramétrables dans les deux ordres. Résultat immédiat, prix après clôture, forfait standard ; quatre arbitrages résolus ; implémentation locale, preuves et réserves au bilan.

- **À faire : EPIC 75**, [Mots croisés assistés par l’IA](epic-75-mots-croises-assistes-ia/README.md) : spécification V1 du 4 novembre, 8 US, 18 critères et neuf arbitrages résolus ; module 190 € HT/12 mois/5 publications, IA externe puis import contrôlé, fiches chez les commerçants, grille correcte et tous les passages requis ; architecture et tests prévus, sans implémentation.

- **Terminée · EPIC 74 — Tombola publique sans commerçant.** QR partageable, inscription immédiate, trois modes de lots et suivi de commune. Les réserves de navigateur, capacité et restauration figurent au bilan. [Spécification](epic-74-tombola-publique/README.md) · [Clôture forcée](epic-74-tombola-publique/verification.md#clôture-forcée-du-30-novembre-2026).

- **Terminée : EPIC 73**, [Animation et/ou Coffrets](epic-73-animation-et-ou-coffrets/README.md), spécification détaillée V1 du 17 octobre : 38 US, 63 critères, 147 décisions ; lots libres/QR/PIN, périmètres commerçants, modules/import/communication, parcours SaaS, migrations et reprise. Clôture technique le 1er novembre 2026 selon E73-DEC-CLOTURE-TESTS ; activation suivie séparément dans le bilan. Évolution du 15 novembre [Messages habitants](epic-73-animation-et-ou-coffrets/messages-habitants.md), MH-01 à MH-15 : fils Live–organisateur et boîte globale/contextuelle, réalisés et vérifiés localement ; migration v322 avant les interfaces.

- **En cours : EPIC 71**, [Localeo CRM PWA](epic-71-crm-prospection/README.md), spécification V1.6 du 12 novembre : socle Animation/Coffrets et E71-EVOL-04 de qualification structurée implémentés. [E71-EVOL-05](epic-71-crm-prospection/actualisation-qualification.md) : actualisation à la demande ; [E71-EVOL-06](epic-71-crm-prospection/niveau-qualification.md) : priorité combinant potentiel/maturité/fiabilité, calcul sur recherche et carte colorée/filtrable ; [E71-EVOL-07](epic-71-crm-prospection/parcours-regles.md#e71-evol-07--dates-des-actions-plus-explicites) : dates des actions plus explicites ; [E71-EVOL-08](epic-71-crm-prospection/rendez-vous.md) : agenda intégré, disponibilités d’équipe et rendez-vous commerciaux, implémentés et vérifiés localement le 12 novembre, migrations v311/v312 appliquées sur TEST le 12 novembre. [E71-EVOL-09](epic-71-crm-prospection/import-carte.md#e71-evol-09--deux-axes-de-lecture-12-novembre-2026) : carte par priorité commerciale ou responsable, communes mixtes et légende accessible. Évolutions du 5 novembre détaillées le 6 novembre ; EVOL-07 implémentée et vérifiée localement, EVOL-05/06 implémentées localement avec API/SQL/PWA et traitements supervisés ; six blocs et seuils commune 5/10, EPCI 20/50 confirmés ; sources réelles, conservation et budgets de capacité restant à préparer avant activation. [E71-EVOL-10](epic-71-crm-prospection/ux-productivite.md) : audit UX et productivité, six lots implémentés et vérifiés localement ; réserves TEST et capacité dans le bilan. 83 critères actifs et 1 reporté ; preuves et réserves historiques conservées.

- **Terminée : EPIC 70**, [validation par PIN sur téléphone client](epic-70-validation-pin/README.md), spécification V1 du 5 octobre : droits, contrats, concurrence QR/PIN, notifications et 34 critères reliés aux preuves ; clôture sur tests le 2 novembre 2026 selon E70-DEC-CLOTURE-TESTS, sans déploiement.
- **Terminée : EPIC 72**, [accès salariés Localeo Pro](epic-72-acces-salaries/README.md), spécification V1 du 5 octobre : invitations, option ERP, isolation des droits, sessions et 22 critères ; implémentation et vérification locales après publication E70.

- **Terminée : EPIC 66**, [Localeo Atelier](epic-66-localeo-atelier/README.md), V1.2 du 29 septembre 2026 implémentée localement : PWA, prix AUTO/MANUEL et prompt expérience ; 23 critères avec traçabilité, clôture produit confirmée le 1er octobre 2026 ; réserves techniques de livraison dans le bilan.
- **Terminée : EPIC 65**, [vues ERP audit, paiements et reversements](epic-65-vues-erp/README.md), V1.4 clôturée le 2 octobre 2026 ; dix critères vérifiés, droits E69 intégrés ; bilan des tests et configuration de livraison.
- **Terminée : EPIC 69**, [accès ERP et satellites](epic-69-acces-internes/README.md), V1.4 clôturée le 2 octobre après correction CA-18 : scopes globaux, invitation/récupération, Finance et exceptions Backoffice. Les 27 critères sont conservés ; preuves, migration v253 et configuration de livraison dans le bilan, sans déploiement implicite.
- **En cours : EPIC 55**, [moteur commun et chasse au trésor](epic-55-moteur-animation/README.md) ; [évolution après audit Animation/ERP/Live du 13 novembre 2026](epic-55-moteur-animation/suivi-implementation.md#e55-audit-20261113-implementation) implémentée localement, avec preuves et limites de capacité/pilote au bilan.
- **Terminée · EPIC 68 — Processus d’onboarding commerçant.** V1.2 en sept étapes, du référencement à la finalisation, avec préparation, envois confirmés et signature le jour J. Les supports et les recettes restantes sont suivis au bilan. [Spécification](epic-68-preparation-onboarding/README.md) · [Clôture forcée](epic-68-preparation-onboarding/verification-livraison.md#clôture-forcée-du-30-novembre-2026).
- **À faire :** [EPIC 54 — Calendrier de l'Avent](epic-54-calendrier-avent-local/README.md) et [EPIC 58 — Filtre annuel](epic-58-filtre-annuel-global/README.md).
- Cadrage encore porté par la roadmap : [EPIC 62 — Validation des modifications de prestations](../roadmap/a-faire/epic-62-validation-modifications-prestations-backlog.md), [EPIC 64 — Rétractation](../roadmap/a-faire/epic-64-parcours-retractation-en-ligne-backlog.md) et [EPIC-MARKETPLACE-54 — Identité visuelle](../roadmap/a-faire/epic-marketplace-54-harmonisation-identite-visuelle-marketplace-backlog.md). Aucun dossier de spécification détaillée supplémentaire n'est créé sans contenu.

## Parcours transverses

Les règles partagées entre plusieurs epics sont accessibles par parcours. [Index des parcours transverses](transverses/README.md)

## Spécifications par EPIC

Commencer par le README du sujet. Le catalogue des conceptions historiques couvre aussi les premières epics. L’état courant relève de la roadmap commune. [Conceptions historiques](conceptions-historiques.md) · [Roadmap par état](../roadmap/README.md)

| EPIC | Dossier | État produit | Applications concernées |
| --- | --- | --- | --- |
| 10 | [Authentification commerçant par mot de passe](epic-10-authentification-commercant/README.md) | Terminée | Backend, Commerçant |
| 41 | [Plateforme Animation, actualités et flyers](epic-41-api/README.md) | Terminée | Backend, Animation, Commerçant, Marketplace / Live |
| 42 | [Localeo Live, carnet et inscriptions](epic-42-localeo-live/README.md) | Terminée | Backend, Marketplace / Live |
| 45 | [Vision 360 Animation](epic-45-vision-360-animation/README.md) | Terminée | Backend, Animation |
| 46 | [Paiement des lots](epic-46-paiement-lots-animation/README.md) | Terminée | Backend, Animation |
| 47 | [Abonnement partenaire](epic-47-souscription-abonnement-partenaire-animation/README.md) | Terminée | Backend, Animation |
| 48 | [Ordonnancement des traitements](epic-48-apscheduler-ordonnancement-batchs/README.md) | Terminée | Backend |
| 49 | [Animations publiques](epic-49-animations-marketplace/README.md) | Terminée | Backend, Marketplace |
| 50 | [BUM, facturation et conformité](epic-50-conformite-fiscale-bum/README.md) | Terminée | Backend et trois interfaces |
| 51 | [Vision 360 Achats](epic-51-vision-360-achats/README.md) | Terminée | Backend |
| 52 | [Accueil géolocalisé](epic-52-accueil-marketplace-geolocalise/README.md) | Terminée | Backend, Marketplace |
| 53 | [Tombola et catalogue de modèles](epic-53-tombola-locale/README.md) | Terminée | Backend, Animation, Live |
| 54 | [Calendrier de l’Avent](epic-54-calendrier-avent-local/README.md) | À faire | Backend, Animation, Live |
| 55 | [Moteur commun, DSL et chasse au trésor](epic-55-moteur-animation/README.md) | En cours | Backend et trois interfaces ; évolution audit Animation/ERP/Live implémentée localement, capacité cible et pilote à qualifier |
| 56 | [Participation des commerçants](epic-56-validation-participation-commercants-animation/README.md) | Terminée | Backend, Animation, Commerçant |
| 57 | [Catalogues publics et pagination](epic-57-bornage-pagination-api-marketplace/README.md) | Terminée | Backend, Marketplace |
| 58 | [Filtre annuel global](epic-58-filtre-annuel-global/README.md) | À faire | Backend, Animation |
| 59 | [Tests de performance API](epic-59-tests-performance-api/README.md) | Terminée | Backend |
| 60 | [Vision 360 Commercialisation](epic-60-vision-360-commercialisation/README.md) ; [UX quotidienne ERP](epic-60-vision-360-commercialisation/ux-productivite.md), six lots implémentés localement le 12 novembre ; CA-20, recette TEST et capacité ouverts | Terminée (socle historique) | Backend |
| 63 | [Démonstrations communes](epic-63-demonstrations-communes/README.md) | Terminée | Backend et trois interfaces |
| 65 | [Vues ERP audit, paiements et reversements](epic-65-vues-erp/README.md) | Terminée | Backend ERP |
| 66 | [Localeo Atelier — Coffrets assistés par IA](epic-66-localeo-atelier/README.md) | Terminée | Backend ERP/PWA/DAM, Marketplace et contrats partagés |
| 68 | [Préparation et finalisation de l'onboarding](epic-68-preparation-onboarding/README.md) | Terminée | Backend ERP/OnBoard, communications, documents, Commerçant |
| 69 | [Profils et accès ERP/satellites](epic-69-acces-internes/README.md) | Terminée | Backend ERP, Support, Atelier, OnBoard, documents et sessions |
| 70 | [Validation par PIN sur téléphone client](epic-70-validation-pin/README.md) | Terminée sur tests le 2 novembre 2026 | Backend/ERP, Commerçant, Marketplace/Live ; contrats Animation partagés |
| 71 | [Localeo CRM PWA](epic-71-crm-prospection/README.md) | En cours | Backend / PWA CRM / profils ERP ; carte, import et rappels ; liens OnBoard, Animation et Achats |
| 72 | [Accès salariés Localeo Pro](epic-72-acces-salaries/README.md) | Terminée sur tests le 1er novembre 2026 | Backend/ERP, Commerçant ; attribution des validations partagées |
| 73 | [Animation et/ou Coffrets](epic-73-animation-et-ou-coffrets/README.md) | Terminée | Backend/ERP et satellites, Animation, Commerçant, Marketplace/Live |
| 74 | [Tombola publique sans commerçant](epic-74-tombola-publique/README.md) | Terminée | Backend/ERP, Animation, Marketplace/Live ; Pro pour remise et non-régression |
| 75 | [Mots croisés assistés par l’IA](epic-75-mots-croises-assistes-ia/README.md) | À faire | Backend/ERP, Animation, Marketplace/Live, Pro ; préparation OnBoard et exploitation partagées |
| 77 | [Le Juste Prix Local](epic-77-juste-prix-local/README.md) | En cours | Backend/ERP, Animation, Commerçant, Marketplace/Live ; démonstration et exploitation |
| 78 | [Le jeu des vitrines](epic-78-jeu-des-vitrines/README.md) | En cours | Backend/ERP, Animation, Commerçant, Marketplace/Live ; démonstration et exploitation |
| 81 | [Clarté des parcours publics Marketplace](epic-81-parcours-ux-marketplace/README.md) | Terminée | Marketplace/Live ; backend pour contrats et recette achat, contenu éditorial conditionnel |
| 82 | [Scan QR depuis l’appareil photo avec Localeo Pro](epic-82-scan-qr-externe-localeo-pro/README.md) | Terminée sur TEST le 24 novembre 2026 | Backend, Commerçant, Marketplace et Live pour les supports QR |
| 83 | [Clés d’accès dans Localeo Pro](epic-83-cles-acces-localeo-pro/README.md) | En cours | Backend Identité et accès, Localeo Pro, Localeo Ops |
| 84 | [Adhérents hors commune dans Localeo Animation](epic-84-adherents-hors-commune-animation/README.md) | Terminée | Backend, Animation, Commerçant et Marketplace/Live |
| 85 | [Parcours organisateur dans Localeo Animation](epic-85-parcours-organisateur/README.md) | En cours | Animation et backend ERP |
| 87 | [Ordonnancement PostgreSQL et supervision dans Localeo Ops](epic-87-ordonnancement-postgresql-supervision-batchs/README.md) | À faire | Backend, ERP et Localeo Ops |
| 88 | [Localeo Tâches](epic-88-localeo-taches/README.md) | Terminée | Backend, PWA Tâches, navigation CRM et accès ERP |
| 90 | [Localeo Live sur l’App Store et Google Play](epic-90-localeo-live-app-store-google-play/README.md) | À faire | Marketplace/Live, backend et recette croisée avec Pro et Animation |
| 91 | [Qualification commerciale Localeo Solo](epic-91-qualification-commerciale-solo/README.md) | À faire | Backend et ERP |
| 92 | [Tarification Solo](epic-92-tarification-solo/README.md) | À faire | Backend et ERP |

## Contrats et historique

- [OpenAPI Animation — EPIC 41](epic-41-api/openapi.json), [Live — EPIC 42](epic-42-localeo-live/openapi.json) et [Vision 360 Animation — EPIC 45](epic-45-vision-360-animation/openapi.json).
- [Contrat des corrections Marketplace du 6 septembre](corrections-marketplace-2026-09-06.openapi.json), lié à la [spécification consolidée](transverses/securisation-production/corrections-marketplace-2026-09-06.md). Les chemins des quatre contrats JSON sont conservés pour leurs consommateurs.
- Archives et provenance de la consolidation documentaire du 18 septembre 2026. [Archives des spécifications](archives/README.md) · [Bilan de consolidation](../comptes-rendus/migrations/2026-09-18/reorganisation-specifications-2026-09-18.md) · [Provenance des fichiers](../comptes-rendus/migrations/2026-09-18/reorganisation-specifications-2026-09-18.json)

Pour une évolution, modifier le document canonique et ses arbitrages, mettre à jour les liens et conserver les bilans datés. Les scripts exécutables et générateurs restent dans les applications.
