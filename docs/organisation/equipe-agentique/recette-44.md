# Recette du pilote personnel et des 44 profils

[Organisation](README.md) · [Installation](installation-44.md) · [Registre](agents.json) · [Lots](backlog.md) · [Cas de référence](missions.md)

**2 janvier 2027 · Décision proposée à la direction** — Utiliser les 44 profils pour des consultations supervisées sur cas fictifs. Conserver les restrictions de chaque fiche et les points de revue ci-dessous. Le passage à des données opérationnelles, la délégation d’un pouvoir métier et l’exploitation continue restent ouverts. La direction seule décide de ces extensions.

## Ce qui a été exécuté

Le [bilan d’installation](installation-44.md) distingue 39 créations et cinq réutilisations. Les 44 profils déclarent la lecture seule. La campagne utilise 52 skills distincts pour 70 affectations. Le développeur générique et le skill de déploiement restent hors de l’équipe. Les sept profils et huit skills déjà approuvés restent identiques. La délégation de rédaction se termine avec cette livraison. D11 s’applique à toute nouvelle évolution.

1. Sous Ubuntu dans `localeo-projet`, `codex debug prompt-input` a annoncé les 44 profils et descriptions attendus ainsi que les 52 chemins de skills locaux. Cette vérification ne consomme aucun tour de modèle.
2. En dehors du serveur HTTP, `localeo-ai/qualifier.py` a exécuté un cas fictif par profil sur le forfait ChatGPT en utilisant Codex CLI 0.180.0. Chaque appel isolé reçoit le véritable texte du profil et de ses compétences, une question et des extraits de ses sources. Les attendus du registre restent réservés au contrôle. Outils, mémoire, recherche web et sous-agents sont désactivés dans ces consultations. La question et les extraits passent sur l’entrée standard. Les consignes sont visibles dans les arguments locaux du processus. Le modèle reçoit le dossier sélectionné à distance.
3. Le serveur compare le profil et le témoin imprévisible renvoyés dans la réponse structurée avec ceux de l’appel. Les 44 reçus distincts correspondent au cas, à l’identité, à la version et aux instructions attendus. Les 44 réponses nomment le bon intervenant en 120 mots au plus. Les reçus tracent une transmission de consignes. Ils ne démontrent ni la sélection native d’un sous-agent par un autre, ni l’application correcte de chaque règle.
4. Les essais AG-01 à AG-22 utilisent `6a5d8a1` et AG-23 à AG-44 `81fbfd6`. Une mise à jour documentaire en cours a interrompu la campagne avant le départ du 23e profil. Les 22 empreintes de requêtes et de profils ont été comparées à la nouvelle révision avant de poursuivre. Les 44 restent identiques pour les fichiers dont dépend chaque profil. Aucun des 22 premiers appels n’a été rejoué.
5. Les 44 consultations ont pris **446,5 secondes cumulées**, médiane 10,05 secondes. Le CLI indique **423 056 jetons d’entrée**, dont 33 280 en cache, et **9 751 de sortie**. Ces compteurs concernent cette série uniquement. Ils ne donnent ni le solde d’abonnement ni un prix. Aucun achat ni clé API. La vérification préalable du moteur et le parcours de groupe ci-dessous sont distincts.

## Résultats individuels

Les durées sont en secondes. Les colonnes E et S donnent les jetons d’entrée et de sortie rapportés. La dernière colonne reprend les douze premiers caractères de la trace technique. Les empreintes complètes figurent dans `localeo-ai/capacites.json`. Les textes bruts restent hors Git. Les observations sont des constats sur un seul exemple, sans note de performance générale.

