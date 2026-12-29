# Forensic reconstruction — how `business-agent` was built

Date: 2026-12-29. Scope: inspect the available development session record, `business-agent` repository
and commit history, the original Praxis `agent-architect` skill, and the fictional end-to-end run.
This is an evidence-backed case study, not a claim that `business-agent` is a universal architecture.
No private production data or secrets were copied here.

## Original mission and outcomes

The founder asked for one persistent, extensible AI Canadian business operations partner for a
minimally funded startup, local-first data ownership, evidence-backed research, revenue-first focus,
controlled self-improvement, multi-founder governance, provider/runtime portability, and a
methodology (not just a chatbot). The session first produced an architectural blueprint (requirements,
reference-project analysis, weighted comparison, agents/modes/data/security/evaluation/cost/roadmap)
and then implemented the foundation.

## Sequence of decisions observed

1. **Research-first architecture selection.** Compared adopting a platform (Paperclip/Hermes-class),
   extending a runtime, and building a custom kernel; studied `career-ops`, Praxis Agent Architect,
   Vibe-Trading, ICM Architect and additional projects. Selected **Approach B**: runtime-agnostic
   role-agent repo executed on an existing MIT coding-agent runtime (OMP primary), with thin custom
   deterministic scripts. Custom kernel rejected for time/maintenance; platforms rejected as core
   because canonical state moved into proprietary/embedded DBs or scope exceeded one-agent needs.
2. **Data boundary:** code/public-safe method in repository; private company records in `$BIZ_DATA_DIR`;
   Markdown/YAML/JSON canonical, SQLite FTS5 only rebuildable derived index; local git/restore check.
3. **Operating method:** outcome-first/revenue-first evidence ladder (problem > willingness to pay >
   paying customer > delivered value > repeatability); explicit separation of verified fact, source,
   founder statement, decision, assumption, hypothesis, estimate, recommendation and unknown.
4. **Contracts and deterministic control:** `AGENTS.md` router, `SPEC.md`, `modes/*/CONTEXT.md`
   contracts (Inputs/Process/Outputs/Check), `bin/new-record`, `bin/validate`, index/search, finance,
   citations/source snapshots, `bin/journal`, snapshots/restore. Prompt instructions were not trusted
   for consequential writes.
5. **Approval design:** Action Requests pending → founder approval on interactive TTY → execution by
   adapter → receipt; later hardened to OS effective UID resolved through passwd, content digest,
   adapter snapshot/hash, contact/DNC rechecks, separate `verify_command`, idempotency key, uncertain
   state blocking retry, and sandbox refusal for approval/execution.
6. **Capability lifecycle:** staged skills, proposals, approval, versioned promotion/archive and
   rollback; core rules/policies require explicit founder-approved change.
7. **Seed archive correction:** original prompt was archived under `archive/` as provenance; user
   corrected it to be self-contained Markdown with core YAML metadata and no runtime/session excess,
   then linted with markdownlint (heading hierarchy, spacing, line lengths). Lesson: archive is not
   operating context; keep provenance clean, minimal and excluded from agent loading.
8. **Audit remediation:** an independent audit found P0 identity spoofing (`getpass.getuser()` reading
   `USER`/`LOGNAME`), no runtime sandbox, no enforced egress routing, incomplete adapter/contact/
   idempotency/verification binding, missing first-customer/product/customer-success workflows and a
   `usage` period bug. The session fixed them and added tests; commercial mode additions and a
   fictional first-paying-customer run (2 accounts, 2 interviews, 1 paid CAD 1,800 pilot, local demo
   adapter, no real email/payment) followed. Deployment requirements remained.

## Findings by evidence category

### Explicitly decided

- Runtime-agnostic single role agent with modes/skills vs persistent multi-agent departments.
- Separate private data root and files-as-canonical; no cloud canonical store; SQLite derived.
- Deterministic gates/approval/verification and capability lifecycle with founder authority.
- No fine-tuning/vector DB/framework platform without measured need; local models only where host/
  data constraints and capability permit.
- Archive is provenance only, not context; keep seed metadata minimal and self-contained.
- Independent evaluation/review is required for high-stakes claims; author is not sole validator.

### Implemented and mechanically verified

- 26 deterministic tests at remediation commit `4996c87` covering IDs/validation, links/citations,
  index rebuild/staleness, ledgers, TTY/UID approvals, spoof resistance, digest tampering, two-person
  thresholds, adapter binding, contact/recheck, uncertainty, snapshots/restore, finance, usage month,
  funnel, journal, sandbox/config-write denial, gateway routing, capability promotion.
