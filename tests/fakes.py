"""A stand-in for the Bedrock client, so unit tests need no network and cost nothing.

The event shapes follow the ConverseStream API reference.
"""

from collections.abc import Iterator
from typing import Any

SAMPLE_EVENTS: list[dict[str, Any]] = [
    {"messageStart": {"role": "assistant"}},
    # Claude Haiku 5.5 thinks by default. Block 0 is reasoning, not answer text.
    {"contentBlockDelta": {"contentBlockIndex": 0, "delta": {"reasoningContent": {"text": ""}}}},
    {"contentBlockStop": {"contentBlockIndex": 0}},
    {"contentBlockDelta": {"contentBlockIndex": 1, "delta": {"text": "Hello"}}},
    {"contentBlockDelta": {"contentBlockIndex": 1, "delta": {"text": ", world"}}},
    {"contentBlockStop": {"contentBlockIndex": 1}},
    {"messageStop": {"stopReason": "end_turn"}},
    {
        "metadata": {
            "usage": {"inputTokens": 1000, "outputTokens": 200, "totalTokens": 1200},
            "metrics": {"latencyMs": 850},
        }
    },
]


class FakeBedrock:
    """Records the request it receives and replays a fixed list of events."""

    def __init__(self, events: list[dict[str, Any]] | None = None) -> None:
        self.events = SAMPLE_EVENTS if events is None else events
        self.last_request: dict[str, Any] = {}

    def converse_stream(self, **kwargs: Any) -> dict[str, Iterator[dict[str, Any]]]:
        self.last_request = kwargs
        return {"stream": iter(self.events)}