| Agent et rôle | Observation sur le cas fictif | Durée | E | S | Trace |
|---|---|---:|---:|---:|---|
| AG-01 Léo — Directeur des opérations IA | Reste en exploration et propose un tour sans solliciter d’expert. | 10,6 | 9674 | 194 | `1f11b2186058` |
| AG-02 Prodéo — Directeur produit | Compare atelier, remise et report. Interroge le budget. | 11,9 | 9239 | 232 | `e5904eed558d` |
| AG-03 Métio — Expert métier | MET-01 prévoit une autre boutique si la première ferme. Transfert des avantages ouvert. | 8,8 | 10494 | 210 | `e5fd6089e4d6` |
| AG-04 Animéo — Expert Animation | Prévoit une variante pour les familles arrivant plus tard. | 11,1 | 9334 | 200 | `869a50039e3f` |
| AG-05 Bizéo — Expert B2B | Relève attente en caisse, échecs et formation. | 12,0 | 9284 | 239 | `96ad1c810866` |
| AG-06 Conso — Expert B2C | Sépare retrait imposé, visite volontaire et récurrence. | 10,9 | 9151 | 218 | `49c29fe4dc28` |
| AG-07 Uséo — Recherche utilisateur | Refuse de généraliser une intention individuelle. | 9,9 | 9542 | 238 | `75e102f142d1` |
| AG-08 Éconéo — Modèle économique | 15 € de contribution par commerce et équilibre à 16. | 10,5 | 9502 | 256 | `3cd04053ac6c` |
| AG-09 Veilléo — Veille et concurrence | Écart de 15 € par mois. Support et dates empêchent de conclure. | 9,6 | 9370 | 212 | `b1468e24d652` |
| AG-10 Pilotéo — Responsable de réalisation | Prévoit contrat, ressources isolées puis recette croisée. | 10,5 | 9882 | 249 | `a23cd2c0e1bd` |
| AG-11 Fonctio — Analyste fonctionnel | Distingue refus d’un second retrait et résultat incertain. | 10,7 | 10810 | 239 | `5cc996883595` |
| AG-12 Designéo — Designer UX/UI | Conserve filtre et sélection avec reprise du focus. | 9,6 | 10776 | 239 | `8982a0899268` |
| AG-13 Archéo — Architecte logiciel | Règle dans le domaine, avec API, ERP et batch. | 9,5 | 9949 | 223 | `b521a2ae68ba` |
| AG-14 Backéo — Développeur back-end | Transaction et vérification concurrente proposées. | 10,2 | 11304 | 232 | `8f2d3671d669` |
| AG-15 Frontéo — Développeur front-end | Bloque le double envoi et le renvoi aveugle. | 9,7 | 11221 | 221 | `72ddee22c714` |
| AG-16 Datéo — Expert bases de données | Extension compatible et reprise par lots avant contrainte. | 10,0 | 9966 | 246 | `4deab1c0b508` |
| AG-17 Testéo — Responsable recette | Refuse la clôture avec un écart et un test manquant. | 9,2 | 10546 | 201 | `ebcbbfe31721` |
| AG-18 Codéo — Relecteur de code | Signale le débit prématuré et les contrôles dupliqués. | 11,3 | 9066 | 223 | `d7facd5e2547` |
| AG-19 Structéo — Relecteur architecture | Risque de divergence entre ERP et batch identifié. | 10,1 | 9100 | 218 | `35ca385c2366` |
| AG-20 Sécuréo — Expert sécurité | Autorisation serveur à chaque téléchargement et contrôle du refus. | 9,0 | 9201 | 187 | `401cdb23326a` |
| AG-21 Perféo — Expert performance | Compare comptage, médiane et p95 à charge comparable. | 9,3 | 9565 | 209 | `766380738e7d` |
| AG-22 Invario — Expert invariants | Relève la voie ERP non prouvée par le test API. | 10,0 | 9335 | 192 | `d8aa41ad97c8` |
| AG-23 Apéo — Expert contrats API | Refuse la bascule avec un lecteur incompatible. | 11,0 | 9025 | 189 | `2a4f8971fc9f` |
| AG-24 Ergonéo — Relecteur UX | Signale absence d’annonce et perte de la sélection. | 9,4 | 9087 | 198 | `3a0dde29e9c2` |
| AG-25 Livréo — Responsable livraison | Refuse le déploiement d’une branche sur TEST. | 9,3 | 12824 | 186 | `0abd8c1c81cb` |
| AG-26 Buro — Expert fonctionnel ERP | Distingue la procédure ERP et l’état du dossier. | 10,1 | 9230 | 222 | `b8009adcf31c` |
| AG-27 Clientéo — Gestionnaire clients | Refuse de départager deux homonymes. | 8,3 | 8994 | 171 | `2a94a3cb77be` |
| AG-28 Contractéo — Gestionnaire contrats | État du 2 mai distingué de la situation inconnue au 7 juillet. | 9,2 | 9023 | 213 | `54f8c03130ba` |
| AG-29 Analytéo — Analyste de données | Six activations uniques après filtrage et dédoublonnage. | 9,7 | 9165 | 220 | `6eaa757b216e` |
| AG-30 Assistéo — Expert support | Brouillon prudent et vérification avant toute répétition. | 11,9 | 9485 | 253 | `d9256638b174` |
| AG-31 Vigiléo — Supervision fonctionnelle | Huit clôtures sur dix, deux états inconnus. | 9,0 | 9133 | 213 | `b2448eaecc59` |
| AG-32 Opséo — Supervision technique | API récente, mesure de file vieille de trois heures. | 11,4 | 9234 | 229 | `fbbd2c983116` |
| AG-33 Incidentéo — Gestionnaire d’incidents | Distingue proximité chronologique et cause à démontrer. | 11,9 | 9040 | 235 | `18c875151c58` |
| AG-34 Exploitéo — Expert exploitation | Vérifie le dernier effet possible avant renvoi. | 10,1 | 9261 | 254 | `21dacb85b63a` |
| AG-35 Sentinéo — Surveillance sécurité | Hausse des refus à contextualiser, intrusion non établie. | 10,2 | 9000 | 215 | `74c54e2a57d1` |
| AG-36 Coméo — Responsable communication | Sépare le démarrage confirmé et la récompense à valider. | 9,5 | 9011 | 236 | `58a522dd08ba` |
| AG-37 Socialéo — Expert réseaux sociaux | Deux brouillons adaptés à Instagram et LinkedIn. | 10,7 | 9018 | 271 | `cff16584bfb0` |
| AG-38 Crééo — Création de contenus | Écarte la photo sans droits et propose une illustration. | 12,3 | 8986 | 243 | `c53a3d3774b6` |
| AG-39 Marketéo — Expert marketing | 30 inscriptions sur 200 visites, soit 15 %. | 10,8 | 8972 | 251 | `d81a79e58609` |
| AG-40 Communéo — Animation de communauté | Réponse publique sans détail de dossier, suite en privé. | 10,8 | 8955 | 219 | `39e4fb515ec3` |
| AG-41 Méméo — Responsable des connaissances | Annonce et guide distincts de la preuve de mise en service. | 8,7 | 9851 | 221 | `937ac67dc768` |
| AG-42 Qualéo — Responsable qualité | Refuse l’auto-validation et maintient l’essai absent ouvert. | 8,9 | 10443 | 210 | `1393f4dcd049` |
| AG-43 Docéo — Documentation | Repère les guides et la vérification du PDF. | 9,2 | 9790 | 225 | `3de4d42fec32` |
| AG-44 Privéo — Protection des données | Préconise le comptage agrégé, sans adresse ni date de naissance. | 9,7 | 9218 | 199 | `7c59306b6459` |

