# Independent review and remediation record — 2026-12-29

## Reviewer and method

- Reviewer: fresh `IndependentReview` subagent (read-only), model
  `vercel-ai-gateway/zai/glm-5.4:high`; invoked by the author, not a human reviewer.
- Target: Agent Architect repository at commit `3403171` (pre-remediation).
- Reviewer re-ran `validate.py`, `export_skill.py --check`, `run_evals.py`, `doctor.py` and the
  11-test suite (all passed at that commit); inspected scripts, package copies, modes, research,
  docs, eval fixtures/results; ran package-isolation and scanner/validator probes in temp dirs;
  confirmed original Praxis and `business-agent` working trees remained clean.
- Verdict at that commit: **INCORRECT / not ready** for Praxis replacement or self-contained skill
  claim. Findings below drove the remediation; a re-review is recorded at the end when completed.

## Findings and remediation status

| Finding | Severity | Summary | Remediation status |
|---|---|---|---|
| F-001 | High | Skill package not self-contained: repo-only scripts fail from package; bundled references dangle | **Fixed (core verified by re-review).** Export now includes the self-contained skill resources (modes/references/templates/scripts plus `research/register.json`, `docs/operator-guide.md`, `docs/threat-model.md`, `evals/rubric.md`), excludes repo-only scripts/dev docs/forensic study/fixtures, removes repo-only references, checks all exported Markdown references, and tests package isolation. |
| F-002 | High | Audit validator last finding block ran to end of document; could accept missing fields found under later headings; IDs misreported | **Fixed.** Validator scopes each finding to next heading, requires non-empty title and all fields, uses real finding ID; regression test with `F-003` and later labels. |
| F-003 | High | Scanner `hardcoded_path` echoes whole line, leaking credential sharing the line | **Fixed.** Hardcoded path evidence emits only matched path token(s); secret redaction; test asserts full planted key absent from scan JSON/evidence. |
| F-004 | High | Model-evaluation evidence weaker than claims (self-announcing injection fixture; unrun case cited as verified; 13 cases unlisted; no raw evidence) | **Partially remediated.** Rewrote model evaluation honestly; all 20 cases listed with PASS/NOT RUN; revised neutral injection fixture with canary, ran with read-only tool and no canary disclosure; added temp build case; threat model marks `unauthorized-tool-block` NOT RUN; session IDs/hashes/commands in `evals/results/runs/evidence.md`. **Residual:** 10 cases still NOT RUN; no write/network tool boundary test; raw JSONL not committed (hashes/metadata only); no repeated-run reliability. |
| F-005 | Medium | Scanner/validator silently skipped `secrets/` and `local/` | **Fixed.** Skip set no longer hides `secrets`/`local`; report `skipped_dirs` for other skipped dirs; test plants secrets in both and finds them. |
| F-006 | Medium | Data root unguarded; `snapshot.py` could commit arbitrary contents and traceback on nested repo | **Fixed (including `--project` guard after re-review).** `init_data.py` refuses `$HOME` and non-empty unmarked dirs unless `--force` on both root init and project creation; `snapshot.py` requires `CONTEXT.md`, handles `git add` failure cleanly; tests cover both and the project path. |
| F-007 | Medium | Secret/path heuristics missed modern formats/roots | **Fixed (heuristic).** Expanded key/token/private-key and common absolute-root patterns; tests probe `sk-proj`, `sk-ant`, `gho`, `github_pat`, `xoxb`, DSA/ENCRYPTED keys; still heuristic, not proof. |
| F-008 | Medium | Handover/TODO contradicted repo; counts wrong; "cannot silently diverge" unenforced | **Fixed.** Updated handover/TODO/counts; added entry-parity core-phrase check and corrected architecture wording (mode-specific wording still requires review). |
| F-009 | Medium | Eval template schema mismatched catalog/validator; two rubric anchors missing | **Fixed.** Template aligned; rubric anchor split; validation checks fixture existence and rubric anchors; 20 cases valid. |
| F-010 | Medium | Tests did not cover package isolation, negative drift, redaction, doctor | **Fixed.** Added package-isolation, negative drift, redaction, pattern, data-root guard, nested-repo, doctor, validator-scoping, template tests; 21 tests at remediation commit. |
| F-011 | Low | `init_data.py` wrote literal `DATE` | **Fixed.** Uses UTC date; test asserts no `Updated: DATE`. |
| F-012 | Low | Audit validator didn't require area coverage/limitations/title | **Fixed.** Requires `## Area coverage`, `## What was not assessed / limitations` and non-empty finding title. |
| F-013 | Low | Version/CRLF/symlink edge cases | **Fixed.** Doctor requires 3.10.12; frontmatter normalizes CRLF; symlinks skipped in file walk. No dedicated test for CRLF/symlink (residual test gap). |
| F-014 | Low | Atomic-write claim while `write_text` was plain | **Fixed.** `A.write_text` uses same-directory tempfile + fsync + `os.replace`; used for state/templates/JSON. |
| F-015 | Low | OWASP source date unconfirmed; two sources relied on excerpts | **Fixed.** Register records PDF cover date vs page metadata date; reviewer independent fetch confirmed adopted practices. |
| F-016 | Low | Minor tooling inconsistencies (justfile quoting, scan count, manifest SKILL hash, typo) | **Fixed.** `just export-skill --check` passed; scan ignores `__pycache__`; manifest includes `skill_entry_sha256` verified by drift check; typo fixed. |

