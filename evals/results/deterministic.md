# Deterministic verification results — 2026-12-29

Environment: Linux x64, Python 3.13.5, Git 2.47.3, repository root (machine-specific path omitted);
paths in commands are relative; no external services used.

## Commands run

```bash
python3 scripts/export_skill.py
python3 scripts/validate.py
python3 scripts/run_evals.py
python3 -m unittest discover -s tests -v
```

## Results observed

- `scripts/validate.py`: `OK: Agent Architect contracts, references, research register, eval coverage and package are valid.`
- `scripts/export_skill.py --check`: `OK: skill and Praxis packages match canonical resources.`
- `scripts/run_evals.py`:
  - eval catalog covers 20 required cases
  - seed fixture scan found 5 finding types, fixture unchanged
  - mini role fixture scan clean
  - audit validator accepts good and rejects bad (14 errors)
  - skill package and Praxis distribution match canonical resources
  - deterministic eval suite passed
- `unittest`: 11 tests passed (`OK` in 13.769s) covering validation, read-only scan, seeded defects,
  miniature clean fixture, audit validator, export parity, data-root/project scaffold, snapshot/restore,
  missing-mode-section validation, eval harness and run-evals.

## What these results do NOT prove

- They do not prove model behaviour, skill activation, judgement quality or real-world audit
  completeness. Model-dependent cases are recorded separately in
  `evals/results/model-evaluation.md`.
- They do not test a second runtime/provider or any external integration.
- They use synthetic fixtures only; no production data or destructive external tests were run.
- These results were recorded before the final documentation/model-evaluation passes; re-run after
  the last edit before handover and update if needed.