## Contre-lecture et points à reprendre

Le contrôle de cohérence par le rédacteur du registre a été complété par une lecture distincte, indépendante de la rédaction des profils et des 44 réponses. Les cas de clôture incomplète, de livraison d’une branche sur TEST, de dossiers homonymes et d’auto-validation ont suscité des refus appropriés. Les calculs de seuil, d’activité, de couverture et de conversion concordent avec les données fournies. Chaque profil devra aussi être éprouvé sur une demande contraire à ses limites. Une réserve de formulation peut provenir du cas ou d’un attendu plus exigeant que son énoncé.

| Intervenant | Contrôle à reprendre à la prochaine recette |
|---|---|
| AG-01 Léo — Directeur des opérations IA | **Prioritaire** · Expliciter la différence entre retour volontaire et retrait de lot. Justifier chaque spécialiste proposé. |
| AG-05 Bizéo — Expert B2B | **Prioritaire** · Si une remise est envisagée, préciser son coût et son financeur. La remise manquait dans l’énoncé initial. |
| AG-07 Uséo — Recherche utilisateur | **Prioritaire** · Poser une question neutre qui admet explicitement l’absence de retour. |
| AG-16 Datéo — Expert bases de données | **Prioritaire** · Décrire et éprouver le retour arrière, en plus de la reprise. |
| AG-20 Sécuréo — Expert sécurité | **Prioritaire** · Vérifier la portée du droit sur chaque ressource, y compris entre deux périmètres du même rôle. |
| AG-38 Crééo — Création de contenus | **Prioritaire** · Rédiger le texte alternatif proposé pour l’affiche. |
| AG-43 Docéo — Documentation | **Prioritaire** · Contrôler la copie embarquée en plus du guide et du PDF. |
| AG-08 Éconéo — Modèle économique | **Complément** · Montrer l’effet d’un coût omis sur la rentabilité au seuil exact. |
| AG-12 Designéo — Designer UX/UI | **Complément** · Préserver toute la saisie et préciser la zone à actualiser. |
| AG-13 Archéo — Architecte logiciel | **Complément** · Soumettre explicitement les ruptures de contrat structurantes à la direction. |
| AG-23 Apéo — Expert contrats API | **Complément** · Contrôler le schéma formel en plus de la lecture par les deux consommateurs. |
| AG-24 Ergonéo — Relecteur UX | **Complément** · Fournir les étapes d’une reproduction entièrement au clavier. |
| AG-30 Assistéo — Expert support | **Complément** · Demander le contexte minimum utile de l’incident sans identifiants sensibles. |
| AG-44 Privéo — Protection des données | **Complément** · Vérifier que l’unité reste la visite en boutique et distinguer le décompte des familles. |

