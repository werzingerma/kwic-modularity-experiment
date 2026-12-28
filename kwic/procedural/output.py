import csv
import io
import json

from .shifts import rotate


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


def format_output(lines, ordered, output_format):
    return _encode((rotate(lines[row], start) for row, start in ordered), output_format)
