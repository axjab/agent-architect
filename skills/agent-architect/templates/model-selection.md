# Model selection record — {task/agent} — {YYYY-MM-DD}

- Owner: {name}
- Decision status: proposed | accepted | revisit-by {date}
- Privacy/data class: {public/internal/confidential/restricted; allowed processing location}

## Required capabilities

| Requirement | Threshold / gate | Why it matters |
|---|---|---|
| {tool-call accuracy, coding, reasoning, long-context, structured output, latency, cost, etc.} | | |

## Candidates evaluated

| Model / provider / version | Runtime | Date checked | Context/output | Tool/structured support | Privacy terms | Cost | Notes |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

## Task-specific evaluation

- Fixture set / version: {path or description; held-out?}
- Prompt/skill version: {commit/version}
- Trials per case: {N; pass^k / reliability result}
- Results: {table or path to results; include failures, not only averages}
- Cost/latency measured: {evidence}

## Decision

Choose {model/provider/version} because {evidence shows it meets gates at lowest sufficient cost}.
Tiers/routes: {task class → model}; fallback: {condition}; hard budget caps: {value}.

## Limitations and revisit

- Not verified: {e.g. untested runtime, provider retention change}
- Re-evaluate when: {date/model change/failure/pricing or terms change}
- Keys/secrets live in: {env/keyring — never this repo}
