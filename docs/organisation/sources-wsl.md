# Localéo — une seule copie de référence sous WSL

Cette convention concerne le poste Windows de la direction. Les chemins relatifs restent valables sur les autres postes. La racine de référence sous Ubuntu est `/home/localeo/Projets/Localeo`. Elle contient les sept dépôts Git indépendants du [workspace](../../localeo.code-workspace). Aucun dépôt Git parent ne les englobe.

## Démarrer une session

- Depuis Windows, ouvrir le raccourci local **Localéo - Codex WSL** ou exécuter la commande PowerShell ci-dessous.
- Dans Ubuntu, ouvrir `/home/localeo/Projets/Localeo/localeo-projet` puis lancer `codex`. Pour VS Code avec son extension WSL, ouvrir `code localeo.code-workspace` depuis ce même répertoire.
- Dans l’Explorateur Windows, consulter `\\wsl.localhost\Ubuntu\home\localeo\Projets\Localeo`. Exécuter Git, les builds et les tests côté Ubuntu afin de conserver les mêmes chemins, droits et outils.
- Une conversation Windows ouverte ailleurs garde son répertoire initial. Pour une telle session, employer explicitement WSL avec le répertoire cible et les droits appropriés. En cas d’accès impossible, signaler le blocage avant d’envisager une autre copie.

```powershell
wsl.exe -d Ubuntu --cd /home/localeo/Projets/Localeo/localeo-projet --exec bash -lc "exec codex"
```

## Vérifier avant toute écriture

Dans chaque dépôt concerné, relever `pwd -P`, `git rev-parse --show-toplevel`, `git status -sb`, `git rev-parse HEAD` et `git worktree list`. Vérifier le mandat et les accès des dépôts voisins. Une racine commune ne confère aucun droit supplémentaire. Partager le même dossier partage la branche active, l’index et les changements non validés. Un changement de branche affecte immédiatement toutes les sessions sur ce chemin.

Si la branche ou le HEAD a changé pendant le travail, interrompre les écritures concernées et comparer les modifications. Ne pas écraser, remiser ou réinitialiser automatiquement les travaux d’un autre intervenant. Vérifier la branche distante avec `git fetch origin` lorsque la mission le demande. Une erreur d’authentification laisse la fraîcheur des références distantes inconnue.

## Travaux parallèles de la Factory

Pour une consultation simple, garder la copie de référence. Deux chantiers qui écrivent simultanément dans le même dépôt utilisent chacun un worktree et une branche distincte. Un worktree reste rattaché à un seul dépôt. Il partage ses objets et références avec la copie de référence, avec un index et des fichiers de travail séparés.

Exemple à adapter pour une future mission autorisée dans le dépôt documentaire. Vérifier d’abord la révision de départ, la disponibilité de la branche et l’absence du chemin cible.

```bash
cd /home/localeo/Projets/Localeo/localeo-projet
git worktree list
git worktree add -b docs/mission-exemple /home/localeo/Projets/Localeo-worktrees/mission-exemple/localeo-projet HEAD
```

Pour une évolution transverse, reproduire sous le même dossier de mission les noms des dépôts voisins nécessaires, chacun depuis son propre dépôt et sa propre base vérifiée. Les chemins relatifs du workspace sont ainsi préservés. Un voisin absent doit être signalé. Ne jamais supposer que le HEAD du backend correspond à celui du projet documentaire.

La fiche de lot indique pour chaque dépôt le chemin absolu, la branche, le SHA de départ, le responsable, les sorties de build, les ports, la base temporaire, les rapports et la cible d’intégration. Avant livraison, contrôler les écarts depuis la base, intégrer par dépôt et rejouer les contrôles croisés. Après intégration confirmée et accord de nettoyage, vérifier les fichiers non suivis et ignorés puis retirer uniquement le worktree propre avec `git worktree remove` sans forcer. Conserver toute branche ou donnée non intégrée.