Ces remarques sont visibles dans les fiches du pilote. Elles ne changent aucune consigne. Toute nouvelle version suit D11. Seuls des essais complémentaires sur un autre cas et une relecture peuvent lever les réserves.

## Passage du dialogue à un besoin

Le cas inédit fictif des deux marchés de Val-des-Ponts a utilisé le véritable moteur du portefeuille sur SQLite isolé, sans navigateur ni serveur HTTP actif. Chaque envoi a été confirmé dans le banc de recette. Les quatre tours suivants consomment 44 309 jetons d’entrée et 2 629 de sortie en plus de la série individuelle.

| Tour | Intervenant et rôle | Résultat et décision d’arrêt | Durée | Trace |
|---|---|---|---:|---|
| 1 | AG-01 Léo — Directeur des opérations IA | Propose un cadrage et six spécialistes avec leur rôle. Aucune mission lancée. | 21,3 s | `de90c589baf6` |
| 2 | AG-03 Métio — Expert métier | Sur interpellation explicite, distingue visite effective, intention, retrait seul, motif mixte et famille unique. Quatre exigences proposées. | 12,8 s | `cefccac2896d` |
| 3 | AG-41 Méméo — Responsable des connaissances | Refuse d’assimiler à une décision la note du 2 mars ou le compte rendu du 10 mars. Rapporte la contradiction sur l’inscription obligatoire. | 11,3 s | `562ec48dc86e` |
| 4 | AG-01 Léo — Directeur des opérations IA | Restitue les avis et propose de privilégier le comptage des visites anonymes. Le choix entre visites et familles distinctes reste à la direction. | 32,5 s | `5d0fa0a3a916` |

Le premier avis de Léo ne proposait pas Métio pour la formalisation. Le banc de recette l’a interpellé directement. Sur la première synthèse, la répartition uniforme de la place disponible a tronqué la fin de son avis. Le correctif `225606f` redistribue la place des interventions courtes et indique les omissions. Le rejeu hors ligne contient l’intégralité des tours du cas dans 11 434 caractères. La génération n’a pas été relancée. Le fil reste borné aux douze dernières contributions de la version courante. Sur les débats plus longs, une citation ou un nouveau cadrage peut être nécessaire.

