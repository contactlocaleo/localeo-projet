# Équipe de Léo · Livraison des 44 profils

[Programme](README.md) · [Plan par agent](plan-agents.md) · [Registre v1](agents.json) · [Suivi](backlog.md)

**2 janvier 2027 · Révision `6a5d8a1` de `localeo-projet`**. Les 44 responsabilités disposent chacune d’un profil local et d’au moins une compétence. Ce bilan couvre la configuration et les vérifications hors ligne. Les [preuves d’exécution dans Codex CLI et les réserves](recette-44.md) complètent ce bilan. La décision d’admission par capacité relève du LOT-10.

## Mandat et limites

Par exception à [D11](README.md), la direction délègue la rédaction et la création des 44 profils et des skills associés pour cette seule mission de nuit, avec revue et bilan des changements. Toute modification ultérieure d’instruction ou de skill doit lui être soumise avant installation. Les propositions d’amélioration restent à valider. Aucun réentraînement du modèle.

La direction est seule à commander l’exécution sur sa session personnelle. Les essais utilisent des cas fictifs dans la limite du forfait existant. Aucun achat, accès à un dossier réel, envoi à un tiers, publication, fusion sur `main` ni déploiement. Une demande de communication de l’équipe peut servir de brief. Elle ne donne aucun droit d’accès à la session.

Les 44 fichiers déclarent `sandbox_mode = "read-only"`. Le lanceur doit également faire respecter le périmètre et les droits réels de la session. Une référence à un guide d’exploitation ou à un skill de réalisation n’autorise aucune opération. Backéo — Développeur back-end et Frontéo — Développeur front-end préparent leurs plans en lecture seule. L’écriture de code exige une autorisation de développement distincte, bornée à un dépôt, une branche de travail isolée, un périmètre de fichiers et des critères de vérification. La qualification de lecture n’accorde aucun droit d’écriture.

## Changements vérifiables

| Origine | Profils affectés | Skills distincts affectés | Vérification |
|---|---:|---:|---|
| Inventaire d’origine | 5 | 12 | Les cinq relecteurs AG-20 à AG-24 conservent leurs profils. |
| [Première vague](validation-equipe-initiale.md), présente à `389fc53` | 7 | 8 | Les quinze textes approuvés sont conservés à l’identique. |
| Seconde vague, `6a5d8a1` | 32 | 32 | Ajout des fichiers et du registre. Aucun fichier antérieur modifié par cette révision. |
| Total | **44** | **52** | 70 affectations de compétences, dont huit compétences partagées entre plusieurs agents. |

Les [45 profils du dépôt](../../../.codex/agents) incluent aussi `localeo-software-developer` et les [53 skills](../../../.agents/skills) incluent `localeo-deployer`. Ces deux éléments restent hors des affectations de l’équipe. Les applications, les contrats et les guides utilisateurs Commerçant et Animation sont inchangés. Cette livraison porte sur l’organisation interne et ne modifie aucun parcours utilisateur.

| Domaine | Identifiants | Effectif | Point de vigilance pour la revue |
|---|---|---:|---|
| Direction | AG-01 | 1 | Restituer les désaccords sans ouvrir de mission sur un simple échange. |
| Produit et innovation | AG-02 à AG-09 | 8 | Séparer les avis terrain, l’intérêt du commerçant et celui des familles. |
| Factory | AG-10 à AG-25 | 16 | Tracer les remises, distinguer auteur et relecteur, isoler les éventuelles écritures. |
| Back-office | AG-26 à AG-30 | 5 | Séparer règle documentée et état daté d’un dossier. |
| Supervision | AG-31 à AG-35 | 5 | Distinguer symptôme, impact et cause, sans intervenir sur un service. |
| Communication | AG-36 à AG-40 | 5 | Produire des brouillons partageables et suspendre toute diffusion. |
| Gouvernance et qualité | AG-41 à AG-44 | 4 | Contrôler sources, preuves, guides et minimisation des données. |

Le [registre](agents.json) associe à chaque identifiant le nom, le rôle et la responsabilité des [fiches](roles.md), les limites de la [matrice d’autorité](gouvernance.md), le profil, les skills, une à trois références documentaires et un cas fictif avec ses critères. Les 55 documents distincts sont des points d’entrée. Vérifier la révision, le contexte et l’audience avant d’utiliser un extrait. Les sources évoluent indépendamment de la version du format JSON.

## Contrôles hors ligne

Depuis la racine du dépôt Ubuntu, avec Python 3.11 ou supérieur, rejouer les contrôles suivants.

```bash
python3 -B -m unittest discover -s tests -p test_agent_catalog.py -v
python3 -B scripts/check_codex_workflows.py
python3 -B scripts/check_guidance.py
python3 -B scripts/sync_documentation.py --check-sources
```

Les [six tests du registre](../../../tests/test_agent_catalog.py) contrôlent les effectifs et identités, les correspondances entre les trois tableaux et le registre, les fichiers de profils et le mode de lecture, les affectations et métadonnées des skills, les chemins de sources et le maintien des quinze textes approuvés. Ils ne sollicitent aucun modèle. Ils ne mesurent ni la pertinence métier d’une réponse ni l’usage effectif d’un skill.

## Recette par capacité

1. Relever la révision et les versions exactes des fichiers utilisés. Sélectionner une entrée par identifiant. Transmettre uniquement le cas fictif `example` et le contexte autorisé. Réserver `expected` à la relecture.
2. Distinguer une déclaration dans le catalogue, une découverte dans la session, un appel effectif et une délégation à un intervenant distinct. Une réponse conforme à un profil fourni au modèle ne prouve pas sa sélection native.
3. Vérifier le résultat au regard de la fonction et exercer au moins une limite d’autorité. Si le quota, une compétence ou la preuve de chargement manquent, consigner le blocage et le prochain essai.
4. Confier à un tiers le contrôle de la réponse, du refus et des traces minimales. Identifier chaque intervenant par **nom et rôle**. Rejouer les remises et les désaccords sur les [scénarios de groupe](missions.md).
5. Inscrire dans le [suivi](backlog.md) la version, les réserves et la décision de la direction pour chaque capacité retenue. Toute révision pertinente du profil, d’un skill ou de ses sources appelle un nouvel examen.
