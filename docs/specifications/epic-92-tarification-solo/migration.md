# EPIC 92 — Plan de migration

**V0.1 · 24 décembre 2026.** Plan pour la conception M1. Les numéros de migration seront réservés à l’implémentation à partir du candidat réel. Le relevé du backend `b4a5c2647838e3929daf0dd06ce20567b0553d50` s’arrête à v365. [Conception technique](architecture.md) · [Procédure de migration Localeo](../../exploitation/deploiement/deployer-et-verifier-schema.md)

## Schéma de départ et ajouts

E91 conserve les profils et les politiques de qualification dans ses propres relations. La migration v363 étend le catalogue nominatif dans `utilisateurs_internes`. Sa contrainte `ck_utilisateur_autorisations_dediees_v292` est attendue par la readiness E91, avec les deux capacités de qualification. [Schéma E91](../../../../localeo-backend/sql/v362_e91_qualification_commerciale.sql) · [Catalogue v363](../../../../localeo-backend/sql/v363_e91_autorisations_dediees.sql) · [Readiness](../../../../localeo-backend/app/application/exploitation/services/schema_readiness.py)

| Ajout | Clés et garanties attendues |
| --- | --- |
| `tarification_solo_politiques` | Référence unique, empreinte du contenu approuvé et valeurs de calcul en entiers. Références et valeurs conservées après enregistrement. |
| `tarification_solo_politique_active` | Une ligne singleton créée par migration avec référence vide et révision 0. Le verrou de ligne sérialise la décision d’activation. Les états suivants portent une référence de politique et une révision attribuée dans la transaction. |
| `tarification_solo_activations` | Registre des décisions et reçus privés. Unicité de la révision aboutie et de la clé d’intention pour l’acteur. Référencer les anciennes et nouvelles politiques et consigner le motif des refus terminaux. L’activation enregistrée et le pointeur changent dans la même transaction. |
| `tarification_solo_conditions` | Instantané référencé par UUID, unicité `(profil_e91_id, revision_activation)`, lien à la version tarifaire et à la décision d’activation. Conserver les références E91 comme provenance. Index `(siret, profil_e91_id, constitue_le DESC, id DESC)` pour l’historique. |
| Catalogue E69 | Ajouter `tarification_solo.simuler` au catalogue nominatif BACKOFFICE et à son CHECK, avec la borne recalculée depuis la liste intégrale. Conserver le nom de contrainte et ses codes E91. La capacité d’activation relève du contrôle administrateur historique. |

Les références E91 de conditions sont des références de provenance. Elles ne déclenchent ni requalification ni suppression en cascade. La première simulation lit le profil E91 existant par son identifiant et crée ses conditions sous la politique active. Aucun recalcul de masse des profils ni backfill de conditions n’accompagne la migration. Les contraintes de prix et d’unicité sont vérifiées dans PostgreSQL et les invariants de calcul restent dans le domaine.

## Couples code–schéma à vérifier

| Code et données | Résultat requis |
| --- | --- |
| Backend de référence, schéma courant | Contrôle témoin de lecture des profils, d’historique E91 et de droits E69. |
| Backend de référence, schéma étendu, droits E92 non attribués | Les parcours E91 et les comptes existants fonctionnent. L’ajout de relations et l’extension additive du CHECK sont compatibles. |
| Backend E92, schéma courant, E92 désactivée | E91 fonctionne et les surfaces E92 sont fermées. Le catalogue des comptes n’attribue pas la nouvelle capacité sur un schéma incompatible. |
| Backend E92, schéma absent ou partiel, E92 active | La readiness E92 signale un schéma incompatible. Les routes E92 refusent la lecture ou la commande avant tout effet. Le témoin E91 compatible reste valide. |
| Backend E92, schéma étendu, sans version active | Un administrateur habilité peut examiner la candidate de simulation approuvée. La simulation indique la politique non configurée tant que l’activation initiale est en attente. |
| Backend E92, schéma étendu et activé | Utiliser un profil E91 créé avant la migration, simuler, changer de version et relire puis rejouer les conditions initiales. Vérifier les contrôles d’accès et le reçu après réponse interrompue. |
| Retour au backend de référence après ouverture | Retirer d’abord les attributions E92 au moyen du service normal des comptes avec le backend qui les connaît. Viser une revalidation des sessions et vérifier que les droits E91 des comptes concernés restent utilisables. |

