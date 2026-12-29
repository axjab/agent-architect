# Research register — adopted findings and limits

Checked 2026-12-29. The structured source register is `research/register.json`; this file explains
which findings changed the design and where they are not universal mandates.

## What changed the design

1. **Simplest sufficient architecture** (`R-002`, `R-017`, `R-001`): Agent Architect defaults to
   outcome-first method, skill or single agent with explicit modes/tools; multi-agent, vector
   stores and orchestration frameworks require a measured need. `references/decision-guide.md`
   records the simplified ladder. Anthropic's guidance is practitioner experience, not proof that
   every project should be simple.
2. **Deliberate agent-computer interfaces and contracts** (`R-003`, `R-004`): tools and workflows
   need explicit inputs, outputs, examples, validation and bounded actions; test actual tool use and
   trajectories. This drove `templates/mode-context.md`, `templates/system-spec.md`, `scripts/scan.py`
   (mechanical checks) and the build/design modes' demand for deterministic boundaries.
3. **Evaluation beyond a demo** (`R-005`–`R-010`): evaluate repeated-run reliability, realistic
   environments and intermediate actions; use representative golden cases and regression tests;
   calibrate model-as-judge against human labels because of position/verbosity/self-bias. This
   drove `references/evaluation.md`, `evals/cases.json` (20 required cases), repeated-run fields and
   `evals/results/` separation of deterministic vs model-dependent evidence.
4. **Security through layers, not prompts** (`R-011`–`R-016`): treat retrieved/external content as
   untrusted; enforce least privilege, approval, validation, sandbox/permission boundaries, supply
   chain review and audit; test injection, identity, exfiltration, destructive and duplicate-action
   scenarios with synthetic fixtures. This drove `references/security.md`, `docs/threat-model.md`,
   the audit checklist and the zero-critical-failure readiness gate.
5. **Model selection is task-specific** (`R-003`, `R-005`–`R-010`): define capabilities first,
   evaluate representative tasks/repeated trials, choose least-cost sufficient model, record provider/
   version/date/cost/retention terms and revisit. No universal model is hardcoded. This drove
   `references/model-selection.md` and `templates/model-selection.md`.
6. **Portability is tested** (`R-017`, `R-002`, `R-015`): use standard formats, self-contained skill
   packages, replaceable provider config and documented interfaces; verify a second runtime/model
   before claiming support. This drove `references/portability.md`, `scripts/export_skill.py` drift
   checks, and the standalone/skill canonical-source design.
7. **Persistent, recoverable state** (`R-013`, `R-018`, `business-agent` case study): keep canonical
   state separate from derived/temporary files, record provenance and corrections, provide cold-start
   checkpoint and tested restore, and never rely on chat history as the sole memory. This drove
   `$ARCHITECT_DATA_DIR`, `templates/project-state.md`, `modes/recover/CONTEXT.md`, snapshot/restore
   scripts and recovery tests.

## Research findings that are NOT universal requirements

- ReAct (`R-001`) is a useful grounding pattern, not a requirement to use a reasoning loop everywhere.
- SWE-agent's ACI lessons (`R-003`) are strong for software tools but should not dictate GUIs or
  messaging interfaces.
- Benchmarks (`R-005`–`R-009`) give evaluation methods and failure modes, not leaderboard proof for
  a specific mission. OSWorld's large human/agent gap at publication and τ-bench's pass^k emphasize
  testing real environments and reliability rather than extrapolating from one success.
- NIST/OWASP/Google/MCP guidance (`R-011`, `R-012`, `R-014`–`R-016`, `R-018`) are frameworks and
  checklists. They do not prove an implementation is secure; each control needs a concrete,
  implementation-specific test.
- Agent Skills (`R-017`) is an open format, not a guarantee that every runtime installs or activates
  a package identically; host compatibility must be tested and listed.

## Evidence quality and verification notes

- Peer-reviewed/empirical: R-001, R-003, R-005–R-010, R-013.
- Official standards/protocol docs: R-012, R-015, R-017, R-018.
- Security/community frameworks: R-011, R-016.
- Vendor/engineering guidance: R-002, R-004, R-014.
- OWASP pages were blocked for direct fetch in this environment; claims were checked against search
  excerpts and metadata, with that limitation recorded in `register.json`.
- Dates are publication/revision dates where available; `checked_at` is the date this repository
  verified them. Re-check model pricing/terms and standards versions before relying on them.