- Fictional demo run (data root separate): plan intake, hypotheses/decision, accounts/contacts,
  interviews, pilot, outreach draft, TTY approval, local outbox execution with verified receipt,
  payment actuals, funnel/finance reports, snapshot/restore, validation/doctor.
- Note: the `business-agent` target repository's latest commit observed at inspection (`508e204`)
  added `skills/_staging/nomenclature/SKILL.md` after remediation; that untracked/committed addition
  was not part of the core remediation record inspected. Check target state before relying on latest
  HEAD.

### Implemented but not evaluated with a real model

- Behavioural quality of business-agent's research/strategy/outreach/finance outputs; there is no
  model-judged golden suite or independent quality baseline. The demo used synthetic records and
  local deterministic adapter; no real email/payment/external service.
- First-paying-customer workflow was exercised with fictional data; real business plan intake and
  real commercial outcome are not verified. Real adapters, multi-founder hub, scheduled runs,
  alternate runtime/model compatibility and local model tier remain untested deployment work.

### Proposed but not implemented

- Model-judged evaluation baseline/rubric, real email/calendar/CRM adapters with OAuth/provider
  verification, multi-founder hub deployment automation, systemd scheduled runs, local model tier,
  deeper Canadian knowledge library, optional web/approval UI. `TODO.md` and `docs/REMEDIATION.md`
  retain these gaps.

### Inferred from development history (not directly proven)

- Context efficiency and local-first principles came partly from ICM/career-ops and worked in the
  demo, but maintainability at larger company scale is not measured.
- Runtime portability is a design property; OMP is primary and other runtimes were not equally
  validated. Markdown/standard formats are necessary, not sufficient proof.
- Same-user development setup can test mechanics but is not production isolation; this was a key
  lesson applied in the new architect's threat model/readiness gates.

### Rejected or superseded

- Paperclip/Hermes as core platform; custom agent kernel; career-ops/Vibe-Trading wholesale; vector
  database before need; multi-agent org as default.
- Original single seed file with runtime/session metadata (superseded by clean Markdown with core
  YAML); `getpass.getuser()` identity (superseded by euid/passwd); initial action adapter without
  verify/idempotency; initial Markdown lints/defaults; initial `usage` all-time default.
- Prompt-only approval/security claims were rejected in favor of deterministic controls, with
  deployment prerequisites explicitly recorded.

### Defective or incomplete at the time found

- P0 identity spoofing; P1 missing sandbox, missing egress enforcement, action approval not bound to
  adapter/version, consent/DNC not rechecked at approval/execution, no idempotency/outcome
  verification; `usage` monthly comparison bug; missing revenue/product/customer-success workflows
  and workforce domain skill (from the audit; fixed in remediation, deployment gates still required).
- `business-agent` still lacks a real model-judged eval suite/CI, real integrations and multi-founder
  deployment; audit said it was a strong foundation but not a complete production system.

## Reusable lessons generalized into Agent Architect

1. Start from the outcome and a representative run; choose the smallest sufficient form.
2. Separate canonical private state from reusable system code; keep provenance and corrections; do
   not treat chat history as memory.
3. Put consequential rules in deterministic scripts/permissions/approval+verification, not prompts.
4. Make judging boundaries explicit: deterministic computation vs model judgement; validate at trust
   boundaries; test security with synthetic adversarial fixtures; record deployment-only gates.
5. Make capability growth a versioned lifecycle: discover repeated need → proposal → design → build
   → evaluate → approval → integrate → monitor → revise/retire; no silent self-modification.
6. Distinguish what was decided, implemented, mechanically verified, model-evaluated, proposed,
   rejected, inferred or defective. Never overclaim readiness.
7. Preserve runtime/provider portability as a tested property; no framework/model/architecture is
   universally optimal, and `business-agent`'s architecture is one case study, not a template to copy
   blindly.

## Business-agent-specific decisions that must NOT become universal rules

- Canadian business/revenue-first domain, `$BIZ_DATA_DIR`, founder approval policy and `AR-NNNN`
  schema are project-specific. The new architect uses generic project state/modes and optional
  approval patterns only where the target's risk justifies them.
- Markdown + YAML + SQLite FTS5 is one good local-first choice, not mandatory for all agents.
- A single persistent role agent is right for that mission; some missions need scripts, a workflow,
  or a justified multi-agent/service architecture instead.
- OMP/Agent Skills packaging is a current distribution choice; the method must remain runtime-agnostic
  and test other runtimes before claiming compatibility.
