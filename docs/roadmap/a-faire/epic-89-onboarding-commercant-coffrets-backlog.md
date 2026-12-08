# EPIC 89 — Refonte de l’onboarding commerçant pour les Coffrets

## Références et état

- **À faire**, cadrage du **6 décembre 2026**. L’identifiant `EPIC-89` appartient au tronc commun de la [roadmap](../README.md).
- [E50](../terminees/epic-50-conformite-fiscale-bum-backlog.md), [E68](../terminees/epic-68-parcours-commercant-preparation-onboarding-backlog.md) et [E73](../terminees/epic-73-animation-et-ou-coffrets-backlog.md) fournissent le dossier Onboard, la préparation dans Pro et les règles d’ouverture des périmètres. E89 refond le parcours Coffrets, depuis la demande du périmètre jusqu’à l’ouverture et à la première offre réutilisable.
- [E39](../terminees/epic-39-stripe-connect-psp-backlog.md) porte les contrôles Stripe Connect. [E66](../terminees/epic-66-localeo-atelier-coffrets-assistes-ia-backlog.md) porte l’assemblage à partir de modèles et [E71](../en-cours/epic-71-crm-prospection-animation-coffrets-pro-backlog.md) consomme la preuve d’ouverture dans le CRM.

## Problème et résultat attendu

Le gestionnaire demande Coffrets dans la fiche ERP, traite les contrôles dans plusieurs onglets d’Onboard, puis revient dans l’ERP pour ouvrir le périmètre. La validation et la clôture du dossier suivent un circuit distinct. Le rendez-vous et son bilan conditionnent la finalisation lorsque la préparation E68 est active. [Guide Onboard actuel](../../produit/formation/backend/guide-preparation-onboarding-commercant.md)

Le commerçant est guidé vers la préparation du rendez-vous, puis passe par son profil pour configurer Stripe. Une proposition de prestation acceptée reste à reprendre manuellement dans le catalogue. [Parcours E68](../../specifications/epic-68-preparation-onboarding/README.md) · [Guide quotidien Pro](../../produit/formation/commercant/guide-quotidien-commercant.md)

Le gestionnaire choisit **Préparer Coffrets** et trouve dans Onboard la prochaine action à réaliser. Il peut vérifier l’avancement et terminer l’ouverture dans le même parcours. Le titulaire voit dans Pro les démarches qui lui incombent, puis peut soumettre une prestation que Localeo pourra reprendre dans son catalogue et assembler dans des coffrets compatibles.

## Parcours cible

### Dans Localeo Onboard

