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


def kwic(text: str, *, source_format="text") -> str:
    lines = [line.split() for line in _decode(text, source_format)]
    shifts = [(row, start) for row, words in enumerate(lines) for start in range(len(words))]

    def render(pair):
        row, start = pair
        words = lines[row]
        return " ".join(words[start:] + words[:start])

    ordered = sorted(shifts, key=render)
    return "\n".join(render(pair) for pair in ordered)
