# {Agent name} system specification

## Purpose

{Who uses this system, which recurring outcome it produces, when it is used, and the constraints on
the result (authority, safety, privacy, cost, environment).}

## One complete run

{Walk through a representative request from trigger to final artifact/action, including what is
saved for the next cycle and what happens when an input is missing or a check fails.}

| Stage | Inputs and authority | Processing and decisions | Output and consumer | Failure or stop condition |
|---|---|---|---|---|
| {Stage} | {Shape, source, prerequisites} | {Deterministic script/service vs model judgement} | {Shape, state change, next stage} | {Flag, recover, ask, stop} |

## Components and interfaces

| Component | Responsibility | Interface / contract | Authority and boundaries |
|---|---|---|---|
| {Entry/router} | {Route and hard limits} | {File/CLI/API} | {What is enforceable vs prompt-only} |

## Domain model and data contracts

| Entity | Identity and links | Authority and provenance | Lifecycle and storage | Validation |
|---|---|---|---|---|
| {Record} | {Stable ID/relations} | {Canonical/derived; source} | {States, owner, retention} | {Check} |

State which data is canonical, derived, private/sensitive, temporary or disposable. Describe how a
fresh session recovers context and how corrections/superseded facts are handled.

## Permissions, security and failure behaviour

- Autonomy: {what the agent may read/write/run without asking}
- Approval gates: {consequential external/destructive actions; preview; authorization; verification}
- Enforcement: {scripts, permissions, sandbox, gateway, environment; what is only an instruction}
- Untrusted input: {how web/docs/tool output is treated}
- Failure/recovery: {what survives interruption; safe retry; uncertain outcome reconciliation}

## Evaluation and acceptance

| Criterion | Representative case and expected result | How checked | Baseline / gate |
|---|---|---|---|
| {Behavior} | {Input/fixture, observable pass condition} | {Script, trace or anchored rubric} | {Pass/fail or threshold} |

Strong output example: {observable description}.
Weak/failing output example: {observable description}.

## Open questions

- `OPEN:` {decision/owner/date; why non-blocking or what blocks implementation}
