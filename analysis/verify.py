"""Cross-check every scenario against a shared, independent oracle on a fresh corpus."""

import csv
import importlib.util
import io
import json
import random
import sys
import tempfile
from pathlib import Path

from .replay import CASES, unpack


def cases():
    yield ""
    yield 'Apple apple\n\n  a\nA\nthe art\na, "quote" 雪\nstraße STRASSE'
    rng = random.Random(2026)
    for _ in range(100):
        yield "\n".join(
            "  ".join(
                rng.choices(
                    ["a", "the", "of", "a,b", "Z", "ä", "ß", "ss", "THE", "文"],
                    k=rng.randrange(9),
                )
            )
            for _ in range(rng.randrange(9))
        )


def check(index, text, case):
    words = [line.split() for line in text.splitlines()]
    result = []
    for row in words:
        for _ in range(len(row)):
            result.append(" ".join(row))
            row.append(row.pop(0))
    assert index(text) == "\n".join(sorted(result))
    if case == "E01":
        payload = json.dumps({"lines": text.splitlines()})
        assert index(payload, source_format="json") == index(text)
    if case == "E04":
        assert index(text, ignore_case=True) == "\n".join(sorted(result, key=str.casefold))
    if case == "E05":
        stop = {"a", "the"}
        assert index(text, stop_words=stop) == "\n".join(
            sorted(r for r in result if r.split()[0] not in stop)
        )
    if case == "E06":
        rows = [{"keyword": r.split()[0], "text": r} for r in sorted(result)]
        assert json.loads(index(text, output_format="json")) == rows
        assert list(csv.DictReader(io.StringIO(index(text, output_format="csv")))) == rows


def verify():
    count = 0
    for case in CASES:
        with tempfile.TemporaryDirectory() as folder:
            unpack(case, folder)
            spec = importlib.util.spec_from_file_location(
                f"snapshot_{case}", Path(folder) / "kwic" / "__init__.py"
            )
            mod = importlib.util.module_from_spec(spec)
            sys.modules[spec.name] = mod
            spec.loader.exec_module(mod)
            for text in cases():
                for index in mod.designs.values():
                    check(index, text, case)
                    count += 1
    print(f"{count} snapshot/design/input combinations passed")


if __name__ == "__main__":
    verify()
