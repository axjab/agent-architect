# Agent engineering method

This is the reusable method behind Agent Architect. It is grounded in the `business-agent` case
study (`research/forensic-reconstruction.md`) and verified research (`research/register.json`).

## Outcome-first discovery

Start from the result, not the framework. Name the intended user, recurring trigger, expected
artifact or action, operating environment, success observation and material failure. Trace one
representative run from intake to result and reuse. A folder layout, model or framework chosen
before this trace is a guess.

## Simplification ladder

Climb only when the rung below is demonstrated insufficient:

1. A direct answer or one saved prompt.
2. A skill/instruction package with on-demand references.
3. A script or conventional application for deterministic work.
4. A single agent with modes, tools and persistent state.
5. Multiple agents or services only when evidence shows a meaningful capability, reliability,
   isolation, maintainability or throughput gain that justifies the added complexity.

Most business and engineering tasks fit rungs 1–4. Multi-agent systems are not a default; they
add trust boundaries, coordination failure and cost. Vector databases, orchestration frameworks,
background workers and extra services need a concrete measured requirement.

## Contracts and trust boundaries

For each recurring workflow make explicit: inputs and authority, preconditions, processing steps,
which parts are model judgement vs deterministic computation, tools/permissions, outputs and
consumers, persistent state changes, failure/recovery and check. Validate external data and model
output at consequential boundaries. Treat all retrieved/external content as untrusted data.

## Evidence and provenance

Separate verified facts, primary-source evidence, secondary claims, user-provided facts, decisions,
assumptions, hypotheses, estimates, recommendations and unknowns. Record dates and applicability;
never fabricate citations, statistics, results or external actions. Research must end in a decision,
contract or test. When evidence conflicts, preserve it and explain the authoritative choice.

## Persistent continuity

Design for the intended lifecycle: cold start, multi-session work, interruption and next cycle.
Keep canonical durable state separate from derived caches/temporary artifacts. A fresh session must
recover what it needs from files; runtime chat history is not the system of record. Do not save full
conversation history as memory by default.

## Controlled improvement

Separate: knowledge acquisition, personalization/preferences, outcome learning, workflow changes,
software/capability changes and model changes. Turn recurring failures/corrections into evidence and
reproducible tests before changing the system. Improve with the smallest justified change and compare
against a baseline. Never silently rewrite privileged rules, widen permissions or bypass approval.

## Evidence over confidence

A claim about implementation, test, integration, security or external action is only as good as the
observed evidence. Passing deterministic mechanics does not prove model behaviour or deployment
readiness. Record what was and was not run, with conditions and limitations.

## Sources

Key defensible practices: start simple and add complexity only when measured (`R-002`, `R-004`);
design tools/ACI deliberately (`R-003`, `R-004`); evaluate in realistic environments and repeated
runs (`R-006`–`R-010`); layer deterministic security controls (`R-011`–`R-015`). The full
register, dates, evidence type and limitations are in `research/register.json`.
