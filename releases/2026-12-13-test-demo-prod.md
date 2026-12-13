# Préparation DEMO et PROD du 13 décembre 2026

Le lot reprend les arbres servis sur TEST pour le Backend `2aad91ff`, Marketplace et Live `6fc7ab32` et Animation `2c049c7a`. Le Backend inclut le correctif CRM retenu pour cette livraison. Commerçant a le même arbre dans les trois environnements et intervient dans la recette des QR, prestations et commandes.

## Changements à vérifier

- **Live.** La refonte UX V2 et Dimension Live modifient Découvrir, le carnet, les fiches publiques et les chargements. Tester la reprise du carnet depuis e-mail ou QR, l’installation mobile existante, la mise à jour de la PWA et un Passeport validé depuis Pro. Sur réseau lent, un tirage attend son suivi, un gain confirmé reste accessible et le retrait aboutit à un seul reçu. Dans **Mes coffrets**, vérifier l’ajout par lien ou par gain, les filtres et la dernière prestation. [Spécification Live](../docs/specifications/epic-73-animation-et-ou-coffrets/localeo-live-entree-unique.md)
- **Marketplace.** Chercher une commune par nom ou code postal, ouvrir l’agenda puis Live et retrouver la rubrique et la carte au retour. Vérifier la pagination, les fiches commerce et Coffret et la vente autorisée. En PROD, recetter également le filigrane lorsque la photo du commerce manque ou échoue. [Parcours commune](../docs/specifications/epic-81-parcours-ux-marketplace/bilan-realisation.md)
- **Animation.** Tester la fiche express sur un Coffret, un bon numérique et un lot externe. Vérifier l’action proposée, le détail des e-mails et SMS, le retrait par numéro et le retour avec filtres et focus. En PROD, rejouer aussi la reprise Stripe sur la même commande et l’annonce du tirage après clôture anticipée. [Fiche express](../docs/specifications/epic-73-animation-et-ou-coffrets/gestion-lots-remises.md)
- **SMS.** Avec des destinataires de recette, vérifier un gain, un achat Coffrets et une confirmation Pro, puis un libellé long ou accentué. Le message tient sur un segment avec son lien, ou le refus est consigné. Le paiement et l’e-mail associé suivent leur propre traitement. Les réglages optionnels par parcours et par domaine utilisent les valeurs par défaut relevées. [Configuration SMS](../docs/exploitation/environnements/reference-configuration-environnement.md#activer-les-sms-par-parcours)
- **CRM.** Sur une fiche organisation, ouvrir le texte complet d’une note longue, le replier au clavier et contrôler le focus et la lisibilité à 320 et 390 px. Une note courte garde sa présentation directe. [Correctif CRM](https://github.com/contactlocaleo/localeo-backend/commit/2aad91ff1f347ca9f26797628abdcaef79fdc469)

E73, E46 et E81 sont terminées. E85 reste en cours selon la décision consignée pour les actions de création. Le correctif CRM porte sur un geste d’E71, toujours en cours. La réconciliation réutilise une partie d’E87, qui reste à faire. [Roadmap commune](../docs/roadmap/README.md) · [Livraison DEMO v359](2026-12-06-demo-suite-v359.md)

## Documentation et configuration

- La révision documentaire est `143a9db7cb5d86cc35f9adfa5f6e7203146b3cb4`. Elle conserve les chemins lus par la configuration ERP et les PDF Ops du Backend candidat. Ses 158 sources sont assemblées et leurs empreintes sont vérifiées.
- Le guide Animation embarqué correspond au canonique de la fiche express au commit Projet `49e204f`. Ouvrir le PDF depuis **Aide et support**. Le guide Commerçant embarqué correspond à la source canonique et les trois arbres Commerçant sont identiques.
- Les deux cibles ont le moteur PostgreSQL E87 actif. Leur configuration actuelle ne fournit aucune surcharge de déclenchement. Le TARGET Backend proposé active uniquement `animations.mesures.reconcilier`, à sa cadence par défaut de cinq minutes. Le workflow injecte la révision du bundle. Les TARGET des deux interfaces conservent leurs réglages. [Baromètre et réconciliation](../docs/exploitation/environnements/configurer-epic-73.md#baromètre-communal)

## Migration, contrôles et reprise

`v361_e73_barometre_communal_journalier.sql` ajoute cinq tables dérivées et seize déclencheurs. Les deux registres ont été relus jusqu’à v359 après le retour de PostgreSQL DEMO. TEST servait le code avec un registre v359 lors du relevé. Le rejeu PostgreSQL 18 conserve les 256 lignes d’origine, applique v361 seule et confirme que le passage suivant est vide. La projection reste à vérifier en recette connectée.

Le test navigateur CRM a réussi sur données simulées. La campagne Backend a 38 succès et un échec E87, 48 profils observés pour 49 attendus, également reproduit sur le Backend PROD servi. Le test de projection et le calcul de repli passent dans cette campagne.

Pour un registre confirmé v359, le workflow sauvegarde la base, applique la configuration et v361, puis livre Backend, Marketplace et Live, et Animation. Vérifier le registre, la santé et la readiness Backend, les reçus de version des interfaces et les parcours ci-dessus. Dans Ops, contrôler un passage de la réconciliation puis les sept jours civils clos de Paris. Comparer les compteurs avec les faits, y compris au seuil de publication de 10.

En cas d’échec, arrêter la progression et conserver la réservation. Relire le checkpoint, le registre et la preuve de sauvegarde avant de décider d’une reprise ou d’une restauration. [Procédure d’exécution et de reprise](../docs/exploitation/deploiement/deployer-localeo-github-actions.md)
