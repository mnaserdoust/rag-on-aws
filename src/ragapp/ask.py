"""Ask one question on Amazon Bedrock. You write this file; the task is in the Day 1 guide."""

from collections.abc import Iterable, Iterator
from decimal import Decimal
from typing import Any

INPUT_PRICE = Decimal("1")
OUTPUT_PRICE = Decimal("5")
MILLION = Decimal("1000000")


def cost_usd(input_tokens: int, output_tokens: int) -> Decimal:
    return (input_tokens * INPUT_PRICE + output_tokens * OUTPUT_PRICE) / MILLION


def stream_text(events: Iterable[dict[str, Any]]) -> Iterator[str]:
    for event in events:
        if "contentBlockDelta" not in event:
            continue
        if "delta" not in event["contentBlockDelta"]:
            continue
        delta = event["contentBlockDelta"]["delta"]
        if "text" not in delta:
            continue
        yield delta["text"]


def main() -> int:
    raise NotImplementedError("Day 1: your code goes here")


if __name__ == "__main__":
    raise SystemExit(main())
