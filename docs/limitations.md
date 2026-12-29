# Known limitations and unverified claims

This file is kept current with observed evidence; see `evals/results/` and `docs/handover.md` for the
latest run records. Do not infer unlisted capabilities from file presence alone.

## Verified (as recorded by deterministic checks)

- Repository structure, mode contracts (`Inputs`/`Process`/`Outputs`/`Check`), references, template
  presence, research register structure and source-ID links, 20-case eval coverage, secret/hardcoded
  path heuristics and package drift checks are validated by `scripts/validate.py`.
- Read-only scan of a target repository and detection of seeded issues in a synthetic fixture are
  covered by deterministic tests and `scripts/run_evals.py`.
- Audit report format validation, data-root initialization/project scaffold, skill export parity,
  private-state snapshot and clean-copy restore are covered by scripts/tests.
- Skill package and Praxis distribution are generated from the same canonical resources and checked
  for drift.

## Model-dependent evaluation status

- Deterministic mechanics do not prove skill activation, model judgement quality, or real-world
  agent-building effectiveness. Preliminary OMP/DeepSeek single-run results are recorded in
  `evals/results/model-evaluation.md`; 10 of 20 required cases are NOT RUN and per-case status is
  listed there.
- The available runtime/model was used only for the cases recorded there. Do not extrapolate a
  single run or a sample to universal reliability. Repeated-run reliability (pass^k) and
  cross-model/provider comparison are NOT established.
- Model-as-judge results are not ground truth; calibration against human-labelled examples and an
  independent reviewer is required for high-stakes tasks. An independent reviewer audited commit
  `3403171`; remediation and the independent re-review at `776e844` are recorded in
  `evals/results/independent-review.md`; post-re-review fixes are in the final commit and a final
  confirmation review has not been run.

## Runtime, installation and portability

- OMP is the reference runtime for standalone/skill smoke checks. Other runtimes (OpenCode, Claude
  Code, Codex, etc.) are not claimed compatible until a recorded installation/activation test is
  performed; Agent Skills format support alone is not proof.
- No published/installed Praxis release was changed by this work unless explicitly recorded in
  `docs/praxis-replacement.md`. The replacement is staged/generated and requires authorized sync.
- No external services, APIs, databases, MCP servers or real production targets were used in tests.
  No destructive/security tests were run against real systems or external services.
- Model/provider pricing/terms and external documentation change; recommendations are date-stamped
  and must be re-checked before decisions.

## Functional limitations

- Agent Architect is a method + deterministic tooling + skill/repo packaging, not a platform that
  executes all target agents. A target agent's runtime, model calls, approvals, sandbox and
  integrations depend on its chosen runtime/environment and must be implemented/tested there.
- Independent audit is a workflow/report contract; it is not a guarantee of completeness or a
  substitute for human/expert review on legal, safety or high-stakes security matters.
- Security validation here is heuristic/adversarial-fixture based; scanners can have false positives/
  negatives. They are supporting signals, not proof.
- Prompt injection and model behaviour cannot be fully controlled by instructions; consequential
  actions need runtime-enforced boundaries and synthetic/controlled testing.
- `scripts/validate.py` does not validate arbitrary target repositories fully; `scripts/scan.py`
  supplies mechanical observations, and a real audit requires reading/tracing the target.
- Private state recovery relies on operator snapshots/backups; no remote/offsite backup service is
  built in. `snapshot.py`/`restore_check.py` are local convenience mechanisms.

## What would close gaps (in priority order)

1. Record actual model-based results for activation, design/build quality, audit quality and
   security cases with exact model/runtime/config/cost/repeats; repeat nondeterministic cases.
2. Obtain and record an independent review from a fresh reviewer (prefer different model family or
   human) and remediate confirmed findings.
3. Verify a second runtime/installation and document exact commands/results before claiming support.
4. Expand fixtures only from observed failures; keep deterministic tests focused on consumer-visible
   bugs and contracts.
5. If high-stakes external actions are targeted, implement and test runtime-enforced permissions,
   approval/verification, sandbox and egress controls in that environment.
