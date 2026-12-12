# Registre des anomalies

## ANO-PRO-CHARTE-CRM-20261104 — Alignement sur la charte de gestion CRM

La palette, la navigation, les composants de formulaire et la hiérarchie
typographique de Localeo Pro sont harmonisés avec Localeo Animation sur la
référence CRM. Le [suivi commun](../../comptes-rendus/audits/ergonomie-gestion-pro-animation-2026-11-01.md#harmonisation-sur-localeo-crm--4-novembre-2026)
conserve les constats, corrections, impacts et preuves locales. Le scan, les
permissions et confirmations métier restent inchangés ; aucun déploiement réalisé.

## Diagnostic du 3 novembre 2026 — récupération sans accès Pro initialisé sur TEST

- **Signalement** : une demande de mot de passe oublié ne produit aucun e-mail
  visible dans l’ERP. Lecture seule sur TEST : le commerce est actif et possède
  une adresse de contact, mais aucune ligne d’identifiant commerçant. Les demandes
  de récupération sont bien enregistrées, sans blocage de débit ni e-mail de reset.
- **Cause** : une adresse de contact n’est pas automatiquement un login Pro.
  Le parcours public répond volontairement de façon générique pour un login
  inconnu, sans créer de compte, token ou e-mail. Le `+` de l’adresse est conservé
  par le formulaire JSON déployé ; l’origine API TEST est correcte.
- **Traitement** : ERP → fiche du commerce → Accès → Envoyer le lien
  d’initialisation. Cette commande crée le premier identifiant et place l’e-mail
  d’initialisation dans la file. L’utilisateur a choisi de l’effectuer lui-même :
  aucune initialisation, modification de mot de passe ou émission d’e-mail exécutée.
- **Preuves** : 27 tests backend isolés réussis dans
  `test_identite_acces_use_cases.py` et `test_acces_preparation_password_api.py` ;
  7 tests Pro réussis dans `api.test.js` et `passwordResetReturn.test.js`.
  Ces tests ne prouvent pas une livraison d’e-mail réel après initialisation.
- **Impacts** : diagnostic de configuration d’accès ; aucun correctif applicatif,
  contrat, migration, générateur ou déploiement nécessaire pour ce cas. Conserver
  la réponse publique neutre afin de ne pas révéler l’existence d’un compte.

## Correction du 1er novembre 2026 — invitation salarié et aide au mot de passe

Signalement : revoir `/salaries/invitation` et reprendre la politique commune
d'initialisation du mot de passe. Version distante non précisée ; reproduction
locale sur la base Commerçant `a946ee2`. La page ne présentait aucune règle et
envoyait une saisie de moins de 12 caractères au serveur. La jauge commune
présentait à tort des classes de caractères obligatoires et validait l'absence
du login même lorsqu'il était inconnu. La politique serveur était déjà partagée.

Correction locale : cadre Localeo Pro, étapes Invitation / Mot de passe /
Connexion, commerce et destinataire masqué, expiration explicite, affichage ou
masquage de la saisie, aide commune à la longueur et messages de refus utiles.
La jauge ne certifie plus une robustesse globale. La longueur minimale affichée
reste la valeur commune de 12 caractères ; les exigences configurées et les
refus de mots courants ou de fragments du login restent vérifiés par le serveur.
Les erreurs 409 de politique reconnues permettent une correction. La résolution
temporairement indisponible se réessaie ; une mutation incertaine ne se rejoue
pas. Lien invalide sans formulaire, succès distinct et connexion explicite.
Le jeton reste dans le corps JSON, l'URL et la session sont nettoyées.

Preuves : reproduction Vitest rouge avant correction pour la saisie trop courte,
puis **27 tests Vitest réussis** (`PublicEmployeeAccess`, `EmployeeAccess`) et
**13 scénarios Playwright réussis** (`employee-invitation-ux`, `employees`).
Rendus inspectés à 320, 390 et 1280 px, texte à 200 %, sans débordement horizontal.
Audit axe sans violation sur l'invitation, son succès, le lien expiré et l'aide
commune de l'initialisation principale. Le contrôle a révélé un contraste
insuffisant dans cette aide ; il passe après correction. Build isolé réussi,
API simulées, aucun email réel. Captures dans
`localeo-commercant/tmp/employee-invitation-ux/`.

Revue backend indépendante : **29 tests existants réussis** via
`scripts/validation/test_isolated.py` : service de politique, gestion du mot de
passe Animation, initialisation/réinitialisation commerçant et API salariés E72.
Les orchestrations emploient des doubles ; aucune recette PostgreSQL ni rejeu
sur TEST n'a été réalisé. La revue frontend indépendante n'a relevé aucun défaut
de nettoyage, de session ou de rejeu des mutations dans les fichiers concernés.

Impacts : interface Commerçant et documentation canonique d'authentification.
Aucune modification de règle serveur, contrat API, permission, schéma, migration,
générateur de démonstration ou configuration d'exploitation. La limite technique
bcrypt de 72 octets, explicitement traitée par Animation mais pas par les services
commerçant/salarié, n'est pas modifiée par cette harmonisation de l'aide.
Aucun commit, push ou déploiement dans cette intervention.

## Correction du 1er novembre 2026 — ergonomie des accès salariés

Signalement : la page **Accès salariés** de Localeo Pro manque de repères
visuels et de hiérarchie. Version distante non précisée ; reproduction locale
sur la base Commerçant `a946ee2`, route `/salaries`, compte principal autorisé.
L'ancien écran réutilisait les styles étroits du PIN, affichait les codes API
bruts et juxtaposait invitations et révocation.

Correction locale : en-tête de gestion commun, formulaire d'invitation distinct,
liste structurée sur toute la largeur, pictogrammes et badges avec libellés,
états d'invitation et d'envoi séparés, expiration lisible, actions regroupées
et pagination par flèches nommées. L'état du compte reste distinct de
`acces_effectif` fourni par le serveur. Les valeurs inconnues restent neutres.
L'option inactive désactive aussi la saisie ; les révocations restent possibles.
Les confirmations contextuelles, le retour du focus, les versions et le blocage
après réponse incertaine sont conservés.

Preuves locales : reproduction navigateur échouant avant correction sur le
libellé « Invitation expirée », puis **21 tests Vitest** réussis
(`EmployeeManagement` et `EmployeeAccess`) et **10 scénarios Playwright** réussis
(`employee-management-ux` et `employee-confirmation`). Couverture : liste longue,
email long, option inactive, état vide, compte activé mais accès indisponible,
invitation expirée, échec d'envoi, révocation, renvoi et annulation avec focus
clavier et une seule commande. Rendu inspecté à 320, 390 et 1280 px, texte
agrandi à 200 % sur 320 px, absence de débordement horizontal et audit axe sans
violation sur la page. Build navigateur isolé réussi, API simulées, aucun envoi
réel. Captures locales dans `localeo-commercant/tmp/employee-management-ux/`.

Impacts : présentation Commerçant et ce suivi uniquement ; aucun changement
de contrat API, droit, règle métier, schéma, migration, générateur de
démonstration ou configuration d'exploitation. Les styles sont isolés dans
`EmployeeManagement.module.css`, avec réutilisation de `BusinessWorkspace`
et `StatusBadge`. Aucun commit, push ou déploiement dans cette intervention ;
rejeu sur TEST après livraison non effectué.

## ANO-COM-E73-INVITATION-DECISION — Accès à la réponse commerçant

Signalement du **30 octobre 2026** sur TEST : absence du bouton de validation
pour **L'Escale Douce / Test passeport TCA**. L'écran observé dans Localeo Pro
`1.0.0+dbf6f52e` est `/animations/99527546-96eb-4a76-9a4b-b88db26ef12a`,
avec retour Notifications, dates du 1 au 9 novembre et kit indisponible.
Le contrôle visuel a été interrompu par Échap ; aucune acceptation ou autre
mutation métier n'a été effectuée sur TEST. Le détail API individuel de la
demande et son échéance n'ont pas été lus.

Trois écarts reproduits localement dans `localeo-commercant`, base `dbf6f52` :

- Le backend expose le lien de notification dans `action_cible`, ignoré par
  le frontend. Le repli ouvre la fiche animation au lieu de la demande.
- Une fiche animation répond déjà 200 lorsqu'une invitation est en attente,
  avec `demande_participation.id` et son statut. Le frontend n'ouvrait la
  demande que sur 404 et affichait sinon la mission et le kit sans décision.
- Une échéance ISO enregistrée à minuit était considérée comme dépassée par
  le navigateur, même si le serveur autorisait encore la réponse. Le domaine
  `DemandeParticipationCommercant` conserve la validité jusqu'à la fin du
  jour de Paris ; ses actions et son indicateur explicite font autorité.

Correction locale : lecture de `action_cible`, conversion des liens historiques
`/animations/invitations/{id}` vers le parcours existant, ouverture de la demande
sur une fiche 200 `EN_ATTENTE`, respect de l'échéance serveur et secours
calendaire Europe/Paris lorsque cet indicateur est absent. Les notifications
historiques de flyer `/animations/{id}/flyer` ouvrent la fiche animation,
qui porte le flyer ; la revue a détecté et corrigé ce cas avant livraison.
Le bouton existant **Accepter la participation** conserve l'accord explicite,
l'idempotence et les refus du serveur.

Quatre reproductions échouent avant correction pour les liens de notification,
la fiche 200 et l'échéance ISO. Le test de flyer ajouté après revue échoue aussi
avant son adaptation. Les tests couvrent les changements été/hiver, les refus
explicites, les réponses incertaines et l'absence de décision avant clic.

Validation : **187 tests Vitest réussis** (Animation, dates et contrat embarqué),
**15 scénarios Playwright réussis** (9 de parcours/invitation dont 6 à 390/1280 px,
6 de flyer dont mobile/bureau), build navigateur isolé réussi et
**22 tests backend existants réussis** pour la décision et l'espace Animation,
via le lanceur isolé. Aucun appel réel du backend dans ces recettes automatisées.
Guides et 130 sources exportées validés, `git diff --check` réussi dans les deux
dépôts touchés.

Périmètre : interface Commerçant et ce suivi canonique. Aucun changement du
backend, de contrat API, de droits, de règle métier, de schéma, migration,
participation ou générateur requis. La spécification E56 du consentement reste
applicable. Correction enregistrée dans le commit Commerçant `7e6b008`, à la
demande de l'utilisateur. **Déploiement et rejeu sur TEST restant à vérifier** ;
aucune acceptation métier effectuée sur TEST.

## Correction du 14 novembre 2026 — lecture durable des notifications Animation (ANO-COM-02)

Le signalement « Marquer comme lue » concerne Localeo Pro, confirmé par
l’utilisateur. Sur la base Commerçant `bc7f305`, l’action masquait localement
le bouton mais, au rechargement, la notification revenait « À lire ».
Le consommateur ne lisait que `lue`, alors que le contrat serveur et l’OpenAPI
embarqué exposent `lue_at`. Le backend enregistre cette date et la renvoie à la
lecture ; la projection Pro la transformait systématiquement en état non lu.
Le même écart affectait la relecture après « Tout marquer comme lu ».

Le normaliseur utilise désormais une date `lue_at` valide pour afficher « Lue »
et conserve « À lire » pour `null` ou une date invalide. Le booléen historique
`lue` reste accepté uniquement si `lue_at` est absent. Les filtres et compteurs
utilisent cet état serveur ; aucune donnée de lecture n’est ajoutée au stockage
du navigateur. Les commandes, autorisations, transactions et invalidations du
cache restent identiques.

Preuves : les tests ajoutés échouent avant correction sur les dates de lecture
et les deux parcours navigateur reproduisent le retour à « À lire » après
actualisation. Après correction, **92 tests Vitest ciblés** réussissent
(`contracts`, `queries`, `queriesSubscribers`, `AnimationPages`, contrat API
embarqué) et **2 parcours Playwright** réussissent à 390/1280 px, avec le vrai
composant et une API simulée n’envoyant que `lue_at`. Ces parcours vérifient la
lecture individuelle, la lecture en lot puis l’actualisation, les compteurs et
l’absence de renvoi automatique de commande. Build navigateur isolé réussi ;
capture mobile inspectée. Commande navigateur :
`npm run test:e2e -- tests/e2e/notification-read-persistence.spec.js --workers=1`.

Périmètre : `localeo-commercant` et documentation canonique. Producteur backend,
contrat API, schéma, migration et générateur de démonstration : sans impact,
car il s’agit de consommer correctement le champ existant. Les notifications
de validation par PIN et la cloche de Localeo Animation ne sont pas modifiées.
Aucune réparation de données ni opération métier sur TEST exécutée.
Correctif Commerçant versionné dans `65600b8defad6482154baa9a9cb63ab33157c985`.
Le push Git ne prouve pas la réussite du déploiement automatique ; recette
sur l’environnement TEST restant à vérifier.

## Correction du 14 novembre 2026 — accès aux notifications du téléphone

Signalement : les réglages des notifications sont difficiles à trouver dans
Localeo Pro ; proposer une entrée **Réglages** et une invitation sur l’accueil.
Version distante non précisée. Reproduction locale sur la base Commerçant
`65600b8defad6482154baa9a9cb63ab33157c985` : aucun accès Réglages dans les menus,
commandes enfouies dans le profil et affichées seulement aux comptes disposant
des fonctions financières. Le backend autorise déjà ces opérations au compte
principal avec le scope `commercant:profil`, y compris pour Animation seul.

Correction : page `/reglages` accessible depuis la navigation principale,
**Plus** sur mobile, le menu du compte et le profil. L’accueil propose d’y
activer les notifications si l’appareil n’est pas abonné ; il oriente vers
l’aide lorsque l’autorisation est refusée, le navigateur indisponible ou l’état
inconnu. Aucun dialogue natif ni abonnement sans clic explicite. Les salariés
restent exclus ; les accès principaux en préparation sont pris en charge.
L’aide couvre notamment l’installation depuis Safari sur iPhone/iPad.

L’état actif exige l’autorisation navigateur et la correspondance avec un
abonnement serveur actif. La désactivation cible seulement cet appareil ; la
préférence d’achat du compte, présentée séparément aux comptes Coffrets, et les
autres appareils sont préservés. Après une réponse incertaine, le parcours
propose une vérification, sans fausse confirmation ni renvoi automatique.
Les réponses d’une ancienne session sont ignorées. La lecture ne reste pas
en attente indéfinie d’un service worker absent ; l’attente nécessaire à une
commande est bornée à 15 secondes.

Preuves locales : reproduction Vitest rouge sur l’absence de Réglages avant
correction, puis **59 tests Vitest réussis dans 8 fichiers** pour les réglages,
le service WebPush, les droits, les menus, le cadre et les accès en préparation.
Commande : `npx vitest run --config scripts/audits/vitest-notifications.config.mjs
--maxWorkers=2 src/features/notifications/NotificationSettings.test.jsx
src/lib/webPush.test.js src/app/merchantNavigation.test.js
src/app/MerchantSessionHeader.test.jsx src/features/perimetres/access.test.jsx
src/app/MobileNavigation.test.jsx src/app/ApplicationFrame.test.jsx
src/features/onboarding/MerchantPreparation.test.jsx`.

**9 scénarios Playwright réussis** : activation et désactivation à 320, 390 et
1280 px, texte à 200 %, accès par les trois menus, refus navigateur, navigateur
incompatible, aide iOS et échec serveur sans renvoi automatique. Le scénario
existant de lisibilité/accessibilité des écrans métier à 390 px passe aussi,
notamment sur l’accueil et le profil. Build navigateur isolé réussi ; captures
mobile, bureau et iOS inspectées. Commande : `npm run test:e2e --
tests/e2e/notification-settings.spec.js tests/e2e/business-ux.spec.js --grep
"réglages|l’accueil et les réglages|une inscription|écrans métier accessibles et
lisibles à 390px" --workers=1`. API et autorisations simulées, clé publique de
test synthétique ; aucune configuration opérateur chargée par ces contrôles.

Une revue indépendante du producteur a confirmé les droits existants et la
séparation entre préférence d’achat et abonnement d’appareil. La revue de code
UX n’a pas relevé de blocage dans le parcours. Périmètre : `localeo-commercant`
et documentation canonique. Backend, contrats API et consommateurs voisins,
règles métier, schéma, migrations et générateur de démonstration sans impact :
le correctif expose les opérations existantes et ne modifie pas leur autorité.
Aucune nouvelle configuration de déploiement ; les paramètres WebPush existants
restent requis. Aucun appel réel d’abonnement, envoi de notification, changement
de données TEST ou déploiement effectué. Réception native sur téléphone physique
et recette de l’environnement TEST restant à vérifier.

Correctif Commerçant versionné dans `bdc9a54d06182847307574da404753c8b0b79c2d`.
Le push Git ne prouve pas la réussite du déploiement automatique.

## ALL
| Identifiant | Périmètre | Description | Suivi |
| --- | --- | --- | --- |
| ANO-COM-01 | Invitation |sur la vue liste des demandes d'invitation, la commune et la date sont marqués "Non renseignés" alors qu'ils le sont das la backoffice| A corriger |
| ANO-COM-02 | Notification |la fonctionnalité "Marquer tout lu" ne fonctionne pas , l'état n'est pas persisté| Corrigé et vérifié localement le 14 novembre 2026 ; déploiement à vérifier |
| ANO-COM-03 | Notification |Le descrptif de la notification comporte des erreurs d'accent notament sur la description de la misttion | A corriger |

## Correction du 29 septembre 2026 — icônes PWA

- Attendu : utiliser le marqueur Localeo Pro de la même famille graphique que Live/OnBoard pour l'installation de Commerçant.
- Cause : les fichiers `public/icon-192.png` et `public/icon-512.png` contenaient encore l'ancien écusson, contrairement au favicon et au logo source.
- Correction locale : génération des deux icônes transparentes depuis `public/localeo-pro-icon.png` ; ajout d'une icône Apple 180 sur fond blanc et de sa référence HTML. Export reproductible via `powershell.exe -NoProfile -ExecutionPolicy Bypass -File scripts/export-pwa-icons.ps1`.
- Preuves : contrôle visuel de l'export Apple, dimensions et transparence des trois exports ; build isolé `node scripts/build-browser-tests.mjs` réussi. Le manifeste conserve les mêmes chemins d'icônes 192/512.
- Impact limité aux ressources statiques et à leur export : aucun contrat API, règle métier, migration ou générateur de démonstration modifié. Déploiement et vérification sur appareils iOS/Android non effectués ; le renouvellement des icônes déjà installées dépend du système.
