# Catalogue public de coffrets : contrat de lecture et pagination

La route `GET /public/commercialisation/coffrets/page` retourne les coffrets
vendables, triés par nom puis identifiant. La pagination intervient après les
contrôles de publication, de qualification BUM et de disponibilité Stripe.

| Paramètre | Comportement |
|---|---|
| `ville_id` | Limite les coffrets à une commune. |
| `type_coffret` | Filtre le type avant le chargement des diagnostics. |
| `commercant_id` | Retient les coffrets contenant une prestation active de ce commerçant. |
| `avec_prestations` | Inclut les prestations actives et leur version courante. |
| `page_size` | 24 par défaut, de 1 à 100. |
| `cursor` | Curseur opaque renvoyé par la page précédente. |
| `q` | Sous-chaîne du nom, jusqu’à 100 caractères. Espaces aux extrémités, casse et accents n’affectent pas le filtre. |
| `apercu` | Active la réponse allégée utilisée par Localeo Live et prend la priorité sur `avec_prestations`. |

La réponse contient `items`, `page_size`, `has_more` et `next_cursor`.
`next_cursor` vaut `null` en fin de catalogue. Le client transmet le curseur
sans le modifier et conserve les filtres de commune, de type, de commerçant et
de recherche. La signature lie le curseur aux filtres normalisés. Un curseur
invalide ou des filtres différents donnent une réponse 400. La navigation suit
l’état courant du catalogue et un nom peut changer entre deux pages.

## Catalogue et recherche dans Localeo Live

Live demande des pages de douze coffrets avec `apercu=true`. La réponse confirme
ce mode dans `apercu`. Chaque carte reçoit les comptes de prestations actives et
de commerces distincts, et au plus deux aperçus parmi les prestations actives,
dans l’ordre de présentation. Les fiches des coffrets et des dotations gardent
leurs lectures propres.

La recherche transmet `q` au moment de la validation. Le filtre SQL s’applique
avant les diagnostics et la limite de candidats, avec le même tri que le
catalogue. Les caractères `%` et `_` sont recherchés littéralement.
Un changement de recherche ou de commune repart au début. Les anciennes
adresses contenant `coffrets_page` ouvrent la première page de la recherche.

Une lecture d’aperçu évalue jusqu’à 400 candidats par appel, avec un lot initial
de 13 candidats pour une page Live de douze. Si le budget est atteint et que
des candidats restent à examiner, la réponse peut contenir moins de douze
résultats, voire aucun. `partielle=true` et le curseur permettent de poursuivre.
En présence d’une page pleine, la continuation démarre après le dernier coffret
affiché. Une page partielle avec des places restantes reprend après le dernier
candidat examiné.

Déployer le backend avant Localeo Live. L’ancien écran peut continuer à demander
le catalogue complet au nouveau backend. Avec un ancien backend, le nouveau Live
peut afficher les pages générales et refuse d’afficher une réponse sans aperçu
comme résultat de recherche.

La route historique `GET /public/commercialisation/coffrets` conserve une
réponse sous forme de tableau complet. Ses filtres restent compatibles.
Les consommateurs qui parcourent toutes les nouvelles pages doivent attendre
la fin du parcours avant de calculer des totaux globaux et transmettre
l'annulation aux requêtes devenues inutiles.

## Contrôles conservés

- Les listes publiques présélectionnent uniquement les coffrets actifs en SQL.
  Le repository général conserve tous les statuts lorsqu'aucun filtre de statut
  ne lui est fourni.
- Le diagnostic utilise les règles du domaine, y compris les prestations
  brouillon pour lesquelles les règles existantes contrôlent le commerçant.
  Seules les prestations actives sont présentées et comptées dans le catalogue.
- La politique BUM, les qualifications, les commerçants et les prestations sont
  chargés par ensemble de coffrets. La présentation réutilise ces mêmes faits.
- Le détail renvoie une erreur 404 lorsque le coffret n'est pas vendable.
- Aucun cache global de vendabilité n'est ajouté : une suspension BUM ou Stripe
  est prise en compte à la consultation suivante.

## Budgets vérifiés

Les tests PostgreSQL isolés de
`tests/integration/test_catalogue_coffrets_performance.py` utilisent 600 coffrets,
dont 500 exclus par de véritables conditions de statut, BUM, Stripe ou de
référencement. Ils vérifient la complétude, les égalités de noms, les versions de
prestations, les filtres et les modifications de statut immédiates.

Avec les gardes BUM et Stripe activés :

- La liste historique, un détail et une page dense coûtent chacun sept SELECT,
  y compris la lecture groupée des périmètres commerçants.
- La première page du catalogue historique avec les 500 exclusions du jeu
  coûte 35 SELECT, avec cinq lots de 100 candidats après exclusion SQL des
  100 brouillons.
- Dans ce même jeu, une page Live de douze peut atteindre le budget sans
  résultat après 49 SELECT. La suite explicite reprend les résultats
  vendables sans doublon. Une recherche ciblée sur un nom livre son aperçu
  en sept SELECT et la requête de prestations omet les descriptions, médias
  et montants.

Les lectures des candidats sont bornées. Le nombre de lots dépend des exclusions
et peut donc augmenter sur un catalogue très majoritairement non vendable.
Ces budgets concernent les cas d'usage, hors authentification et traitement HTTP.

Sur ce jeu isolé, pour la recherche `rives 25`, l’ancienne lecture générale
transfère 86 113 octets JSON et lit 36 fois PostgreSQL. La première page
filtrée de Live transfère 9 357 octets et lit sept fois PostgreSQL. Les douze
coffrets affichés correspondent à ceux obtenus par filtrage de la réponse
générale. Ces mesures n’incluent ni un appel HTTP ni une charge concurrente.

Un plan PostgreSQL 18 sur table temporaire avec l’index de catalogue
`(ville_id, statut, nom, id)` montre une limite de la recherche par
sous-chaîne. De 1 000 à 10 000 candidats par commune, le plan passe
d’environ 15 à 219 ms pour un terme fréquent et de 14 à 169 ms pour un
terme absent. Chaque chiffre correspond à une exécution SQL sur le poste
de test, sans le diagnostic de vendabilité. Le coût du filtre reste lié
au stock de la commune et devra être confirmé sous charge représentative.
