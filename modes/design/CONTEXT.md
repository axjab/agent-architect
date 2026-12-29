# Design the smallest sufficient system

One job: produce an explicit, testable system specification, workflow contracts, data model,
permissions, failure/recovery design and acceptance criteria before substantial implementation.

## Inputs

- Working: discovery summary, research/decision record, target repository path; existing system
  spec/routes when modifying an agent; project state in `$ARCHITECT_DATA_DIR`.
- Reference: `templates/system-spec.md`, `templates/mode-context.md`, `templates/adr.md`,
  `references/architecture.md`, `references/memory.md`, `references/security.md`,
  `references/evaluation.md`.

Do NOT load: unrelated projects, full source archive or secrets.

## Process

1. **Choose the simplest architecture.** Confirm whether a skill, workflow, single agent or
   multi-agent/service is justified by requirements and evidence. Record meaningful alternatives
   and consequences in an ADR only when consequential (`templates/adr.md`).
2. **Define a representative end-to-end run first.** Trace trigger → inputs/authority → processing
   (deterministic vs model judgement) → output/consumer → persistent state → failure/stop. One
   complete run beats a folder diagram.
3. **Specify contracts.** For each recurring workflow write Inputs (exact sources/authority),
   Process, Outputs, side effects and Check. Identify deterministic tools; reserve model judgement
   for ambiguity, synthesis and decisions. Validate external/model output at consequential boundaries.
4. **Define data and memory.** Entities with stable IDs, authority/provenance, lifecycle/status,
   retention, canonical vs derived storage, cold-start recovery, corrections and privacy. Separate
   reusable references from per-run artifacts. Avoid vectors/services unless a measured retrieval
   or concurrency need requires them.
5. **Define permissions and failure behavior.** What the agent may read/write autonomously, what
   needs approval, where controls are technically enforced, how ambiguous/interrupted operations are
   reconciled, how retries are made safe and what is logged.
6. **Define evaluation and acceptance.** Normal cases, failure cases, adversarial/security cases,
   repeated-run reliability, cost/latency limits and who reviews judged output. Complete
   `templates/system-spec.md` and update `SPEC.md` in the target repository when one exists.
7. **Handoff.** Ask the user to review consequential trade-offs; unresolved non-blocking items are
   `OPEN:` with owners. Route implementation to `modes/build/CONTEXT.md`.

## Outputs

- Target `SPEC.md` (or specification artifact) using `templates/system-spec.md`.
- Workflow contracts/modes under the target's appropriate location; ADR/decision record when
  consequential; acceptance and evaluation plan; project state updated.

## Check

One complete run is traceable end to end; each recurring workflow names inputs, outputs, consumer,
state change, failure and check; deterministic vs model responsibility is explicit; permissions and
privacy boundaries are enforceable or residual risk is stated; acceptance cases are observable;
no unapproved architecture expansion or speculative framework/database is introduced.