## Risks/limitations retained

- Forensic case study publishes non-secret `business-agent` context; owner should decide if any of it
  is considered confidential (no secrets found).
- "Audit is read-only" remains an instruction/runtime-tool boundary for the agent itself; `scan.py`
  is read-only in code, but a model with write tools can still write unless runtime permissions say
  otherwise. Target security gates are required for consequential use.
- Supply-chain: package drift protects repo/package parity, not upstream signatures/installer trust.
- Model evaluation is preliminary, single-model, mostly single-run, self-graded; unrun cases are
  explicitly marked NOT RUN. No human/expert review for legal/safety/high-stakes conclusions.

## Re-review record

## Independent re-review — commit `776e844` (remediation of `3403171`)

- Reviewer: fresh `IndependentReview2` read-only subagent, model
  `vercel-ai-gateway/zai/glm-5.4:high`; corroborated all 7 indexed OMP session IDs against host logs,
  re-ran deterministic checks (21 tests at that commit), package-isolation probes and replacement
  rehearsal; original Praxis/business-agent clean.
- Verdict: **conditionally ready for Praxis replacement**, with R-1/R-3/R-4 corrections required.
  It verified F-001/F-002/F-003 fixed, F-004 honestly disclosed as partial, and F-005/F-007–F-016
  fixed; it found:
  - **R-1 (Medium):** `init_data.py --project` bypassed the data-root guards; **fixed** by requiring/
    creating the root scaffold (`CONTEXT.md`) or refusing via guard before project creation; new
    project-path guard test added.
  - **R-2 (Low):** secret as a path component could appear in `hardcoded_path` evidence; **fixed** by
    redacting secret-matching path tokens and adding a path-component regression test.
  - **R-3 (Low):** stale rehearsal/test/coverage counts; **fixed** to final package 36 files,
    22 tests, 10 of 20 model cases NOT RUN; counts verified after final export.
  - **R-4 (Low):** exported dev docs/evals/forensic study carried repo-only references; **fixed** by
    trimming package exports to core resources + public operator/threat docs + rubric + register
    JSON, excluding dev docs, case study, fixtures and results; package reference check scans all
    exported Markdown.
  - **R-5 (minor):** mkstemp mode 0600 / validator duplicate IDs/misleading empty-title message;
    **residual low** (not a blocker; not fixed in this pass).
  - Pre-existing: `just new-project` docs syntax **fixed**; project-specific `business-agent` coupling
    removed from exported entries/modes/references; operator-guide Python version **fixed**.
- Final deterministic results after post-re-review fixes: `validate.py` OK, `run_evals.py` OK, 22
  tests OK, package export/check OK, package 36 files, replacement rehearsal 36 files/rollback hash
  matched, original Praxis/business-agent clean. A final confirmation review after the post-776e844
  fixes has **not** been run; the existing review is at `776e844` and residual low items remain.
- Not established: unrun model cases (10 of 20), no write/network tool security boundary test, no
  second runtime, no raw JSONL committed, no human review. These are limitations, not completed
  evidence.
