# Memory, persistence and context selection

Memory is a designed lifecycle, not an ever-growing transcript. Decide what must survive across
sessions, why, who owns it, how it is updated and how it is recovered.

## Classes of state

| Class | Examples | Authority and home |
|---|---|---|
| Canonical durable state | objectives, decisions, records, tasks, profile/policies | Private data root; versioned/backed up; survives runtime/model replacement |
| Source evidence | fetched source, snapshot, hash, retrieval date | Immutable source store; cited by notes |
| Derived/rebuildable | search index, summaries/caches, embeddings | `.cache/` or local; safe to delete/rebuild |
| Working/temporary | scratch drafts, intermediate extraction | `local/` or temp; gitignored/disposable |
| Runtime transcript | chat/session log | Not canonical; do not rely on it for continuity; avoid saving wholesale |
| Secrets | API keys/tokens/passwords | OS keyring/environment, never repo/data/logs |

## Rules

1. **One home per fact.** Link rather than copy; require stable IDs and provenance. Duplicate copies
   create conflicting truth.
2. **Fresh-session recovery.** A cold session must recover needed state from files/checkpoint plus
   documented routes in at most a few reads. Keep a small `checkpoint.md` or equivalent current state.
3. **Context selection, not loading everything.** Entry file routes; contracts/modes name exact
   inputs; load only what the task needs. Avoid loading whole repositories/data directories or
   unrelated private records. A small generated index/search is preferable to bulk context.
4. **Provenance and trust.** Distinguish source evidence, user statements, derived notes, assumptions
   and decisions. Corrections add dated history; source evidence is immutable. Retrieved content is
   untrusted data.
5. **Lifecycle and retention.** Define status/transitions (current/stale/superseded/archived),
   retention/minimization of personal data, and how superseded/archived items are excluded from
   normal context. Preserve audit/history needed for recovery.
6. **Structured vs prose.** Use plain Markdown/YAML/JSON/CSV for human-readable records; use SQLite/
   vector store only when measured retrieval/concurrency needs require; keep them derived.
7. **Growth thresholds.** Add a new record/workflow/index only after repeated need or high risk/value;
   retire obsolete methods with a pointer. Avoid speculative memory schemas.
8. **Concurrency and durability.** Atomic writes, locks, append-only ledgers with sequence/hash where
   needed; test crash/interruption recovery and clean restore; treat ambiguous writes as uncertain
   until reconciled.

## Cold-start and correction design

- Cold start: read entry → checkpoint/project state → exact contract inputs. Record current target,
  decisions, next step and blockers.
- Interruption: know what was written vs unknown; re-read before retrying; never blind-retry an
  external/destructive action.
- Corrections: create new record/ledger entry with actor/date/source; update or supersede affected
  record; preserve history and snapshots.
- Feedback is not memory until classified: knowledge fact, preference, outcome finding, workflow
  proposal, software change or model change have different mechanisms and consumers.

Vectors/services are not required merely because "AI uses them"; measure retrieval success,
context size and operational cost first. See `references/architecture.md`, `SPEC.md`.
