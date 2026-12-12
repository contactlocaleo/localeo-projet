# Formation et livraison des correctifs Marketplace

Mise a jour : 7 septembre 2026. Perimetre : MARKET-001 a MARKET-010.

## Consignes pour le support et la formation

- MARKET-001 / MARKET-005 : Analytics est suspendu dans le code. Accepter les cookies ou modifier un flag ne reactive pas Google. Le retrait est synchronise entre onglets ; les cookies applicatifs sont conserves. Toute reactivation exige une revue et une recette reseau des routes sensibles, y compris les emissions automatiques du fournisseur.
- MARKET-002 / MARKET-003 : seul un statut d'achat confirme par le backend permet d'annoncer le succes. En attente, erreur reseau ou acces perdu : verifier la commande existante, ne pas demander un second paiement. Une URL, une session Stripe marquee payee ou un ancien ecran ne sont pas une preuve du statut local. La mise en file d'un email ne prouve pas sa livraison.
- MARKET-002 : l'acces de retour est conserve dans l'onglet d'origine pendant au plus 24 heures apres creation de l'achat. Il ne donne ni gestion, ni activation, ni QR. En cas de perte d'onglet, utiliser les liens de gestion recus par email ou la procedure support existante. Effacer le navigateur ne revoque pas une copie du jeton : la revocation serveur utilise checkout_request.return_access_revoked. Ne jamais collecter un jeton dans un ticket.
- MARKET-007 : apres une reponse perdue, le formulaire fige les champs et permet de reprendre la meme demande. Ne pas conseiller de changer d'email pour contourner cette attente. La meme cle et le meme contenu restituent le meme participant et le meme acces, sans nouvel email, pendant 24 heures. Une modification de contenu avec cette cle est refusee. Une expiration ou revocation de l'acces reste bloquante.
- MARKET-008 : une animation disparue du catalogue peut rester accessible au participant disposant d'un jeton valide. Les etats annule, cloture ou archive sont explicites ; ils ne rouvrent ni les inscriptions ni les droits de validation.
- MARKET-009 : les conditions Pro sont chargees depuis le backend, meme sans solde ou session credit. Lorsque requises, le client doit lire la version courante et cocher explicitement son acceptation. Une erreur de chargement bloque l'achat. Conserver le flag credit desactive jusqu'a validation de la recette complete avec et sans credit.
- MARKET-010 : une commande contient de 1 a 1000 coffrets entiers. Ne pas contourner ce plafond par un appel API. Toute commande historique hors borne doit etre rapprochee par les responsables metier avant migration, sans modification automatique de l'historique financier.

## Preparation de la livraison coordonnee

1. Figer les deux revisions a livrer, leurs artefacts et la configuration cible. D'autres changements ANIM/PRO evoluent dans le backend partage : les seuls commits MARKET ne valident pas automatiquement ces changements.
2. Controler les dependances et les alertes de securite actuelles selon le processus autorise. Le controle externe npm n'a pas ete execute : l'envoi des noms et versions attend une autorisation explicite.
3. Executer le diagnostic commente dans sql/v224_quantite_achat_bornee.sql sur la cible selon la procedure d'exploitation. Si des achats hors borne existent, suspendre la migration et les rapprocher. Appliquer la migration par le mecanisme habituel et verifier que ck_achats_coffret_quantite_bornee est validee. Aucun schema reel n'a ete migre pendant cette correction.
4. Publier le backend compatible puis le client dans une fenetre coordonnee. MARKET-004 supprime les anciens appels par query pour initialiser le paiement et consulter le detail QR : recenser les autres consommateurs avant bascule. Si leur bascule ne peut etre garantie, suspendre la livraison. Aucun fallback silencieux n'est prevu.
5. Verifier les preflights CORS pour Content-Type, Idempotency-Key, X-Payment-Return-Token, X-Checkout-Session, X-QR-Token et les headers credit/Live utilises. Interdire la journalisation des corps et headers sensibles dans le proxy et l'APM ; appliquer la retention aux anciennes traces contenant des query, sans les exporter.
6. MARKET-006 : controler la destination API publique finale et la liste exacte des cles exposees. Priorite : processus, .env.MODE.local, .env.MODE, .env.local, .env. Le serveur Node utilise son processus ; configurer explicitement celui-ci. Le parseur lit des valeurs litterales, sans substitution. La commande node scripts/write-app-config.cjs production --check n'ecrit pas de fichier et ne remplace pas la verification de la destination cible.
7. Livrer les assets et la CSP de MARKET-001, desactiver tout tag injecte par l'hebergeur, recharger les anciens onglets et verifier la version servie et les caches. Une ancienne page ouverte ne recoit pas retroactivement le correctif.
8. Effectuer la recette ci-dessous sur l'environnement cible avec des donnees de test et les prestataires en mode test. Ne declarer le GO qu'avec les preuves de schema, versions, configuration et parcours reels.

