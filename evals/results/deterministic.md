# Deterministic verification results — 2026-12-29

Environment: Linux x64, Python 3.13.5, Git 2.47.3, repository root (machine-specific path omitted);
paths in commands are relative; no external services used.

## Commands run

```bash
python3 scripts/export_skill.py
python3 scripts/validate.py
python3 scripts/run_evals.py
python3 -m unittest discover -s tests -v
just export-skill --check
python3 scripts/doctor.py --quiet
```

## Results observed (after independent-review remediation)

- `scripts/validate.py`: `OK: Agent Architect contracts, references, research register, eval coverage and package are valid.`
- `scripts/export_skill.py --check`: `OK: skill and Praxis packages match canonical resources and resolve all package references.`
- `scripts/run_evals.py`:
  - eval catalog covers 20 required cases
  - seed fixture scan found 5 finding types, fixture unchanged
  - scanner redacts planted credential value
  - mini role fixture scan clean
  - audit validator accepts good and rejects bad (16 errors)
  - skill package and Praxis distribution match canonical resources
  - deterministic eval suite passed
- `unittest`: 22 tests passed (`OK` in 28.176s) covering validation, read-only scan, seeded defects,
  miniature clean fixture, audit validator scoping/title/sections, export parity, package isolation/
  reference resolution, negative drift detection, secret redaction/pattern probes, data-root guards,
  nested-repo snapshot error, project scaffold, snapshot/restore, missing-mode-section validation,
  eval template/catalog contract, doctor and run-evals, plus project-path data-root guard.
- Private data-root smoke: `init_data.py` created the private data-root scaffold and a project
  state; `snapshot.py` recorded `553bc97`; `restore_check.py` restored 4 files and verified
  required state. (Private path is machine-specific and not committed to the repo.)
- `just export-skill --check` passed; `doctor.py --quiet` exited 0.
- Replacement rehearsal in a temporary copy: new package matched `dist` (36 files), rollback matched
  original hash, original Praxis working tree had 0 changed lines.

## What these results do NOT prove

- They do not prove model behaviour, skill activation, judgement quality or real-world audit
  completeness. Model-dependent cases are recorded separately in
  `evals/results/model-evaluation.md` and caveated there.
- They do not test a second runtime/provider or any external integration.
- They use synthetic fixtures only; no production data or destructive external tests were run.
- These results were recorded after remediation and documentation updates; re-run after any further
  edit. No claim is made for tests not listed.
