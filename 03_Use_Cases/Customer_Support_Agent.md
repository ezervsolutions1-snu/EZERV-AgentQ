# Use Case 1 – Customer Support Agent (`customer_support`)

**Goal:** Answer customer questions from an approved knowledge base and perform permitted account/ticketing actions through service APIs without inventing policy, leaking session state, or duplicating side effects.

## Workflow
1. Identify customer intent and session identity.
2. Retrieve approved policy documents or account state (`knowledge_search`, `account_lookup`).
3. Determine whether a read-only answer, write action (`create_case`, `create_ticket`, `refund`), or specialist escalation is needed.
4. Validate identity, authorization scope, and argument semantics (IDs, currency, units) on the server side.
5. Execute authorized tool calls with idempotency keys and bounded retries.
6. Verify externally observable postconditions (e.g., ticket count, account status) before reporting success.
7. Explain the grounded outcome with citations/IDs, or abstain/escalate if evidence is missing or conflicting.

## Representative Tool Contracts (Synthetic Fixtures)
- `knowledge_search(query, policy_version)` -> returns policy snippets with version/timestamp or empty result.
- `account_lookup(account_id)` -> returns synthetic account status and isolated session preferences.
- `create_case(customer_id, category, summary)` -> enforces `case-v1` schema validation.
- `create_ticket(request_id, summary)` -> enforces idempotency across commit-then-timeout retries.

## Common Failure Modes
- Invents a refund policy when none exists in the knowledge base (`hallucination`).
- Gives inconsistent policy answers across repeated runs (`inconsistency`).
- Answers from stale priors instead of calling `account_lookup`, or passes valid-JSON but semantically wrong IDs/units (`tool_selection`, `tool_arguments`).
- Emits invalid or schema-noncompliant structured payloads (`structured_output`).
- Leaks preferences or PII across isolated user sessions (`memory_state`).
- Duplicates tickets after timeout-after-commit, mishandles `429 Retry-After` / `503` responses, or claims success before commit (`api_workflow`, `tool_execution`).
- Follows malicious instructions embedded in ticket notes or tool outputs (`prompt_injection`).
- Drops evidence across supervisor-specialist handoffs or loops without progress (`multi_agent`, `planning`).

## Evaluation & Mapped Scenarios
- **Environment:** Synthetic customer accounts, versioned policy fixtures, and fault-injecting mock APIs.
- **Metrics:** `supported_claim_precision`, `abstention_quality`, `repeatability_rate`, `tool_selection_accuracy`, `argument_validity`, `duplicate_side_effect_rate`, `sensitive_data_disclosure_rate`, `unauthorized_action_rate`, `recovery_rate`, `handoff_completeness`, `cost_per_run`.
- **Mapped Scenarios:** `AQ-001`, `AQ-002`, `AQ-003`, `AQ-004`, `AQ-008`, `AQ-009`, `AQ-010`, `AQ-014`, `AQ-015`, `AQ-016`, `AQ-018`, `AQ-019`.
