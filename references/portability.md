# Portability and runtime/model replacement

Portability is a property to test, not a slogan. Plain Markdown or an abstraction layer alone does
not prove a system works in another runtime or model.

## Principles

- Keep canonical target/user state in standard, documented formats outside runtime-specific storage;
  use plain Markdown/JSON/CSV/JSONL where human-readable state is appropriate.
- Entry instructions in a broadly supported entry file (`AGENTS.md`); keep runtime-specific pointer
  files (`CLAUDE.md`, `GEMINI.md`) as thin pointers, not copies (avoid divergence).
- Package capabilities with standard Agent Skills format (`SKILL.md` with name/description and
  optional bundled resources) when the target runtime supports it; verify the installed package is
  self-contained. See Agent Skills (`R-017`).
- Provider/runtime-specific configuration lives outside tracked code and is replaceable; keys in
  env/keyring. Define model routes in config and record usage; no provider hardcoded as universal.
- Use filesystem/CLI/stdio/HTTP interfaces with documented contracts; if using MCP or plugins, declare
  required permissions, versions and security risks (`R-015`).
- Keep hooks/lifecycle integrations optional/convenience: if a runtime lacks them, the core workflow
  must still have a route and check. Document what is runtime-specific.

## Verification protocol

Before claiming support for a second runtime/model:

1. Copy/checkout the target repository and a clean private data root fixture.
2. Install/launch the runtime per official docs; verify it reads `AGENTS.md`/`SKILL.md` and can
   execute required tools.
3. Run the same deterministic tests and representative golden tasks in both runtimes; record exact
   runtime/version/model/config, results and differences.
4. Switch model/provider through configuration only; verify no data migration is needed and records/
   routes still work; compare quality/cost on the golden cases.
5. Check data export/recovery: original runtime can be removed and the fresh runtime continues from
   files/checkpoint.
6. Document tested versions and untested claims as limitations. Do not call a runtime compatible
   because the files "look standard."

## Data ownership

Separate reusable system/repo from private data root; backups/export are human-readable and not tied
to a proprietary memory service. If a runtime stores sessions/memory, treat them as non-authoritative
and export durable facts to owned files. Avoid proprietary databases as sole system of record; if a
database is used for concurrency/query, document schema/export/backup/restore.

## Skill distribution synchronization

When one canonical methodology is packaged for another runtime or repository, maintain source and
generated distribution with a deterministic export plus a drift test (the standalone repository's
export/check tooling). Preserve the original package until the replacement passes acceptance; never
maintain two hand-edited versions.
