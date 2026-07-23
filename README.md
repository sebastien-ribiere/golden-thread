# Golden Thread

Ce dépôt porte la manière dont une équipe développe avec des agents IA :
une pratique explicite, partageable et améliorable.

Golden Thread est une **discipline de continuité** : garder un lien lisible entre intention, contexte, choix, changements, preuves et validation humaine — surtout quand un agent a fait une partie du travail.

La série se construit au fil des articles de [L’Atelier du Vieux Castor](https://blog.mentursidae.net/).

## Le chemin

```text
Décision de délégation
   ↓
Readiness
   ↓
Délégation à l’agent
   ↓
Validation
   ↓
Capitalisation
```

Avant d’ouvrir un agent, l’équipe décide explicitement :

> Devons-nous déléguer tout ou partie de cette tâche — et jusqu’où ?

Puis elle prépare la demande (Readiness) pour que l’agent puisse réussir sans inventer ce qui manque.

## État actuel

| Étape | Contenu |
| --- | --- |
| Décision de délégation | [`delegation/decision.md`](delegation/decision.md) |
| Readiness | [`skills/readiness/spec-readiness/`](skills/readiness/spec-readiness/) (PoC v0.1.0) |
| Harness, preuves, mémoire | Places réservées — à venir |

## Commencer

1. Choisissez une **tâche réelle**.
2. Remplissez [`delegation/decision.md`](delegation/decision.md) : quoi déléguer, quoi garder humain, comment détecter une erreur.
3. Si vous déléguez (en tout ou partie), passez la demande au skill [Spec Readiness](skills/readiness/spec-readiness/) pour exposer faits, ambiguïtés, contradictions et décisions requises — **sans** les combler en silence.
4. Conservez ces traces dans Git.

Articles utiles :

- [Retrouver le fil quand on délègue à des agents IA](https://blog.mentursidae.net/posts/golden-thread-retrouver-le-fil/) — pourquoi le fil
- [Demain matin, je commence par quoi ?](https://blog.mentursidae.net/posts/golden-thread-demain-matin/) — la décision avant la Readiness

## Structure

```text
golden-thread/
├── README.md
├── delegation/
│   └── decision.md
├── skills/
│   └── readiness/
│       └── spec-readiness/   # skill agnostique (PoC)
├── readiness/                # place réservée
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

## Suite

Les prochains incréments porteront sur le **harnais**, les **preuves** et la **validation** — pour que le fil reste praticable une fois l’agent lancé.
