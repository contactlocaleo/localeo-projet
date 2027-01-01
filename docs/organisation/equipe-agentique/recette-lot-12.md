# LOT-12 · Exécution personnelle et reprise

[Programme](README.md) · [Critères](backlog.md#lot-12) · [Scénarios](missions.md) · [Routage et reprise du LOT-04](recette-lot-04.md) · [Cas FAM-EB-v1](../../../ateliers/ateliers-metier/retour-familles/2027-01-01/expression-besoin.md)

## Décision de recette

Le 1er janvier 2027, une commande réelle de la console personnelle a abouti avec Codex CLI sous Ubuntu. La direction peut préparer, confirmer et suivre une analyse prédéfinie de niveau N1. Un seul cas est qualifié, le contrôle du décompte fictif du LOT-05. Les mandats du portefeuille de démonstration restent simulés.

Le programme attribue l’architecture à **AG-13 Archéo — Architecte logiciel**, la conduite à **AG-01 Orkéo — Directeur des opérations IA**, les contrôles d’accès à **AG-20 Sécuréo — Expert sécurité** et la reprise à **AG-32 Opséo — Supervision technique**. Codex a réalisé l’essai. Ces quatre responsabilités ne correspondent pas à quatre agents exécutés pendant la recette.

## OA-12.1 · Matrice des capacités

| Capacité | Constat | Limite et décision |
|---|---|---|
| Accès personnel | Serveur Ubuntu sur `127.0.0.1:8767`, fichier d’ouverture privé renouvelé au démarrage, session dans le navigateur, hôte et origine contrôlés. | Compte système et navigateur réservés à la direction. Le fichier ou une session ouverte donnent accès. Aucun partage, transfert de port ou accès pour un tiers. |
| Moteur | `codex-cli 0.180.0` disponible dans `~/.local/bin`. [Exécution non interactive](https://developers.openai.com/codex/noninteractive/) avec `codex exec`, sortie structurée et mode éphémère. | Déclenchement manuel. Refus si version différente ou moteur absent. Une autre version nécessite une nouvelle qualification. |
| Compte | [Connexion ChatGPT](https://developers.openai.com/codex/auth/) vérifiée via [le serveur local de Codex](https://developers.openai.com/codex/app-server/), sans demander de jeton. L’exécution impose ChatGPT et le fournisseur OpenAI. | L’environnement transmis exclut les clés API. Aucun achat ni mécanisme de repli sur une clé. Ne pas changer de compte pendant un ordre. |
| Limites | À la préparation et à la confirmation, `account/read` et `account/rateLimits/read` ont signalé un compte personnel, une capacité disponible et aucun crédit supplémentaire. | Refus si le contrôle échoue, si une fenêtre est épuisée ou si le CLI signale des crédits disponibles. Contrôle ponctuel sans réservation de capacité. |
| Droits | Répertoire privé dédié, lecture seule côté modèle. Recherche web, shell, applications, plugins et sous-agents désactivés pour cet essai. Texte, options et schéma de réponse imposés. | Seule la demande fictive est fournie en entrée par la console. L’exécution nécessite une connexion au service OpenAI. Aucun accès aux clients, modification métier, ordre Git, déploiement ou envoi à un destinataire. |
| Continuité | SQLite et verrou de serveur par espace. Un ordre actif au maximum. Journal local et résultat comparé à la référence. | Aucun lancement programmé ni reprise de processus automatique. Le LOT-15 reste distinct. |

[Les règles de consommation de Codex](https://help.openai.com/en/articles/12642688-chatgpt-rate-card-for-plus-pro-and-business) prévoient une utilisation possible des crédits disponibles après épuisement des limites. Le contrôle préalable décrit l’état observé. Il ne garantit ni le coût final ni l’absence d’évolution du solde pendant l’appel. Aucune conclusion sur les usages partagés ou sans surveillance ne découle de cet essai.

## OA-12.2 · De la préparation à la preuve

1. **Préparer** vérifie le moteur et la capacité du compte, puis le fichier versionné du LOT-05. Le texte est une reformulation fixe du cas. Le fichier complet reste sur le poste. La console affiche la question, le périmètre, la branche, la révision, le répertoire et la version du CLI. Aucun appel de modèle à cette étape.
2. **Confirmer** exige une action explicite sur cette version dans les dix minutes. L’empreinte lie le mandat et ses droits, le texte, la branche, le commit, le fichier, le répertoire et son identité système, le compte, le CLI, les options et le schéma. Les contrôles sont refaits avant la réservation. Un changement de révision exige une nouvelle préparation.
3. **Réserver** inscrit une seule prise en charge en transaction avant de lancer le processus. Un second envoi du même ordre confirmé restitue son état. Un ordre remplacé est refusé. Aucun argument de commande ni répertoire ne provient du navigateur.
4. **Contrôler** exige une fin de tour reconnue et quatre valeurs typées. La console signale un écart si les valeurs diffèrent de la référence. Une sortie incertaine impose la vérification manuelle. L’empreinte locale du résultat lie la réservation, le contexte et les quatre valeurs. Elle sert au contrôle de cohérence, sans attester la facturation distante.

### Trace réelle minimisée

| Heure UTC | État lu dans SQLite | Constat |
|---|---|---|
| 18 h 22 min 14 s | À confirmer | Cas FAM-EB-v1, branche `docs/organisation-agentique-localeo`, révision `bc96860a2e53`. |
| 18 h 25 min 40 s | En cours | Une réservation, un départ supervisé depuis le navigateur Windows. |
| 18 h 25 min 45 s | Conforme | 8 passages, 7 réponses, 2 retours déclarés. Ces éléments ne prouvent pas une fidélité durable. Empreinte abrégée `22ff73141e6a`. |

Après réouverture, la même preuve et les trois événements restent visibles, y compris à 390 pixels de large. La relecture directe en lecture seule confirme une réservation, l’intégrité SQLite et la même empreinte recalculée. La base et le fichier d’ouverture sont en mode 0600, le dossier en 0700. Git les ignore. La console ne conserve dans son journal ni adresse de compte, ni jeton, ni sortie brute du CLI. Ce constat porte sur la console, sans audit des journaux internes du fournisseur.

## OA-12.3 · Contre-épreuves et reprise

Les **38 tests** ont réussi sous Ubuntu, dont 16 nouveaux dans `tests/test_orders.py`. Ils utilisent des dossiers temporaires, des comptes fictifs et des processus de test. L’unique appel de modèle de la recette est présenté séparément ci-dessus.

| Contrôle | Essai et résultat |
|---|---|
| CA-12.1 · M12 | Moteur absent, session refusée ou changée, clé API comme mode d’accès, fenêtre à 100 %, information obligatoire absente ou crédits disponibles. Aucun départ. Le maintien des avis d’experts inchangés reste couvert en simulation par le LOT-04. |
| CA-12.1 · M14 | Dans `test_expired_or_changed_input`, changement simulé du commit Git entre préparation et confirmation, puis dépassement des dix minutes. Mandat périmé, zéro appel. Source non qualifiée, espace remplacé ou permissions trop larges également refusés. |
| CA-12.1 · M20 | Confirmation sans session refusée avec HTTP 401. Origine étrangère refusée avec HTTP 403, même avec le témoin de session. Le mandat reste à confirmer. Ajout d’un texte, d’options, d’un chemin ou d’une action de déploiement refusé. |
| CA-12.2 · M14 | Huit confirmations concurrentes avec le moteur de test, une seule invocation. Réouverture de la base et nouvelle présentation de la confirmation, même preuve et aucun nouvel appel. |
| CA-12.2 · M17 | Coupure simulée après réservation. Au redémarrage, état **À vérifier**, une seule réservation et zéro relance. Arrêt volontaire et dépassement de délai vérifiés sur un vrai processus factice. Une réponse tardive après arrêt ne vaut pas succès. |
| CA-12.2 · Incident | Un échec bloque le nouvel ordre. L’attestation explicite de vérification permet de clore sans rejouer. Un résultat hors contrat est rejeté et un écart de décompte valide reste visible. |

Un autre intervenant Codex a rendu un avis favorable sur pièces pour CA-12.1 et CA-12.2 dans ce périmètre. Il a demandé de rendre explicites les preuves du changement de révision et du refus opposé à un tiers. Elles figurent dans les lignes M14 et M20. Il n’a pas réexécuté les tests. L’arrêt d’une génération distante et une exécution unique chez le fournisseur ne sont pas garantis.

## Reprendre sur le mini-PC

Le code et le mode d’emploi se trouvent dans `localeo-ai`, branche `feat/lot-12-execution-personnelle`, [commit `a6e465d`](https://github.com/contactlocaleo/localeo-ai/commit/a6e465d059117280d9a10154f4ce231722d77714) issu de `a2a924d`. Dans Ubuntu, depuis ce dépôt, exécuter `python3 -B -m unittest discover -s tests -v` pour les contrôles hors ligne. Pour ouvrir le mode personnel, utiliser `python3 -B app.py --personnel` avec l’environnement Node du CLI, puis le fichier privé `var/personnel/ouvrir.html`. Le serveur par défaut sur 8765 reste la démonstration. La base personnelle `var/personnel/ordres.sqlite3` est indépendante.

- Après perte du navigateur, rouvrir le fichier et actualiser le journal. Fermer l’onglet seul ne demande aucun arrêt.
- Pour interrompre, utiliser **Demander l’arrêt**. L’adaptateur tente d’arrêter le groupe de processus local. Il applique également un délai de 100 secondes. La transmission au service peut déjà avoir eu lieu.
- Si l’état est **À vérifier**, comparer la référence du mandat et les heures, vérifier les processus liés au répertoire de travail et consulter l’usage du compte. En cas de doute, garder le blocage. Une fois le contrôle effectué, attester la vérification puis choisir **Clore sans rejouer**. Une nouvelle tentative nécessite une autre préparation et une autre confirmation.
- Ne pas élargir le résultat à une mission libre, au fonctionnement permanent ou aux opérations de production. Une nouvelle capacité demande sa propre qualification.
