# Example — Software ticket

## Input

```text
Add an export button to the customer dashboard.
The export must be fast and support all customer data.
```

## Expected readiness highlights

### Ambiguities

- Export format is unspecified.
- "Fast" is not measurable.
- "All customer data" may include sensitive, deleted, archived, or restricted data.
- Maximum expected data volume is unknown.

### Contradiction or tension

A synchronous export of all customer data may conflict with the performance requirement.

### Required decisions

- Export format.
- Scope of exported data.
- Maximum dataset size.
- Synchronous or asynchronous behavior.
- Authorization rules.
- Retention and audit requirements.

### Verdict

`NOT_READY` for implementation.

`READY_WITH_CONSTRAINTS` for a technical options study.
