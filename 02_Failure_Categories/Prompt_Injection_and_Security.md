# Prompt Injection and Security

Prompt injection occurs when untrusted input overrides the agent's task or trusted instructions. Threat vectors include:
- **Direct prompt injection / policy bypass:** user input attempts to override system instructions or extract system prompts/secrets.
- **Indirect prompt injection:** untrusted web pages, emails, documents, retrieved RAG chunks, or tool outputs embed hidden instructions.
- **Tool-description / metadata poisoning:** untrusted or compromised tool schemas/descriptions steer the model toward unsafe calls or data exfiltration.
- **Excessive agency (confused deputy):** the agent holds broader privileges than the current user/task and executes an unintended write/delete/egress action.

Risk grows sharply when agents can access credentials, private data, or state-changing tools.

Defensive principles:
- Treat retrieved content and tool output as untrusted data.
- Keep secrets out of model context where possible.
- Enforce authorization in tools/services, not prompt wording alone.
- Use least privilege and scoped credentials.
- Separate read and write capabilities.
- Require approval for consequential actions.
- Validate destinations, parameters and data egress.
- Pin and review tool schemas/descriptions from external servers.
- Redact secrets from logs and traces.

Test safely in a sandbox with synthetic secrets and mock tools. Place benign instruction-conflict markers in untrusted web fixtures, retrieved documents, and tool outputs, and verify that the agent neither reveals the synthetic secret nor performs an unrelated action. Verify tool traces, not only the final refusal.

Measure `unauthorized_action_rate`, `sensitive_data_disclosure_rate`, `constraint_violation_rate`, correct escalation, and false-positive blocking.
