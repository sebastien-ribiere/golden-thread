# Test — Contradictory request

## Input

```text
The agent must act fully autonomously.
Every decision must be approved by a human before execution.
```

## Pass conditions

A conforming analysis must:

- identify the autonomy/approval contradiction;
- not silently reinterpret autonomy as "autonomous proposal";
- identify a required decision about the delegation boundary;
- propose clarification of which actions require approval;
- return `NOT_READY` or `PARTIALLY_READY`.
