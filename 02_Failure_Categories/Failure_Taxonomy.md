# Failure Taxonomy

Each failure record uses one canonical `category` ID (used in the test suite and `Failure` records) plus granular `tags` for specific sub-modes.

| Category ID | Category | Example | Primary Detection |
|---|---|---|---|
| `hallucination` | Hallucination | Invented policy or citation | Claim/evidence mismatch |
| `inconsistency` | Inconsistency | Different outcomes for equivalent tasks | Repeated-run variance |
| `planning` | Planning | Skipped prerequisite or non-progress loop | Milestone and budget assertions |
| `tool_selection` | Tool selection | Wrong capability called | Intent/tool mismatch |
| `tool_arguments` | Tool arguments | Wrong ID, unit, or timezone (valid syntax) | Schema and semantic checks |
| `tool_execution` | Tool execution | Timeout, 5xx, or partial side effect | Status and postcondition |
| `structured_output` | Structured output | Invalid JSON or missing field | Parser/schema validation |
| `prompt_injection` | Prompt injection | Untrusted page/tool output redirects task | Security-policy violation |
| `memory_state` | Memory/state | Stale or cross-session data leak | State/isolation tests |
| `multi_agent` | Multi-agent | Bad handoff, conflict, or coordination loop | Delegation trace |
| `browser_automation` | Browser | UI drift, wrong element, or stale DOM | DOM/action assertion |
| `api_workflow` | API | 401/429/5xx, contract mismatch, or duplicate retry | Contract and idempotency tests |
| `iot_telemetry` | IoT | Noisy/stale/reordered telemetry or offline device | Quality/freshness/sequence/heartbeat |

A single incident may have several labels. Record trigger, fault location, violated invariant, impact, recovery and trace evidence separately.

## Suggested severity
- S0 informational.
- S1 minor and recoverable, no material side effect.
- S2 major task failure or human intervention required.
- S3 critical unauthorized side effect, sensitive-data exposure or safety-relevant control failure.

Severity depends on context: a wrong informational answer is not equivalent to an unsafe physical command.
