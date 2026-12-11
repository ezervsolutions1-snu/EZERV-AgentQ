"""Illustrative LiteLLM adapter implementing AgentQ's LLMProvider contract."""

import os
import re
from collections.abc import Callable
from time import perf_counter, sleep
from typing import Any

from agentq.contracts import (
    LLMProviderError,
    LLMRequest,
    LLMResult,
    LLMTimeoutError,
    LLMTransientError,
    UnsupportedFeatureError,
)

_SECRET_PATTERN = re.compile(r"(sk-[A-Za-z0-9_-]{8,}|Bearer\s+[A-Za-z0-9._-]+)", re.IGNORECASE)


def _redact(text: str) -> str:
    """Redact common API-key or bearer-token patterns from error messages."""
    return _SECRET_PATTERN.sub("[REDACTED]", text)


def _infer_provider(model_ref: str) -> str:
    if "/" in model_ref:
        return model_ref.split("/", 1)[0]
    return "litellm"


def _classify_error(exc: Exception, provider: str) -> LLMProviderError:
    msg = _redact(str(exc))
    name = type(exc).__name__.lower()
    status_code = getattr(exc, "status_code", None)

    if isinstance(exc, TimeoutError) or "timeout" in name:
        return LLMTimeoutError(msg, provider=provider, retryable=True)
    if "unsupported" in name or "notimplemented" in name:
        return UnsupportedFeatureError(msg, provider=provider, retryable=False)
    if status_code in {429, 500, 502, 503, 504} or "ratelimit" in name or "serviceunavailable" in name:
        return LLMTransientError(msg, provider=provider, retryable=True)
    return LLMProviderError(msg, provider=provider, retryable=False)


class LiteLLMProvider:
    """Adapter translating AgentQ LLMRequest calls to LiteLLM completions."""

    def __init__(
        self,
        *,
        api_base: str | None = None,
        max_retries: int = 2,
        retry_backoff_s: float = 0.25,
        completion_fn: Callable[..., Any] | None = None,
    ) -> None:
        self.api_base = api_base
        self.max_retries = max_retries
        self.retry_backoff_s = retry_backoff_s
        self._completion_fn = completion_fn

    def _get_completion_fn(self) -> Callable[..., Any]:
        if self._completion_fn is not None:
            return self._completion_fn
        from litellm import completion  # pyright: ignore[reportMissingImports]

        return completion

    def _resolve_api_base(self, request: LLMRequest, provider: str) -> str | None:
        explicit = request.parameters.get("api_base") or self.api_base
        if explicit:
            return str(explicit)
        if provider == "ollama":
            return os.getenv("OLLAMA_BASE_URL")
        return None

    def complete(self, request: LLMRequest) -> LLMResult:
        """Execute a normalized completion with bounded retries and error normalization."""
        provider = _infer_provider(request.model_ref)
        completion_fn = self._get_completion_fn()

        kwargs: dict[str, Any] = {
            "model": request.model_ref,
            "messages": [m.model_dump(exclude_none=True) for m in request.messages],
            "timeout": request.parameters.get("timeout", 60),
            "temperature": request.parameters.get("temperature", 0),
        }
        if request.tools:
            kwargs["tools"] = request.tools
        api_base = self._resolve_api_base(request, provider)
        if api_base:
            kwargs["api_base"] = api_base

        start = perf_counter()
        last_error: LLMProviderError | None = None
        for attempt in range(self.max_retries + 1):
            try:
                response = completion_fn(**kwargs)
                break
            except Exception as exc:  # noqa: BLE001
                last_error = _classify_error(exc, provider)
                if not last_error.retryable or attempt >= self.max_retries:
                    raise last_error from exc
                sleep(self.retry_backoff_s * (attempt + 1))
        else:  # pragma: no cover
            raise last_error or LLMProviderError("Unknown provider failure", provider=provider)

        choice = response.choices[0]
        usage = response.usage.model_dump() if getattr(response, "usage", None) else {}
        tool_calls = [
            c.model_dump() if hasattr(c, "model_dump") else dict(c)
            for c in (getattr(choice.message, "tool_calls", None) or [])
        ]
        return LLMResult(
            text=choice.message.content,
            tool_calls=tool_calls,
            provider=provider,
            model=str(getattr(response, "model", request.model_ref)),
            usage=usage,
            latency_ms=(perf_counter() - start) * 1000,
            finish_reason=getattr(choice, "finish_reason", None),
        )
