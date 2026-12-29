"""Ask one question on Amazon Bedrock. You write this file; the task is in the Day 1 guide."""

import sys
from collections.abc import Iterable, Iterator
from decimal import Decimal
from typing import Any

import boto3

INPUT_PRICE = Decimal("1")
OUTPUT_PRICE = Decimal("5")
MILLION = Decimal("1000000")

MODEL_ID = "us.anthropic.claude-haiku-4-5-20251001-v1:0"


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


def ask(client: Any, question: str) -> None:
    response = client.converse_stream(
        modelId=MODEL_ID,
        messages=[{"role": "user", "content": [{"text": question}]}],
        inferenceConfig={"maxTokens": 1000},
    )
    # loop over stream_text(response["stream"]) and print each piece
    for text in stream_text(response["stream"]):
        print(text, end="", flush=True)
    print()


def main() -> int:
    client = boto3.client("bedrock-runtime")
    ask(client, sys.argv[1])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
