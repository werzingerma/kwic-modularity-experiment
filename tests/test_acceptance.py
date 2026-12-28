import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from kwic import designs


def reference(text):
    result = []
    for line in text.splitlines():
        words = line.split()
        for _ in range(len(words)):
            result.append(" ".join(words))
            words.append(words.pop(0))
    return "\n".join(sorted(result))


@pytest.mark.parametrize("index", designs.values(), ids=designs.keys())
@pytest.mark.parametrize(
    "text,expected",
    [
        ("", ""),
        (" \n\t \r\n", ""),
        ("  single   ", "single"),
        ("a a\na", "a\na a\na a"),
        ("Sauber\tcode\r\nÄpfel!", "Sauber code\ncode Sauber\nÄpfel!"),
        ("a  b c", "a b c\nb c a\nc a b"),
        ("z x\nb", "b\nx z\nz x"),
        ("straße\u2003β  🐈", "straße β 🐈\nβ 🐈 straße\n🐈 straße β"),
    ],
)
def test_contract(index, text, expected):
    assert index(text) == expected


@settings(max_examples=150, deadline=None, derandomize=True)
@given(
    st.lists(
        st.lists(st.sampled_from(["A", "a", "foo.", "ä", "猫", "1"]), max_size=9), max_size=8
    )
)
def test_rotations(lines):
    text = "\n".join("  ".join(line) for line in lines)
    expected = reference(text)
    for index in designs.values():
        assert index(text) == expected
