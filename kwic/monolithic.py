import csv
import io
import json


def _encode(entries, output_format):
    if output_format == "text":
        return "\n".join(entries)
    rows = ({"keyword": entry.partition(" ")[0], "text": entry} for entry in entries)
    if output_format == "json":
        return json.dumps(list(rows), ensure_ascii=False)
    if output_format == "csv":
        out = io.StringIO(newline="")
        writer = csv.DictWriter(out, fieldnames=["keyword", "text"], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
        return out.getvalue()
    raise ValueError(output_format)


def kwic(text: str, *, output_format="text") -> str:
    lines = [line.split() for line in text.splitlines()]
    shifts = [(row, start) for row, words in enumerate(lines) for start in range(len(words))]

    def render(pair):
        row, start = pair
        words = lines[row]
        return " ".join(words[start:] + words[:start])

    ordered = sorted(shifts, key=render)
    return _encode((render(pair) for pair in ordered), output_format)
