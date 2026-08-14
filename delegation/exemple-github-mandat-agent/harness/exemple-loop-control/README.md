# Exemple — Contrôler une boucle agentique

Ce PoC démontre une idée simple :

> une limite de tours borne l'exécution ; des checkpoints comparables permettent d'observer si la trajectoire progresse encore.

L'exemple est volontairement agnostique du provider et du harness. Il ne pilote pas Claude Code, OpenAI Agents SDK ou LangGraph. Il consomme des checkpoints structurés et évalue uniquement ce qu'il peut comparer.

## Utilisation

```bash
python -m pip install -e ".[test]"
python loop_control.py fixtures/productive
python loop_control.py fixtures/stagnant
python loop_control.py fixtures/claimed-only
pytest
```

## Ce que démontre l'exemple

- `PROGRESS_OBSERVED` : un signal mesuré évolue dans le sens attendu.
- `NO_OBSERVED_PROGRESS` : aucun signal mesurable ne s'améliore.
- `claimed_progress=true` : l'agent affirme avoir appris quelque chose, sans que cela remette à zéro le compteur.
- `STAGNATION_DETECTED` : plusieurs checkpoints consécutifs n'apportent plus de progression observée.

## Limites volontaires

Ce PoC :
- ne pilote pas un vrai agent ;
- ne définit pas universellement le progrès ;
- ne vérifie pas qu'une déclaration de l'agent est vraie ;
- ne décide pas quoi faire après `STAGNATION_DETECTED` ;
- ne vérifie pas la correction finale du changement.
