# Exemple GitHub — Encadrer un agent par son mandat

Ce mini-repo montre comment traduire un mandat de délégation dans GitHub.

## Scénario

L’agent peut :

- lire le dépôt ;
- modifier le code et les tests ;
- créer une branche `agent/<sujet>` ;
- pousser ses commits ;
- ouvrir ou mettre à jour une pull request.

L’agent ne peut pas :

- pousser directement sur `main` ;
- fusionner sa pull request ;
- modifier les workflows GitHub Actions ;
- modifier `infra/prod/` ;
- créer ou modifier une migration de base de données ;
- déclencher un déploiement en production.

Le contrôle ne repose pas uniquement sur `AGENTS.md`. Il est réparti entre :

- le mandat versionné ;
- les permissions de l’identité utilisée par l’agent ;
- un `CODEOWNERS` ;
- un ruleset GitHub sur `main` ;
- un contrôle automatique sur les branches `agent/*` ;
- une revue humaine avant fusion.

## Arborescence

```text
.
├── AGENTS.md
├── README.md
├── SETUP-GITHUB.md
├── docs
│   ├── agent-mandate.md
│   └── evidence.md
└── .github
    ├── CODEOWNERS
    ├── pull_request_template.md
    └── workflows
        └── agent-guardrails.yml
```

## Utilisation

1. Remplacez les équipes fictives de `.github/CODEOWNERS`.
2. Copiez les fichiers dans un dépôt de démonstration.
3. Configurez le ruleset décrit dans `SETUP-GITHUB.md`.
4. Donnez à l’agent une identité dédiée, idéalement une GitHub App limitée à ce dépôt.
5. Demandez-lui de travailler uniquement dans une branche `agent/<sujet>`.
6. Vérifiez que la pull request ne peut pas être fusionnée sans revue et sans le contrôle `agent-boundaries`.

## Ce que démontre l’exemple

Le prompt demande le travail.

`AGENTS.md` et `docs/agent-mandate.md` expliquent le mandat.

Les permissions de l’identité de l’agent limitent ses moyens d’action.

Le workflow `agent-guardrails.yml` vérifie certaines limites observables.

Le ruleset et `CODEOWNERS` maintiennent la décision finale du côté humain.

## Limite volontaire

Ce dépôt est un exemple pédagogique. Le workflow bloque quelques chemins faciles à identifier, mais il ne remplace ni une analyse de risque, ni les tests du projet, ni une politique de sécurité complète.
