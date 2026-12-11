# Research sources (checked December 11, 2026)

## Agent orchestration
- LangGraph overview: https://langchain-ai.github.io/langgraph/ — stateful graph runtime, deterministic + agentic nodes, persistence, streaming and human-in-the-loop.
- LangGraph persistence: https://langchain-ai.github.io/langgraph/concepts/persistence/ — checkpoints and stores.
- CrewAI docs: https://docs.crewai.com/ — agents, crews, flows, guardrails, memory and stateful orchestration.

## LLMs
- LiteLLM: https://docs.litellm.ai/docs/ — unified interface, provider integrations, retries/fallback and gateway.
- LiteLLM providers: https://docs.litellm.ai/docs/providers/ — cloud and local/self-hosted providers including Ollama and vLLM.
- Ollama API: https://github.com/ollama/ollama/blob/main/docs/api/introduction.mdx — local server and API endpoints.

## Browser
- Playwright Python: https://playwright.dev/python/docs/intro — Python automation and recommended PyTest plugin.
- Playwright languages: https://playwright.dev/docs/languages — Python/PyTest versus JS/TS runner ecosystem.
- Playwright TypeScript: https://playwright.dev/docs/test-typescript — TS support and separate compiler checks.

## Test/API
- PyTest fixtures: https://docs.pytest.org/en/stable/explanation/fixtures.html
- PyTest parametrization: https://docs.pytest.org/en/stable/how-to/parametrize.html
- FastAPI testing: https://fastapi.tiangolo.com/tutorial/testing/ — TestClient uses HTTPX.
- Schemathesis: https://schemathesis.readthedocs.io/en/stable/ — schema-driven property-based API testing.

## IoT
- Eclipse Mosquitto: https://mosquitto.org/ — MQTT broker and protocol support.
- Eclipse Paho Python: https://eclipse.dev/paho/clients/python/ — MQTT publish/subscribe client.

## Quantum
- Qiskit QSVC API: https://qiskit-community.github.io/qiskit-machine-learning/stubs/qiskit_machine_learning.algorithms.QSVC.html
- Qiskit Optimization: https://qiskit-community.github.io/qiskit-optimization/

## Platform foundations
- OpenTelemetry Python: https://opentelemetry.io/docs/languages/python/
- PostgreSQL: https://www.postgresql.org/docs/current/
- Docker Compose: https://docs.docker.com/compose/gettingstarted/

## User-provided source: AI OBSERVABILITY(1).pptx
The slides distinguish LLM observability from agentic AI observability; summarize a five-layer LLM monitoring framework; summarize LumiMAS logging, LSTM-autoencoder anomaly detection and LLM-assisted explanation; report 75.0% average detection accuracy, 75.4% average F1 and ~0.057 seconds average detection time over seven CrewAI/LangGraph applications; and identify retraining and task-verification limitations. AgentQ adopts cross-layer correlation but ties it to explicit test cases and deterministic verification. Reported paper figures are not independently validated or AgentQ results.
