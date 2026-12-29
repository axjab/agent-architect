# Recover after cold start, interruption or uncertain state

One job: reconstruct where work stands from durable files, identify what is safe to continue or
retry, and prevent duplicate or destructive recovery actions.

## Inputs

- Working: `$ARCHITECT_DATA_DIR/checkpoint.md`, project `state.md`, recent decisions/research/eval
  records, target repository Git status/log, and any pending/uncertain operation records.
- Reference: `docs/operator-guide.md`, `templates/project-state.md` (use the root/skill entry available
  in the current mode).

Do NOT load: runtime conversation history as authoritative; secrets; unrelated projects' private data.

## Process

1. **Orient from files.** Read the current root/skill entry (`AGENTS.md` in the standalone repo or
   `SKILL.md` in skill mode), `$ARCHITECT_DATA_DIR/checkpoint.md`, project `state.md` and relevant
   decision/result files. Run `scan.py` (read-only) for the target and any environment/validation
   checks available in the current mode. State target explicitly.
2. **Inventory uncertain state.** Check Git status/log/uncommitted changes, checkpoint/next steps,
   pending operations, backups/snapshots and any interrupted writes. Determine what is known complete,
   partial or unknown from observable files—not from memory.
3. **Reconcile before retry.** For an interrupted destructive/external action, verify external or
   target state before retrying; never blind-retry an uncertain write. For partial file writes,
   compare copies/hashes and restore from backup/version control if needed. If state is ambiguous,
   report it and ask for a decision rather than guessing.
4. **Restore and validate.** Use `scripts/restore_check.py` for a clean copy validation when private
   state backup exists; re-run target checks/tests to establish the actual current baseline. Rebuild
   derived caches only if needed and safe.
5. **Continue or hand back.** If authorized, continue the next unfinished task using the matching
   mode; otherwise report recovered state, evidence, blockers and the next safe action. Update
   `checkpoint.md` after any progress.

## Outputs

- Updated `checkpoint.md` and project `state.md`; list of recovered facts/next actions/blockers;
  evidence from doctor/validate/tests/restore check. No duplicate or unverified recovery mutations.

## Check

Target and data paths are explicit; recovery claims are based on file/hash/command evidence; no
uncertain action was retried without reconciliation; restore/validation results are recorded;
remaining unknowns and decisions are presented to the user; no secrets or unrelated private data
were read or copied.
