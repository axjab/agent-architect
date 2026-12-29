# Improve and maintain an existing agent from evidence

One job: make the smallest justified change that fixes an observed failure or improves a measured
outcome without needless redesign, preserve rollback/history and prove the change did not regress
protected behavior.

## Inputs

- Working: explicit target repo, observed failure/correction/audit finding, current spec and tests,
  evaluation baseline, project state.
- Reference: `references/evaluation.md`, `references/security.md`, `templates/adr.md`,
  `docs/operator-guide.md`, `research/register.json`.

Do NOT load: unrelated target code, secrets or production data; do not edit the target unless the
user requested remediation (an audit alone is read-only).

## Process

1. **Classify the problem and evidence.** Separate knowledge/fact correction, user preference,
   workflow defect, software bug, model/runtime limitation and security issue. Verify the failure
   exists and identify its root cause before editing; do not fix symptoms or suppress errors.
2. **Reproduce as a test first where practical.** Create a synthetic fixture/test that fails on the
   current system and states expected vs observed. Preserve the raw failure evidence.
3. **Choose the smallest fix.** Prefer updating the existing workflow/data/check over adding a new
   framework or service. Check alternatives and consequences; record an ADR/decision when the change
   affects architecture, permissions, data schema or security.
4. **Implement and migrate.** Back up/ensure version history; update all affected callers, contracts,
   schemas and docs in the same change; keep private data out of repo; write atomic/safe changes.
5. **Run regression and targeted checks.** Run checks covering the changed behaviour and its
   callers plus every stated edge case; for model-dependent changes, compare before/after results on
   the same golden cases where possible. Re-run security gates for permission/action changes.
6. **Record and hand off.** Report change, evidence, checks actually run, remaining risks and
   rollback. Update `TODO.md`/checkpoint; do not publish/deploy without authorization. Mark proposed
   changes that are not implemented honestly.

## Outputs

- Minimal target change (or a documented proposal if implementation not authorized); new
  test/case; updated spec/ADR/checkpoint; regression evidence.

## Check

A reproducible failing case exists before the fix (or reason for not reproducing is recorded);
checks pass after the last edit; affected callers/docs updated; no protected behaviour regression
observed or explicitly reported; permissions/secrets intact; rollback possible; claims match
evidence.
