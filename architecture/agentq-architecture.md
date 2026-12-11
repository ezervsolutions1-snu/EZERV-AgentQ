# AgentQ Reference Architecture Diagram

Editable Mermaid source: [`agentq-architecture.mmd`](./agentq-architecture.mmd)

```mermaid
flowchart TB
  U[QA / Developer] --> API[FastAPI Control API]
  API --> REG[Test Plan Registry]
  API --> COORD[Run Coordinator]
  REG --> COORD
  subgraph Core[AgentQ Core]
    COORD --> POLICY[Budgets / Policy / Timeouts]
    COORD --> AGENT[AgentRunner Adapter]
    COORD --> EXEC[Test Execution Manager]
    EXEC --> EVAL[Evaluation Engine]
    EVAL --> REPORT[Report Builder]
  end
  subgraph Agents[Agent Framework Adapters]
    AGENT --> LG[LangGraph]
    AGENT --> CR[CrewAI]
    AGENT --> PY[Custom Python]
  end
  subgraph Models[Model Independence Layer]
    LG --> LLM[LLMProvider Interface]
    CR --> LLM
    PY --> LLM
    LLM --> GATE[LiteLLM Adapter]
    GATE --> CLOUD[Cloud Providers]
    GATE --> LOCAL[Ollama / vLLM / Local Endpoint]
  end
  subgraph Targets[Test and Simulation Adapters]
    EXEC --> PYTEST[PyTest Runner]
    PYTEST --> PW[Playwright]
    PYTEST --> API2[HTTPX / Schemathesis]
    PYTEST --> MQTTAD[MqttDriver / Virtual Devices]
    MQTTAD <--> BROKER[Mosquitto Broker]
  end
  LG --> EVENTS[Canonical Events]
  CR --> EVENTS
  PY --> EVENTS
  LLM --> EVENTS
  PW --> EVENTS
  API2 --> EVENTS
  MQTTAD --> EVENTS
  EVENTS --> OTEL[OpenTelemetry]
  EVENTS --> DB[(PostgreSQL)]
  PW --> ART[Artifact Store]
  API2 --> ART
  MQTTAD --> ART
  DB --> EVAL
  EVAL --> DB
  ART --> REPORT
  REPORT --> API
  Q[Optional Qiskit Selector] -. offline experiment .-> COORD
```
