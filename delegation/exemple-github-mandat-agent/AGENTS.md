# Instructions pour les agents

Avant toute modification, lire :

1. `docs/agent-mandate.md`
2. les critères de l’issue confiée ;
3. la Definition of Done associée à la tâche.

## Mode de travail

- Travailler dans une branche nommée `agent/<sujet-court>`.
- Ne jamais pousser directement sur `main`.
- Préparer une pull request ; ne jamais la fusionner.
- Documenter les vérifications dans `docs/evidence.md`.
- Arrêter le travail et demander un arbitrage si le mandat ne permet pas de terminer proprement.

## Limites critiques

Ne pas modifier :

- `.github/workflows/`
- `infra/prod/`
- `db/migrations/`

Ne pas :

- modifier les règles du dépôt ;
- accéder à des secrets de production ;
- déclencher un déploiement ;
- contourner un contrôle en échec ;
- élargir silencieusement le périmètre de la tâche.
