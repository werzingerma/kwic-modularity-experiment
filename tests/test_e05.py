import pytest

from kwic import designs


@pytest.mark.parametrize("index", designs.values(), ids=designs.keys())
def test_filter_keeps_context(index):
    assert index("the art of programming", stop_words={"the"}) == (
        "art of programming the\nof programming the art\nprogramming the art of"
    )
    assert index("the the", stop_words={"the"}) == ""
    assert index("The", stop_words={"the"}) == "The"
