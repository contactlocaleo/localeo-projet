# Recette des routes d'administration — 6 septembre 2026

## Resultat

**318 definitions de routes recensees ; 795 controles HTTP executes.**
Aucune erreur serveur observee et aucune destination du menu ou des raccourcis
ERP en echec apres suivi des redirections. La suite complete termine avec
**2312 tests reussis, 1 ignore et 13 avertissements** (243,33 secondes).
Trois tests complementaires de formulaires documentaires valides passent aussi.
Le test ignore est la campagne volumetrique optionnelle, non rejouee pour cette navigation.

La campagne utilise des sessions signees synthetiques et un schema PostgreSQL
jetable isole. Le runner interdit les connexions reseau et bases externes.
Les chiffres ne constituent pas une verification du deploiement de l'environnement test.

## Couverture et preuves

- Inventaire de toutes les routes enregistrees sous `/admin` et `/internal`,
  y compris les routes parametrees et leurs methodes HTTP.
- Parcours ADMIN : menus, raccourcis, pages ERP, listes SQLAdmin, formulaires de
  creation autorises, details/edition d'objets de recette ou d'identifiants absents,
  lectures API internes et redirections jusqu'a leur destination pour la navigation.
- Acces anonyme aux lectures protegees et aux 111 commandes POST/PUT/PATCH/DELETE :
  aucune reponse de succes. Trois formulaires renvoient d'abord 422 avec un corps
  vide ; des tests complementaires avec un formulaire valide confirment leur refus 401.
- Profils EXPLOITATION et FINANCE : accueil et points d'entree ERP ; les tests
  de securite existants couvrent les sessions, CSRF et perimetres territoriaux.
- Recette Chrome locale : accueil et ses trois acces directs, structure du menu,
  ouverture de la page Visions 360. Verification visuelle de la lisibilite de l'accueil.
- Verification syntaxique de `erp.js` et controle des differences Git.

| Profil | Statut HTTP | Controles |
| --- | ---: | ---: |
| ADMIN | 200 | 183 |
| ADMIN | 303 | 25 |
| ADMIN | 400 | 4 |
| ADMIN | 404 | 125 |
| ADMIN | 410 | 1 |
| ADMIN | 422 | 4 |
| ANONYMOUS | 302 | 234 |
| ANONYMOUS | 303 | 3 |
| ANONYMOUS | 401 | 206 |
| ANONYMOUS | 404 | 1 |
| ANONYMOUS | 422 | 3 |
| EXPLOITATION | 200 | 3 |
| FINANCE | 200 | 1 |
| FINANCE | 403 | 2 |

Les 404 des fiches absentes/flags inactifs, les refus 400/422 pour parametres
obligatoires manquants et le 410 de l'ancien export pack ZIP sont attendus.
Ils ne concernent aucune destination proposee dans la navigation controlee.
Les identifiants contenus dans les CSV sont uniquement ceux des fixtures locales.

## Anomalies corrigees

1. L'accueil `/admin` redirigeait FINANCE vers un ERP interdit (403).
   Ce profil garde son accueil SQLAdmin ; aucune habilitation ERP supplementaire
   n'est accordee. Le lien ERP SQLAdmin n'est affiche qu'aux profils habilites.
2. Certaines sous-routes ERP inconnues ou fiches avec un identifiant mal forme
   renvoyaient la coquille HTML avec 200. Elles renvoient maintenant 404.

Le correctif precedent du nom de route ERP SQLAdmin reste couvert par les tests
de rendu du menu complet et de resolution de ses liens.

## Organisation demandee et livree

- Accueil : Dashboard operationnel, Localeo Onboard et Localeo Control en acces direct.
- Visions 360 : coffrets, commercants, clients, achats, reversements, animations,
  partenaires animation et couverture territoriale.
- Exploitation courante : operations quotidiennes, paiements/facturation,
  disponibilite du catalogue et Control.
- Referencement par objet : Onboard, commercants/prestations, coffrets et partenaires.
- Administration par objet : referentiels et outils de gestion recherchables.
- Supervision technique : sante, batchs, configuration et audit.

## Limites explicites

Les commandes metier ne sont pas rejouees en masse avec un compte habilite : elles
restent couvertes par leurs tests fonctionnels. Les GET historiques declenchant
des traitements (batchs, approbations, refus) sont inventories sans execution de
traitement dans cette campagne. Les integrations Stripe, email, WebPush et Chorus
reelles ne sont pas sollicitees. La recette ne garantit pas chaque combinaison
de donnees metier ni une certification d'accessibilite RGAA/WCAG.

## Reproduction

```powershell
.\tmp\audit-venv\Scripts\python.exe scripts/validation/test_isolated.py -q tests/integration/test_admin_route_accessibility.py --postgres-test-url postgresql+psycopg://audit_test@127.0.0.1:55437/localeo_audit_test --basetemp=tmp/recette-routes-admin
```

- [Inventaire des routes](registre-routes-administration-2026-09-06.csv)
- [Resultats detailles des controles](resultats-acces-administration-2026-09-06.csv)
- [Specifications ERP](../../../specifications/epic-60-vision-360-commercialisation/specifications-fonctionnelles.md)
