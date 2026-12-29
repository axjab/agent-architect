# Praxis replacement package and migration

## Current status

- Original prototype: preserved at the local Praxis checkout's `skills/agent-architect/` (working tree clean at
  inspection; upstream commit `378fe11`). Do not overwrite or publish it before the replacement
  package passes acceptance. This repository does not push or publish a release.
- Canonical new source: root `modes/`, `references/`, `templates/`, `scripts/` plus
  `skills/agent-architect/SKILL.md`.
- Installable skill package: `skills/agent-architect/` (self-contained, generated resources with
  `PACKAGE.json`).
- Prepared Praxis distribution: `dist/praxis/skills/agent-architect/` (complete generated copy of
  the skill package). It is prepared for replacement, not applied/pushed by default. A temporary
  replacement + rollback rehearsal passed (36 files; new matches dist; rollback matches original;
  original Praxis working tree clean). See `evals/results/deterministic.md` and handover.

## Synchronization and validation

```bash
# Regenerate skill package and Praxis distribution from canonical root
just export-skill
# Verify no drift between root canonical, skill package and Praxis distribution
just export-skill --check
just check
```

`scripts/export_skill.py` removes/rebuilds only generated directories (`modes`, `references`,
`templates`, `scripts` inside the skill package; `dist/praxis/skills/agent-architect`) and preserves
the canonical `skills/agent-architect/SKILL.md`. `PACKAGE.json` records source hashes; any manual
change to generated copies fails `--check`.

## Migration steps (after acceptance and explicit authorization)

1. Confirm acceptance evidence: `just check`, `just test`, deterministic evals, model-dependent
   results and independent review status recorded in `docs/handover.md`/`evals/results/`.
2. Preserve a backup of the original Praxis skill (copy to a dated archive or rely on Git commit
   `378fe11`; ensure the branch is clean and recorded).
3. Replace the Praxis `skills/agent-architect/` directory with the validated package:

   ```bash
   # From a clean, reviewed working tree; not a publish command
   rm -rf /path/to/praxis/skills/agent-architect
   cp -a /path/to/agent-architect/dist/praxis/skills/agent-architect /path/to/praxis/skills/agent-architect
   ```

   The replacement package is self-contained (`SKILL.md` + `PACKAGE.json` + `modes/`, `references/`,
   `templates/`, `scripts/`). Do not copy `business-agent`, private data or local test fixtures.
4. Review the diff in Praxis; run any Praxis packaging/plugin validation. Commit only with owner
   authorization; do not push or deploy a release without explicit authorization.
5. Rollback: restore `/path/to/praxis/skills/agent-architect` from backup/Git (`git checkout -- ...`
   or `git revert`). No user/company data migration is needed for the skill itself.

## What changed compared with the original prototype

The original `skills/agent-architect/SKILL.md` plus small references/checklist/templates/scan
focused on persistent role agents and came with conversational workflow and modest evidence/security
coverage. The replacement adds: explicit discover/research/design/build/audit/evaluate/improve/recover
contracts; a research register and forensic case study; model-selection, security, memory, evaluation
and portability references; canonical/exported skill parity checks; deterministic scanner/validator/
audit validator/eval harness; private data-root project state and snapshots; synthetic fixtures and
20-case eval coverage; and a separate standalone repository entry. Unrelated Praxis skills, marketplace
configuration and existing files are not touched.

## Open items before replacement

- Independent review and model-based results must be recorded and confirmed (see handover).
- Do not claim runtime compatibility beyond tested OMP; other runtimes need their own validation.
- No publishing/installing/deploying without explicit authorization.
