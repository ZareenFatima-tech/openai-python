from __future__ import annotations

import pytest

from openai.lib._polling import DEFAULT_POLL_INTERVAL_MS, parse_poll_interval_ms


@pytest.mark.parametrize(
    ("headers", "expected"),
    [
        ({}, DEFAULT_POLL_INTERVAL_MS),
        ({"openai-poll-after-ms": "2000"}, 2000),
        ({"openai-poll-after-ms": "0"}, 0),
        ({"openai-poll-after-ms": "-1"}, DEFAULT_POLL_INTERVAL_MS),
        ({"openai-poll-after-ms": "1.5"}, DEFAULT_POLL_INTERVAL_MS),
        ({"openai-poll-after-ms": "not-a-number"}, DEFAULT_POLL_INTERVAL_MS),
        ({"openai-poll-after-ms": ""}, DEFAULT_POLL_INTERVAL_MS),
    ],
    ids=["missing", "valid", "zero", "negative", "non-integer", "garbage", "empty"],
)
def test_parse_poll_interval_ms(headers: dict[str, str], expected: int) -> None:
    assert parse_poll_interval_ms(headers) == expected
