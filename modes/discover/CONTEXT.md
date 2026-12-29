# Discover and specify the real problem

One job: turn an idea, request or existing fragmented system into a clear mission, outcome, user,
environment and scope decision. Ask only what materially changes the design; record assumptions
when a missing answer does not block responsible work.

## Inputs

- Working: user request or existing agent repository path (explicit target); available files,
  environment facts, constraints and prior project state in `$ARCHITECT_DATA_DIR`.
- Reference: `references/method.md`, `references/architecture.md`, `references/security.md`,
  `templates/project-state.md`.

Do NOT load: the whole target repository when a scan or specific files suffice; unrelated private
projects; secrets; runtime conversation history as authoritative state.

## Process

1. **Clarify outcome first.** State the intended user, recurring trigger, expected deliverable or
   action, operating environment, success observation and material failure conditions. Do not start
   from folders, models or frameworks.
2. **Classify the need.** Choose the smallest sufficient form: saved prompt/skill, deterministic
   script/conventional app, single agent with modes, or (only with evidence) multi-agent/service.
   Explain why simpler forms do not satisfy the outcome.
3. **Map inputs, authority and boundaries.** Identify authoritative vs derived data, external
   dependencies, read/write capabilities, consequential actions requiring approval, privacy
   constraints and persistence lifecycle.
4. **Separate facts, assumptions and unknowns.** Record user-provided facts, verified facts,
   assumptions with owners, and `OPEN:` decisions. Ask only when missing information blocks a
   responsible design; otherwise state the assumption and proceed.
5. **Define acceptance before building.** Write observable pass/fail criteria, representative
   normal and failure cases, cost/reliability targets and a stop condition.
6. **Decide whether to proceed.** For a simple task, answer directly or route to a single mode; do
   not force a large questionnaire or directory scaffold. For a build, create/update project state
   (see `templates/project-state.md`) and route to `modes/design/CONTEXT.md`.

## Outputs

- Discovery summary and project state under `$ARCHITECT_DATA_DIR/projects/<slug>/` (or inline for a
  one-off question).
- A scope decision: smallest sufficient form, explicit assumptions/`OPEN:` items, acceptance and
  next route. For an existing system, a read-only request goes to `modes/audit/CONTEXT.md`.

## Check

Outcome, user, trigger, environment, acceptance and authority are stated; no framework/multi-agent
choice is made without evidence; unknowns are labelled; no private data copied into the repository;
the chosen route matches the scope (one-step work is not forced into a mode).
