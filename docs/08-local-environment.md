# 8. Initial local development environment

## Recommended setup
- Windows 11 with WSL2/Ubuntu, or Linux/macOS.
- Python 3.11+ virtual environment; pin exact versions after compatibility checks.
- Node.js LTS only if TypeScript Playwright is needed.
- Docker Desktop/Engine + Compose.
- Git and VS Code or equivalent.
- Ollama for local inference if hardware permits.
- No GPU is required for the initial API/browser/MQTT work. Model speed depends on available RAM/VRAM and model size.

## Setup sequence
1. Create/activate a virtual environment.
2. Install project and development dependencies from `examples/pyproject.toml` (for example, `pip install -e "./examples[dev]"`), then generate/pin a lockfile once compatibility checks pass.
3. Copy `examples/.env.example` to `.env`; add cloud keys only if required.
4. Start PostgreSQL and Mosquitto with `docker compose -f examples/compose.yaml up -d`.
5. Start Ollama separately and pull a small model suitable for the machine.
6. Run the starter contract unit tests (`pytest` from `examples/`), and run an MQTT publish/subscribe smoke test once the MQTT driver is implemented.
7. Start FastAPI once its skeleton exists.
8. Run a browser smoke test against a local test web app.
9. Verify one run emits correlated events and a JSON report.

## Environment variables
`DATABASE_URL`, `LLM_PROVIDER`, `LLM_MODEL`, provider API keys, `OLLAMA_BASE_URL`, `MQTT_HOST`, `MQTT_PORT`, `ARTIFACT_DIR`, `AGENTQ_LOG_LEVEL`.

For modest-RAM/no-GPU laptops, use cloud inference for larger models and local inference for small models/integration tests. Local inference must not be a core platform prerequisite.