Le catalogue Python de la version de référence refuse un code d’autorisation dédié qu’il ne connaît pas. La compatibilité du SQL additif seule ne suffit donc pas pour un repli binaire après attribution. Désactiver E92 sur le code compatible est le premier moyen de repli. La révocation ciblée du droit E92 avant retour binaire garde les autres attributions. Vérifier ce cas sur un compte porteur des deux droits E91 et E92. [Validation du catalogue des accès](../../../../localeo-backend/app/domaine/identite_acces/acces_interne.py) · [Service de comptes](../../../../localeo-backend/app/application/identite_acces/services/comptes_internes.py)

## Ordre et reprise

1. Sur PostgreSQL jetable, partir du schéma de référence et enregistrer un profil E91, une politique E91 et des comptes témoins. Appliquer la migration additive avec le runner standard et vérifier le registre, le checksum, le singleton initial et le CHECK étendu. Exécuter les couples code–schéma du tableau.
2. Avant livraison, contrôler la cible et l’empreinte du candidat SQL. Appliquer la migration selon la procédure de l’environnement puis livrer le backend compatible et son bundle documentaire. Sur TEST, suivre le parcours direct Render, depuis les révisions autorisées. Le drapeau proposé `LOCALEO_TARIFICATION_SOLO_ENABLED` démarre à `false`.
3. Présenter la candidate de simulation approuvée par la référence de fichier `LOCALEO_TARIFICATION_SOLO_POLITIQUE_CANDIDATE_FICHIER`. Vérifier le fichier et son approbation dans le bundle de la révision Projet. Ouvrir E92 après vérification du schéma et des capacités. Un administrateur habilité confirme l’activation, puis les gestionnaires nommés reçoivent le droit de simuler et de relire dans leur contexte E91.
4. En cas de migration incomplète ou de checksum incohérent, conserver E92 désactivée et suivre le diagnostic du runner. Un correctif de schéma est versionné en avant. En cas d’activation d’une politique à corriger, l’administrateur peut confirmer une version approuvée de reprise sous une nouvelle révision. Les conditions conservées restent consultables après reprise.

[Livraison et migration du schéma](../../exploitation/deploiement/deployer-et-verifier-schema.md) · [Déploiement direct sur TEST](../../exploitation/deploiement/deployer-localeo-github-actions.md#déploiement-direct-sur-test) · [Révision documentaire du bundle](../../exploitation/deploiement/reference-documentation-centralisee.md)

## Preuves à produire

- Rapports PostgreSQL sur application, relecture après migration, schéma partiel, retour compatible, révocation ciblée et reprise après restauration. Vérifier que les versions, les preuves d’activation et les instantanés historiques restent lisibles avec les mêmes montants.
- Transactions concurrentes avec deux décisions, rejeu de la même intention après réponse perdue, changement de révision et création concurrente des mêmes conditions. Tester l’échec de transaction entre changement de pointeur et audit. Mesurer attente de verrou et coût par requête.
- Pour la livraison, joindre au lot le SHA complet candidat, le registre vérifié et la preuve de migration. La recette TEST relève les SHA servis, rejoue T-01 et T-02 et établit la jonction E91 sur les données autorisées.

Le backend réserve `v366_e92_tarification_solo.sql` à cette extension. Le bilan consigne la migration locale, le rejeu du runner et la restauration des conditions et des reçus. La recette TEST relève le registre et les versions servies sur sa cible. [Migration v366](../../../../localeo-backend/sql/v366_e92_tarification_solo.sql) · [Bilan d’implémentation](bilan-implementation.md)
