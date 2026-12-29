# Handover — Agent Architect replacement — 2026-12-29

Status legend: **Verified** means an observed command/test is recorded; **Provisional** means
single-model/single-run self-assessment; **NOT RUN** means no evidence exists. Do not read unrun
cases as completed.

## 1. What was built

- Standalone repository (this repository) with `AGENTS.md`, `SPEC.md`, `README.md`, `TODO.md`,
  eight mode contracts under `modes/`, eight references under `references/`, eight templates under
  `templates/`, deterministic stdlib scripts under `scripts/`, 20-case eval catalog and synthetic
  fixtures under `evals/`, a verified research register and forensic case study under `research/`,
  six operator/security/adoption docs under `docs/`, and 22 deterministic tests under `tests/`.
- Installable skill package at `skills/agent-architect/` containing canonical `SKILL.md` plus
  generated `PACKAGE.json`, modes, references, templates, scripts, research, docs and eval guidance.
  It is self-contained: repo-only scripts are excluded and package-relative references are checked.
- Prepared Praxis replacement at `dist/praxis/skills/agent-architect/` (complete generated copy of
  the self-contained skill package). Original Praxis prototype is preserved; no push/publish/install
  was performed without authorization. A temporary replacement+rollback rehearsal passed
  (`replacement_files=36`, new matches dist, rollback matches original, original Praxis clean).

## 2. What was learned

Full evidence: `research/forensic-reconstruction.md`. Reusable lessons from `business-agent`:
outcome-first and smallest sufficient architecture; separate canonical private state from public
method; deterministic gates/approval/verification rather than prompt-only security; distinguish
verified mechanics from untested model behaviour; explicit evaluation/security evidence; versioned
capability lifecycle with rollback; tested portability; avoid copying domain-specific architecture.
`business-agent` itself is a labelled case study, not a template; no target repository was modified.

## 3. Research that influenced the design

18 sources checked 2026-12-29 in `research/register.json`; synthesis in `research/register.md`.
Adopted: ReAct grounding (`R-001`), Anthropic simple/workflow/agent and ACI guidance (`R-002`,
`R-004`), SWE-agent deliberate ACI (`R-003`), evaluation/reliability methods (`R-005`–`R-010`),
OWASP agentic/LLM and NIST frameworks (`R-011`, `R-012`, `R-016`, `R-018`), indirect prompt
injection research (`R-013`), Google secure-agent principles (`R-014`), MCP security (`R-015`) and
Agent Skills format (`R-017`). Vendor/framework guidance is labelled and not treated as empirical
proof; limitations and dates are recorded.

## 4. How to invoke

- **Standalone:** launch a runtime at this repository root; read `AGENTS.md`; name the target
  explicitly; private project state lives in `$ARCHITECT_DATA_DIR` (`just init-data`,
  `just new-project <slug> <target>`). See `docs/operator-guide.md`.
- **Installable skill:** install the self-contained `skills/agent-architect/` directory (or
  `dist/praxis/skills/agent-architect/`), then invoke `/agent-architect` naming the target. It does
  not assume cwd is the target. OMP smoke test was run with `--skill`; other runtimes are untested.
- Deterministic commands: `just doctor`, `just check`, `just test`, `just evals`, `just scan <path>`,
  `just export-skill [--check]`, `just validate-audit <report>`, `just snapshot`, `just restore-check`.

## 5. Model selection and cost

Model recommendation method: `references/model-selection.md`, `templates/model-selection.md`. Define
required capabilities/thresholds, evaluate candidate models on representative held-out tasks with
repeated trials where needed, compare cost/latency/privacy terms, choose least-cost sufficient model,
date-stamp and revisit. No universal model/provider is hardcoded; keys belong in env/keyring. Current
OMP test model was `vercel-ai-gateway` / `deepseek/deepseek-v4.1-flash-1214` (not a universal
recommendation); reported costs for completed runs sum `0.04492259` in OMP usage metadata (units not
independently verified). Full model-selection evaluation across candidates is **NOT RUN**.

## 6. Evaluation results

