# EPIC 72 — Accès salariés dans Localeo Pro

Spécification du 5 octobre 2026. Le [backlog E72](../../roadmap/terminees/epic-72-acces-salaries-validation-localeo-pro-backlog.md) conserve les 22 critères et le statut produit ; implémentation et vérifications locales des 7–8 octobre 2026, après publication E70. La publication Git et la migration TEST historique ne prouvent pas la recette fonctionnelle sur une cible déployée.

Clôture du **1er novembre 2026 : Terminée sur tests**, selon la décision
E72-DEC-CLOTURE-TESTS. Les 22 critères sont vérifiés par tests unitaires,
d’intégration et fonctionnels ; audit des refus corrigé et variantes intégrées
complétées. Le [bilan de clôture](verification-livraison.md) conserve les résultats,
les limites et la dette préexistante de lecture non bornée. Pilote, appareil
physique, messagerie réelle et hébergement ne conditionnent pas cette clôture ;
ils restent des contrôles de mise en service séparés.

- [Utilisation et exploitation](guide-utilisation-exploitation.md).
- [Architecture, invariants et contrats](architecture-contrats.md).
- [Preuves, démonstration et livraison](verification-livraison.md).
- [E70 — Validation par PIN](../epic-70-validation-pin/README.md) : identité partagée du commerce distincte de l'identité individuelle salariée ; livraison indépendante possible.

## Décisions acquises

L'option salariés est désactivée par défaut pour tout commerce, existant ou nouveau. Seuls Admin et Backoffice Localeo l'activent depuis l'ERP. Le responsable dispose alors de la gestion des salariés dans Localeo Pro, sans plafond ni facturation en V1. La possibilité de monétisation future ne crée aucun tarif ni dépendance à un paiement.

Le responsable invite par email. Le lien est à usage unique et valable 24 heures. Son destinataire choisit son mot de passe avant toute connexion. Un email normalisé ne peut appartenir qu'à un seul accès Localeo Pro : pas de cumul responsable/salarié ni de rattachement à un autre commerce, pas de fusion automatique. Les identités ERP restent un espace distinct ; un salarié n'acquiert aucun rôle interne.

Le salarié utilise son navigateur mobile personnel sans installation obligatoire. Après connexion, il arrive sur le scanner Coffret/Animation. Il peut consulter toutes les validations du commerce, quel que soit l'auteur ou le mode, en lecture seule et sans donnée financière. Les autres fonctionnalités, notamment PIN, catalogue, profil commercial, remboursements, exports, messages, facturation et administration Animation, lui sont interdites, y compris par API.

## Présentation commune Localeo Pro

Correctif **E72-CORR-20261009-UX** : l’espace salarié reprend l’en-tête, le menu
du compte, la navigation et les styles de l’espace commerçant. Sur mobile,
l’en-tête reste sur une ligne et la navigation donne accès au scanner et à
l’historique ; sur ordinateur, ces mêmes entrées figurent dans le menu latéral.
Les entrées affichées respectent les capacités de la session salariée.
Le menu du compte propose la récupération de l’accès et la déconnexion, sans
profil commercial, contrat ni fonctions réservées au responsable. L’arrivée
directe sur le scanner et les contrôles serveur restent applicables.

## Parcours et refus

Évolution **E72-EVOL-20261009-ACCUEIL** : l’email d’initialisation contextualise
l’invitation par le responsable, nomme le commerce et explique les droits
scanner/historique, le mot de passe personnel, l’expiration effective et la
connexion suivante. Les données proviennent du rattachement serveur ; aucun
nom de responsable n’est inventé. Le mail de récupération reste distinct.

Après connexion salariée, le scanner tente immédiatement d’ouvrir la caméra,
sous réserve de l’autorisation du navigateur et des capacités disponibles.
Aucun passage par un tableau de bord ni clic « Ouvrir la caméra » n’est requis
dans le cas nominal. En cas de refus ou d’incompatibilité, la saisie manuelle et
un réessai explicite restent proposés. Le scanner ne confirme jamais à la place
du salarié et ne démarre pas un nouveau scan si un résultat incertain doit être
relu. Quitter le scanner ou lire un QR libère la caméra.

