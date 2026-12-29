from decimal import Decimal

from fakes import SAMPLE_EVENTS, FakeBedrock

from ragapp.ask import cost_usd, stream_text


def test_cost_of_a_small_call() -> None:
    assert cost_usd(13, 4) == Decimal("0.000033")


def test_stream_text_ignores_other_events() -> None:
    result = list(stream_text(SAMPLE_EVENTS))
    assert result == ["Hello", ", world"]


def test_fake_client_replays_a_stream() -> None:
    """Proves the setup works. Replace it with your three tests."""
    stream = FakeBedrock().converse_stream(modelId="any")["stream"]
    assert "messageStart" in next(stream)
