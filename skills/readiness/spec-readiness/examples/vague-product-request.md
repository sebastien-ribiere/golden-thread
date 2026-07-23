# Example — Vague product request

## Input

```text
Build a chatbot that helps employees find internal documents faster.
```

## Expected readiness highlights

### Explicit facts

- A chatbot is requested.
- The intended users are employees.
- The system concerns internal documents.
- The stated objective is to find documents faster.

### Possible interpretations

- Locate a known file.
- Search across document contents.
- Answer questions from documents.
- Retrieve procedures or past decisions.

### Unknowns

- Document repositories.
- User populations.
- Access-control rules.
- Confidentiality requirements.
- Freshness requirements.
- Definition of "faster".
- Acceptable error rate.
- Citation requirements.

### Required decisions

- Whether the chatbot is a requirement or only a proposed interface.
- Whether answers must cite sources.
- How access permissions are enforced.
- Which metric defines success.

### Verdict

`NOT_READY` for autonomous implementation.

`PARTIALLY_READY` for exploration and clarification.
