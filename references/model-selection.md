# Model selection and routing methodology

The architect is model-agnostic. Select models from the mission's required capabilities and
measured task reliability, not leaderboards, reputation or marketing. Recommendations are
date-stamped and revisited when the landscape changes.

## Step 1 — Define requirements before looking at models

Record: task types (planning/reasoning, coding, extraction, research synthesis, tool-call
arguments, structured output, long-context retrieval, multimodal/computer use), environment/runtime
support, tool-calling reliability needs, instruction adherence, context/output limits, latency,
privacy/data-retention constraints, availability, budget and required repetition reliability.
Separate hard requirements from preferences. Identify which workload tiers are justified.

## Step 2 — Candidate shortlist and evidence

For each candidate record provider/model/version, date checked, context/output limits, tool/
structured-output support, modality, runtime availability, pricing/terms, data retention/training
terms and known limitations. Treat vendor benchmarks as claims, not proof for your task. Verify
pricing/terms from official sources at decision time; never hardcode a universal winner.

## Step 3 — Task-specific evaluation

Build a small held-out set representative of the actual mission (normal, hard edge, failure,
tool/argument-sensitive, misleading prompt/instruction-following). Run each candidate on the same
fixture set, same runtime/prompt version, multiple trials where nondeterminism matters (report
per-trial and pass^k/reliability, not only best run). Measure outcome quality against the rubric,
tool-call/argument validity, invalid/unsafe actions, latency and token/cost usage. Inspect failures
qualitatively; a cheaper model is acceptable only if it meets the defined quality/reliability gates.

## Step 4 — Choose least-cost sufficient model and route tiers

Prefer the least expensive model meeting the required quality/reliability and privacy constraints.
Use smaller/local models for classification/extraction/summarization of sensitive data where they
meet the gate; mid-tier for research/drafting; frontier sparingly for complex planning/strategy with
budget caps. Record model route config outside the repo (no keys), usage ledger, fallback and
re-evaluation trigger/date. For local sensitive processing, verify hardware/memory and actual model
quality; do not assume a local model matches remote capability.

## Step 5 — Record and revisit

Write a date-stamped model decision record (model/provider/version, task, eval evidence, cost,
retention terms, limits, reviewer). Re-evaluate on provider/runtime/model change, new observed
failures, pricing/terms changes or when the review date arrives. Switching models must not require
data migration: canonical state stays in files/standard formats and is verified by the regression
suite. See `references/portability.md`, `templates/model-selection.md`; record results in the
standalone repository's evaluation results (not bundled in this skill package).

## Anti-patterns

- "Best model" chosen by public leaderboard only.
- Assuming one model for all tasks without measuring tier tradeoffs.
- Evaluating on the same examples used to tune prompts without a held-out set.
- Claiming local processing is private without checking egress, telemetry and provider terms.
- Ignoring repeated-run reliability and tool-argument errors when a demo succeeds once.
