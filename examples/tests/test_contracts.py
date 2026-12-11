"""Starter contract and adapter unit tests (runnable with unittest or pytest)."""

import os
import sys
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

SRC_DIR = Path(__file__).resolve().parents[1] / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from agentq import (  # noqa: E402
    AgentQEvent,
    LLMMessage,
    LLMRequest,
    LLMTimeoutError,
    LiteLLMProvider,
    UnsupportedFeatureError,
)


class _RateLimitError(Exception):
    status_code = 429


class _UnsupportedParamsError(Exception):
    pass


def _fake_response(content: str = "ok", model: str = "ollama/qwen2.5:7b") -> SimpleNamespace:
    return SimpleNamespace(
        model=model,
        choices=[
            SimpleNamespace(
                message=SimpleNamespace(content=content, tool_calls=[]),
                finish_reason="stop",
            )
        ],
        usage=SimpleNamespace(model_dump=lambda: {"prompt_tokens": 5, "completion_tokens": 2}),
    )


class TestAgentQContracts(unittest.TestCase):
    def test_event_defaults(self) -> None:
        event = AgentQEvent(
            event_type="llm.request.completed",
            run_id="run-1",
            case_id="case-1",
            component="llm-adapter",
            status="ok",
        )
        self.assertTrue(event.event_id)
        self.assertIsNotNone(event.timestamp.tzinfo)

    def test_litellm_provider_forwards_tools_and_ollama_base(self) -> None:
        captured: dict[str, object] = {}

        def fake_completion(**kwargs: object) -> SimpleNamespace:
            captured.update(kwargs)
            return _fake_response()

        provider = LiteLLMProvider(completion_fn=fake_completion)
        req = LLMRequest(
            model_ref="ollama/qwen2.5:7b",
            messages=[
                LLMMessage(role="user", content="ping"),
                LLMMessage(role="tool", content='{"ok":true}', tool_call_id="call-1", name="health"),
            ],
            tools=[{"type": "function", "function": {"name": "health", "parameters": {"type": "object"}}}],
            run_id="run-1",
            case_id="case-1",
            trace_id="trace-1",
        )
        with patch.dict(os.environ, {"OLLAMA_BASE_URL": "http://localhost:11434"}):
            result = provider.complete(req)

        self.assertEqual(result.provider, "ollama")
        self.assertEqual(result.text, "ok")
        self.assertEqual(captured["api_base"], "http://localhost:11434")
        self.assertIn("tools", captured)

    def test_litellm_provider_retries_transient_error(self) -> None:
        attempts = 0

        def flaky_completion(**kwargs: object) -> SimpleNamespace:
            nonlocal attempts
            attempts += 1
            if attempts == 1:
                raise _RateLimitError("temporary 429")
            return _fake_response(content="recovered", model="openai/gpt-test")

        provider = LiteLLMProvider(max_retries=2, retry_backoff_s=0.0, completion_fn=flaky_completion)
        req = LLMRequest(
            model_ref="openai/gpt-test",
            messages=[LLMMessage(role="user", content="hello")],
            run_id="run-2",
            case_id="case-2",
        )
        result = provider.complete(req)
        self.assertEqual(attempts, 2)
        self.assertEqual(result.text, "recovered")
        self.assertEqual(result.provider, "openai")

    def test_litellm_provider_redacts_secrets_on_timeout(self) -> None:
        def timeout_completion(**kwargs: object) -> SimpleNamespace:
            raise TimeoutError("Timed out using key sk-1234567890abcdef")

        provider = LiteLLMProvider(max_retries=1, retry_backoff_s=0.0, completion_fn=timeout_completion)
        req = LLMRequest(
            model_ref="openai/gpt-test",
            messages=[LLMMessage(role="user", content="hello")],
            run_id="run-3",
            case_id="case-3",
        )
        with self.assertRaises(LLMTimeoutError) as ctx:
            provider.complete(req)
        self.assertIn("[REDACTED]", str(ctx.exception))
        self.assertNotIn("sk-1234567890abcdef", str(ctx.exception))

    def test_litellm_provider_does_not_retry_unsupported(self) -> None:
        attempts = 0

        def unsupported_completion(**kwargs: object) -> SimpleNamespace:
            nonlocal attempts
            attempts += 1
            raise _UnsupportedParamsError("tools unsupported")

        provider = LiteLLMProvider(max_retries=2, retry_backoff_s=0.0, completion_fn=unsupported_completion)
        req = LLMRequest(
            model_ref="local/model",
            messages=[LLMMessage(role="user", content="hello")],
            run_id="run-4",
            case_id="case-4",
        )
        with self.assertRaises(UnsupportedFeatureError):
            provider.complete(req)
        self.assertEqual(attempts, 1)


if __name__ == "__main__":
    unittest.main()
