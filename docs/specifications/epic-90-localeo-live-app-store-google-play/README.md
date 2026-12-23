# EPIC 90 — Localeo Live sur l’App Store et Google Play

**Spécification fonctionnelle V0.2 du 12 décembre 2026, à valider.**
[Backlog et critères E90-01 à E90-07](../../roadmap/a-faire/epic-90-localeo-live-app-store-google-play-backlog.md)

## Résultat attendu

L’habitant découvre les activités locales et retrouve ses participations, lots et coffrets à partir des accès dont il dispose. Depuis un e-mail, un QR ou un lien Live de la Marketplace, il ouvre la destination attendue directement dans l’app installée. En l’absence de l’app, le même lien ouvre cette destination dans la PWA actuelle. L’habitant peut ensuite effectuer un passage en commerce et choisir de recevoir les alertes sur son téléphone. Les écrans reprennent les parcours Live et le Book de conception V2. [Entrée Live et Book V2](../epic-73-animation-et-ou-coffrets/localeo-live-entree-unique.md#e73-evo-live-ux-v2)

La réutilisation de la PWA est confirmée. Capacitor sur iOS et Android est l’hypothèse à qualifier au premier essai. La récupération par e-mail fournit le premier parcours de reprise du carnet. La variante TWA peut être réexaminée pour Android à partir des résultats observés sur un même téléphone. [Comparaison des options](../../roadmap/a-faire/epic-90-localeo-live-app-store-google-play-backlog.md#comparaison-des-options-mobiles)

## Parcours de la version installée

### Ouvrir Live et reprendre ses accès

Au premier lancement, l’habitant arrive dans **Mon carnet** et peut accéder à **Mes lots** et **Découvrir**. Un carnet vide donne accès à **Retrouver mon carnet**. L’ouverture et la consultation laissent l’habitant choisir le moment où il activera les alertes.

L’habitant demande un lien sur la boîte utilisée pour ses inscriptions. Il ouvre le lien dans le support choisi, confirme son accès, sélectionne les participations autorisées puis choisit **Ajouter à mon carnet**. La confirmation indique quels accès ont été ajoutés et lesquels restent à rattacher. Un lien expiré ou déjà utilisé propose de demander un nouveau lien. Après une synchronisation partielle, l’habitant retrouve les ajouts déjà enregistrés et peut reprendre les rattachements en attente.

La reprise donne accès aux participations choisies et à leurs lots sous réserve des droits courants. **Mes coffrets** utilise le parcours de récupération des coffrets. Le carnet d’origine reste disponible depuis le navigateur, et une mise à jour de l’app conserve les accès enregistrés dans l’app. [Récupération du carnet et périmètre CN-ARB-01](../epic-73-animation-et-ou-coffrets/localeo-live-entree-unique.md#évolution-du-9-novembre-2026--carnet-personnel-unifié-e73-evo-live-carnet)

### Ouvrir Live depuis un e-mail, un QR ou la Marketplace

**Règle confirmée le 12 décembre 2026.** Un lien HTTPS sert pour l’app et pour la PWA. Avec l’app installée et l’association vérifiée, le toucher ouvre directement la destination Live, au lancement comme lorsque l’app est déjà ouverte. En l’absence de l’app, le lien ouvre la même destination dans la PWA existante. Si l’habitant choisit le navigateur dans les réglages de son téléphone ou depuis le lien, la PWA répond avec le même parcours. [Universal Links sur iOS](https://developer.apple.com/documentation/xcode/allowing-apps-and-websites-to-link-to-your-content) · [Android App Links](https://developer.android.com/training/app-links/about)

| Depuis | Destination attendue après le toucher ou le scan |
| --- | --- |
| **E-mail** | Ouvrir l’inscription, la participation, le coffret, le lot ou l’écran de récupération visé par le lien. Le parcours applique les confirmations déjà prévues. [Ajout depuis l’e-mail E73](../epic-73-animation-et-ou-coffrets/localeo-live-entree-unique.md#e73-evo-live-ajout-depuis-email) |
| **QR destiné à l’habitant** | En ouvrant le lien détecté par l’appareil photo, arriver sur la page exacte. Conserver le contexte de l’inscription sur place pour une Tombola et de la vitrine pour un QR Vitrines. Les QR de validation destinés à Pro et les QR de lieu lus pendant une étape de Chasse suivent leurs parcours métier. [Scan QR dans Pro](../epic-82-scan-qr-externe-localeo-pro/README.md) |
| **Marketplace** | **Ouvrir Localeo Live** mène à **Mon carnet**. Un lien vers une animation ou un accès personnel transmet la destination et le contexte attendus. Pour **Ajouter à mon carnet** ou **Ouvrir mon carnet** depuis un coffret, retrouver le coffret choisi et son parcours d’ajout ou de consultation. [Ajout d’un coffret depuis sa fiche](../epic-42-localeo-live/frontend-pwa.md#ajouter-un-coffret-depuis-sa-vue-detaillee) |

Depuis la Marketplace, le lien cible directement le domaine Live dédié de l’environnement. La Marketplace et Live peuvent partager un service Web tout en ayant des domaines distincts. Cette distinction permet l’ouverture directe dans Safari, qui peut conserver une navigation vers le même domaine dans le navigateur. Les origines effectivement émises dans les e-mails et les QR doivent être relevées pour qualifier les liens déjà diffusés. [Domaine dédié Live E73](../epic-73-animation-et-ou-coffrets/localeo-live-entree-unique.md#évolution-du-11-novembre-2026--entrée-live-par-domaine-e73-evo-live-domaine) · [Routage Safari dans la documentation Apple](https://developer.apple.com/documentation/xcode/allowing-apps-and-websites-to-link-to-your-content)

Les liens déjà diffusés conservent leur destination, avec ouverture directe pour les origines et routes historiques qui peuvent être associées et repli Web dans les autres cas. La qualification couvre les liens personnels historiques, la confirmation Tombola, la reprise du carnet, l’ajout de coffret et le retrait du lot. Un ancien QR de participant qui contient un lien Live conserve l’aperçu prévu depuis l’appareil photo. Depuis le scanner de Pro, ce même QR continue de mener à la validation à confirmer. [Compatibilité des liens e-mail E73](../epic-73-animation-et-ou-coffrets/localeo-live-entree-unique.md#e73-evo-live-ajout-depuis-email) · [Formats QR reconnus par Pro](../epic-82-scan-qr-externe-localeo-pro/README.md)

Le backend contrôle les droits sur chaque objet personnel. Le lien transporte le contexte et la preuve d’accès nécessaires au parcours, notamment pour retrouver le coffret depuis la Marketplace. Les confirmations assurent les mêmes effets sur l’objet autorisé quel que soit le support. Les fragments contenant un accès personnel sont retirés après lecture et restent exclus des rapports et de la mesure. Un accès expiré donne une action de reprise. Une deuxième ouverture retrouve la même participation et deux inscriptions à la même animation gardent chacune leur fiche.

### Scanner, présenter un QR et confirmer un passage

Dans une étape avec QR de lieu, Live demande l’accès à la caméra au moment du scan. Le repli par photo ou code suit les choix du parcours existant. Une lecture du QR de lieu lance le geste prévu par l’étape, puis Live affiche l’état correspondant à la confirmation serveur.

Dans un Passeport commerçant, l’habitant présente son QR personnel au commerçant habilité. Localeo Pro ouvre l’action à confirmer. Le reçu et le suivi de la participation reflètent le même passage. En cas de réponse incertaine, le parcours permet de relire l’état confirmé. Pour les QR personnels concernés par `LIVE-ARB-40`, une vérification par le verrouillage de l’appareil précède chaque affichage. Un refus ou un passage en arrière-plan garde le QR masqué. La couverture actuelle de cette exigence reste à qualifier. [Validation Pro](../epic-82-scan-qr-externe-localeo-pro/README.md) · [Exigence QR et écart connu](../epic-42-localeo-live/frontend-pwa.md#9-écarts-documentaires-à-confirmer)

### Consulter les avis et activer les alertes

Après la reprise, l’habitant peut ouvrir **Notifications** et consulter les messages auxquels sa participation rattachée lui donne accès. Les anciens avis reçus sur une autre installation restent dans le périmètre de cette installation. La récupération de la participation et l’autorisation des alertes sont deux gestes distincts.

L’habitant choisit **Activer les notifications**, confirme ses catégories et communes, puis accorde la permission système sur cette installation. Après confirmation de l’abonnement par Live, une alerte éligible s’affiche et son ouverture mène à l’objet exact après contrôle des droits. Un refus de permission laisse le centre consultable. Désactiver une catégorie arrête les futures alertes concernées sur cette installation. Un habitant qui conserve deux abonnements actifs peut recevoir l’événement sur chacun. [Messages et consentements E73](../epic-73-animation-et-ou-coffrets/modules-souscriptions-import-communication.md#7-messages-organisateur-live-et-web-push) · [Circuits des alertes](../../exploitation/batchs/reprendre-notifications-sortantes.md#localeo-live-installé-sur-un-téléphone)

## Premier essai sur TEST

Préparer un **Passeport commerçant en mode Visite sans achat**, publié et démarré, avec un commerce accepté et au moins deux passages restant à faire. Utiliser un jeu de données équivalent et une adresse de test contrôlée pour chaque plateforme. Le participant s’inscrit d’abord sur la PWA. Un testeur Pro dispose d’un autre téléphone pour le scan du QR personnel. Un organisateur TEST habilité peut envoyer un message de recette dont le bouton **Reprendre mon parcours** cible la participation. Rejouer le même parcours sur iPhone et Android. [Condition de visite du Passeport](../epic-56-validation-participation-commercants-animation/README.md#e56-evo-achat-passeport--condition-dachat-du-passeport-24-novembre-2026) · [Cas de recette métier E73](../epic-73-animation-et-ou-coffrets/recette-metier.md)

| Critère | Geste sur appareil | Preuve attendue |
| --- | --- | --- |
| **E90-01** | Installer les candidats signés depuis TestFlight et le canal interne Play, puis ouvrir Live. | Version installée, cible API TEST et entrée **Mon carnet** vérifiées. Tester aussi l’accès Web sur le même téléphone. |
| **E90-02** | Sur iPhone et Android, toucher le lien de l’e-mail de confirmation, ouvrir un QR d’inscription avec l’appareil photo puis ouvrir Live depuis la Marketplace. Rejouer chaque entrée app ouverte, app fermée et app absente. Vérifier aussi les QR Tombola sur place et Vitrines, un accès coffret depuis sa fiche Marketplace, les liens historiques concernés, un lien expiré et une deuxième ouverture. | Les entrées ouvrent directement la bonne destination dans l’app installée avec les réglages d’ouverture usuels. App absente, la même URL mène à cette destination dans la PWA actuelle. L’inscription garde son contexte, le coffret conserve son accès autorisé, la participation reste unique et un lien expiré donne une action de reprise. |
| **E90-03** | Récupérer par e-mail la participation inscrite dans le carnet PWA. Confirmer la sélection, puis mettre l’app à jour. | Le carnet de l’app contient la même participation et l’ajout est confirmé. La mise à jour conserve cet accès. Un rattachement partiel donne un moyen de reprendre. |
| **E90-04** | Présenter le QR de passage, scanner depuis Pro et confirmer. Avec une fixture de Chasse, tester aussi un QR de lieu et le repli sans caméra dans Live. | Progression et reçu portent sur la participation attendue, avec un seul passage compté. Tester le masquage du QR personnel en arrière-plan et après refus du déverrouillage. |
| **E90-05** | Autoriser la catégorie **Animations** et les alertes du téléphone. Envoyer un message avec **Reprendre mon parcours**, app en arrière-plan. Rejouer le contrôle avec permission refusée, puis avec la catégorie désactivée. | L’alerte système ouvre la participation attendue. Le centre affiche les avis autorisés après refus de permission. Une alerte suivante de la catégorie désactivée ne s’affiche pas sur cette installation. |

**E90-06 et E90-07** relèvent de la préparation de la version publique. Le périmètre des concours et conditions d’achat doit être qualifié par store. Les contenus de revue doivent permettre d’exercer les fonctions principales avec des données et des QR de démonstration. La publication se vérifie après approbation et mise à disposition dans les pays retenus. [Conditions de soumission](../../roadmap/a-faire/epic-90-localeo-live-app-store-google-play-backlog.md#qualification-pour-les-stores)

### Prérequis du premier essai

- Préparer une chaîne Android compatible avec le SDK de publication et une chaîne macOS/Xcode pour iOS. Sur le poste inspecté, Node répond en version 24.14.0 et le Java actif est en version 8. Aucun SDK Android n’a été trouvé dans les emplacements vérifiés. [Environnement Capacitor](https://capacitorjs.com/docs/v8/getting-started/environment-setup)
- Confirmer les identifiants et certificats des candidats TEST, les accès aux canaux de test et les téléphones. Associer les liens au domaine réellement émis dans les e-mails. Le profil de configuration prévoit `test-live.localeo.city` et `test-api.localeo.city`. La vérification HTTPS directe de Live TEST a échoué à la résolution DNS depuis le poste inspecté. [Configuration Live E73](../../exploitation/environnements/configurer-epic-73.md)
- Relever aussi l’hôte des QR d’accès et le lien effectivement présenté dans la Marketplace. Vérifier l’association iOS et Android de chaque hôte et des seules routes Live prévues pour la candidate signée. Recetter le repli sur la PWA et l’ouverture depuis Safari sur le domaine Marketplace. [Domaines associés iOS](https://developer.apple.com/documentation/xcode/supporting-associated-domains) · [Associations de sites Android](https://developer.android.com/training/app-links/configure-assetlinks)
- Préparer le canal d’e-mail TEST et relever les versions servies. Préparer les remises natives APNs et FCM, y compris pour le circuit des messages organisateurs utilisé comme témoin. [Remises Live et messages organisateurs](../../exploitation/batchs/reprendre-notifications-sortantes.md#localeo-live-installé-sur-un-téléphone)

## État des preuves au 12 décembre 2026

Dans Marketplace, dont le HEAD relevé est `1a9a4dd`, **42 tests Node existants** passent sur l’arbre local lu. Ils couvrent la récupération, le carnet, la réception du Web Push et l’ouverture qui suit. Les quatre fichiers exécutés sont `live-carnet-recovery.test.cjs`, `live-unified-carnet.test.cjs`, `live-push-received.test.cjs` et `live-push-navigation.test.cjs` sous `tests/security/`. Node signale un avertissement de type de module dans les sources Marketplace.

Le lanceur isolé de Marketplace termine **41 scénarios Playwright avec succès** au même HEAD, avec API simulées. Les suites `live-carnet-recovery.spec.cjs`, `live-participation-recovery.spec.cjs`, `live-passport-direct-validation.spec.cjs` et `live-push-received.spec.cjs` couvrent la reprise, l’ouverture du lien e-mail, la présentation du QR et la confirmation du passage, et l’actualisation des avis lors d’un événement Push simulé. Le rapport local se trouve dans `test-results/visual-runs/2026-12-12T17-41-10-597Z-5tVS7j/results.json` dans Marketplace. [Recettes navigateur isolées](../../exploitation/recette/marketplace/recettes-locales.md)

Un appel ciblé au résolveur `liveRootEntryPath` donne `/live/carnet` pour l’origine Web déclarée dans le profil TEST. Pour `https://localhost` et `capacitor://localhost`, il ne produit aucune entrée Live. Le candidat mobile doit choisir son entrée Live explicitement. L’appel vérifie le résolveur actuel en Node.

Pour la V0.2, **12 tests Node** des suites `live-entry-routing.test.cjs` et `live-carnet-recovery.test.cjs` passent. Ils vérifient notamment l’origine Live configurée, le transfert du QR d’inscription et la récupération Web. Les entrées Marketplace génériques utilisent déjà l’origine Live configurée. L’ouverture d’un coffret depuis sa fiche Marketplace repose aujourd’hui sur une navigation locale et un transfert temporaire dans le navigateur. La redirection Web historique d’une animation restitue la commune et la source. La conservation du contexte Vitrines sur ce chemin et le transfert du coffret vers l’app font partie de la recette E90-02.

L’inventaire hors ligne de la recette backend E73 classe **RM-05-03, RM-17-02, RM-18-03 et RM-18-04** comme partiels. Il fournit les gestes métier de référence. La recette physique et les envois réels restent à exécuter sur un jeu TEST autorisé. [Harnais de recette E73](../epic-73-animation-et-ou-coffrets/automatisation-recette.md)

Les contrôles sur appareils, les builds signés et les preuves de livraison restent à produire. Les données de recette doivent couvrir des identités distinctes, un passage réel avec Pro et les deux états de consentement. Les liens personnels, codes et QR utilisent des fixtures de TEST ou des accès contrôlés et sont masqués dans les rapports à partager.

## Impacts à traiter à la livraison

Le backend est propriétaire des accès, des états de participation et des confirmations de passage et de retrait. La conception doit préciser les associations de liens, les abonnements natifs et la coexistence des apps installées avec l’API Web. Vérifier le jeu de démonstration pour les parcours testés. Les guides [Commerçant](../../produit/formation/commercant/guide-quotidien-commercant.md) et [Animation](../../produit/formation/animation/guide-quotidien-animation.md) ont été revus pour les gestes de scan et de remise. Les actualiser si les gestes, libellés ou règles visibles changent.

La V0.2 couvre les parcours à présenter pour validation, avec la règle d’ouverture confirmée depuis les e-mails, QR et liens Live de la Marketplace. Le choix de la couverture publique des concours, les identités d’app, les comptes éditeur et le raccordement des alertes restent à instruire pour les phases qui en dépendent. [Cycle de validation](../../organisation/cycle-epic.md#spécifier)
