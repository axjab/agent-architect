# Architecture selection and agent-computer interfaces

## Decision guide

Use the smallest form that satisfies the mission and failure cost. See `references/decision-guide.md`
for the comparison table. A framework is justified when it supplies a concrete capability,
maintenance or portability benefit you would otherwise build and test; not merely because it is
popular. A single capable agent with modes and tools is the default starting point for open-ended
work. Multi-agent architecture requires a measurable justification such as hard isolation,
independent failure domains, genuinely parallel throughput or demonstrated accuracy gain.

Anthropic distinguishes **workflows** (predefined code paths orchestrating models/tools) from
**agents** (models dynamically direct their process and tool use), and recommends finding the
simplest solution, often a single optimized LLM call with retrieval/examples (`R-002`). ReAct shows
interleaving reasoning and actions grounds decisions in environment observations (`R-001`). Use
these patterns where they help; do not turn either into a mandatory loop.

## Agent-computer interface (ACI)

SWE-agent research shows interface design itself materially affects agent performance (`R-003`);
Anthropic's tool guidance recommends clear names, examples, edge cases, boundaries, and reducing
formatting friction/poka-yoke parameters (`R-004`). Concrete rules:

- Tools should have narrow, explicit contracts: purpose, parameters/types, examples, failure output,
  idempotency/approval requirements and boundaries from other tools.
- Prefer structured output and deterministic parsing at trust boundaries; validate model output
  before consequential writes.
- Keep tool outputs bounded; summarize deterministic extraction rather than dumping huge files.
- Make destructive/external effects explicit and gate them outside the prompt where possible.
- Test tool selection and arguments on representative cases, not only final text.

## Tools, models and orchestration

- Use deterministic scripts for repeatable operations (IDs, validation, search, file writes,
  calculations, state transitions); reserve judgement for ambiguity, synthesis, planning and tradeoffs.
- Provider abstraction: define task classes (classify/extract, research/draft, strategy review),
  configured outside the repo; keys never in tracked files; route confidential/restricted data per
  policy. Model claims are date-stamped and task-evaluated (`references/model-selection.md`).
- State and memory: local files/structured records are canonical when appropriate; derived indexes
  rebuildable; choose a database only for measured query/concurrency needs. See `references/memory.md`.
- Scheduling/background execution: add only when proactive behavior is a requirement and bounded by
  budgets/approval; make interrupted runs recoverable.
- Interfaces: CLI/file interfaces are cheapest; browser/GUI/API/messaging chosen by actual user and
  action surface. Verify the real surface when UI changes.

## Anti-patterns

- Persona/folder structure that does not change behavior; workflow jargon with no consumer.
- Prompt-only enforcement of consequential rules; hidden hooks; stale schema checks in code.
- Context loading of the whole workspace; memory as unbounded transcripts; duplicated facts.
- Multi-agent org charts without a measured necessity; vector store before a measured retrieval failure.
- Monolithic prompts with no acceptance criteria; claiming framework portability without tests.

## Evidence boundary

Research and role-agent case-study experience support outcome-first, simple composable architectures,
deliberate ACI, explicit state/contracts and deterministic gates. They do not prove that one runtime,
framework or multi-agent design is universally better. Validate the selected architecture on the
actual mission and environment.
