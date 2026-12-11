"""Canonical AgentQ data contracts, error hierarchy, and adapter protocols."""

from datetime import datetime, timezone
from typing import Any, Literal, Protocol
from uuid import uuid4
from pydantic import BaseModel, Field


class LLMProviderError(Exception):
    """Base exception for normalized LLM provider failures."""

    def __init__(self, message: str, *, provider: str = "unknown", retryable: bool = False) -> None:
        super().__init__(message)
        self.provider = provider
        self.retryable = retryable


class LLMTimeoutError(LLMProviderError):
    """Raised when an LLM provider request exceeds the configured timeout."""


class LLMTransientError(LLMProviderError):
    """Raised on transient upstream errors such as rate limits or 5xx responses."""


class UnsupportedFeatureError(LLMProviderError):
    """Raised when a model/provider does not support a requested feature (e.g. tools)."""


class LLMMessage(BaseModel):
    """Normalized chat message passed across AgentQ adapters."""

    role: Literal["system", "user", "assistant", "tool"]
    content: str
    tool_call_id: str | None = None
    name: str | None = None


class LLMRequest(BaseModel):
    """Normalized LLM completion request."""

    model_ref: str
    messages: list[LLMMessage]
    tools: list[dict[str, Any]] = Field(default_factory=list)
    parameters: dict[str, Any] = Field(default_factory=dict)
    run_id: str
    case_id: str
    trace_id: str | None = None


class LLMResult(BaseModel):
    """Normalized LLM completion result."""

    text: str | None = None
    tool_calls: list[dict[str, Any]] = Field(default_factory=list)
    provider: str
    model: str
    usage: dict[str, Any] = Field(default_factory=dict)
    latency_ms: float
    finish_reason: str | None = None


class ArtifactRef(BaseModel):
    """Reference to an evidence artifact stored outside PostgreSQL."""

    artifact_id: str = Field(default_factory=lambda: str(uuid4()))
    kind: Literal["screenshot", "trace", "har", "log", "payload", "report"]
    path: str
    media_type: str = "application/octet-stream"


class AgentRunContext(BaseModel):
    """Execution budgets and correlation metadata passed to an AgentRunner."""

    run_id: str
    case_id: str
    trace_id: str | None = None
    model_ref: str
    max_steps: int = 20
    timeout_s: float = 120.0
    max_tokens: int | None = None
    allowed_tools: list[str] = Field(default_factory=list)


class AgentRunResult(BaseModel):
    """Normalized outcome returned by an AgentRunner adapter."""

    status: Literal["passed", "failed", "error", "timeout"]
    output: dict[str, Any] = Field(default_factory=dict)
    steps_executed: int = 0
    error: str | None = None
    artifacts: list[ArtifactRef] = Field(default_factory=list)


class AgentQEvent(BaseModel):
    """Canonical correlated event emitted by all AgentQ components."""

    event_id: str = Field(default_factory=lambda: str(uuid4()))
    event_type: str
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    run_id: str
    case_id: str
    trace_id: str | None = None
    component: str
    status: Literal["ok", "error", "warning"]
    duration_ms: float | None = None
    attributes: dict[str, Any] = Field(default_factory=dict)
    evidence_refs: list[str] = Field(default_factory=list)


class LLMProvider(Protocol):
    """Platform-owned interface for model-independent LLM execution."""

    def complete(self, request: LLMRequest) -> LLMResult: ...


class AgentRunner(Protocol):
    """Platform-owned interface wrapping LangGraph, CrewAI, or custom Python agents."""

    def run(self, case_spec: dict[str, Any], context: AgentRunContext) -> AgentRunResult: ...


class BrowserDriver(Protocol):
    """Platform-owned interface for Playwright browser automation."""

    def navigate(self, url: str) -> None: ...
    def click(self, selector: str) -> None: ...
    def fill(self, selector: str, value: str) -> None: ...
    def assert_visible(self, selector: str) -> None: ...
    def capture_artifacts(self, out_dir: str) -> list[ArtifactRef]: ...
    def close(self) -> None: ...


class ApiDriver(Protocol):
    """Platform-owned interface for HTTPX/Schemathesis API testing."""

    def request(self, method: str, path: str, **kwargs: Any) -> dict[str, Any]: ...
    def validate_schema(self, response: dict[str, Any], schema: dict[str, Any]) -> bool: ...


class MqttDriver(Protocol):
    """Platform-owned interface for MQTT publish/subscribe assertions."""

    def connect(self, host: str, port: int = 1883) -> None: ...
    def publish(self, topic: str, payload: str | bytes, qos: int = 0, retain: bool = False) -> None: ...
    def subscribe(self, topic: str, qos: int = 0) -> None: ...
    def wait_for_message(self, topic: str, timeout_s: float = 5.0) -> dict[str, Any]: ...
    def disconnect(self) -> None: ...


class VirtualDevice(Protocol):
    """Platform-owned interface for deterministic simulated IoT devices."""

    def start(self) -> None: ...
    def stop(self) -> None: ...
    def publish_telemetry(self) -> None: ...
    def handle_command(self, topic: str, payload: bytes) -> None: ...
    def inject_fault(self, fault_profile: dict[str, Any]) -> None: ...
