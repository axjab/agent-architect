# Research and select methods, tools and architecture

One job: gather verified evidence and compare meaningful options before recommending a design.
Research is not a bibliography exercise: every adopted claim must change a concrete design or test
decision.

## Inputs

- Working: discovery/requirements, target repository path, constraints, candidate options and
  current model/runtime environment.
- Reference: `references/method.md`, `references/architecture.md`, `references/security.md`,
  `references/model-selection.md`, `references/evaluation.md`, `references/portability.md`,
  `research/register.json`.

Do NOT load: unrelated sources or the entire library; read only sections relevant to the decision.

## Process

1. **State the decisions research must inform.** List the concrete choice(s), acceptance criteria
   and what would make an option unsuitable. Prefer existing code/files when they answer the question.
2. **Classify sources.** Prefer peer-reviewed papers, primary technical documentation, standards,
   official security guidance and inspectable source. Treat vendor guidance and practitioner reports
   as supplementary; note publication/revision dates and retrieval/check dates.
3. **Evaluate fit and limits.** For each option record what it solves, assumptions, evidence
   (experimental/standard/opinion), maintenance/license/security posture, operational cost and where
   it is inappropriate. Do not recommend a project solely by popularity or star count.
4. **Test portability and model assumptions.** Prefer standard file formats and documented interfaces;
   require actual runtime/model checks before claiming compatibility. Define candidate models by
   required capabilities first (see `references/model-selection.md`).
5. **Update reusable evidence.** Add verified sources to `research/register.json` with stable IDs,
   URLs, dates, type, claim and limitation notes; update project research notes when reused. When
   evidence conflicts, preserve both and state which is authoritative and why.
6. **Recommend.** Choose the smallest option meeting requirements, list rejected alternatives and
   why, state residual uncertainty, and route to `modes/design/CONTEXT.md`.

## Outputs

- Updated `research/register.json` (reusable verified sources) and project research notes under
  `$ARCHITECT_DATA_DIR/projects/<slug>/research/`.
- A concise recommendation or options comparison with evidence, limits and a design implication.

## Check

Every important factual claim has a source and checked date or is labelled founder-provided /
assumption / unknown; cited sources actually support the claim; no invented benchmarks or costs;
recommendations explain why alternatives were rejected; dates make model/tool recommendations
revisitable; private data and secrets remain outside the repository.
