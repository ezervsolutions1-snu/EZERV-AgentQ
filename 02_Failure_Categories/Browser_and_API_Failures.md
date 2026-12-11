# Browser Automation and API Workflow Failures

## Browser
Failures include selector drift, hidden/disabled elements, asynchronous loading, wrong tab/frame, session expiry, missed dialogs, duplicate submissions and false success claims. Use a controlled staging site, resettable fixtures, explicit state assertions and trace artifacts. Test renamed controls, delayed rendering, stale sessions and unexpected dialogs.

Playwright offers browser automation and auto-waiting, but application correctness still requires postcondition assertions.

## API
Failures include 401/403 authorization errors, 429 rate limits, 5xx server errors, timeout after commit, schema/version mismatch, pagination mistakes, eventual consistency and duplicate non-idempotent retries.

Use contract tests, mock responses, fault injection, idempotency tests and independent state verification. Test timeout-before-commit separately from timeout-after-commit.

Retries must be bounded and error-aware. Respect Retry-After; use backoff with jitter for suitable transient failures; never blindly retry a non-idempotent action without an idempotency mechanism.
