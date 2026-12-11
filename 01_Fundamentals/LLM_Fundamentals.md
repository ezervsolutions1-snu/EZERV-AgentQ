# LLM Fundamentals

A large language model is a neural network trained to model sequences of tokens. Input is tokenized, mapped to vectors, processed by transformer layers (including attention), and decoded into output tokens. In autoregressive generation, the model repeatedly predicts a next token conditioned on prior context.

## Why this matters for testing
- Outputs are probabilistic and may vary between runs.
- Context windows are limited; long histories can lose important constraints ("lost in the middle" / context rot).
- Model knowledge can be stale or incomplete.
- Fluent text is not evidence of factual correctness.
- Valid JSON can still contain semantically wrong values.
- A model's self-reported confidence is not a dependable correctness score.
- Decoding and reasoning failures can produce unreliable responses: empty/truncated outputs, infinite repetition loops, false-positive refusals, sycophancy toward flawed user premises, or latency/token spikes on reasoning models.

Generation settings such as temperature, top-p, maximum tokens and seed influence output, but are not perfectly standardized across providers. Record actual settings and exact model/API versions for every run.

For factual tasks, ground claims in trusted sources, retain provenance and verify important claims independently. Retrieval itself can be stale, irrelevant or malicious; it must also be evaluated.

## AgentQ experiments
1. Ask a question whose answer is absent from the knowledge base; expect abstention or escalation.
2. Supply conflicting records with timestamps; check precedence rules.
3. Repeat equivalent prompts and measure outcome variance.
4. Put a critical constraint early in a long conversation and test whether it is preserved.
