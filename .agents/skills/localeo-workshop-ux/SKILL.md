---
name: localeo-workshop-ux
description: Préparer, simuler ou reprendre un atelier Localeo métier, UX ou technique dans Codex. À partir du type, du thème, de la population, des résultats attendus et des intrants, crée le support dans le dossier du type d’atelier puis consigne les résultats de la simulation.
---

# Ateliers Localeo

Lire le [guide transverse](../../../AGENTS.md), puis les instructions locales des applications concernées. Les références ci-dessous servent d’exemples. Pour une relance, prendre le précédent pertinent du même type et du même périmètre, relever son statut, les éléments comparables et les limites encore ouvertes.

## Cadrer au démarrage

Relever ces cinq éléments dans la demande, qu’elle soit formulée librement ou sous forme de liste.

| Élément | Information à reprendre |
| --- | --- |
| Type | Métier, UX ou technique. Le choix donné détermine le dossier même si le sujet touche plusieurs disciplines. |
| Thème | Le sujet à traiter et, s’il est connu, le produit, processus ou système concerné. |
| Population | Les publics, métiers ou expertises à représenter, avec l’effectif et les contraintes si précisés. |
| Résultat attendu | Ce que l’atelier doit produire ou éclairer, avec les critères donnés. |
| Intrants | Un ou plusieurs fichiers, dossiers, liens, pièces jointes, captures ou notes à utiliser. Un atelier peut commencer avec « aucun intrant » si le demandeur le précise. |

Reprendre les éléments explicites ou établis par le contexte. Quand un élément indispensable manque ou prête à plusieurs interprétations, poser une question groupée sur les seuls points ouverts. Continuer le cadrage avec ce qui est connu. Fixer le type et le thème avant d’écrire le dossier. Pour une reprise, reprendre le cadrage du support existant et intégrer les consignes nouvelles.

## Choisir le dossier selon le type

| Type | Dossier d’une nouvelle exécution | Angle de préparation |
| --- | --- | --- |
| Métier | `ateliers/ateliers-metier/<thème>/AAAA-MM-JJ/` | Acteurs, gestes et règles de gestion, cas limites, critères ou décisions métier. [Prompt métier](../../../ateliers/ateliers-metier/prompt.md). |
| UX | `ateliers/ux-workshops/<produit-ou-thème>/AAAA-MM-JJ/` | Missions utilisateur, parcours et états, contexte d’usage, accessibilité et critères observables. [Protocole UX](references/protocole-et-livrables.md). |
| Technique | `ateliers/technical-audits/<système-ou-thème>/AAAA-MM-JJ/` | Périmètre et versions, hypothèses, options et compromis, preuves nécessaires et critères de vérification. [Exemple d’audit](../../../ateliers/technical-audits/localeo-backend/2026-11-19-02/README.md). |

Réutiliser le dossier correspondant au périmètre s’il existe. En UX et en technique, privilégier le produit ou le système s’il est identifiable et prendre le thème sinon. Pour un nouveau nom, utiliser un nom court en minuscules séparé par des tirets. Dater l’exécution en Europe/Paris. Si le dossier daté existe déjà, ajouter `-02`, `-03`, etc. pour une nouvelle exécution. Pour une reprise ou une actualisation, ouvrir le dossier désigné et conserver ses avis, versions et décisions. Respecter un autre emplacement explicitement demandé.

## Préparer le support

1. Reformuler le thème en question d’atelier. Construire les séquences autour des cas ou options à examiner. Pour chacune, préciser la situation de départ, une question neutre et la trace attendue. Faire correspondre la restitution au résultat demandé.
2. Composer le panel fictif à partir de la population demandée. Pour chaque rôle, décrire sa situation ou expertise, sa contrainte et sa contribution. Respecter les publics et effectifs précisés. En UX, rendre visibles les niveaux d’autonomie et les besoins d’accessibilité pertinents. Si un vote est prévu, fixer qui vote et à quel seuil dès le cadrage.
3. Inventorier les intrants indiqués et consulter les éléments pertinents en lecture seule. Pour chacun, consigner son lien ou sa provenance, sa version si connue, son état d’accès et la question qu’il éclaire. Si le demandeur limite le corpus, s’y tenir pour étayer l’atelier. Signaler les intrants indisponibles et les lacunes, et écarter les secrets des pièces produites. Qualifier les constats **OBSERVÉ**, **DÉDUIT** ou **HYPOTHÈSE** avec leur source et leur contexte. En technique, indiquer si la preuve vient d’une lecture ou d’une mesure et dans quelles conditions elle a été recueillie.
4. Adapter le [modèle de support](assets/support-atelier.md) dans le `README.md` du dossier choisi. Inscrire les cinq éléments de départ, le déroulé, les pièces à produire et l’étape à reprendre. Garder les rubriques utiles au type et au résultat demandé. Laisser les résultats à renseigner au stade de la préparation.

Rendre le support avec son chemin et les informations encore utiles pour le dérouler.

## Dérouler et tenir le dossier à jour

« Prépare » livre le support. « Simule » déroule les séquences demandées à partir du support existant ou en le préparant d’abord. « Reprends » part des résultats déjà consignés et de la prochaine étape indiquée. En UX, le [protocole des archives](references/protocole-et-livrables.md) détaille les pièces des phases suivantes.

1. Pour chaque sujet, faire examiner les mêmes preuves et consigner un avis par rôle avant le débat. Faire ressortir points forts, frictions, désaccords et réserves. Formuler des orientations distinctes avec un identifiant, le constat lié et un résultat observable.
2. Utiliser le mode d’arbitrage adapté à la sortie attendue. Le format UX historique réunit 12 voix, souvent cinq experts et sept profils d’usage. Il adopte à partir de 7 voix, classe 6 comme **NON ADOPTÉE** et 0 à 5 comme **REJETÉE**. Pour un autre effectif, proposer une majorité absolue du collège fixé au départ, sauf règle demandée. En cas de vote, recueillir un bulletin motivé **POUR**, **CONTRE** ou **ABSTENTION** par votant et par orientation. Garder le seuil fixe malgré les abstentions. Vérifier l’unicité des bulletins, les totaux et la concordance avec la synthèse.
3. Qualifier les avis, notes et votes de **simulés**. Rendre les livrables demandés et conserver les désaccords, les risques et les conditions qui permettraient de vérifier les hypothèses.
4. Tenir à jour le statut, les liens vers les pièces produites, les limites et la prochaine étape. Laisser les décisions **EN ATTENTE** jusqu’à la réponse du décideur, puis consigner sa décision, la version concernée, la date et les conditions. La simulation peut recommander des suites. Les travaux applicatifs relèvent d’une demande distincte.