**Un écran par action.** Chaque écran présente une consigne, les seuls champs ou justificatifs utiles au geste courant et un bouton principal. **Retour**, **Étapes** et **Aide** servent à la navigation. L’historique, les réglages et l’accompagnement s’ouvrent à la demande. Une étape qui comporte plusieurs gestes les présente dans des écrans dédiés, au moment où ils deviennent utiles. [Règles UX de l’ERP](../../architecture/transverse/conventions-backoffice.md#ux-des-pages-de-gestion-erp)

**Un en-tête commun à chaque écran.** Il affiche le commerce, l’état de Coffrets et les cinq étapes dans leur ordre. Sur téléphone, il indique par exemple **Étape 3 sur 5 · Vérifier la convention** et donne accès à la liste complète. Les libellés **À faire**, **En attente de…**, **À corriger**, **Terminée** et **Non requise** rendent les états lisibles au-delà de la couleur. Une attente indique qui doit agir et quel résultat est attendu.

| Étape | Action et résultat attendus |
| --- | --- |
| **1. Vérifier le commerce** | Relire les données préremplies, compléter les éléments manquants et enregistrer. Réutiliser les informations et preuves valides du dossier existant. |
| **2. Donner accès à Pro** | Vérifier le destinataire et confirmer l’invitation si nécessaire. Un accès déjà vérifié ou une connexion personnelle réussie du titulaire termine l’étape. |
| **3. Vérifier la convention** | Mettre à disposition la convention à signer. Examiner le PDF reçu dans un écran dédié et enregistrer la décision. Une copie conforme permet d’attester la couverture Coffrets dans le même geste. Demander une correction avec un motif lorsque la copie ne convient pas. |
| **4. Préparer les versements** | Traiter un contrôle de facturation applicable par écran. Lorsqu’une démarche Stripe est requise, indiquer son état réel et l’action attendue. |
| **5. Activer Coffrets** | Relire le récapitulatif et confirmer l’ouverture. Le serveur revérifie les preuves et les droits, active le commerce si nécessaire et enregistre la validation du dossier et l’ouverture de Coffrets. La fiche indique à qui passer la main lorsqu’une habilitation manque. |

À l’ouverture ou à la reprise du dossier, Onboard présente la première action réalisable. Pendant une attente, le gestionnaire peut avancer sur une autre étape disponible. Après confirmation d’une action, l’en-tête se met à jour et présente la prochaine étape utile. Une erreur conserve la saisie et indique comment reprendre. Le rendez-vous, le pack de préparation et le bilan deviennent des aides facultatives.

### Dans Localeo Pro

L’entrée **Préparer mes Coffrets** affiche au titulaire les actions qui lui reviennent. Il vérifie ses coordonnées, télécharge la convention applicable pour signature, puis dépose le PDF signé dans Pro. Il voit si la copie est en cours de vérification, acceptée ou à corriger. Il accède directement à Stripe si requis et voit le résultat du contrôle à son retour.

Le titulaire peut proposer une première prestation **avant ou après l’activation**. Il voit les informations attendues avant de soumettre son brouillon, par exemple **« Atelier savon pour deux, valeur 35 € TTC, sur réservation, quatre créneaux par mois »**. Localeo examine la proposition sur un écran dédié et partage les corrections utiles. Le titulaire confirme la version finale, ses conditions et le montant reversé. Un gestionnaire habilité reprend cette version dans un seul modèle du catalogue sans ressaisie. Le titulaire suit ensuite la disponibilité de son offre, et Localeo peut la rattacher à un coffret compatible dans l’Atelier.

**Localeo peut ouvrir Coffrets dès que les prérequis sont réunis, sans attendre une offre.** Le suivi des propositions a sa propre entrée depuis le dossier et sert aussi aux prestations suivantes. La composition et les contrôles de publication du coffret relèvent de l’Atelier et de la commercialisation. [E62](epic-62-validation-modifications-prestations-backlog.md) porte les modifications des prestations déjà rattachées.

## Critères d’acceptation

| Critère | Situation et action | Résultat observable |
| --- | --- | --- |
| **E89-01 · Démarrage et reprise** | Un gestionnaire demande Coffrets pour un nouveau commerce ou pour un commerce déjà actif sur Animation. | Le parcours retrouve le dossier, le compte et les preuves valides. Il présente le complément Coffrets d’un dossier clos et le commerçant continue d’utiliser Animation. L’envoi de l’invitation et l’ouverture exigent des décisions explicites. |
| **E89-02 · Convention à distance** | Le titulaire télécharge la convention applicable, dépose le PDF signé et suit le retour de Localeo. | Le gestionnaire contrôle la version, les signataires et la date réelle. Seule la copie courante vérifiée satisfait le contrôle d’ouverture. Une demande de correction indique quoi reprendre. Le dépôt par un salarié ou pour un autre commerce est refusé. |
| **E89-03 · Activation depuis Onboard** | Un gestionnaire ouvre Coffrets avec les preuves applicables, y compris sans rendez-vous et sans première offre. | Une seule confirmation suffit dans le cas nominal. Une preuve manquante ou périmée, un conflit ou un droit absent bloque l’activation sans effet partiel. Le dossier fournit la preuve attendue par le CRM. |
| **E89-04 · Offre exploitable** | Un titulaire reprend sa proposition après l’ouverture, la corrige et accepte la version finale. Localeo rend l’offre disponible. | Les conditions approuvées sont reprises dans le modèle sans ressaisie. Un réessai crée au plus un modèle pour la proposition. Le modèle peut être rattaché à un coffret compatible. |
| **E89-05 · Un écran par action** | Le gestionnaire parcourt Onboard sur ordinateur, téléphone et au clavier, y compris pour examiner une convention ou une proposition. | Chaque écran d’action présente un seul geste métier, avec les informations et la commande utiles. Les écrans d’attente indiquent le responsable et l’issue attendue. |
| **E89-06 · Avancement lisible et fiable** | Le gestionnaire retrouve une étape déjà acquise, une attente Stripe, un dossier interrompu ou une preuve à revoir. | L’en-tête reflète l’état confirmé et la prochaine action utile. Une erreur laisse la saisie disponible. Le pilote compare au parcours antérieur les changements d’écran, les ressaisies et les délais jusqu’à l’ouverture et à la première offre disponible. |

## Impacts à instruire

| Sujet | Impact initial |
| --- | --- |
| **Applications et domaine** | **Concerné.** Onboard porte le parcours interne et Pro les actions du titulaire. Le backend porte les exigences de préparation et les preuves, l’ouverture du périmètre et les règles du catalogue. Vérifier le complément Animation et la preuve lue par le CRM. |
| **API et consommateurs** | **Concerné.** Définir les faits d’avancement, le responsable et la prochaine action autorisée pour chaque interface, ainsi que le dépôt, la vérification et le suivi de la convention et des propositions. Identifier les contrats canoniques et les copies embarquées à synchroniser. |
| **Persistance et migrations** | **À examiner.** Préserver les preuves, les dossiers déjà clos, les invitations et les propositions déjà enregistrées. Préciser le versionnage et la conservation des PDF signés ainsi que le lien entre une proposition et le modèle créé. Vérifier la coexistence avec les dossiers historiques et les politiques de périmètre en vigueur. |
| **Démonstration et fixtures** | **Concerné.** Couvrir un nouveau commerce, un complément Coffrets depuis Animation, une convention à corriger, une attente Stripe et une proposition reprise après activation. Examiner l’adaptation du générateur et de la restauration. |
| **Documentation fonctionnelle** | **Concerné.** Actualiser le guide Onboard et le [guide Commerçant](../../produit/formation/commercant/guide-quotidien-commercant.md) lors de la livraison. Vérifier les gestes concernés du [guide Animation](../../produit/formation/animation/guide-quotidien-animation.md) et appliquer la [procédure de maintenance des guides](../../organisation/maintenance-guides-utilisateurs.md) aux guides touchés. |
| **Exploitation et déploiement** | **À examiner.** Préparer le suivi des dossiers en attente, la reprise des envois prévus et les contrôles d’accès aux PDF. Définir l’ordre de livraison des contrats et de leurs consommateurs, puis la recette pilote. |

## Passage à la spécification

Les décisions de cadrage sont le dépôt de la convention signée dans Pro, l’accompagnement facultatif et l’ouverture de Coffrets indépendante de la première offre. La spécification devra détailler les preuves, les habilitations par action, le passage de la proposition au catalogue et les scénarios de reprise. Relier les critères aux contrôles de domaine, de contrat et de parcours ainsi qu’à la checklist ERP. [Cycle d’epic](../../organisation/cycle-epic.md#spécifier)
