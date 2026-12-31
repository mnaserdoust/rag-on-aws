"""Ask one question on Amazon Bedrock. You write this file; the task is in the Day 1 guide."""

import json
import sys
import time
from collections.abc import Iterable, Iterator
from dataclasses import dataclass
from decimal import Decimal
from typing import Any

import boto3
from botocore.exceptions import BotoCoreError, ClientError

INPUT_PRICE = Decimal("1")
OUTPUT_PRICE = Decimal("5")
MILLION = Decimal("1000000")

MODEL_ID = "us.anthropic.claude-haiku-4-5-20251001-v1:0"


def cost_usd(input_tokens: int, output_tokens: int) -> Decimal:
    return (input_tokens * INPUT_PRICE + output_tokens * OUTPUT_PRICE) / MILLION


@dataclass
class StreamStats:
    input_tokens: int = 0
    output_tokens: int = 0
    stop_reason: str = ""


def stream_text(events: Iterable[dict[str, Any]], stats: StreamStats) -> Iterator[str]:
    for event in events:
        if "metadata" in event:
            usage = event["metadata"]["usage"]
            stats.input_tokens = usage["inputTokens"]
            stats.output_tokens = usage["outputTokens"]
        if "messageStop" in event:
            stats.stop_reason = event["messageStop"]["stopReason"]
        if "contentBlockDelta" not in event:
            continue
        if "delta" not in event["contentBlockDelta"]:
            continue
        delta = event["contentBlockDelta"]["delta"]
        if "text" not in delta:
            continue
        yield delta["text"]


def ask(client: Any, question: str) -> None:
    start = time.perf_counter()
    response = client.converse_stream(
        modelId=MODEL_ID,
        messages=[{"role": "user", "content": [{"text": question}]}],
        inferenceConfig={"maxTokens": 1000},
    )
    # loop over stream_text(response["stream"]) and print each piece
    stats = StreamStats()
    first_text_seconds: float | None = None

    for text in stream_text(response["stream"], stats):
        if first_text_seconds is None:
            first_text_seconds = time.perf_counter() - start
        print(text, end="", flush=True)
    print()
    log = {
        "model": MODEL_ID,
        "input_tokens": stats.input_tokens,
        "output_tokens": stats.output_tokens,
        "cost_usd": str(cost_usd(stats.input_tokens, stats.output_tokens)),
        "stop_reason": stats.stop_reason,
        "total_seconds": round(time.perf_counter() - start, 2),
        "first_text_seconds": round(first_text_seconds, 2)
        if first_text_seconds is not None
        else None,
    }
    if stats.stop_reason == "max_tokens":
        print("Warning: the answer was cut off", file=sys.stderr)
    print(json.dumps(log), file=sys.stderr)


def main() -> int:
    try:
        client = boto3.client("bedrock-runtime")
        ask(client, sys.argv[1])
    except (BotoCoreError, ClientError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
