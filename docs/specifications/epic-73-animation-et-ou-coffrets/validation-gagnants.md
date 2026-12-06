# Valider et informer les gagnants après le tirage

Évolution E73-EVO-VALIDATION-GAGNANTS du 6 décembre 2026. Elle couvre les lots externes, les bons numériques et les Coffrets gagnés. Elle révise E73-DEC-43 sur le déclenchement de l’annonce et GS-02, GS-03 et GS-05 sur le choix des canaux et le point de départ du délai sans réponse. Les rappels de retrait suivent leur propre [parcours de gestion](gestion-lots-remises.md#rappels--règles-retenues).

## Parcours et règles

**Lancer le tirage** scelle le classement et réserve chaque unité au résultat provisoire. **Informer le gagnant** propose les canaux encore utilisables pour cette inscription. L’organisateur choisit pour cette personne un ou plusieurs canaux, puis confirme. Cette confirmation enregistre l’attribution et la mise en file des messages. Elle ouvre la disponibilité du lot dans Live et démarre la validité du bon ou du Coffret. Un résultat sans canal disponible reste à valider.

**Annuler ce résultat** exige un motif et agit sur le résultat provisoire. **Tirer un remplaçant** conserve la position et l’unité, prend le premier suppléant disponible dans l’ordre aléatoire du tirage ou sélectionne un candidat restant dans la population gelée. Le participant écarté et les participants déjà retenus sortent de la sélection. Le remplaçant passe à valider. À épuisement, le dossier passe sans gagnant et la justification rejoint les contrôles de fin.

Les résultats provisoires restent dans la gestion. Les participants qualifiés voient un état d’attente tant qu’un résultat peut changer, et chaque lot validé devient accessible à son bénéficiaire. Un Web Push seul ouvre **Mes lots**. L’accès au bon ou au Coffret s’établit depuis la preuve personnelle de l’installation et la participation liée.

L’historique distingue e-mail, SMS et Web Push, avec l’heure de la demande et les faits remontés par le transport. Un service Push peut accepter l’envoi à certains appareils et le refuser à d’autres. L’acceptation, la livraison confirmée par le fournisseur, l’ouverture signalée et la remise sont des faits distincts. Un e-mail ou un Push dont l’issue est connue peut être renvoyé explicitement pour le droit courant encore utilisable. Le SMS s’appuie sur ses reprises techniques. Pour un gain du nouveau parcours soumis au remplacement après 14 jours, le délai démarre au premier envoi accepté par son service, tous canaux sélectionnés confondus. Cette date est conservée lors d’un renvoi.

## Contrats et bascule

Le domaine Animation porte les transitions. Les commandes de gestion utilisent la session de la commune active, la permission d’envoi, la version du résultat et une clé d’idempotence. La confirmation, les droits et les intentions sont commités ensemble. Les workers réutilisent les sorties transactionnelles et revérifient le droit et le destinataire avant une émission encore révocable. Les secrets d’accès restent dans les parcours personnels.

- Les lectures et commandes organisateur sont sous `/protected/animation-locale/animations/{animation_id}/attributions-tirage`. Le détail inclut les actions autorisées et une page des envois. Le reçu permet de relire une commande dont la réponse est incertaine.
- L’ouverture dans Live passe par `POST /public/localeo-live/installations/{installation_id}/recompenses/{gain_id}/acces`, dans le périmètre de l’installation, avec une réponse privée sans cache.
- À la bascule, toute animation dont le tirage initial n’est pas enregistré suit la validation individuelle. Un classement en cours conserve son opération, sa population, ses rangs et ses réservations. Les intentions de préparation de l’ancien circuit restent hors du traitement automatique pour ces résultats. Les résultats déjà enregistrés suivent leur circuit historique et le suivi exploite leurs preuves disponibles.

La [procédure d’exploitation](../../exploitation/exploitation/gerer-tirages-libres-animation.md#bascule-vers-la-validation-individuelle) décrit l’ordre de livraison et la reprise.

## Critères et preuves

| Critère | Résultat observable | Contrôle |
| --- | --- | --- |
| VG-01 | Tirage provisoire sur les trois natures. Le classement en cours bascule sans changer les rangs ni émettre un résultat personnel. | PostgreSQL, migrations et lectures Live, contrats et navigateur Animation |
| VG-02 | Une décision validée produit un seul droit, les canaux sélectionnés et un reçu. Un refus de version, d’habilitation ou de canal laisse un dossier relisible. | Concurrence et rejeu PostgreSQL, scénarios canal seul, isolation des périmètres |
| VG-03 | Une annulation motivée libère la place pour un seul remplaçant issu de la population gelée. Le lot sans candidat rejoint la fin. | Domaine, classement et suppléance PostgreSQL, parcours clavier et lectures de fin |
| VG-04 | Les faits de transport et l’incertitude restent visibles. Le renvoi conserve le gain et l’origine du délai. | Adaptateurs transport, preuves natives PostgreSQL et recette Animation |
| VG-05 | Un lot validé accessible par Push seul s’ouvre dans le carnet de son titulaire. | PostgreSQL et navigateur Live, régressions QR/PIN |
| VG-06 | Les documents, les contrats embarqués et la recette de démonstration décrivent les gestes actuels. | Contrôles de sources, guide Animation rendu et servi, revue du geste de remise Commerçant |

Les éditions de démonstration à tirer passent par le parcours normal. Les historiques synthétiques conservent leurs preuves, et la table de suivi est incluse dans le registre de conservation.

### Vérifications locales du 6 décembre 2026

- **VG-01 à VG-03.** Les tests PostgreSQL de validation et de régression Tombola/Coffrets ont vérifié la reprise d'un classement libre, la reprise d'une préparation Coffrets, la concurrence entre information et annulation, le remplacement d'une seule position et la validité du bon à partir de la confirmation. Les tests de lecture ont contrôlé les compteurs publics, les bilans, les dossiers ERP, la pagination à 10 000 attributions et les engagements pris au retrait d'un commerce.
  Les tests des tirages globaux ont confirmé le budget de deux requêtes. Le comptage des résultats à valider porte sur les éditions de la page.
- **VG-04 et VG-05.** Les tests de transport ont utilisé des fournisseurs simulés, dont des résultats Web Push différents par appareil et la conservation du premier succès après purge. Les recettes Chromium ont vérifié le choix des canaux et le renvoi dans Animation, ainsi que l'ouverture d'un bon, l'ajout d'un Coffret et la reprise de son accès via Live avec Web Push seul.
- **VG-06.** Les tests ont contrôlé les routes et schémas embarqués dans Animation et le contrat de lecture/validation dans Pro. Le [guide Animation](../../produit/formation/animation/guide-quotidien-animation.md#21--tirer-au-sort-et-remettre-les-lots) a été rendu sur 38 pages et vérifié dans le build. Les gestes de [remise dans Pro](../../produit/formation/commercant/guide-quotidien-commercant.md#4--remettre-un-lot-à-un-gagnant) s'appliquent au bon utilisable présenté après la validation de l'attribution.
- **Démonstration.** Le lanceur `scripts/validation/run_demo_compatibility_tests.py` a validé les 14 scénarios de génération, d'installation et de restauration sur PostgreSQL 18 jetable. Le test unitaire `test_proofs_require_a_participating_merchant_and_an_open_period` a échoué de la même façon sur la révision de départ `0742ebbc`.
