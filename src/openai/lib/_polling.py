"""Shared parsing for the server-provided polling interval hint."""

from __future__ import annotations

from typing import Mapping

DEFAULT_POLL_INTERVAL_MS = 1000


def parse_poll_interval_ms(headers: Mapping[str, str]) -> int:
    """Return the `openai-poll-after-ms` hint, or the one-second default.

    A hint that is missing, not an integer, or negative is unusable: passing
    it to ``sleep`` either raises ``ValueError`` or, on some async runtimes,
    returns immediately and turns polling into a busy loop. Ignore such
    hints and fall back to the default interval instead.
    """
    from_header = headers.get("openai-poll-after-ms")
    if from_header is None:
        return DEFAULT_POLL_INTERVAL_MS
    try:
        interval = int(from_header)
    except ValueError:
        return DEFAULT_POLL_INTERVAL_MS
    return interval if interval >= 0 else DEFAULT_POLL_INTERVAL_MS
