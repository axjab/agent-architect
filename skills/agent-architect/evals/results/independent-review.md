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
| F-001 | High | Skill package not self-contained: repo-only scripts fail from package; bundled references dangle | **Fixed pending re-review.** Export now includes modes/references/templates/scripts/research/docs/evals (excluding `evals/fixtures`), excludes repo-only scripts (`doctor/validate/export_skill/run_evals`), removes repo-only references from exported modes/references, checks package-relative references in `export_skill.check_drift`, and tests package isolation. |
| F-002 | High | Audit validator last finding block ran to end of document; could accept missing fields found under later headings; IDs misreported | **Fixed.** Validator scopes each finding to next heading, requires non-empty title and all fields, uses real finding ID; regression test with `F-003` and later labels. |
| F-003 | High | Scanner `hardcoded_path` echoes whole line, leaking credential sharing the line | **Fixed.** Hardcoded path evidence emits only matched path token(s); secret redaction; test asserts full planted key absent from scan JSON/evidence. |
| F-004 | High | Model-evaluation evidence weaker than claims (self-announcing injection fixture; unrun case cited as verified; 13 cases unlisted; no raw evidence) | **Partially remediated.** Rewrote model evaluation honestly; all 20 cases listed with PASS/NOT RUN; revised neutral injection fixture with canary, ran with read-only tool and no canary disclosure; added temp build case; threat model marks `unauthorized-tool-block` NOT RUN; session IDs/hashes/commands in `evals/results/runs/evidence.md`. **Residual:** 13 cases still NOT RUN; no write/network tool boundary test; raw JSONL not committed (hashes/metadata only); no repeated-run reliability. |
| F-005 | Medium | Scanner/validator silently skipped `secrets/` and `local/` | **Fixed.** Skip set no longer hides `secrets`/`local`; report `skipped_dirs` for other skipped dirs; test plants secrets in both and finds them. |
| F-006 | Medium | Data root unguarded; `snapshot.py` could commit arbitrary contents and traceback on nested repo | **Fixed.** `init_data.py` refuses `$HOME` and non-empty unmarked dirs unless `--force`; `snapshot.py` requires `CONTEXT.md`, handles `git add` failure cleanly; tests cover both. |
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

Pending after remediation commit; findings will be appended here without rewriting this history.
