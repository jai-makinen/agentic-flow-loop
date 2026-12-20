"""Small retry/backoff helper (plan section 8: 2-3 attempts on transient failure).

Re-raises the last exception once attempts are exhausted, so callers
(and ultimately Lambda/DLQ/CloudWatch alarms) see the failure rather than
having it swallowed.
"""
from __future__ import annotations

import logging
import time
from typing import Callable, TypeVar

logger = logging.getLogger(__name__)

T = TypeVar("T")


def call_with_retry(
    func: Callable[[], T],
    *,
    attempts: int = 3,
    backoff_seconds: float = 1.0,
    operation: str = "operation",
) -> T:
    last_error: Exception | None = None
    for attempt in range(1, attempts + 1):
        try:
            return func()
        except Exception as exc:  # noqa: BLE001 - intentionally broad, we re-raise
            last_error = exc
            logger.warning(
                "retry: %s failed on attempt %d/%d: %s",
                operation,
                attempt,
                attempts,
                exc,
            )
            if attempt < attempts:
                time.sleep(backoff_seconds * attempt)

    logger.error("retry: %s failed after %d attempts", operation, attempts)
    assert last_error is not None
    raise last_error
