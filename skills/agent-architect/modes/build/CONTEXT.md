# Build, integrate and hand over a working system

One job: implement the approved specification in the explicit target repository and leave it
usable, tested and recoverable. A specification or prototype alone is not completion when an
implementation was requested.

## Inputs

- Working: approved spec/decision, target repository path, existing patterns and scripts, available
  runtime/tooling, project state in `$ARCHITECT_DATA_DIR`.
- Reference: `references/architecture.md`, `references/memory.md`, `references/security.md`,
  `templates/mode-context.md`, `research/register.json`.

Do NOT load: unrelated repositories, private production data or secrets; never modify `business-agent`
or other projects unless explicitly targeted and authorized.

## Process

1. **Inspect before editing.** Read target entry instructions, spec, relevant code/contracts and
   manifest/check commands. Back up or ensure version control covers affected files; check rollback.
   Confirm the target path explicitly and avoid touching unrelated work.
2. **Update data/contracts first.** Define entities, interfaces, templates and validation before
   implementing tools; migrate readers/writers together. Keep private data out of the public repo.
3. **Implement the smallest sufficient slice.** Start with one complete representative workflow
   (entry route, mode/skill, deterministic scripts/tools, one output and check). Add helpers,
   hooks, integrations or lifecycle mechanisms only where the spec justifies them. Use runtime-native
   mechanisms only for actual lifecycle events; keep logic portable.
4. **Make consequential operations safe.** Deterministic validation, narrow tool interfaces,
   preview + approval for destructive/external actions, atomic writes/locks where concurrency or
   interruption matters, safe retry/reconciliation and audit trail.
5. **Test what changed.** Run deterministic checks; add tests only for consumer-visible bugs or
   requested edge cases; verify actual behaviour on a disposable fixture, not production data. If a
   model-dependent path was changed, record what was and was not run.
6. **Document and hand off.** Update README/setup, `AGENTS.md`/entry, `TODO.md` backlog/checkpoint,
   limitations and handover; report changed files, checks run with results and remaining risks.
   Leave clean rollback and do not publish/deploy without authorization.

## Outputs

- Working target implementation and deterministic checks/tests.
- Updated target spec/entry/README/backlog; project state and handover record updated.

## Check

Repo/target validation and tests pass after the last edit; each requested edge case was exercised;
entry instructions route to implemented workflows; private data and secrets are excluded; no
unapproved destructive/external action occurred; claims in the handover match observed checks.
