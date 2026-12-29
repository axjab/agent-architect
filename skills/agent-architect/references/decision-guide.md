# Choosing skill, script, agent or application

Ask: what does success look like, who triggers it, how repeatable/flexible is the path, what can go
wrong, and what is the cost of a wrong action?

| Form | Use when | Avoid when |
|---|---|---|
| Direct answer / saved prompt | one-off or rare judgement task, no persistent state | repeated work needing checks, provenance or collaboration |
| Skill package (`SKILL.md` + resources) | repeatable procedural knowledge, on-demand in an existing agent, no dedicated runtime | workflow needs tools/state/approval enforcement or independent operation |
| Deterministic script / CLI / conventional app | deterministic, testable operations; calculations, validation, parsing, scheduling; high reliability/repeatability | open-ended ambiguity/judgement is the core problem |
| Single persistent agent with modes/tools | open-ended work across related tasks, needs tools, memory, human interaction and recovery | a script or fixed workflow is sufficient; high-consequence autonomy without deterministic gates |
| Workflow with model steps | known sequence, predictable branches, checks between steps | path is inherently dynamic and branches unknown |
| Multi-agent system | demonstrated need for isolation/independent failure domains, parallel throughput, different trust boundaries or measurable capability gain | merely dividing departments/personas; coordination cost outweighs benefit |
| Database/vector store/extra service | measured query/concurrency/retrieval need or durability requirement | merely "AI apps usually have one" |
| Framework/orchestrator | concrete feature/maintenance/portability benefit you would otherwise build/test; understood internals | simple few-line API calls suffice; abstraction hides prompts/errors |

## Required justification for complexity

State the simpler option, why it fails for the mission, the measurable benefit of the added
component, its operational cost/risk and how you will verify it. A claimed benefit not measured is
a hypothesis, not a reason to ship complexity.

## Agent or automation?

If the path is fixed and deterministic, write a script/workflow with model steps only where needed.
If success needs dynamic decisions/tool selection/ambiguity handling, use an agent with bounded
tools, explicit state and recovery. If individual actions are consequential, keep authorization at
the execution boundary regardless of how it is called. See `references/architecture.md`.
