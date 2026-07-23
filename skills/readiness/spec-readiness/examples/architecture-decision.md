# Example — Architecture decision

## Input

```text
Replace the monolith with microservices so teams can deploy independently.
```

## Expected readiness highlights

### Explicit facts

- Independent team deployment is an intended outcome.
- Replacing the monolith with microservices is proposed.

### Inference

Deployment coupling may currently exist, but this is not demonstrated by the request.

### Weak assumptions

- Microservices will solve organizational coupling.
- Team boundaries match service boundaries.
- Operational maturity is sufficient.
- The current monolith cannot support independent deployment.

### Required decisions

- Whether deployment independence is the actual problem.
- Whether modularization inside the monolith was evaluated.
- Ownership boundaries.
- Operational and observability expectations.
- Migration risk and acceptable transition period.

### Verdict

`NOT_READY` as an architecture decision.

`PARTIALLY_READY` as a problem-framing workshop input.
