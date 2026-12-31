from decimal import Decimal

import pytest
from fakes import SAMPLE_EVENTS, FakeBedrock

from ragapp.ask import StreamStats, cost_usd, stream_text


def test_cost_of_a_small_call() -> None:
    assert cost_usd(13, 4) == Decimal("0.000033")


def test_stream_text_ignores_other_events() -> None:
    stats = StreamStats()
    result = list(stream_text(SAMPLE_EVENTS, stats))
    assert result == ["Hello", ", world"]
    assert stats.input_tokens == 1000
    assert stats.output_tokens == 200


def test_fake_client_replays_a_stream() -> None:
    """Proves the setup works. Replace it with your three tests."""
    stream = FakeBedrock().converse_stream(modelId="any")["stream"]
    assert "messageStart" in next(stream)


def test_warns_when_answer_is_cut_off(capsys: pytest.CaptureFixture[str]) -> None:
    client = FakeBedrock(
        [
            {
                "metadata": {"usage": {"inputTokens": 10, "outputTokens": 5}},
                "messageStop": {"stopReason": "max_tokens"},
                "contentBlockDelta": {"delta": {"text": "Hello"}},
            }
        ]
    )
    ask(client, "question that triggers max_tokens")
    errors = capsys.readouterr().err
    assert "Warning: the answer was cut off" in errors
