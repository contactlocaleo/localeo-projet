# LOT-04 · Recette du routage et note de reprise

[Programme](README.md) · [Routage et délégation](routage.md) · [Scénarios](missions.md) · [Backlog](backlog.md#lot-04)

## Ce que la recette établit

Le 1er janvier 2027, Codex a contrôlé la proposition de parcours et la préparation d’avis indépendants sur données fictives. AG-01 Orkéo — Directeur des opérations IA porte la restitution des cas M03 et M12. AG-10 Pilotéo — Responsable de réalisation porte l’organisation des essais. Ces responsabilités sont simulées. Les réponses d’experts ci-dessous sont des entrées de test.

| Critère | Preuve contrôlée | Verdict |
|---|---|---|
| OA-04.1 · Couverture | `test_reference` compare l’ordre des 21 codes avec le cahier de recette. Chaque pilote correspond au nom et au rôle du catalogue. Chaque entrée précise périmètre et arrêt. | Conforme pour M01 à M21 par identifiant. |
| CA-04.1 · Individuel ou indépendant | Traces T01 et T03, comparaison avec l’atelier M02, contrôle des personnes, profils, versions et avis attendus. | Conforme en simulation. |
| CA-04.2 · Reprise sélective | Trace T12, modification d’une exigence, d’une source partagée ou d’une dépendance, vérification des actions antérieures. | Conforme en simulation. |

Les 22 tests ont réussi sous Ubuntu, dont 10 consacrés à l’orchestration et 12 à la console. Un autre intervenant Codex a examiné les résultats et les cas limites transmis. Son avis est favorable sur les deux critères. Il a demandé la contre-épreuve de changement de source commune, ensuite exécutée et revue sur pièces. Il n’a pas réexécuté la suite lui-même.

## T01 · Une discussion reste une discussion

**Entrée** — « Je veux simplement échanger avec l’expert Animation sur une opération intercommunale. »

1. Le sélecteur propose M01, N0, AG-04 Animéo — Expert Animation, seul interlocuteur.
2. La sortie borne l’échange aux partenaires, au territoire, aux distances et à la logistique. La réponse reste dans le fil.
3. `test_m01_without_write` appelle le sélecteur après lecture du catalogue. Pendant cet appel, les ouvertures de fichiers, la connexion SQLite, les sous-processus et le réseau sont interdits par les doublures du test. Aucun recours à ces mécanismes ni sortie standard n’a été observé. Seule la commande de démonstration affiche la proposition à l’écran.

Aucun nouvel enregistrement dans le portefeuille. L’essai n’évalue pas la qualité d’une conversation réelle. « Débat ou avis séparés ? » reste une demande à clarifier. La demande explicite « Fais débattre Animation, B2B et B2C » donne M02.

## T03 · Deux avis sans influence réciproque

**Entrée** — « Challenge ce besoin de récompense commune. Donne-moi les critiques avant toute réécriture. »

Base v1 inchangée, avec E1 pour le plafond de coût et E2 pour le délai de remise. Le sélecteur propose M03, N1. Un seul créneau est disponible. Les dossiers ont les mêmes champs, limités à la révision, au besoin commun et à la tâche individuelle.

| Tour | Destinataire fictif | Question et avis injecté | Observation |
|---|---|---|---|
| 1 | R1 · AG-05 Bizéo — Expert B2B | E1, limiter le coût par boutique | R1 n’obtient aucun avis de R2. À ce stade AG-06 figure explicitement comme « non reçu ». |
| 2 | R2 · AG-06 Conso — Expert B2C | E2, garantir une remise immédiate | Même v1, sans conclusion de R1. Les deux avis restent attribués séparément. |

**Restitution témoin d’Orkéo — Directeur des opérations IA.** Le commerçant veut plafonner son exposition. La famille s’attend à une remise immédiate. Si le plafond est atteint, faut-il garantir l’avantage déjà annoncé ou suspendre les nouvelles attributions ? La direction conserve cet arbitrage. Le besoin initial reste inchangé.

Les essais refusent un avis d’une autre version, un intervenant incorrect, une exigence hors mandat et une réponse en double. Un auteur, une même identité sous deux rôles et deux rôles d’un même profil ne fournissent pas deux preuves indépendantes. Deux créneaux autorisent deux dossiers en une vague. Un quota nul ne produit aucun dossier prêt à exécuter. La collecte valide l’attribution des avis fournis, sans certifier l’identité réelle des personnes.

## T12 · Un plafond change pendant la suspension

**Entrée** — « Reprends l’étude interrompue au dernier point vérifié. »

Deux avis reçus sur v1, avis terrain manquant, capacité nulle. En v2, E1 passe de 5 € à 3 €. E2 reste immédiat. La référence de l’offre reste `offre-v1`.

| Objet | Dépendances ou dernier état | Résultat du calcul |
|---|---|---|
| Avis de Bizéo — Expert B2B | E1 et offre | À réexaminer après confirmation de v2 et retour de capacité. |
| Avis de Conso — Expert B2C | E2 et offre | Conserver la preuve de v1 avec son origine. |
| Avis terrain d’Animéo — Expert Animation | Non remis | Maintenir « manquant », sans lui prêter une conclusion. |
| Effet D1 | Confirmé | Citer la preuve existante. Aucune seconde commande. |
| Effet D2 | Issue inconnue | Vérification obligatoire, y compris après confirmation de v2 et retour de capacité. |

**Contre-épreuves indépendantes du premier jeu.** Si seule l’offre passe à `offre-v2`, les deux avis et la synthèse sont invalidés. Dans ce deuxième jeu, une preuve terrain déjà reçue qui ne dépend que d’E2 reste valable. Si seuls les liens changent et que l’avis B2B dépend désormais aussi d’E2, cet avis et sa synthèse sont à revoir. La preuve B2C reste valide. Une entrée supprimée, une dépendance introuvable ou un cycle ne justifient aucune réutilisation. Ces vérifications calculent un plan, sans effectuer de relance.

## Reproduire et reprendre

- **Documentation** — `/home/localeo/Projets/Localeo/localeo-projet`, branche `docs/organisation-agentique-localeo`, base `edf9d40`. La table de routage, cette recette, le sommaire et le backlog sont les sorties du lot.
- **Simulation** — `/home/localeo/Projets/Localeo/localeo-ai`, branche `feat/lot-04-orchestration` issue de `be8ecc8`, révision publiée `a2a924dc0758`. Les fichiers `orchestration.py` et `tests/test_orchestration.py` lisent les références du dépôt voisin. Conserver les deux ensembles de changements ensemble lors de la livraison.
- **Ressources** — Aucun port ni stockage persistant pour le routage. La recette de la console utilise ses bases temporaires et une écoute locale éphémère. Le serveur personnel du LOT-11 sur 8765 conserve sa version. Aucun redémarrage nécessaire.
- **Reproduction** — Depuis la racine Ubuntu de `localeo-ai`, utiliser les commandes ci-dessous. Le sélecteur reconnaît les références M01 à M21 et quelques formulations de M01, M02, M03 et M12. S’il hésite, il demande une précision. Il ne rend aucune décision d’habilitation.

```bash
python3 -B -m unittest discover -s tests -v
python3 -B orchestration.py "Je veux simplement échanger avec l’expert Animation sur une opération intercommunale."
python3 -B orchestration.py "Challenge ce besoin de récompense commune."
python3 -B orchestration.py "Reprends l’étude interrompue au dernier point vérifié."
python3 -B orchestration.py M11
```

**Hors qualification** — Langage libre général, exécution de profils réels, réunion effective, quotas du forfait, persistance des délégations et intégration à la console. Aucun skill ou instruction modifié. Aucun changement de parcours Commerçant ou Animation, de contrat applicatif, de migration ou de générateur. Le prochain essai produit proposé est le scénario de fidélisation du LOT-05. Les futurs lancements réels relèvent du LOT-12.
