import pytest

from kwic import designs


@pytest.mark.parametrize("index", designs.values(), ids=designs.keys())
def test_formats(index):
    import csv
    import io
    import json

    text = 'a, "ß"'
    expected = [{"keyword": s.partition(" ")[0], "text": s} for s in index(text).splitlines()]
    assert json.loads(index(text, output_format="json")) == expected
    assert list(csv.DictReader(io.StringIO(index(text, output_format="csv")))) == expected
    assert index("", output_format="csv") == "keyword,text\n"
    with pytest.raises(ValueError):
        index(text, output_format="unknown")
