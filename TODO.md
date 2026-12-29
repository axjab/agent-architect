# Development backlog and checkpoint — Agent Architect

## Current objective

Deliver and validate the replacement Agent Architect: canonical standalone repository + installable
skill + prepared Praxis distribution, grounded in the `business-agent` case study and verified
research.

## Status (2026-12-29)

- [x] Forensic reconstruction of `business-agent` and original Praxis `agent-architect` skill.
- [x] Research register with 18 primary/framework sources, evidence type, limitations and adopted
  practices.
- [x] Canonical modes (8), references (8), templates (8), scripts, skill entry and generated skill /
  Praxis packages.
- [x] Deterministic validators, scanner, package-isolation/drift checks, data-root guards, atomic
  writes, snapshot/restore, audit-format validation and 22 tests.
- [x] Synthetic fixtures, 20-case eval catalog and deterministic eval harness.
- [x] Preliminary model-based evaluation on OMP/DeepSeek (10 of 20 cases have recorded evidence;
  10 NOT RUN; honest limitations recorded; metadata/hashes in `evals/results/runs/evidence.md`).
- [x] Initial independent review completed; remediation applied (see
  `evals/results/independent-review.md`).
- [x] Independent re-review at `776e844` and post-review remediation (see
  `evals/results/independent-review.md`); final confirmation review not run.
- [x] Prepared Praxis replacement distribution and temporary replacement/rollback rehearsal;
  original Praxis preserved (not applied/pushed).
- [x] Operator guide, handover, limitations, threat model, architecture and replacement docs.

## Next priorities (evidence-driven only)

1. Obtain a final confirmation review of the post-`776e844` fixes if required by the owner.
2. Run remaining 10 model cases (build role/tool agents, model selection, memory, failure recovery,
   cold start, unauthorized-tool-block, portability) and repeated-run reliability (pass^k); record
   raw session IDs/costs/conditions and failures.
3. Verify one additional runtime/model installation from the self-contained package; update
   compatibility claims only from recorded evidence.
4. Add targeted tests only for observed gaps (CRLF/symlink/atomic-write edge cases when changed).
5. Apply Praxis replacement only after acceptance and explicit authorization; preserve rollback.

## Working rules

- Follow `SPEC.md`; update it when intended behaviour changes.
- Keep canonical content in root `modes/`, `references/`, `templates/`, `scripts/`, `research/`,
  `docs/`, `evals/`; run `scripts/export_skill.py` after changes and verify `--check`.
- Do not modify `business-agent` or publish/deploy Praxis changes without explicit authorization.
- Private project state lives in `$ARCHITECT_DATA_DIR`; never put secrets in this repository.
