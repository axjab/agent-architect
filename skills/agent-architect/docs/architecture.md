# Agent Architect architecture

## Goals and constraints

Agent Architect is a reusable engineering specialist, not a domain-specific agent. It must design,
build, audit, evaluate, maintain and improve different kinds of agents while staying usable as
models, providers, frameworks, runtimes and protocols change. It must be simple enough to inspect,
strong enough to enforce consequential controls where practical, and honest about unverified claims.

## Two entry points, one methodology

- **Standalone repository agent:** launch a runtime at this repository root; it reads `AGENTS.md`.
  Long-running project state lives in `$ARCHITECT_DATA_DIR` (default `$HOME/data/agent-architect`),
  not in the public repo. Target repositories are named explicitly; the current working directory is
  never assumed to be the target.
- **Installable skill:** `skills/agent-architect/SKILL.md` is the canonical skill entry. It is
  self-contained with copies of `modes/`, `references/`, `templates/` and `scripts/` plus
  `PACKAGE.json`. It can be installed in another runtime and invoked as `/agent-architect` to work
  on another repository.

Root directories `modes/`, `references/`, `templates/` and `scripts/` are canonical source. `scripts/export_skill.py`
deterministically generates the copies beside `skills/agent-architect/SKILL.md` and generates
`dist/praxis/skills/agent-architect/` as the prepared Praxis replacement. `scripts/export_skill.py --check`
and `just check` detect resource drift, package-reference dangling paths and core hard-limit parity
between the two entries; mode-specific wording still requires review. The original Praxis prototype
is preserved until replacement acceptance; see `docs/praxis-replacement.md`.

## Components and rationale

| Component | Why it exists | Key boundary |
|---|---|---|
| `AGENTS.md` | Small root router, hard limits and operating method | Instructions are not a security boundary |
| `modes/` | Explicit contracts for discover/research/design/build/audit/evaluate/improve/recover | One job per mode; one-step tasks handled directly |
| `references/` | Reusable method, decision rules, security/evaluation/model/memory/portability guidance | Load on demand; no project secrets |
| `templates/` | Reproducible specs, audits, ADRs, eval cases and handovers | Instantiate; not live project state |
| `scripts/` | Read-only scan, validation, packaging, data-root scaffold, audit validator, snapshot/restore, eval runner | Deterministic; writes only explicit commands |
| `evals/` | Cases, synthetic fixtures, rubrics and recorded results | Test architect behaviour, not only syntax |
| `research/` | Forensic case study, verified sources with dates/limits/adopted practices | Evidence must support claims |
| `docs/` | Architecture, threat model, operator guide, limitations, replacement and handover | Operator-facing truth |
| `$ARCHITECT_DATA_DIR` | Project state, checkpoints, decisions, private notes/results | Never secrets or committed public data |

## Why not heavier infrastructure by default?

A framework, database, vector store, orchestrator or multi-agent layer adds dependencies, failure
modes, abstraction and maintenance. The method is built on plain text/standard formats and Python
stdlib scripts so it works across coding-agent runtimes. A target system may need a database,
sandbox, workflow engine or multiple agents when the mission justifies it; the architect recommends
those only with a concrete requirement/evidence (see `references/decision-guide.md`). This mirrors
the `business-agent` lesson: platform adoption should be justified by capability, ownership and
maintenance trade-offs, not trend.

## Runtime and model independence

Target output uses standard files/interfaces; runtime-specific hooks/config are optional convenience.
Model/provider selection is task-driven and recorded with dates/evidence; keys and machine paths stay
outside tracked files. Portability claims require a second-runtime test; the only current tested
runtime is documented in `docs/handover.md` and `docs/limitations.md`. The architecture does not
depend on `business-agent`, OMP, a specific provider or language.

## Data and state model

- Public repository: reusable method and tools only; no confidential target data, keys or secrets.
- Private data root: operator-owned project state, checkpoints, research notes, decisions and eval
  records; optional local git snapshots and clean-copy restore checks.
- Target repository: the target's own canonical state and implementation. Agent Architect never
  assumes ownership of target private data and never modifies a target during an audit.
- Derived/temporary files: caches/local workspace; independently rebuildable and excluded from
  public repo/backups as appropriate.

## Security architecture (summary)

Defense in depth is documented in `docs/threat-model.md` and `references/security.md`: treat
retrieved/external content as untrusted, use least-privilege tools/data, validate at boundaries,
require approval for consequential actions with verification/idempotency, keep secrets out of
repo/logs, review supply chain (skills/MCP/dependencies), and require synthetic adversarial tests
plus deployment-specific gates before sensitive/consequential use. The code-enforced pieces here are
read-only scanning by default, audit format validation, deterministic package drift checks, secret/
hardcoded-path detection in repository validation, and separate private data root. Model-behaviour
security remains a target evaluation requirement, not an assumed property.
