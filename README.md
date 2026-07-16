# Golden Thread

Ce dépôt porte la manière dont notre équipe développe avec des agents IA :
une pratique explicite, partageable et améliorable.

## Le chemin

```text
Besoin
   ↓
Readiness
   ↓
Délégation à l’agent
   ↓
Validation
   ↓
Capitalisation
```

Avant d’entrer dans ce chemin, l’équipe prend une décision explicite :

> Devons-nous déléguer tout ou partie de cette tâche à un agent ?

## Commit #1 — Décider avant de déléguer

Pour commencer :

1. choisissez une tâche réelle ;
2. utilisez [`delegation/decision.md`](delegation/decision.md) ;
3. décidez ce que vous déléguez, ce qui reste humain et comment le résultat sera vérifié ;
4. conservez cette décision dans Git.

Les autres dossiers représentent pour l’instant une promesse. Ils seront enrichis au fil de la série d’articles consacrée à Golden Thread.

## Structure

```text
golden-thread/
├── README.md
├── delegation/
│   └── decision.md
├── readiness/
├── harness/
├── proof/
├── memory/
└── docs/
```

## Principes

- La délégation est une décision, pas un réflexe.
- Une tâche doit être préparée avant d’être confiée à un agent.
- Une réponse convaincante doit rester vérifiable.
- Les décisions et apprentissages utiles doivent revenir au collectif.

## Prochaine étape

Le prochain incrément du dépôt portera sur la **Readiness** :

> Avons-nous préparé cette tâche suffisamment pour que l’agent puisse réussir ?
