"""Consecutive-failure circuit breaker."""

import time
from collections.abc import Callable

from acprl.model_gateway.errors import CircuitOpenError


class CircuitBreaker:
    def __init__(
        self,
        failure_threshold: int = 5,
        cooldown_s: float = 30.0,
        clock: Callable[[], float] = time.monotonic,
    ) -> None:
        self._threshold = failure_threshold
        self._cooldown_s = cooldown_s
        self._clock = clock
        self._failures = 0
        self._opened_at: float | None = None

    def require_closed(self) -> None:
        """Raise while open. After the cool-down, requests pass and one failure reopens it."""
        if self._opened_at is None:
            return
        remaining = self._cooldown_s - (self._clock() - self._opened_at)
        if remaining > 0:
            raise CircuitOpenError(f"Ollama circuit is open for another {remaining:.0f} s")

    def record_success(self) -> None:
        self._failures = 0
        self._opened_at = None

    def record_failure(self) -> None:
        self._failures += 1
        if self._failures >= self._threshold:
            self._opened_at = self._clock()
