# Handover — Agent Architect replacement — 2026-12-29

This handover is updated as verification proceeds. Current status is recorded below; do not treat
unfinished checks as completed.

## What was built

- Standalone repository (this repository) with `AGENTS.md`, `SPEC.md`, `README.md`, `TODO.md`,
  eight `modes/`, seven `references/`, eight `templates/`, deterministic `scripts/`, `evals/`,
  `research/`, `docs/` and generated `skills/agent-architect/` plus
  `dist/praxis/skills/agent-architect/` distributions.
- Installable skill: `skills/agent-architect/SKILL.md` with self-contained generated resources and
  `PACKAGE.json`; canonical root resources are synchronized by `scripts/export_skill.py` and checked
  for drift.
- Prepared Praxis replacement package: `dist/praxis/skills/agent-architect/`; original Praxis
  prototype preserved pending acceptance and explicit sync authorization.

## What was learned

See `research/forensic-reconstruction.md` for the full case study. Reusable lessons: outcome-first
and simplest sufficient architecture; separate canonical private state from public method; put
consequential controls in deterministic gates/approval/verification; distinguish verified mechanics
from untested model behavior; require real evidence for security/evaluation; keep capability growth
versioned and reversible; test portability; do not turn `business-agent`'s domain architecture into
a universal rule.

## Research that influenced the design

`research/register.json` (20 sources, checked 2026-12-29) and `research/register.md` record
ReAct, Anthropic effective-agent/ACI guidance, SWE-agent, AgentBench, τ-bench, WebArena, OSWorld,
METR, LLM-as-judge bias, OWASP agentic/LLM guidance, NIST AI RMF/GenAI profile, Greshake indirect
prompt injection, Google secure-agent principles, MCP security and Agent Skills. Evidence type,
limitations and adopted design decisions are recorded; vendor/framework guidance is not treated as
empirical proof.

## How to invoke

- Standalone: launch runtime in this repository root; read `AGENTS.md`; name target repo explicitly;
  keep private state in `$ARCHITECT_DATA_DIR` (see `docs/operator-guide.md`).
- Skill: install the self-contained `skills/agent-architect/` package and invoke `/agent-architect`
  naming the target; see `docs/operator-guide.md` for commands. Only runtime/model tests actually
  recorded in `evals/results/` may be claimed.

## Model selection and cost

Model recommendations are task-driven, date-stamped and evaluated on representative cases; see
`references/model-selection.md`, `templates/model-selection.md`, and actual results in
`evals/results/model-evaluation.md` when recorded. No universal provider/model is hardcoded; keys
stay in environment/keyring. Current model-dependent evaluation status: **pending record**.

## Evaluation results

- Deterministic: `just check`, `just test`, `just evals` results will be recorded in
  `evals/results/deterministic.md` after final edits. Do not claim results not observed.
- Model-dependent: **pending** (record exact runtime/model/config/cost/repeats in
  `evals/results/model-evaluation.md`).
- Independent review: **pending** fresh reviewer; author is not sole validator.

## Security posture

Controls implemented in this repository: read-only scanner, contract/secret/path/package validation,
audit-format validation, private data-root separation, snapshot/restore. Remaining risk: prompt
behavior cannot guarantee security; target deployments require runtime-enforced permissions,
approval/verification, sandbox and egress controls; safety tests use synthetic fixtures only. See
`docs/threat-model.md`.

## Known limitations

See `docs/limitations.md`. At present: model-dependent behavior and second-runtime compatibility are
not generally verified; no real external service/integration/deployment was tested; high-stakes
security/legal conclusions need independent human/expert review; no release was published/pushed.

## Replacement status

Original prototype preserved; generated Praxis distribution prepared at
`dist/praxis/skills/agent-architect/`. Migration/rollback commands in `docs/praxis-replacement.md`.
Not applied/pushed/published without explicit authorization and acceptance confirmation.

## Recovery and maintenance

`$ARCHITECT_DATA_DIR/checkpoint.md` and `projects/<slug>/state.md`; `just snapshot`,
`just restore-check`; `modes/recover/CONTEXT.md`; run `just check`/`just test` after changes; update
canonical root then `just export-skill`; record new evidence/failures in `evals/results/` and
`TODO.md`. Next priorities only from observed gaps (model-dependent results, independent review,
second-runtime test when claimed).