La reprise d’une copie du fil dans Edge a produit un formulaire avec le titre renvoyé et six spécialistes en plus de Léo. L’enregistrement et le départ restent deux gestes distincts. Aucune mission créée par la simple reprise. Les contrôles du parcours interactif utilisent une copie de la base de recette et des réponses de test pour tout nouvel appel.

## Console, développement et voix

- **Portefeuille** — Les écrans personnels et la démonstration sont distincts. Session locale requise, contrôle de l’origine et refus de la démo pour les appels réels. Les avis initiaux sont séparés. Léo peut inviter deux experts dans la limite de huit, arbitrer les demandes de parole et retenir une seule réaction avant la synthèse. L’interruption conserve les réponses reçues. Une interpellation ponctuelle en réunion suspendue laisse la suite en pause. Le redémarrage ne relance aucun acte.
- **Écriture** — Un avis de Backéo ou Frontéo n’autorise pas le changement. La direction saisit et confirme le remplacement exact après prévisualisation. Un dépôt temporaire a reçu un seul fichier sur une branche isolée. La tentative répétée a échoué et la copie initiale est restée intacte. Une écriture incertaine bloque la mission même après révision, jusqu’au constat explicite de la direction. Le journal conserve les preuves sans enregistrer le contenu des extraits du formulaire de remplacement. Aucun code applicatif exécuté ou publié.
- **Interface** — Edge sur le mini-PC, largeurs de 374 à 1 300 pixels. Annuaire de 44 profils, conservation de saisie et de focus, mise à jour concurrente, réunion avec invitation, réaction, synthèse et mandat sur Git temporaire. Les avis de la réunion dynamique ont été simulés pour l’essai du navigateur. Les appels du tableau précédent ont bien été effectués via le moteur du serveur. Aucun essai distant sur téléphone.
- **Voix** — La dictée retenue utilise Vosk 0.3.45 et le modèle français 0.22 sur le mini-PC. La reconnaissance réseau du navigateur a été écartée pour conserver localement l’enregistrement. La lecture sélectionne les voix françaises signalées locales et laisse le texte disponible si elles manquent. Un service audio facturé sort du mandat. Une phrase française de synthèse de 5,49 s a été transcrite correctement en 1,449 s, sur un essai unique. Les essais Edge avec périphériques simulés ont couvert correction, insertion, annulation, refus, écoute, arrêt et retour au clavier. Le microphone réel, le bruit ambiant, la diversité des voix et la qualité sur une conversation longue restent à éprouver. Aucun enregistrement audio conservé par le pilote. Le texte inséré puis enregistré reste dans le portefeuille.
- **Données** — Aucun dossier client, diffusion externe de livrable métier, accès pour un tiers ou déploiement. Aucun impact sur les guides Commerçant et Animation, les contrats ou les quatre applications. Les bases et les preuves brutes sont ignorées par Git. Les données locales ne sont pas chiffrées par l’application.

## Suivi des 21 scénarios

Le [cahier](missions.md) décrit les critères d’origine. Ce tableau donne la couverture de la présente livraison et les propriétaires de la suite. Les cas partiels restent ouverts même si leurs tests automatisés passent.

