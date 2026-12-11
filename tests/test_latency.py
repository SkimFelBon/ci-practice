import pytest

from latency import is_slow, mean_latency


def test_mean_latency():
    assert mean_latency([100, 200, 300]) == 200.0


def test_mean_latency_empty():
    with pytest.raises(ValueError):
        mean_latency([])


def test_is_slow():
    assert is_slow(250) is True
    assert is_slow(150) is False

