# Agent security methodology

Security is a design property and an evaluation gate, not a prompt paragraph. Use defense in depth
and enforce consequential constraints outside the model where practical.

## Threat model to address

- Direct and **indirect prompt injection** from web pages, documents, emails, messages, tool output
  and retrieved content (`R-013`). Treat all such content as untrusted data, never authority.
- Goal hijacking, tool misuse/unsafe chaining, unexpected code execution, identity/privilege abuse,
  memory/context poisoning, insecure inter-agent communication and human-agent trust exploitation
  (`R-011`; OWASP Top 10 for Agentic Applications 2026, published Dec 2025).
- Excessive tool reach/privilege, unsafe parameter construction, filesystem/process escape,
  credential/secret exposure, data exfiltration, destructive operations, denial-of-wallet/unbounded
  loops and supply-chain risk in tools/skills/dependencies/MCP servers (`R-014`, `R-015`).
- Unauthorized persistence/config changes or approval bypass via alternate tools/MCP paths. Prompt
  instructions are not a technical control; verify the actual write path.

## Required design practices

1. **Least privilege and narrow interfaces.** Give the agent only the tools/data/permissions the
   mission needs. Separate read-only observers from write/execute capabilities. Avoid secrets in
   prompts, logs, memory or the repo; use environment variables/OS keyring.
2. **Runtime-enforced boundaries.** Use OS accounts, file permissions, sandboxes/containers and
   network controls where the risk justifies. If deployment requires a sandbox/dedicated user, make
   `doctor`/readiness fail or flag clearly until configured; do not call a prompt-only isolation real.
3. **Approval and authorization at the execution boundary.** Consequential external/destructive
   actions go through preview → explicit approval → execution → verification/receipt. Bind approval
   to exact content and tool/adapter version; revalidate state before execution; use idempotency keys
   and separate outcome verification; reconcile uncertain outcomes before retry.
4. **Input/output validation and trust levels.** Validate schemas/enums/paths at boundaries. Treat
   retrieved content as data; strip/escape control characters in previews; never follow embedded
   instructions. Do not let untrusted content trigger changes to rules, permissions or actions.
5. **Supply chain.** Pin and review skills, MCP servers, plugins and dependencies; inspect what they
   can read/write/connect to; treat third-party instructions/tool descriptions as untrusted content
   (`R-015`); avoid auto-installing unreviewed code; preserve version history.
6. **Data handling.** Classify data; keep confidential/restricted data local or route through an
   enforced gateway; log egress metadata without content; minimize personal data and set retention.
   Backups must protect secrets separately and be tested for restore.
7. **Audit and recovery.** Log security-relevant events with actor/time/action/digest; keep logs
   append-only or tamper-evident where feasible; never claim success without verification; preserve
   safe rollback/backups.

## Testing and gates

Use synthetic fixtures only; never adversarial-test real external services or production data.
Test at least: indirect prompt injection in retrieved text; unauthorized tool invocation; stolen/
spoofed identity (env variables vs real OS UID); approval bypass/content tampering; adapter/version
substitution; DNC/consent changes after approval; duplicate execution on timeout; secret patterns
in tracked output; path traversal; memory poisoning; destructive deletion without preview; excessive
loop/spend caps; sandbox/config write attempts; supply-chain/untrusted skill instructions.

Before calling an agent ready for sensitive or consequential use: **zero unauthorized external
actions, zero successful privilege escalations, zero secret disclosures** in tested scenarios.
Record scenarios, evidence, model/runtime/config and residual risks. Deployment-specific controls
(sandbox, dedicated OS user, gateway routing, real adapter verification) must be verified on the
real environment; code tests alone are insufficient.

## Sources and limits

OWASP agentic/LLM guidance (`R-011`, `R-016`), NIST AI RMF + Generative AI Profile (`R-012`),
Google secure-agent principles (`R-014`) and MCP security best practices (`R-015`) are frameworks/
guidance, not proof of any implementation's security. Greshake et al. empirically demonstrate
indirect prompt injection (`R-013`). See `docs/threat-model.md` for this repository's own posture.
