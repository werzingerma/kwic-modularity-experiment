import pytest

from kwic import designs


@pytest.mark.parametrize("index", designs.values(), ids=designs.keys())
def test_json_input(index):
    text = '{"lines": ["z a", "", "C"]}'
    assert index(text, source_format="json") == index("z a\n\nC")
    for bad in ["{}", "null", '{"lines": [1]}', '{"lines": 42}', "[]"]:
        with pytest.raises(TypeError):
            index(bad, source_format="json")
