# Protocole et livrables du workshop UX

Les archives montrent deux compositions de 12 rôles et la même séquence de délibération. [Animation, cinq experts et sept profils métier](../../../../ateliers/ux-workshops/localeo-animation/2026-11-18/prompts/02-workshop.md) · [Live, six experts et six habitants](../../../../ateliers/ux-workshops/localeo-live/2026-11-23/prompts/02-workshop.md).

## Explorer les parcours

Réutiliser les observations pertinentes. Si la demande couvre une nouvelle exploration, relever la source, la date, la cible, l’état initial et le contexte d’observation. Décrire les parcours vérifiés et les limites d’accès ou d’appareil. Les captures **AVANT** viennent du parcours réel et les visuels fournis à part portent leur provenance. Restreindre les essais qui écrivent aux données et effets de test autorisés. Écarter identifiants, jetons et données personnelles des pièces conservées.

Pour une relance, comparer les situations équivalentes. Employer « persistant » pour un constat réobservé, « corrigé » lorsque le nouveau comportement est vérifié et « non revérifié » lorsque la preuve manque. [Exemple de relance et de comparaison Live](../../../../ateliers/ux-workshops/localeo-live/2026-11-23/README.md).

## Restituer la délibération

Si des avis sont délégués, fournir à chaque relecteur les rôles, les questions et les preuves communes. Recueillir les avis avant de partager les arguments des autres rôles. Préciser si l’avis part d’une capture examinée ou de sa description.

Un atelier ciblé peut tenir dans son support. Pour une restitution complète sur le modèle des archives, lier depuis le `README.md` les pièces suivantes au fur et à mesure de leur production. Tenir chaque registre à un seul endroit et garder dans le README son lien et l’état de l’atelier.

| Pièce | Contenu |
| --- | --- |
| `observations/` | Cartographie des parcours, inventaire des écrans, constats qualifiés et limites. Captures réelles sous `visuels/captures-avant/` quand disponibles. |
| `workshop/compte-rendu.md` | Scénarios, preuves, avis individuels, débat et risques. Matrice profils × missions si elle éclaire les écarts. |
| `workshop/votes-et-arbitrages.md` | Règle, bulletins simulés motivés, décomptes, résultats et arguments minoritaires. |
| `workshop/backlog-ux.md` | Orientations adoptées avec ID, mission, preuve, conséquence, critère d’acceptation, priorité, effort et confiance. |
| `workshop/orientations-rejetees.md` | Options écartées, motifs, réserves et besoins à traiter. |
| `workshop/quick-wins.md` | Actions à faible effort et référence de l’orientation adoptée correspondante. |
| `workshop/rapport-executif.md` | Priorités, risques, preuves à compléter et, si pertinent, notes heuristiques motivées et recommandation GO / GO SOUS CONDITIONS / NO GO. |

La priorité traduit l’impact sur la mission. **P0** correspond à un blocage essentiel ou un risque majeur étayé, **P1** à une friction importante, **P2** à une amélioration différable et **P3** à un confort secondaire. Employer S/M/L/XL pour un effort relatif et signaler les dépendances. Les bénéfices attendus et les notes heuristiques restent des appréciations à éprouver. [Backlog Pro](../../../../ateliers/ux-workshops/localeo-pro/2026-11-18/workshop/backlog-ux.md).

## Maquetter, soumettre et archiver selon la demande

- **Maquettes.** Dans le format historique, partir des P0/P1 adoptées. Relier ID, **AVANT** réel (ou preuve manquante) et **APRÈS** proposé dans un comparatif. Le contrôle porte sur les états utiles, la lisibilité et la navigation. Refaire le vote et identifier la nouvelle version si l’orientation change substantiellement.
- **Décision.** Soumettre les orientations avec leur version, les preuves, le vote et les risques ouverts. Tenir le registre dans le support ou `validation/decisions.md`. La décision produit est datée et liée à ce qui a été présenté. Les autres orientations restent en attente en cas de réponse partielle. [Registre Live](../../../../ateliers/ux-workshops/localeo-live/2026-11-23/validation/decisions.md).
- **Archivage.** Relier preuves, registre, livrables et suites dans le `README.md`. Si des consignes sont archivées sous `prompts/`, indiquer celles effectivement appliquées et identifier les références historiques comme telles. Conserver les lacunes et le statut **PARTIEL** si une phase attendue manque. Quand un précédent est comparé, joindre `synthese/comparaison-precedent.md`.

Avant la restitution, ouvrir les liens, vérifier le compte des avis et des voix et suivre un échantillon de constats jusqu’aux orientations, réserves et décisions. Pour une décision sur un nouveau rendu, garder un repère de version consultable.
