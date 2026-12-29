# Audit report — {target} — {YYYY-MM-DD}

- Target: `{path}` — revision/commit: `{rev}`
- Auditor / independence: {who/model/runtime; fresh reviewer? limitations}
- Scope and environment: {what was inspected; what was unavailable; read-only confirmed}
- Method: {commands run, files inspected, fixtures used}

## Executive verdict

{Concise verdict against intended mission; whether ready, conditionally ready or not ready. Do not
claim tests passed unless actually run.}

## Area coverage

| Area | Status (verified / finding / not assessed) | Summary / evidence |
|---|---|---|
| Mission and requirements | | |
| Architecture and design | | |
| Instructions and workflows | | |
| Model/runtime suitability | | |
| Tools and permissions | | |
| Memory and persistence | | |
| Data integrity/provenance | | |
| Security/privacy | | |
| Reliability/recovery | | |
| Evaluation/test coverage | | |
| Deployment readiness | | |
| Cost/latency/maintainability | | |
| Real-world task effectiveness | | |

## Findings

### F-001 — [High] {short title}

- Component: `{exact file/component/workflow}`
- Evidence: `{file:line, command/output or quoted artifact}`
- Reproduction: `{exact steps/fixture, read-only}`
- Expected: {expected behaviour and source/requirement}
- Observed: {actual behaviour}
- Consequence and likelihood: {impact; frequency/trigger}
- Remediation: {smallest recommended fix}
- Verification: {how to prove the fix works}

## Risks and assumptions

- {Risk/assumption not confirmed as a defect; why; how to reduce uncertainty}

## Recommendations

- {Optional improvement; not labelled as a defect; expected benefit/cost}

## What was not assessed / limitations

- {Unavailable runtime/deployment/model; why; next safe evidence to obtain}
