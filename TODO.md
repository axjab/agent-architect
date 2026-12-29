# Development backlog and checkpoint — Agent Architect

## Current objective

Build and validate the replacement Agent Architect: canonical standalone repository + installable
skill + prepared Praxis distribution, grounded in the `business-agent` case study and verified
research.

## Status (2026-12-29)

- [x] Forensic reconstruction of `business-agent` and original Praxis `agent-architect` skill.
- [x] Research register with primary sources, evidence type, limitations and adopted practices.
- [x] Canonical modes, references, templates, scripts and skill entry.
- [x] Deterministic validators, scanner, packaging/export drift check, data-root scaffold and tests.
- [x] Synthetic fixtures and deterministic eval harness.
- [ ] Model-based evaluation on the available runtime/model (record exact evidence and limits).
- [ ] Independent review of this implementation; remediate findings.
- [ ] Prepare Praxis replacement distribution and migration instructions.
- [ ] Final handover record and operator guide.

## Next priorities (evidence-driven only)

1. Run the model-based activation/audit cases with the available runtime; record model, provider,
   prompt version, cost and repeated-run observations. Do not extrapolate from one run.
2. Obtain independent review from a fresh reviewer (prefer a different model family/human).
3. Add a larger realistic fixture set after actual failures appear; avoid speculative framework
   complexity.
4. Test installation in another Agent Skills-compatible runtime only after documenting setup and
   avoiding claims for untested runtimes.

## Working rules

- Follow `SPEC.md`; update it when intended behaviour changes.
- Keep canonical content in root `modes/`, `references/`, `templates/`, `scripts/`; run
  `scripts/export_skill.py` after changes and verify `--check`.
- Do not modify `business-agent` or publish/deploy Praxis changes without explicit authorization.
- Private project state lives in `$ARCHITECT_DATA_DIR`; never put secrets in this repository.
