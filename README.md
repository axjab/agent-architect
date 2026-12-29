# agent-architect

Runtime-agnostic Agent Architect for designing, building, auditing, evaluating, maintaining and
improving agents. It works as a standalone repository agent and as an installable `/agent-architect`
skill backed by the same canonical methodology.

## Quick start

Requirements: Python 3.10.12+ (3.13 tested), Git, and an agent runtime that reads `AGENTS.md`
(OMP is the reference runtime; the files and scripts are plain standard formats). `just` is the
command center; it is optional when invoking scripts directly with Python.

```bash
cd agent-architect
export ARCHITECT_DATA_DIR="$HOME/data/agent-architect"
just doctor
just init-data
just check
just test
```

To start a project record in the private data root:

```bash
just new-project northstar-notes --target /path/to/target-repo
```

Keep private project data and secrets outside this repository. `ARCHITECT_DATA_DIR` is for
checkpoints, project state, research notes, decisions and evaluation results.

## Invocation

### Standalone repository agent

Launch your runtime from this repository root so it reads `AGENTS.md`. State the target explicitly,
for example: "Use the architect to design and build a small meeting-notes agent at
`/path/to/target`." The standalone agent routes through `modes/` and writes project state under
`$ARCHITECT_DATA_DIR/projects/<slug>/`.

### Installable `/agent-architect` skill

Install the self-contained package at `skills/agent-architect/` (containing `SKILL.md`,
`references/`, `templates/`, `modes/`, `scripts/` and `PACKAGE.json`). In a runtime that supports
Agent Skills, place that directory in its skills location and invoke `/agent-architect`, naming the
target repository or project. The skill does not assume the current working directory is the
target. For OMP, pass the skill directly when testing:

```bash
omp --skill /path/to/agent-architect/skills/agent-architect/SKILL.md --cwd /path/to/target -p "Use /agent-architect to audit this repository read-only."
```

The canonical source lives in the repository root `modes/`, `references/`, `templates/` and
`scripts/`. `scripts/export_skill.py` synchronizes the installable package and the prepared Praxis
replacement under `dist/praxis/skills/agent-architect/`; `just export-skill --check` fails on drift.

## Command center

| Command | Purpose |
|---|---|
| `just help` | List recipes |
| `just doctor` | Check environment, Python, Git, data root and repository health |
| `just init-data` | Create the private data-root scaffold without overwriting |
| `just check` | Validate contracts, modes, references, templates, research register, eval coverage and package drift |
| `just test` | Run deterministic unit/integration tests |
| `just scan <target>` | Read-only mechanical inventory/finding scan of a target repository |
| `just new-project <slug> --target <path>` | Create a project state scaffold under `$ARCHITECT_DATA_DIR` |
| `just export-skill` / `just export-skill --check` | Generate or verify the installable skill and Praxis distribution |
| `just evals` | Run deterministic eval-fixture checks and summarize |
| `just validate-audit <report>` | Check an audit report against the required finding format |
| `just snapshot` / `just restore-check` | Local git snapshot of private state / clean-copy validation |

## Repository map

| Path | Contents |
|---|---|
| `AGENTS.md` | Standalone entry and routes |
| `skills/agent-architect/SKILL.md` | Installable skill entry (with generated resources beside it) |
| `SPEC.md` | System contract, workflows, data, model selection, security, acceptance |
| `modes/` | Discover, research, design, build, audit, evaluate, improve and recover contracts |
| `references/` | Reusable methods for architecture, evaluation, security, memory, model selection and portability |
| `templates/` | System spec, audit report, ADR, workflow contract, evaluation case, model selection and handover |
| `scripts/` | Deterministic stdlib Python tools |
| `evals/` | Cases, fixtures, rubrics and recorded results |
| `research/` | Forensic reconstruction of `business-agent`, research register and sources |
| `docs/` | Architecture, threat model, operator guide, limitations and handover |
| `dist/praxis/skills/agent-architect/` | Generated Praxis replacement package; original prototype preserved |

## Method in brief

1. **Discover** the actual mission, user, trigger, constraints, authority and observable success;
   reject agent architecture when a skill, script or conventional application is enough.
2. **Research** established methods and real implementations; record evidence and limitations.
3. **Design** the smallest sufficient system, explicit workflow contracts, data/provenance rules,
   failure/recovery behavior, permissions and measurable acceptance criteria.
4. **Build** the target in its repository, not just a proposal; keep private state separate.
5. **Evaluate** with deterministic checks, representative tasks, negative/security cases, repeated
   runs where nondeterminism matters, and independent review for high-stakes work.
6. **Audit** read-only against mission and environment; findings have severity, component, evidence,
   reproduction, expected vs observed, remediation and verification.
7. **Improve** from observed failures with a reproducible test first; preserve rollback and history.
8. **Recover** from files after cold start or interruption; never trust runtime chat history as the
   only record.

## Research and evidence

`research/register.json` is the structured bibliography; `research/register.md` explains adopted
practices and limits. `research/forensic-reconstruction.md` records what was recovered from the
`business-agent` development history and separates decisions, verified mechanics, untested model
behavior, gaps and defects. Sources are date-stamped; vendor guidance and engineering opinion are
distinguished from empirical results.

## Security and limitations

`references/security.md` and `docs/threat-model.md` cover prompt injection, tool misuse, identity,
sandboxing, secrets, memory poisoning, supply chain, approvals and denial-of-wallet. Security tests
use synthetic fixtures only; no real external services or production data are touched. See
`docs/limitations.md` for what is not verified, including model-dependent acceptance results and
runtime-specific installation tests. Do not use an unverified target for sensitive or consequential
actions.
