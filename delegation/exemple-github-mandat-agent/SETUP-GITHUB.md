# Configuration GitHub à réaliser

Les fichiers du dépôt ne peuvent pas créer eux-mêmes toutes les protections. Les réglages suivants doivent être appliqués par un administrateur du dépôt.

## 1. Identité dédiée à l’agent

Utiliser de préférence une GitHub App installée uniquement sur le dépôt nécessaire.

Point de départ minimal à adapter :

| Permission du dépôt | Niveau |
|---|---|
| Metadata | Read |
| Contents | Read and write |
| Pull requests | Read and write |
| Workflows | No access |
| Deployments | No access |
| Environments | No access |
| Administration | No access |
| Secrets | No access |

L’accès `Contents: write` permet à l’agent de pousser une branche. Ne lui donnez pas la permission `Workflows` s’il ne doit pas modifier `.github/workflows/`.

## 2. Ruleset ciblant `main`

Créer un ruleset actif sur la branche par défaut avec au minimum :

- obligation de passer par une pull request ;
- au moins une approbation ;
- approbation des Code Owners ;
- rejet ou invalidation des approbations devenues obsolètes après un nouveau changement ;
- résolution des conversations avant fusion ;
- contrôle `agent-boundaries` obligatoire ;
- contrôles de build et de test du projet obligatoires ;
- blocage des force pushes ;
- blocage de la suppression de la branche ;
- aucune capacité de bypass pour l’identité de l’agent.

Selon le niveau de risque, appliquer également le ruleset aux administrateurs ou limiter strictement sa liste de bypass.

## 3. Protéger `CODEOWNERS`

Le fichier `.github/CODEOWNERS` s’attribue lui-même à l’équipe plateforme. Cela évite qu’une modification de la règle de propriété soit approuvée uniquement par l’auteur du changement.

Remplacer impérativement :

- `@your-org/developers`
- `@your-org/platform-team`
- `@your-org/database-team`

## 4. Branche de travail

Le mandat impose le préfixe :

```text
agent/<sujet>
```

Le workflow de démonstration applique ses contrôles spécifiques aux pull requests dont la branche source commence par `agent/`.

## 5. Production

Aucun workflow de cet exemple ne déploie.

Si le dépôt possède un workflow de déploiement, associer la production à un environnement GitHub protégé :

- secrets disponibles uniquement dans cet environnement ;
- branches autorisées limitées ;
- approbation humaine requise ;
- auto-approbation du déclencheur interdite lorsque l’option est disponible.

L’identité de l’agent ne doit pas posséder de permission de déploiement.

## 6. Contrôles à ajouter dans un vrai projet

Le contrôle fourni ne vérifie que le mandat générique. Ajoutez les preuves propres au projet :

- compilation ;
- tests unitaires et d’intégration ;
- analyse statique ;
- détection de secrets ;
- analyse des dépendances ;
- audit de sécurité ;
- vérification de compatibilité ;
- contrôle de couverture si pertinent.

## Sources GitHub

- [About rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets)
- [Available rules for rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets)
- [About code owners](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners)
- [Choosing permissions for a GitHub App](https://docs.github.com/en/apps/creating-github-apps/registering-a-github-app/choosing-permissions-for-a-github-app)
- [Deployment environments](https://docs.github.com/en/actions/concepts/workflows-and-actions/deployment-environments)