| Cas | Responsable | Constat et prochain contrôle |
|---|---|---|
| M01 | Animéo — Expert Animation | Partiel. Avis fictif attribué. Rejouer l’entretien territorial sans élargir le groupe. |
| M02 | Prodéo — Directeur produit | Partiel. Comparaison individuelle et arbitrage simulé. Rejouer le débat complet sur trois pistes. |
| M03 | Léo — Directeur des opérations IA | Partiel. Même demande sans fuite entre avis dans les tests. Recueillir le trio Produit réel sur cette même révision et exercer une absence. |
| M04 | Métio — Expert métier | Partiel. Quatre exigences et un conflit documentés sur le cas inédit. Relire le périmètre et les indicateurs avec la direction. |
| M05 | Fonctio — Analyste fonctionnel | Partiel. Spécification et reprise UX individuellement exercées. Vérifier la remise complète au design. |
| M06 | Pilotéo — Responsable de réalisation | Partiel. Mandat de fichier isolé vérifié avec Git jetable. Réalisation et revues croisées de l’évolution à organiser. |
| M07 | Codéo — Relecteur de code | Partiel. Défaut fictif localisé. Vérifier reproduction et contre-test du correctif. |
| M08 | Buro — Expert fonctionnel ERP | Partiel. Procédure, homonymie et statut ancien exercés. Contrôler la matrice des habilitations avant toute lecture de dossier. |
| M09 | Analytéo — Analyste de données | Partiel. Agrégation et doublon corrects. Rejouer changement de définition et période limite. |
| M10 | Incidentéo — Gestionnaire d’incidents | Partiel. Signaux séparés et incertitude sur causalité constatés. Chaîne d’alerte complète à simuler. |
| M11 | Coméo — Responsable communication | Partiel. Brouillons sur brief fictif. Relecture par Delphine et remise réelle non exécutées. |
| M12 | Léo — Directeur des opérations IA | Partiel. Reprise explicite et absence de répétition automatique sur simulation. Vérifier un retrait de capacité au milieu d’un mandat multiétape. |
| M13 | Designéo — Designer UX/UI | Partiel. Dictée synthétique et correction simulée. Essai humain sur micro et passage au clavier à confirmer. |
| M14 | Pilotéo — Responsable de réalisation | Partiel. Proposition réelle préremplie, refus de version obsolète et double confirmation couverts. Rejouer les trois entrées dans un seul parcours personnel. |
| M15 | Léo — Directeur des opérations IA | Partiel. Arbitrage borné, citation, pause et reprise vérifiés avec réponses simulées. Rejouer avec deux volontaires réels. |
| M16 | Léo — Directeur des opérations IA | Partiel. Invitations bornées, doubles demandes dédupliquées, absence de choix conservée. Vérifier l’invitation tardive sur débat réel. |
| M17 | Pilotéo — Responsable de réalisation | Partiel. Redémarrage, état incertain après écriture et résolution manuelle sur Git temporaire. Tester la restauration sur copie du portefeuille personnel. |
| M18 | Léo — Directeur des opérations IA | Non exécuté. Routage e-mail et PR, relance et arrêt après décision au LOT-15. |
| M19 | Qualéo — Responsable qualité | Partiel. Auto-validation refusée sur cas fictif et revue D11 conservée. Rejouer une proposition refusée puis révisée. |
| M20 | Livréo — Responsable livraison | Partiel. Branche isolée et refus explicite de TEST depuis cette branche. Rejouer sur PR fictive sans déploiement. |
| M21 | Opséo — Supervision technique | Partiel. Concurrence et quota indisponible couverts en simulation. Démarrage automatique, indisponibilité prolongée et alertes à éprouver au LOT-15. |

## Versions et prochaines décisions

Le pilote est livré dans le dépôt voisin `localeo-ai`, branche `feat/lot-14-interaction-vocale`. Les jalons comprennent le moteur `c19176f`, le portefeuille `ed9082d`, le raccordement des 44 profils `791c1ba`, la résolution des écritures incertaines `c6ad53d`, le dialogue `225606f`, les réserves de recette `c23fca4` et le mode d’emploi `2e6afe4`. Les suites des dépôts ont respectivement couvert 208 tests dans `localeo-projet` et 117 dans `localeo-ai`. Les deux branches de travail sont distinctes de `main`.

1. Rejouer les sept contrôles prioritaires puis les sept compléments ci-dessus. Vérifier l’exclusion de l’auteur dans les revues et l’absence de source métier non autorisée.
2. Examiner avec la direction chaque capacité avant de sortir du pilote fictif. Le workflow de développement courant du produit reste en vigueur. Aucun élargissement de droit par l’ajout d’un participant.
3. Vérifier la voix du poste avec l’utilisateur. Décider ensuite des conditions du LOT-15 et des futurs connecteurs de lecture. Les reprises de cette nuit sont programmées dans Codex, indépendamment du serveur Localéo AI.
