import json


def _decode(text, source_format):
    if source_format == "text":
        return text.splitlines()
    if source_format != "json":
        raise ValueError(source_format)
    obj = json.loads(text)
    if not isinstance(obj, dict) or not isinstance(obj.get("lines"), list):
        raise TypeError("expected an object with a lines array")
    if any(not isinstance(line, str) or len(line.splitlines()) > 1 for line in obj["lines"]):
        raise TypeError("expected single-line strings")
    return obj["lines"]


def read_lines(text, source_format):
    return [line.split() for line in _decode(text, source_format)]
