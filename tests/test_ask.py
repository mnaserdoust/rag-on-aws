from fakes import FakeBedrock


def test_fake_client_replays_a_stream() -> None:
    """Proves the setup works. Replace it with your three tests."""
    stream = FakeBedrock().converse_stream(modelId="any")["stream"]
    assert "messageStart" in next(stream)