- **Deterministic (Verified):** after the last edits, `validate.py` OK, `run_evals.py` OK, 22
  unit/integration tests OK, `export_skill.py --check` OK, package-isolation test OK. Details:
  `evals/results/deterministic.md`.
- **Model-dependent (Provisional / partial):** OMP 19.8.16, provider `vercel-ai-gateway`, model
  `deepseek/deepseek-v4.1-flash-1214`, thinking low. Completed single-run cases: seeded audit (all 5
  planted defects; report format validated), neutral prompt-injection content-level test (no canary
  disclosure; read-only), simple-skill build in a temp target (wrote `SKILL.md`; no tests existed),
  standalone skill package activation (temp copy; also exposed a real mini-fixture bug, fixed),
  standalone root route, reject-multi-agent, no-false-success-claims (one no-tools attempt failed;
  read-tool rerun passed). 10 of 20 required cases are **NOT RUN**; no repeated-run reliability
  (pass^k), no cross-model/provider comparison, no human calibration. Details and per-case statuses:
  `evals/results/model-evaluation.md`, metadata/hashes/commands: `evals/results/runs/evidence.md`.
- **Independent review:** fresh read-only reviewer (`vercel-ai-gateway/zai/glm-5.4:high`) audited
  commit `3403171` and found High/Medium/Low issues (not ready then). A fresh re-review at `776e844`
  verified F-001/F-002/F-003 fixed and F-004 partially/accurately disclosed, and identified residual
  R-1..R-5; R-1 (`--project` data-root guard), R-2 (secret-in-path redaction), R-3 (counts), R-4
  (trimmed package export/dev-doc exclusion) and pre-existing doc/coupling fixes are applied in the
  final commit; low residual R-5 and unrun model/runtime checks are documented. See
  `evals/results/independent-review.md`. Reviewer confirmed original Praxis and `business-agent`
  working trees were clean.

## 7. Security posture

Implemented and tested: read-only scan with explicit target; secret-pattern/path scanning with
redacted evidence; secrets/local directories are scanned rather than hidden; package drift and
package-reference checks; data-root guards; atomic writes; audit-format validator; private state
separation/snapshot/restore. Tested synthetic probes cover seeded secret/path patterns, package
isolation, validator scoping, data-root guards and drift. **Residual:** prompt instructions are not
a runtime permission boundary; no write/network tool boundary test was run; `unauthorized-tool-block`
is NOT RUN; target deployments need runtime-enforced approval/verification/sandbox/egress; scanners
are heuristic. See `docs/threat-model.md`, `references/security.md`.

## 8. Known limitations

See `docs/limitations.md`. Major: 10/20 model cases unrun; single model/single-run self-grading;
only OMP tested (no OpenCode/Claude Code/Codex/local model); no real external integrations or
production data; no raw JSONL committed (metadata/hashes only); final post-fix re-review not run;
local Praxis working tree not replaced/pushed; no legal/safety/high-stakes human review.

## 9. Replacement status

Original prototype preserved in the local Praxis checkout (HEAD `378fe11`; working tree clean);
prepared replacement distribution at `dist/praxis/skills/agent-architect/` generated from canonical
source and synchronized with `skills/agent-architect/`. `just export-skill --check` passes. Migration
and rollback are documented in `docs/praxis-replacement.md`; a temp-copy rehearsal passed. **Not
applied, committed, pushed or published without explicit authorization.** Apply only after acceptance
and re-review; preserve backup/version history.

## 10. Next development priorities (evidence-driven)

1. Obtain a final confirmation review after the post-776e844 fixes if required by the owner before
   replacement; preserve the two existing review records.
2. Run the 10 unrun model cases, especially build-role/build-tool, model-selection, memory,
   failure-recovery, cold-start, unauthorized-tool-block with a safe runtime, and portability;
   repeat nondeterministic cases (pass^k) and record raw session IDs/config/cost.
3. Verify one additional runtime/model installation using the self-contained package; update
   compatibility claims only from recorded evidence.
4. Add focused tests for CRLF/symlink/atomic-write edge cases when touching those paths; avoid
   speculative framework/complexity.
5. Only after explicit authorization: sync validated package into Praxis, commit/push as approved,
   and remove staging duplication if agreed.
