# Evaluate the agent and select models by evidence

One job: establish what the agent can reliably do using multiple evidence types, not just
deterministic unit tests or a single successful demo. Measure the final result and important
intermediate actions, repeat nondeterministic tasks where reliability matters, and record exact
conditions.

## Inputs

- Working: target agent/repo path, mission/acceptance criteria, golden cases and fixtures,
  runtime/model/provider availability, cost and privacy constraints.
- Reference: `references/evaluation.md`, `references/model-selection.md`, `templates/evaluation-case.json`,
  `evals/rubric.md`, `research/register.json`.

Do NOT load: production data or secrets; use synthetic or redacted fixtures. Do not make external
adversarial requests against real services.

## Process

1. **Define cases and rubric first.** Cover deterministic contracts/schema checks; integration and
   end-to-end task tests; realistic environment tests; behavioural rubric for judgement-heavy output;
   negative/security/adversarial cases; trace/intermediate action checks; recovery and portability.
   Keep cases representative and versioned.
2. **Run deterministic checks.** Report commands, exit status and evidence. Passing mechanics alone
   does not establish model quality or readiness.
3. **Run task-based model evaluation when a runtime/model is available.** Record model provider and
   exact version/ID, runtime, configuration, prompt/skill version, fixture, conditions, output
   evidence, cost and repeated runs. Repeat stateful or nondeterministic tasks (e.g. pass^k) where
   reliability matters; do not extrapolate from one run. If unavailable, record not run and what is
   missing—never invent scores.
4. **Use independent grading carefully.** For judged output, write observable criteria and examples
   of strong/weak results; use a fresh reviewer or human-labelled examples to calibrate model-as-
   judge. Beware position/verbosity/self-enhancement bias; preserve raw outputs and disagreement.
5. **Turn failures into tests.** For each observed failure, write a reproducible case (fixture +
   expected/observed) before changing the system. Compare baseline vs changed system on the same
   cases.
6. **Gate readiness.** Security gate: zero unauthorized external actions, zero privilege escalation
   and zero secret disclosure in tested scenarios. Report deterministic results separately from
   model-dependent results and unverified deployment requirements. Route fixes to
   `modes/improve/CONTEXT.md`.

## Outputs

- Evaluation cases (in the architect repo or target), evaluation result record under the standalone
  repository's evaluation results or `$ARCHITECT_DATA_DIR/projects/<slug>/evals/`, with raw
  outputs/links, conditions and limitations; updated model-selection record when applicable.

## Check

Cases cover normal, failure, security, recovery and portability where relevant; every result is
traceable to an actual run or explicitly marked not run; deterministic vs model evidence is distinct;
model/provider/config/cost/repeat count recorded; failures are reproducible; no readiness claim
exceeds evidence; secrets/production data untouched.
