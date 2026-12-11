# Experiment factors and levels

The engine should distinguish controllable factors from nuisance/context variables.

| Factor | Example levels | Type | Notes |
|---|---|---|---|
| Model | Model-A, Model-B | categorical | Pin provider/model version |
| Prompt version | baseline, concise, structured | categorical | Hash exact prompt |
| Temperature | 0.0, 0.3, 0.7 | numeric | Provider semantics may differ |
| Agent architecture | single-agent, planner+executor, multi-agent | categorical | Keep tool permissions comparable |
| Network latency | 50 ms, 300 ms, 1000 ms | numeric/ordinal | Inject in controlled test network |
| Tool reliability | 100%, transient errors | categorical | Include deterministic fault injection |
| Context size | short, long | ordinal | Fix content and token measurement |
| Memory state | empty, relevant, stale/conflicting | categorical | Use isolated synthetic memory |
| Tool schema | stable, changed/strict | categorical | Version tool contract |

## Example pilot design
Use five primary factors:
- Model: A / B
- Prompt: baseline / structured
- Temperature: 0.0 / 0.7
- Architecture: single / planner-executor
- Latency: 50 ms / 500 ms

A full 2^5 factorial has 32 configurations before repetitions. A half-fraction (16 configurations) can screen main effects under an explicit aliasing assumption. A pairwise covering array can be smaller still, but it is designed for interaction coverage, not unbiased estimation of every main effect and interaction.

## Controls and constraints
- Do not compare different models with different task fixtures.
- Pin tool schemas and agent code.
- Randomize run order where practical to reduce time/order bias.
- Block by provider, machine, or execution window if those conditions vary.
- Define invalid combinations (e.g. architecture requiring a planner model unavailable in a provider).
- Use synthetic fixtures and deterministic network fault profiles.
- Record actual measured latency; configured latency is not necessarily achieved latency.
