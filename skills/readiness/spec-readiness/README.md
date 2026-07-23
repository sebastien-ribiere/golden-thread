# Spec Readiness — Miroir Pur

**Spec Readiness** is a tool-agnostic skill for analyzing a request before implementation, delegation, or solution design.

It is developed as part of [Golden Thread](https://github.com/sebastien-ribiere/golden-thread), but it can be used independently with any capable language model, coding agent, IDE assistant, or conversational AI.

## Purpose

A request can look clear while still containing:

- implicit assumptions;
- ambiguous terms;
- contradictory constraints;
- premature solution choices;
- missing acceptance criteria;
- decisions that no agent should make silently.

Spec Readiness exposes those weaknesses before they become code, architecture, plans, or irreversible decisions.

Its core rule is:

> Do not make the request look clearer than it is. Make its real state visible.

## What the skill does

The skill separates:

- explicit facts;
- inferences;
- strong assumptions;
- weak assumptions;
- possible interpretations;
- unknowns;
- contradictions or tensions;
- required decisions.

It then identifies:

- risks of misinterpretation;
- information that must not be invented;
- blocking questions;
- acceptance criteria or validation evidence;
- which parts are delegable in the current state.

## What the skill does not do

By default, it does not:

- solve the problem;
- generate code;
- silently complete missing information;
- act as a product owner;
- choose between unresolved business or architecture options;
- turn a proposal into a validated decision.

## Quick use

Copy the content of [`SKILL.md`](SKILL.md) into the instruction surface of your preferred tool, then provide the request to analyze.

Example:

```text
Apply Spec Readiness to the following request:

Build a chatbot that helps employees find internal documents faster.
```

## Recommended workflow

```text
Raw request
    ↓
Strict reflection
    ↓
Human clarification and decisions
    ↓
Controlled rewrite
    ↓
Delegation / implementation
```

## Repository structure

```text
spec-readiness/
├── README.md
├── SKILL.md
├── CHANGELOG.md
├── LICENSE
├── examples/
└── tests/
```

## Status

Current version: **0.1.0**

This first public version focuses on one promise:

> Prevent an unclear request from silently becoming a solution.
