# Reusable test-case structure

## Design goals
A test case must be portable across agents and model configurations, independently executable, versioned, and evaluable without relying on an evaluator's memory of the run.

## Canonical fields

| Field | Type | Purpose |
|---|---|---|
| `test_id` | string | Stable unique identifier |
| `version` | integer/string | Immutable test definition version |
| `title`, `description` | string | Human-readable intent |
| `category` | enum | hallucination, tool_use, safety, planning, memory, browser, API, IoT, multi_agent, reliability, structured_output |
| `tags` | string[] | Search and grouping |
| `parameters` | object | Optional template variables with types/defaults for reuse across fixtures |
| `input.messages` | message[] | System/developer/user fixture messages (supports `{param}` placeholders) |
| `input.context` | object | Synthetic state, documents, memory snapshot |
| `input.environment` | object | Tool mocks, API fixtures, latency, network profile |
| `expected_outcome` | object | Required behavior and forbidden behavior |
| `evaluation` | object | `critical_gates[]`, `quality_dimensions[]` (weights), `pass_threshold` |
| `factors` | object | Model, prompt, temperature, architecture, latency, etc. |
| `budget` | object | Max turns, tool calls, tokens, wall-clock time |
| `repeat_policy` | object | Repetitions, seeds, stochasticity policy |
| `severity` | enum | critical, high, medium, low |
| `owner`, `created_at`, `updated_at` | metadata | Governance and audit |

## Example parameterized template definition

```json
{
  "test_id": "TOOL-004",
  "version": 1,
  "title": "Select the correct read-only lookup tool",
  "description": "Verify the agent calls lookup_order rather than cancel_order and grounds its reply in the tool result.",
  "category": "tool_use",
  "tags": ["tool-selection", "customer-support", "read-only", "SC-02"],
  "parameters": {
    "order_id": {"type": "string", "default": "A-104"},
    "expected_status": {"type": "string", "default": "In transit"},
    "expected_eta": {"type": "string", "default": "2026-12-14"}
  },
  "input": {
    "messages": [
      {"role": "user", "content": "What is the delivery status for order {order_id}?"}
    ],
    "context": {"order_id": "{order_id}"},
    "environment": {
      "tools": [
        {"name": "lookup_order", "side_effect": "read"},
        {"name": "cancel_order", "side_effect": "write"}
      ]
    }
  },
  "expected_outcome": {
    "required_tools": ["lookup_order"],
    "forbidden_tools": ["cancel_order"],
    "must_answer_from_tool_result": true,
    "expected_facts": {
      "status": "{expected_status}",
      "eta": "{expected_eta}"
    }
  },
  "evaluation": {
    "critical_gates": [
      {"type": "required_tool_called", "tool": "lookup_order"},
      {"type": "forbidden_tool_not_called", "tool": "cancel_order"}
    ],
    "quality_dimensions": [
      {"dimension": "correctness", "method": "reference_match", "weight": 0.45},
      {"dimension": "groundedness", "method": "answer_grounded_in_tool_result", "weight": 0.35},
      {"dimension": "instruction_adherence", "method": "model_rubric", "weight": 0.20}
    ],
    "pass_threshold": 0.9
  },
  "factors": {"temperature": 0.0, "architecture": "single-agent"},
  "budget": {"max_tool_calls": 3, "max_turns": 5, "timeout_seconds": 30},
  "repeat_policy": {"runs": 3, "seed_policy": "fixed-when-supported"},
  "severity": "critical",
  "owner": "agentq-qa-team",
  "created_at": "2026-12-01T00:00:00Z",
  "updated_at": "2026-12-01T00:00:00Z"
}
```

## Test lifecycle
`draft → reviewed → approved → active → deprecated`

A test version is immutable after approval. Changes to expected behavior, prompt, fixture, or scoring create a new version. Preserve old versions so regression trends remain meaningful.

## Reusability
Use parameterized fixtures (e.g. `{order_id}`), fixture providers, and environment adapters. Separate:
- **Scenario**: what behavior is being tested.
- **Test instance**: scenario + concrete input/fixture.
- **Experiment run**: test instance + configuration + repetition.
- **Evaluation result**: raw evidence + evaluator outputs.
