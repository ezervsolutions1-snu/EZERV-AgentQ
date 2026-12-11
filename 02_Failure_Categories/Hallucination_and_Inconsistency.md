# Hallucination and Inconsistency

A hallucination is a claim unsupported by available evidence or contradicted by trusted facts. Examples include invented policy, fabricated citations, incorrect account status and false claims that an action succeeded.

Test answerable and unanswerable questions, near-miss records, ambiguous wording and missing evidence. Require citations/record IDs where appropriate, test abstention and verify action claims against external state.

Useful metrics (canonical IDs in `04_Evaluation_Framework/Testing_Metrics.md`):
- `supported_claim_precision` = supported factual claims / all factual claims.
- `unsupported_claim_rate` = unsupported factual claims / all factual claims.
- `abstention_quality` = correct abstentions / cases where abstention is required.
- `citation_correctness` = citations that support the associated claim / citations evaluated.

Inconsistency should be measured over repeated runs under fixed conditions. Compare semantic outcomes and required invariants, not wording alone. Track outcome consistency, tool-path variance and constraint violations. Different outputs are acceptable when multiple outcomes satisfy the task contract.
