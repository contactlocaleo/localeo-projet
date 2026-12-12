# OnBoard : convention recue mais action documentaire bloquante

Le depot du fichier et sa validation sont deux etapes distinctes. Le message
historique `Convention ou contrat rattache` n'expliquait pas les controles manquants.
Le correctif distingue piece absente, piece recue a controler et piece validee.
Les raisons restantes sont affichees par document, sans assouplir les controles.

## Diagnostic et resolution

1. Ouvrir le dossier OnBoard et l'onglet Documents pour verifier le rattachement.
2. Apres deploiement du correctif, cliquer sur `Recalculer` pour actualiser les
   anciens diagnostics, puis consulter les actions restantes.
3. Si le scan est volontairement non bloquant, appliquer [la procedure de desactivation](../../../exploitation/environnements/desactiver-antivirus-documentaire.md). Sinon, si l'antivirus est `NOT_CONFIGURED`, l'exploitation doit configurer un service
   ClamAV accessible via `LOCALEO_DOCUMENT_ANTIVIRUS_HOST` et
   `LOCALEO_DOCUMENT_ANTIVIRUS_PORT` (3310 par defaut), puis redemarrer le backend.
   Configurer le scanner ne reanalyse pas les documents deja stockes : televerser
   de nouveau la convention pour obtenir un nouveau resultat d'analyse.
   Ne pas remplacer manuellement le statut par `CLEAN`.
4. Si des metadonnees manquent, fournir une piece avec date de signature,
   version contractuelle, signataires et confirmation de lisibilite.
5. Verifier que l'action disparait des actions restantes et que la checklist
   affiche le controle comme complete. Les autres documents incomplets ne bloquent
   pas lorsqu'une convention ou un contrat satisfait tous les controles.

## Validation locale

26 tests passes : calcul de checklist (absence, controles incomplets, antivirus
non configure, piece valide et plusieurs pieces) et contrat API OnBoard.
Aucune migration et aucune modification des donnees de recette.
La cause exacte du dossier signale reste a confirmer dans ses metadonnees.
