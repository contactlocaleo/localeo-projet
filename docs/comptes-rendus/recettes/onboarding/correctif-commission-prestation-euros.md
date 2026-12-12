# Commission par prestation et montants en euros - compte rendu

7 septembre 2026. Correction locale implementee ; aucun deploiement ni migration
sur la base de recette metier effectue pendant ce travail.

## Comportement livre dans le code

- ERP : saisie en euros du prix coffret et de la valeur TTC des prestations,
  avec point ou virgule et deux decimales maximum. Conversion en centimes pour
  les contrats API existants.
- ERP et OnBoard : taux de commission Localeo explicite par prestation ; apercu
  du reversement et de la marge. Reversement calcule et controle par le serveur.
- Exemple : 100 EUR, commission 20 % -> reversement 80 EUR, marge 20 EUR.
- Marge cible retiree de la configuration des types et des ateliers coffret.
  L'ancien seuil ne conditionne plus les ajouts ni les modifications.
- Coffret : sommes des valeurs, reversements et marges, avec ecart commercial
  entre prix et valeurs, et solde sur prix presentes separement. Le plafond
  absolu prix >= reversements reste controle.
- Taux conserve sur modele, prestation et nouvelle version ; aucun recalcul des
  anciennes conditions. Le rattachement copie les conditions du modele sans
  propagation des modifications suivantes.
- Anciens clients a montant seul compatibles ; le taux reste absent. Une
  modification de montants par le repository historique efface un taux devenu
  non justifie. Les anciennes versions restent inchangees.
- Nouvelle API de creation de type : sans marge ; ancien argument zero accepte,
  taux non nul refuse avec explication. Champ de lecture historique neutralise
  a zero pour compatibilite.

Reference fonctionnelle : [commission par prestation](../../../specifications/epic-60-vision-360-commercialisation/commission-par-prestation.md).
Le plan de campagne a ete adapte sans remettre a zero les resultats saisis.

## Verification

| Verification | Resultat |
| --- | --- |
| Suite generale isolee | 2534 passes, 61 ignores, 3 echecs preexistants |
| Chromium, formulaires ERP/OnBoard, images et mobile | 19 passes |
| PostgreSQL jetable, ateliers et migration additive | 11 passes |
| PostgreSQL, OnBoard et migration avec montants preexistants | 1 passe supplementaire |
| Readiness, contrat OnBoard, snapshots vendus et repository | 34 passes apres les derniers ajustements |

Les tests ne sont pas additionnes : plusieurs ensembles se recouvrent.
Les tests navigateur utilisent des reponses simulees ; les tests PostgreSQL
utilisent exclusivement la base locale jetable, jamais la recette de l'utilisateur.

Les trois echecs generaux sont les memes que dans le
[rapport precedent](../../../exploitation/recette/correctifs-anomalies-septembre-2026.md) : deux controles OpenAPI
sur la route Animation `participants/resoudre`, et l'absence de classe de test
dediee a `ConsulterRetourPaiement`. Ils ne sont pas declares resolus par ce correctif.

Commandes de verification :

```powershell
python scripts/validation/test_isolated.py -q --basetemp=tmp/commission-regression --tb=short --show-capture=no
$env:LOCALEO_BROWSER_TESTS = '1'
python -m pytest tests/browser/test_erp_anomalies.py -q -p no:cacheprovider --basetemp=tmp/commission-browser
```

Pour PostgreSQL, le runner `scripts/validation/test_isolated.py --postgres-test-url` a ete
utilise sur `localeo_audit_migrations_test`, en loopback, avec
`tests/integration/test_epic60_erp.py`. Ne pas reutiliser une base metier pour ces
tests : la fixture cree et detruit des schemas de test.

## Livraison et recette courte

1. Livrer le schema par le runner habituel : nouvelle migration
   [v225](../../../../../localeo-backend/sql/v225_commission_par_prestation.sql), avant le code qui lit
   les nouveaux champs. Les migrations deja appliquees ne changent pas.
2. Verifier la readiness, puis livrer le backend et ses assets ERP/OnBoard.
3. Recharger les onglets ouverts pour obtenir les nouveaux formulaires.
4. Creer une prestation 100,00 EUR / 20 %, verifier 80,00 EUR et 20,00 EUR,
   enregistrer puis reouvrir ; tester aussi 0,03 EUR / 50 % -> 0,02 EUR reverses.
5. Saisir un coffret a 100,50 EUR et verifier que la valeur enregistree reste
   100,50 EUR. Verifier l'absence de configuration de marge sur le type.
6. Ouvrir un ancien enregistrement sans taux : montants preserves, aucun taux
   invente ; saisir explicitement le taux si ses nouvelles conditions doivent
   etre modifiees. Relire une instance deja vendue pour confirmer son historique.

Le retour a un ancien frontend a montant seul reste possible au niveau des
commandes de prestation, mais il n'expose pas le nouveau calcul guide. Ne pas
supprimer les colonnes ni recalculer les anciens montants pour effectuer un repli.
