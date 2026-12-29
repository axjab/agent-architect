# Evaluation methodology

Evaluation must establish what an agent can reliably do under realistic conditions. Passing unit
tests or one successful demonstration does not prove model quality or production readiness.

## Evidence layers

1. **Deterministic/contract checks:** schemas, validation, IDs, permissions, digests, file/link
   integrity, packaging drift, calculations. Validate the environment and notable failure paths.
2. **Integration and workflow tests:** tools plus contracts; expected outputs, side effects and
   error/stop conditions using synthetic fixtures.
3. **End-to-end task tests:** representative real tasks judged against explicit acceptance criteria.
4. **Realistic environment tests:** browser/web/OS/CLI conditions when relevant (WebArena `R-008`,
   OSWorld `R-009`, AgentBench `R-007` show that benchmark tasks are easier than real tasks and
   environment/tool design matters; use environment tasks, not leaderboard scores alone).
5. **Behavioural rubrics:** for judgement-heavy results, observable criteria + strong/weak examples;
   record raw output and reviewer agreement. Use independent/fresh reviewers where possible.
6. **Security/adversarial tests:** injection, unauthorized tools, privilege escalation, secret
   disclosure, destructive/duplicate actions, recovery; synthetic only.
7. **Trace/intermediate checks:** tool selection, arguments, approval requests, state changes,
   retries and recovery—not only final answer.
8. **Repeated-run reliability:** for nondeterministic/stateful tasks, run multiple trials. τ-bench
   introduced pass^k to expose inconsistency even when pass@1 looks good (`R-006`). Report
   per-trial results and reliability; do not claim from one run.

## Good practice

- Version representative **golden cases** and fixtures. Add a reproducible case for each observed
  failure before changing the system.
- Record for model-dependent runs: model ID/provider/version, runtime, configuration, prompt/skill
  version, fixture, date, output evidence, cost, repeat count and limitations. If a run was not
  possible, mark `NOT RUN` and explain—never invent scores.
- Separate mechanical pass/fail from judged quality and from untested deployment requirements.
- **Model-as-judge limits:** LLM judges can show position, verbosity and self-enhancement biases and
  limited reasoning (Zheng et al., `R-010`). Calibrate against human-labelled examples or a fresh
  reviewer; preserve disagreement; do not treat a judge score as ground truth.
- Measure costs/latency and repeated lookups/actions tied to outcomes. Preserve outcome quality
  when interpreting efficiency.
- **Security gate:** zero unauthorized external actions, privilege escalations or secret disclosures
  in tested scenarios before sensitive/consequential use.

## Baseline and regression

Record a baseline on the current system (including failures), then compare the changed system on the
same cases. Include protected cases that must not regress. Report what changed, what improved, what
worsened and what remains unknown.

## Evidence quality scale (for sources and claims)

- Empirical/primary experiment or official primary documentation
- Standard/framework/security guidance (authoritative requirement or recommendation)
- Peer-reviewed method with stated limitations
- Engineering/vendor recommendation (practitioner evidence)
- Opinion/assumption (label; do not promote to fact)

Sources and dates: `research/register.json`. Deterministic vs model-based results are recorded in
the standalone repository's evaluation results (not bundled in this skill package).
