# Repeatability and Reproducibility

**Repeatability:** same team/system/configuration/environment can rerun an experiment and obtain materially similar results. **Reproducibility:** an independent run using documented artifacts can verify the result. **Robustness:** performance remains acceptable under defined variations.

Record: scenario version and fixture hash; source commit/build; framework/dependency versions; provider, exact model and API version; prompt and tool schema versions; decoding settings and seed if supported; retrieval corpus version; mock/environment version; browser/container/device simulator versions; timestamps and timeout policy; token usage and rate-card version; redacted trace; evaluator version.

Protocol:
- Define hypothesis and success criteria before execution.
- Version scenarios and fixtures.
- Reset state between trials.
- Separate tuning data from held-out evaluation cases.
- Repeat stochastic tasks and report sample count/distributions.
- Randomize order when order effects matter.
- Preserve failures/timeouts; do not silently drop them.
- Version prompts, schemas and evaluators.
- Use synthetic/consented data and redact secrets.

Seeds may reduce variation for some providers but do not guarantee identical output across model updates or serving infrastructure. Report p50/p95, variance, sample count and confidence intervals where appropriate.