1. **Inviter** : responsable connecté, option activée ; saisie email, confirmation d'envoi ou état d'échec récupérable. L'invitation n'accorde aucun droit. L'ancien lien est annulé lors d'un renvoi. Une invitation expirée peut être renvoyée ; aucune création de compte doublon.
2. **Accepter** : écran public Localeo Pro, email masqué et commerce non modifiables, obtenus par résolution du lien sans le consommer, choix du mot de passe ; acceptation atomique puis invitation à se connecter. Lien expiré, annulé ou utilisé : message générique et orientation vers le responsable, sans révéler de comptes tiers.
3. **Valider** : scanner, récapitulatif minimal, confirmation explicite, résultat serveur ; même éligibilité, consommation et progression que le principal. Un échec réseau ne produit jamais de succès local. Après réponse incertaine, relire le reçu avant toute nouvelle commande.
4. **Historique** : liste paginée des validations du seul commerce, filtres type/date/mode, détail limité au service ou passage, date, résultat et auteur professionnel. Aucun client nominatif, montant, reversement ou export. Les validations anciennes sans auteur individuel sont étiquetées « Compte principal — historique », jamais attribuées rétroactivement à un salarié.

   Ergonomie du 1er novembre 2026 : présentation commune au responsable et au
   salarié, avec pictogramme du type, résultat en badge, horaire en heure de Paris,
   auteur et référence dépliable. Les filtres compacts distinguent saisie en
   cours et sélection appliquée ; **Aujourd’hui**, **7 derniers jours** et
   **Réinitialiser** repartent de la première page. **Actualiser** relit la
   page courante. Le compteur porte uniquement sur les éléments de cette page,
   sans déduire un total global ni télécharger tout l'historique. Le lien vers
   le scanner est proposé seulement si les capacités courantes l'autorisent.

5. **Révoquer** : le responsable révoque un salarié ; refus immédiat des anciennes sessions et confirmations postérieures à l'effet de révocation. L'historique et le compte sont conservés. Une nouvelle invitation ou un reset ne contourne pas sa révocation ; la restauration individuelle explicite reste hors de cette conception, sans décréter le compte irréversible ni réserver l’email à vie.
6. **Désactiver l'option** : ERP, suspension immédiate des salariés et annulation définitive de toutes les invitations en attente. Le compte principal, les comptes salariés et leurs traces sont conservés. Réactivation : salariés non révoqués de nouveau éligibles après nouvelle connexion ; aucune ancienne session ou invitation ressuscitée.
7. **Récupérer** : email autonome, lien unique valable une heure. Mot de passe modifié : toutes les sessions de ce salarié sont invalidées, pas celles du principal ou de ses collègues. L'opération ne lève ni révocation ni suspension. La perte du téléphone est traitée par cette récupération ou la révocation par le responsable ; aucun transfert de session vers un autre appareil.

## Portée et limites

Backend/ERP et Localeo Pro sont concernés. Marketplace/Live n'accueille ni identité salariée ni lien d'invitation ; les droits client restent inchangés. L'application partenaire `localeo-animation` n'acquiert aucun rôle salarié : seul le backend transmet l'attribution de l'acteur dans les traces existantes. Le support E68 présente cette possibilité sans imposer son activation.

Les décisions produit recensées sont résolues. Le [rattachement commun de conservation](../transverses/identite-acces/conservation-validations-acces.md) est établi depuis le 7 octobre sur l'Annexe A, sans durée nouvelle propre à E72. La [matrice de livraison](verification-livraison.md) consigne les preuves locales d’implémentation et de conservation, ainsi que les contrôles d’exploitation restant à effectuer avant mise en service.
