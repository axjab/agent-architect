# Operator guide

## Setup

```bash
cd agent-architect
export ARCHITECT_DATA_DIR="$HOME/data/agent-architect"
just doctor
just init-data
just check
just test
```

Note: `just` recipes and repository-only validation/export tools are available in the standalone
repository; an installed skill package provides `SKILL.md`, resources and the bundled `scripts/`
for target work, not the development `justfile`.

Requirements: Python 3.10.12+ (3.13 tested), Git; `just` recommended; an agent runtime that reads
`AGENTS.md` (OMP is the reference tested runtime; other runtimes are untested unless recorded in the
standalone repository's handover). No database, framework, external service or API key is required
for the repository's deterministic checks.

Keep private project state and secrets outside the repository. Never commit `ARCHITECT_DATA_DIR`
or place API keys in tracked files. `just snapshot`/`just restore-check` exercise local git backup
and clean-copy recovery of private state.

## Start a project

```bash
just new-project my-agent /absolute/or/relative/path/to/target-repo
```

This creates `$ARCHITECT_DATA_DIR/projects/my-agent/state.md` plus decision/research/eval folders.
The target path is explicit; the current working directory is never assumed. Update `state.md` with
objective, acceptance, constraints, decisions, `OPEN:` items and next action.

## Invoke the standalone repository agent

Launch the runtime in this repository root so it reads `AGENTS.md`; name the target explicitly:

> Use the architect to design and build a small meeting-notes agent in `/path/to/target`. The target
> is local Markdown, no cloud database. Return a spec, implementation, checks actually run and
> remaining limits.

Routes: `modes/discover/CONTEXT.md`, `modes/research/CONTEXT.md`, `modes/design/CONTEXT.md`,
`modes/build/CONTEXT.md`, `modes/audit/CONTEXT.md`, `modes/evaluate/CONTEXT.md`,
`modes/improve/CONTEXT.md`, `modes/recover/CONTEXT.md`. Simple one-step questions may be answered
directly without a mode.

## Invoke the installable skill

Install the self-contained skill package (`SKILL.md`, `PACKAGE.json`, `modes/`,
`references/`, `templates/`, `scripts/`) into a runtime with Agent Skills support. Invoke
`/agent-architect` in a session targeting another repository. The skill works independently of this
repository and must not assume the target is the current directory. For OMP smoke-testing:

```bash
omp --skill /path/to/installed-skill/SKILL.md \
    --cwd /path/to/target-repo -p "Use /agent-architect to audit this repository read-only."
```

Tested invocation commands and their actual results are recorded in the standalone repository's
evaluation results and handover; do not claim a runtime tested until recorded.

## Common commands

| Command | Purpose |
|---|---|
| `just check` | Validate contracts/references/research/eval coverage/package drift |
| `just test` | Deterministic unit/integration tests |
| `just scan <target>` / `just scan-json <target>` | Read-only target inventory/findings; explicit target required |
| `just new-project <slug> <target>` | Create private project state |
| `just export-skill` / `just export-skill --check` | Generate/verify skill and Praxis distribution |
| `just evals` | Run deterministic eval fixtures/coverage checks |
| `just validate-audit <report>` | Check audit report format |
| `just snapshot` / `just restore-check` | Private state backup/clean restore validation |
| `just doctor` | Environment/repo/data-root health |

## Operating workflow

1. **Discover** outcome, user, trigger, environment, constraints, authority and acceptance; choose
   smallest sufficient form. Record assumptions/`OPEN:` items instead of blocking on nonessential
   questions.
2. **Research** only decisions that need evidence; update `research/register.json` for reusable
   verified sources; choose the least complex acceptable approach.
3. **Design** a representative end-to-end run, workflow contracts, data/provenance/lifecycle,
   permissions/failure/recovery and acceptance before substantial implementation.
4. **Build** in the explicit target; back up/ensure version control; implement one complete slice;
   keep private data out; run the cheapest checks that cover the last edit and named edge cases.
5. **Evaluate** deterministic checks, representative tasks, negative/security/recovery cases and
   repeated runs where reliability matters; record actual model/runtime/config/cost/results and
   `NOT RUN` items honestly.
6. **Audit** read-only using `modes/audit/CONTEXT.md` and `templates/audit-report.md`; validate with
   `scripts/validate_audit.py`. Do not fix during an audit unless asked. Use a fresh independent
   reviewer for high-stakes work.
7. **Improve** from an observed failure: write a failing case first, choose the smallest fix, run
   regression, record rollback/evidence. Avoid needless redesign.
8. **Recover** after cold start/interruption by reading `checkpoint.md`, project `state.md`, running
   `doctor`/`validate`/`scan` and reconciling uncertain state before retry.

## Model selection

Do not pick a model by leaderboard only. Define capabilities/thresholds, evaluate candidates on a
small representative held-out set with multiple runs where needed, compare quality/tool accuracy/
latency/cost/privacy terms, then choose the least expensive sufficient model. Record provider,
model ID/version, date, configuration, results, cost and revisit date in `templates/model-selection.md`.
Keep keys in env/keyring, never in repo. Document tested models; untested recommendations are not
claims of compatibility.

## Troubleshooting and recovery

- `just check` fails: read each `FAIL:`; run `just export-skill` after canonical edits; do not edit
  generated copies beside `SKILL.md` by hand.
- Scan fails/empty: pass an explicit existing target path; `scan.py` is read-only.
- Data root missing: `just init-data`; for an existing project do not overwrite—read
  `projects/<slug>/state.md` and `checkpoint.md`.
- Interrupted/uncertain state: `modes/recover/CONTEXT.md`; compare files/Git status/snapshots,
  validate restore, reconcile before retry; never blind-retry destructive/external actions.
- Model/runtime not available: record `NOT RUN`; deterministic checks still valuable but do not
  claim model-dependent readiness.