## Recette de la version servie

### Champs du retour de paiement

`GET /public/gestion-achats/paiements/retour/{achat_id}` renvoie désormais
`montant` (total de l'achat en euros), `email_acheteur`, `date_paiement` et
`duree_validite_jours` attendus par les confirmations particulier et Pro.
L'ancienne projection omettait ces champs, provoquant les mentions « non disponible ».
Le nom et la durée proviennent en priorité du snapshot d'achat, avec repli sur
le coffret pour les achats sans snapshot. La durée commence à l'activation ;
aucune date d'expiration n'est déduite de la date de paiement.
Le jeton de retour, la vérification d'appartenance de la session Checkout et
`Cache-Control: no-store` sont conservés. Aucun jeton de gestion ou QR n'est exposé.
Le statut local reste seul décisif pour afficher le paiement comme confirmé.
Correction backend uniquement : aucune migration ni modification marketplace requise.

### Presentation du recapitulatif PDF d'achat

Le recu et le justificatif BUM generes (y compris la piece jointe email) utilisent
un rendu ReportLab avec polices Unicode integrees et logo Localeo embarque.
Le coffret, la ville, la quantite, le montant et les experiences proviennent du
snapshot d'achat ; aucun catalogue courant ni image distante n'est consulte.
Les paragraphes BUM du snapshot sont integralement conserves sur les pages de
conditions. L'empreinte n'est plus imprimee, mais reste enregistree dans le
snapshot et le document pour les controles internes. Aucune revalidation BUM
ni migration n'est necessaire. Les pieces jointes deja envoyees restent telles
qu'elles ont ete emises ; le nouveau rendu s'applique aux prochaines generations.

### Reprise de la mention BUM du 10 septembre 2026

La migration `v227_mention_marketplace_bum.sql` remplace uniquement la mention
avant achat de la politique active et recalcule son empreinte. Elle conserve
la version et le statut de politique, les metadonnees d'approbation, les regles,
le justificatif d'acquisition et les qualifications des coffrets. Le trigger
existant demande une reevaluation de la disponibilite, sans requalification BUM.
Le script d'initialisation `activate_bum_policy_2026_02.py` utilise le meme texte.

Reprise appliquee sur test le 10 septembre 2026 : `BUM_POLICY_2026_02` reste
`ACTIVE`, les 12 qualifications existantes sont identiques avant/apres et
le wording marketplace reste valide. La migration est inscrite au registre SQL.
Production non modifiee.

### Diagnostic et correction CORS

Le preflight de test accepte `content-type,idempotency-key` mais renvoie 400
`Disallowed CORS headers` avec `x-payment-return-token`. L'origine marketplace
est deja autorisee ; la liste de headers configuree sur le serveur est ancienne.
Le backend conserve desormais les headers applicatifs de `DEFAULT_CORS_HEADERS`
et ajoute ceux de `LOCALEO_CORS_ALLOW_HEADERS` (dedoublonnage insensible a la casse).
Les origines, methodes et controles d'acces des routes restent configures comme avant.

Avant de deployer le correctif, un correctif de configuration consiste a ajouter
`X-Payment-Return-Token,X-Checkout-Session,X-QR-Token,X-Localeo-Credit-Session`
a la valeur existante de `LOCALEO_CORS_ALLOW_HEADERS`, puis redemarrer l'API.
Verifier un OPTIONS avec `Origin: https://test-marketplace.localeo.city`,
`Access-Control-Request-Method: POST` et
`Access-Control-Request-Headers: content-type,idempotency-key,x-payment-return-token` :
200 attendu. Ce controle ne cree ni achat ni paiement.

- Consentement ancien puis retrait dans deux onglets ; navigation directe et SPA sur les liens sensibles : aucune requete Google ni fuite de sentinelle dans les traces.
- Achat particulier, Pro sans credit, Pro avec credit partiel et integral : verification backend, attente webhook puis confirmation, echec, erreur reseau et acces expire. Le succes ne doit jamais provenir de l'URL ou du cache. Verifier aussi la livraison effective des emails via le dispositif de recette.
- Inspection reseau : paiement en JSON, detail QR en header ; un token de retour ne permet aucune operation de gestion. Rejeu avec mauvais token refuse.
- Inscription : couper la reponse, reprendre sans changer le formulaire ; une seule inscription et un seul email. Tester deux requetes simultanees et un contenu different avec la meme cle.
- Animation hors catalogue ou abonnement termine : le participant autorise conserve son affichage ; token invalide refuse ; aucune inscription nouvelle ni validation indue.
- Conditions Pro : aucune case pre-cochee ; acceptation version courante obligatoire si requise, y compris sans session credit. Versions perimees refusees avant effets.
- Quantites 0, -1, 1.5 et 1001 refusees avant paiement ; 1 et 1000 admises par la validation. Verification SQL de la contrainte appliquee.

## Repli et surveillance

Conserver le couple de versions precedent et les sauvegardes selon la procedure d'exploitation. Un repli doit etre coordonne : l'ancien client en query n'est pas compatible avec le nouveau contrat JSON. Ne pas rouvrir un ancien parcours exposant les P0 ; suspendre le parcours concerne si le couple corrige ne peut etre servi. Ne pas supprimer automatiquement une contrainte ou modifier les achats pour faire passer une migration. Surveiller les erreurs de retour paiement, les reprises en conflit, les echecs webhook et les emails en attente sans journaliser les capacites.

## Tests reproductibles

Dans Marketplace : npm test (securite et Playwright, scenarios MARKET inclus), npm run test:server, npm run lint, npm run build. Le navigateur de test utilise des reponses simulees : il ne prouve pas la configuration du prestataire deploye. Le contrat API extrait se trouve dans [corrections-marketplace-2026-09-06.openapi.json](../../../specifications/corrections-marketplace-2026-09-06.openapi.json).

Depuis le backend, utiliser le lanceur courant pour les tests sans base externe :

~~~console
python scripts/validation/test_isolated.py tests/security tests/application/services/test_participants_animation.py -q
~~~

Les anciens lanceurs MARKET sont conservés dans scripts/archives pour la trace de la campagne de septembre. Les intégrations courantes utilisent deux contrats PostgreSQL distincts ; préparer des instances jetables conformes aux workflows tests.yml et animation-audit.yml avant ces commandes :

~~~powershell
# Contrat audit/sécurité : instance locale jetable, utilisateur et base réservés.
# Cette variable ne doit pas détourner la première campagne vers une base Animation.
Remove-Item Env:ANIMATION_TEST_DATABASE_URL -ErrorAction SilentlyContinue
python scripts/validation/test_isolated.py tests/security tests/application/services/test_participants_animation.py -q --postgres-test-url postgresql+psycopg://audit_test@127.0.0.1:55437/localeo_audit_test
# Contrat Animation : instance jetable distincte anim_test, port 55439,
# base anim_remediation_test ; la variable de connexion est fixée par le runner.
python scripts/validation/run_animation_audit_tests.py tests/security/test_animation_finance_tenant.py tests/security/test_animation_validation_concurrency.py tests/security/test_animation_creation_atomicity.py -q -p no:cacheprovider
~~~

La première commande PostgreSQL ne remplace pas les trois tests Animation : ceux-ci relèvent du second runner. Sous Windows, le wrapper commerçant de la campagne Animation apporte une adaptation asyncio et vérifie un répertoire de cluster spécifique ; consulter sa procédure et ne pas le pointer vers une instance inconnue. Ces commandes documentent les outils actuels et ne constituent pas une nouvelle preuve d'exécution de la campagne historique.
