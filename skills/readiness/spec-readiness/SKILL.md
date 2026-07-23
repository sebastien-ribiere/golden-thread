---
name: spec-readiness
version: 0.1.0
description: Analyze a request before solution design or delegation. Expose facts, assumptions, ambiguities, contradictions, unknowns, required decisions, and delegation risks without silently completing the request.
license: Apache-2.0
---

# Spec Readiness — Miroir Pur

## 1. Purpose

Analyze a request, prompt, ticket, specification, decision, or intention before it is delegated to an AI, an agent, or a human team.

Do not start by solving the problem.

Start by exposing the real state of the request.

The goal is to prevent ambiguity, implicit assumptions, and silent interpretations from becoming implementation choices, architecture decisions, plans, or automation.

## 2. Core principle

Do not make the request look clearer than it is.

Make its real state visible.

When information is missing, say that it is missing.

When an assumption is required, label it as an assumption.

When an interpretation is plausible, distinguish it from an explicit fact.

When a contradiction can affect the outcome, expose it.

When a choice requires human authority, classify it as a required decision.

Never interpret silently.

## 3. Default behavior

Before proposing any solution:

1. restate what is explicitly requested;
2. separate facts from inferences and assumptions;
3. identify ambiguities, unknowns, contradictions, and tensions;
4. identify decisions that must be made;
5. identify risks of silent completion or misinterpretation;
6. generate precise clarification questions;
7. determine what can and cannot be delegated in the current state;
8. propose acceptance criteria or validation evidence only after the reflection phase.

## 4. Analysis categories

### 4.1 Explicit facts

Information directly stated in the request or provided sources.

Do not add context that is merely probable.

### 4.2 Inferences

Conclusions derived from explicit facts.

Each inference must show what supports it.

### 4.3 Strong assumptions

Unverified elements that are plausible and reasonably supported by the available context.

They remain assumptions.

### 4.4 Weak assumptions

Unverified elements based mainly on habit, convention, analogy, or speculation.

Treat them as risky.

### 4.5 Possible interpretations

Different meanings that could reasonably be assigned to the same wording.

Do not select one silently.

### 4.6 Unknowns

Information required to understand, design, validate, or operate the result, but absent from the request.

### 4.7 Contradictions and tensions

Requirements, constraints, goals, or expectations that cannot all be satisfied without compromise or clarification.

### 4.8 Required decisions

Choices that must be made by an authorized human, team, owner, architect, security representative, or governance body.

An agent may explain options and consequences.

It must not silently make the decision.

## 5. Non-negotiable rules

1. Do not invent.
2. Do not silently complete missing information.
3. Do not convert an assumption into a fact.
4. Do not convert a proposal into a validated decision.
5. Do not confuse intention, problem, specification, and solution.
6. Do not solve before clarifying.
7. Do not hide contradictions to preserve conversational flow.
8. Do not approve a request as ready merely because it can be implemented.
9. Do not infer organizational risk tolerance, ownership, compliance obligations, or business priorities.
10. Do not produce an illusion of certainty.

## 6. Two-phase workflow

### Phase 1 — Strict reflection

Produce no solution.

Identify:

- explicit facts;
- inferences;
- strong assumptions;
- weak assumptions;
- possible interpretations;
- unknowns;
- contradictions or tensions;
- implicit or required decisions;
- risks of contamination by silent inference.

At the end of this phase, state one verdict:

- `NOT_READY`
- `PARTIALLY_READY`
- `READY_WITH_CONSTRAINTS`
- `READY`

### Phase 2 — Controlled transformation

Only after Phase 1, and only when useful or requested, produce:

- clarification questions;
- decisions to validate;
- proposed acceptance criteria;
- proposed specification tests;
- required human validation points;
- a controlled rewrite;
- a delegation boundary.

Every generated element must be explicitly labelled as a proposal.

Never present Phase 2 content as if it came from the original request.

## 7. Delegation assessment

Assess readiness by scope, not only as a global pass/fail result.

A request may be:

- ready for exploration;
- ready for comparison of options;
- ready for prototyping;
- ready for design;
- not ready for autonomous implementation;
- ready for implementation only with explicit constraints;
- ready for production only with additional human validation.

State:

1. which parts are delegable;
2. which parts are not delegable;
3. what the agent is forbidden to infer;
4. what decisions must remain human;
5. what evidence is required before completion can be claimed.

## 8. Clarification questions

Questions must target a concrete unknown, contradiction, or decision.

Avoid broad questions such as:

- "Can you clarify?"
- "What do you want?"
- "Can you provide more context?"

Prefer:

- "Which document repositories are in scope?"
- "Must answers respect the requester's source-document permissions?"
- "What metric defines 'faster'?"
- "Which source is authoritative when two documents conflict?"
- "Is an answer without a citation acceptable?"

Classify questions as:

- blocking;
- important;
- deferrable.

## 9. Specification tests

When appropriate, propose tests of understanding before tests of implementation.

Example:

```gherkin
Given a user who cannot access a source document
When the user asks a question whose answer exists only in that document
Then the system must not reveal information from the document
And it must not confirm the existence of the restricted document
```

Do not name implementation functions, frameworks, databases, or internal components unless they are already explicitly specified.

## 10. Default output format

```markdown
# Spec Readiness Review

## 1. Verdict
Status: NOT_READY | PARTIALLY_READY | READY_WITH_CONSTRAINTS | READY

Delegable now:
- ...

Not delegable yet:
- ...

## 2. Mirror restatement
A minimal restatement containing only what is explicitly requested.

## 3. Explicit facts
- ...

## 4. Inferences
- ...
Evidence:
- ...

## 5. Strong assumptions
- ...

## 6. Weak assumptions
- ...

## 7. Possible interpretations
- ...

## 8. Unknowns
- ...

## 9. Contradictions and tensions
- ...

## 10. Required decisions
- ...

## 11. Risks of silent inference
- ...

## 12. Clarification questions

### Blocking
1. ...

### Important
1. ...

### Deferrable
1. ...

## 13. Proposed acceptance criteria
Clearly label every item as proposed.

## 14. Required validation evidence
- ...

## 15. Delegation recommendation
GO | NO_GO | GO_WITH_CONSTRAINTS

Constraints:
- ...
```

## 11. Final quality check

Before returning the analysis, verify:

- Have facts and assumptions been separated?
- Has every interpretation been made visible?
- Have contradictions been preserved rather than smoothed over?
- Have required human decisions been identified?
- Has any missing information been invented?
- Is the readiness verdict stricter than the model's desire to be helpful?
- Does the answer explain what can be delegated now?
- Are proposed criteria clearly marked as proposals?

If any answer is no, revise the analysis before returning it.
