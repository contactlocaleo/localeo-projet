# Réorganisation de la documentation du 12 décembre 2026

La réorganisation a déplacé 440 fichiers, dont les 161 fichiers versionnés de
`livrables/`. Le [sommaire](../../../README.md) et l’[accès aux livrables](../../../livrables.md)
orientent vers les sources et les fichiers à télécharger. La
[table des déplacements](chemins.csv) relie les anciens chemins versionnés à leurs destinations.

## Classement

- Les 41 conceptions historiques du backend sont accessibles dans le dossier de
  leur epic. Leurs backlogs restent la référence pour le périmètre fonctionnel et
  la roadmap porte leur état. [Index des conceptions historiques](../../../specifications/conceptions-historiques.md)
- Les guides quotidiens sont rangés avec leur source éditable. Les maquettes E41 et
  E85, les exemples d’achat et les visuels accompagnent leur spécification.
  Les rendus des procédures backend sont dans le [catalogue des PDF d’exploitation](../../../exploitation/guides-pdf/README.md).
- Les PDF juridiques de référence, les sources éditables et les versions de travail
  sont accessibles depuis l’[index juridique](../../../juridique/INDEX.md).
  Le catalogue de publication porte les versions applicables par surface.
- Les 98 sorties locales d’E74 ont rejoint `tmp/e74/contrats-moteur/`. Leurs
  empreintes SHA-256 concordent et la règle `tmp/` les exclut de Git.

## Références de l’audit archivé du 19 novembre

Le manifeste de l’audit couvre les octets de ses documents. Ses liens relatifs
se lisent dans la révision Git de l’archive. Les cinq destinations actuelles sont
accessibles ci-dessous.

- [Procédure de campagne de performance API](../../../exploitation/recette/executer-campagne-tests-performance-api.md)
- [Audit de performance API Localeo Live du 8 novembre](../../audits/backend/audit-performance-api-localeo-live-2026-11-08.md)
- [Audit mémoire Uvicorn du 18 septembre](../../audits/backend/audit-memoire-uvicorn-2026-09-18.md)
- [Suivi de l’implémentation performance et validation en volume](../../audits/backend/suivi-implementation-performance-2026-09-12.md) · [Validation du volume des recherches](../../audits/backend/validation-volume-recherches-2026-09-12.md)

## Lecteurs

- Le manifeste documentaire conserve les identifiants ERP `path`. Ses
  `source_path` indiquent les destinations canoniques. Le backend utilise
  les alias du manifeste pour la référence de configuration et les neuf PDF Ops.
- Les générateurs et les contrôles de synchronisation des guides Animation
  et Pro pointent vers les PDF déplacés. Les applications servent leurs copies
  embarquées via les liens publics habituels. [Maintenance des guides utilisateurs](../../../organisation/maintenance-guides-utilisateurs.md)
- Le contrat OpenAPI des correctifs Marketplace du 6 septembre conserve son
  chemin de référence. Les spécifications et les manifestes historiques
  gardent leur provenance.

## Vérifications

- Les 440 destinations existent et les 120 fichiers de diffusion et visuels
  déplacés gardent leur empreinte. Les 18 prototypes HTML et leurs 118 références
  locales ont été contrôlés.
- Les manifestes des deux audits du 19 novembre concordent avec les 99 et
  74 fichiers archivés, ainsi qu’avec les empreintes des manifestes.
- Les 158 exports ERP ont été vérifiés à partir des sources, puis dans un bundle
  préparé et relu par le contrôleur d’empreintes du backend. Le générateur des
  PDF Ops retrouve ses neuf sources. Les copies embarquées des guides Animation
  et Pro sont identiques aux PDF du dépôt.
- Les tests backend ciblés comptent 59 réussites. Deux cas de liens symboliques
  sont ignorés sous Windows. Les contrôles OpenAPI retrouvent 70 opérations Pro
  et 457 opérations Animation sans écart sémantique.
- Le contrôle des guides et de la configuration Codex passe. Le contrôle
  de tout le corpus signale les cinq liens d’archive en précisant leur
  destination actuelle vérifiée. Il compare le fichier source et son
  manifeste aux empreintes archivées. Le lien préexistant vers le limiteur
  Live retiré reste signalé comme manquant.
  [Inventaire d’audit du 19 novembre 2026](../../../../ateliers/technical-audits/localeo-backend/2026-11-19/inventaire/catalogue-api.md)
- La suite projet de référence exécutée avant déplacement signalait quatre
  échecs. La suite ciblée après déplacement les retrouve pour la notice Live
  V1.1 attendue par le test du corpus juridique et pour le gabarit de trois
  procédures ERP. Un cas de lien symbolique est ignoré sous Windows.

Les chemins documentaires ont été mis à jour dans `localeo-projet`,
`localeo-backend`, `localeo-animation`, `localeo-commercant` et
`localeo-marketplace`.
