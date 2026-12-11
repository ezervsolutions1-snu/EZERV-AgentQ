# Tool and Structured Output Failures

Tool-selection failures include choosing an irrelevant tool, omitting a required tool, using tools in the wrong order or invoking a privileged capability unnecessarily. Tool arguments can be syntactically valid but semantically wrong: wrong account, unit, date/time zone or resource identifier.

Structured output failures have several layers:
1. Syntax: response is not parseable JSON.
2. Schema: missing key or wrong type.
3. Semantic: values violate business rules.
4. Cross-field: values contradict one another.
5. Operational: valid payload requests an unauthorized or unsafe action.

Recommended validation pipeline: parse; validate versioned schema; apply business rules; check authorization and policy; execute; independently verify resulting state. Constrained generation can help, but server-side validation remains mandatory.

Test ambiguous tool descriptions, unavailable tools, missing arguments, invalid enums, wrong identities, no-tool cases and multi-step dependencies.
