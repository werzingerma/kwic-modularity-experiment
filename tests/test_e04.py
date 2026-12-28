import pytest

from kwic import designs


@pytest.mark.parametrize("index", designs.values(), ids=designs.keys())
def test_stable_fold(index):
    text = "straße\nSTRASSE\nApple\napple\nZ"
    assert index(text, ignore_case=True) == "Apple\napple\nstraße\nSTRASSE\nZ"
    assert index(text) == "Apple\nSTRASSE\nZ\napple\nstraße"
