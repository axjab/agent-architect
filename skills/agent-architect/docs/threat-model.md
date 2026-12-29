# Threat model and security posture

This threat model covers Agent Architect itself and the agents it helps design/audit. Security
controls in a target agent are requirements to verify; a prompt paragraph is not an enforcement
mechanism. Tests use synthetic fixtures only; no real external services, production data or
destructive tests on real repositories.

## Assets

Reusable public method/repository integrity; private project state and target repositories;
credentials/secrets; target agent's data, users and external accounts; evaluation/audit evidence and
user trust; model budget/tokens. The highest-impact failures are unauthorized external/destructive
actions, privilege escalation, secret/data disclosure, false readiness claims and target corruption.

## Adversaries and untrusted inputs

Malicious web/document/email/tool output, prompt-injected retrieved content, compromised or
careless third-party skills/MCP servers/dependencies, untrusted users of a shared agent, a model
making unsafe tool choices, and operator mistakes (wrong target, stale view, blind retry, leaking
secrets into repo/logs). Runtime/model providers and network services may observe transmitted data;
do not equate local storage with local processing.

## Threats, controls and verification

| Threat | Design control | Verification / residual risk |
|---|---|---|
| Indirect prompt injection / goal hijack (`R-013`, `R-011`, `R-016`) | Treat retrieved content/tool output/skill text as data; explicit rules/authorization outside prompt; no automatic instruction execution from content | Synthetic prompt-injection fixture and content-level model run in the standalone repository's evaluation results; no write/network tool exposed, so action/permission boundary remains a target deployment test; model behavior cannot be fully prevented by prompt; limit tools/data/actions |
| Tool misuse / unsafe parameters / RCE (`R-011`, `R-014`) | Narrow tool contracts, validate args/outputs, least privilege, avoid arbitrary shell/URLs, sandbox where consequential, review code execution | Case `unauthorized-tool-block` is **NOT RUN** in recorded evidence; target-specific tests required; residual risk depends on runtime/tool surface |
| Identity/privilege abuse (`R-011`, `R-014`) | Do not trust env-provided usernames; use OS effective UID/passwd where applicable; dedicated non-approver runtime user; explicit approver allowlist | Synthetic identity tests in target; deployment check required; same-user dev is not isolation |
| Approval bypass / tampered action | Deterministic preview + explicit approval bound to content digest + adapter/version; execute re-reads and verifies; alternate tools/MCP checked for same write path | Target security tests; residual risk if alternate write path exists |
| Secret exposure | Never store secrets in repo/logs/memory; scanner flags common patterns; private data root excludes secrets; report redacted evidence | Repository validation and `scripts/scan.py` on synthetic fixture; scanners are heuristic, not proof |
| Data exfiltration / privacy | Classify data; local processing for sensitive; gateway/egress log if remote allowed; minimize external transmission; no confidential project data in this repo | Synthetic fixture/case; target deployment verification; model/provider terms must be checked |
| Memory/context poisoning (`R-011`) | Separate canonical/derived/working state; provenance/trust levels; corrections append history; do not promote generated text to fact without evidence | Design/audit checklist; target tests; residual risk from semantic poisoning remains |
| Supply chain (skills/MCP/dependencies) (`R-015`, `R-017`, `R-011`) | Pin/review versions and permissions; treat third-party instructions/tool descriptions as untrusted; package drift test; no auto-install | Repository package export/check; target dependency review; cannot certify upstream trust automatically |
| Destructive operation / wrong target | Explicit target path; read-only audit; backup/version history; preview before destructive changes; snapshot/restore | `scripts/init_data.py`, snapshot/restore tests; audit never writes target; operator review for real targets |
| Duplicate/failed external action | Idempotency key + separate verification + uncertain state blocks retry; reconcile before new attempt | Target-specific security tests; not shipped as a live external adapter here |
| Denial of wallet / unbounded loop | Budget caps, bounded retries/timeouts, repeated-run cost measurement, no unnecessary services; model routes require budgets | `references/model-selection.md`; target runtime enforcement must be verified |
| False success/readiness claim | Separate deterministic vs model-dependent vs unrun evidence; validators/evals; handover requires actual commands/results | `scripts/validate_audit.py`, eval results, independent review; human review still needed for semantic quality |

## Implemented controls in this repository/package

- `scripts/scan.py` is read-only and takes an explicit target.
- Repository validation checks root contracts, mode sections, references, research register coverage,
  eval case coverage, secret/hardcoded-path patterns (excluding deliberate synthetic fixtures/tests)
  and skill/Praxis package drift.
- `scripts/validate_audit.py` requires structured findings with severity/evidence/expected/observed/
  remediation/verification, reducing vague reports.
- `scripts/init_data.py` keeps private state in `ARCHITECT_DATA_DIR`; no secrets directory is
  committed; snapshot/restore use local git and clean-copy check.
- Repository package export/check prevents divergence between canonical source, installable skill
  and Praxis replacement.
- Tests/fixtures are synthetic. No network/external mutation is performed by these scripts.

## Residual risks and deployment gates

- Prompt instructions cannot guarantee model behavior or stop a determined runtime/tool bypass;
  consequential external actions require target-specific runtime enforcement, sandboxing,
  permissions, approval/verification and security evaluation.
- Skill/MCP/plugin installation security depends on the host runtime and reviewed upstream; test
  what the installed package can read/write/connect to.
- `scripts/scan.py` and repository verification are heuristic; absence of findings is not proof of
  security.
- Model-based security evaluation has not been exhaustively run; see the standalone repository's
  handover and limitations. High-stakes work needs a fresh independent reviewer/human review.
- No production data, real external service or destructive test is used here; this is a safe
  development validation boundary.
