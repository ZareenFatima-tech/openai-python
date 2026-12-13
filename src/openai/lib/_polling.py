"""Shared parsing for the server-provided polling interval hint."""

from __future__ import annotations

from typing import Mapping

DEFAULT_POLL_INTERVAL_MS = 1000
# Same upper bound as openai-node #3241: larger hints overflow time.sleep()
# on the sync path (OverflowError) and stall async polling indefinitely.
MAX_POLL_INTERVAL_MS = 2**31 - 1


def parse_poll_interval_ms(headers: Mapping[str, str]) -> int:
    """Return the `openai-poll-after-ms` hint, or the one-second default.

    A hint that is missing, not an integer, zero or negative, or above
    ``MAX_POLL_INTERVAL_MS`` is unusable: passing it to ``sleep`` either
    raises ``ValueError``/``OverflowError`` or, on some async runtimes,
    returns immediately and turns polling into a busy loop. Ignore such
    hints and fall back to the default interval instead. Unlike
    openai-node #3241, ``0`` is not kept: Node's timer floors it to a
    real wait, while Python's ``sleep(0)`` is a no-op, so keeping ``0``
    here would preserve the number but not the behaviour.
    """
    from_header = headers.get("openai-poll-after-ms")
    if from_header is None:
        return DEFAULT_POLL_INTERVAL_MS
    try:
        interval = int(from_header)
    except ValueError:
        return DEFAULT_POLL_INTERVAL_MS
    return interval if 0 < interval <= MAX_POLL_INTERVAL_MS else DEFAULT_POLL_INTERVAL_MS
