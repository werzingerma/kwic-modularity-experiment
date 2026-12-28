"""Run one case from a source snapshot. Run from the repository root."""

import argparse
import csv
import gc
import hashlib
import itertools
import json
import platform
import random
import statistics
import sys
import time
import tracemalloc
from pathlib import Path

from kwic import designs

SIZES = {
    "XS": (10, 5),
    "S": (100, 10),
    "M": (1000, 10),
    "L": (10000, 10),
    "long": (100, 100),
    "XL": (100000, 10),
}
VOCAB = [
    "a",
    "the",
    "program",
    "alpha",
    "Zeta",
    "book",
    "foo",
    "code",
    "software",
    "river",
    "green",
    "tree",
    "word",
    "Apple",
    "beta",
    "apple",
]


def corpus(size):
    n, width = SIZES[size]
    rng = random.Random(1972)
    return "\n".join(" ".join(rng.choices(VOCAB, k=width)) for _ in range(n))


def prepare(size, case):
    text = corpus(size)
    opts = {}
    if case == "E01":
        text = json.dumps({"lines": text.splitlines()})
        opts["source_format"] = "json"
    elif case == "E04":
        opts["ignore_case"] = True
    elif case == "E05":
        opts["stop_words"] = {"a", "the"}
    elif case == "E06":
        opts["output_format"] = "json"
    return text, opts


def stages(fn, text, opts):
    """Time top-level statements in a separate run, without per-rotation probes."""
    import ast
    import inspect

    node = ast.parse(inspect.getsource(fn)).body[0]
    points = []
    code = []
    for stmt in node.body:
        if isinstance(stmt, ast.Return) or (
            isinstance(stmt, ast.Assign)
            and isinstance(stmt.targets[0], ast.Name)
            and stmt.targets[0].id in {"storage", "lines", "shifts", "ordered"}
        ):
            code.append(ast.parse("stamp()").body[0])
        code.append(stmt)
    node.body = code
    env = dict(fn.__globals__, stamp=lambda: points.append(time.perf_counter_ns()))
    mod = ast.Module(body=[node], type_ignores=[])
    exec(compile(ast.fix_missing_locations(mod), "<stage timer>", "exec"), env)  # noqa: S102 - own KWIC source only
    output = env[fn.__name__](text, **opts)
    env["stamp"]()
    assert len(points) == 5, points
    return output, [(b - a) / 1e6 for a, b in itertools.pairwise(points)]


def measure(case, size, samples):
    text, opts = prepare(size, case)
    n, width = SIZES[size]
    loops = {"XS": 200, "S": 10}.get(size, 1)
    names = list(designs)
    stats = {}
    expected = None
    for name in names:
        fn = designs[name]
        output = fn(text, **opts)
        digest = hashlib.sha256(output.encode()).hexdigest()
        if expected is None:
            expected = digest
        assert digest == expected
        del output
        stats[name] = {
            "case": case,
            "size": size,
            "lines": n,
            "width": width,
            "design": name,
            "loops": loops,
            "sha256": digest,
        }
    rows = []
    for k in range(samples):
        for name in names[k % 3 :] + names[: k % 3]:
            gc.collect()
            fn = designs[name]
            start = time.perf_counter_ns()
            for _ in range(loops):
                fn(text, **opts)
            elapsed = (time.perf_counter_ns() - start) / loops / 1e6
            rows.append(dict(**stats[name], sample=k + 1, ms=round(elapsed, 6)))
    for name in names:
        fn = designs[name]
        gc.collect()
        tracemalloc.start()
        output = fn(text, **opts)
        peak = tracemalloc.get_traced_memory()[1]
        tracemalloc.stop()
        del output
        durations = []
        if size == "M":
            for _ in range(5):
                result, times = stages(fn, text, opts)
                assert hashlib.sha256(result.encode()).hexdigest() == expected
                durations.append(times)
        for row in rows:
            if row["design"] == name:
                row["peak_bytes"] = peak
                for i, stage in enumerate(("input", "shifts", "sort", "output")):
                    row[stage + "_ms"] = (
                        round(statistics.median(d[i] for d in durations), 6)
                        if durations
                        else ""
                    )
    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("case", choices=["base"] + [f"E{i:02}" for i in range(1, 7)])
    parser.add_argument("--out", type=Path, default=Path(".measurements"))
    parser.add_argument("--sizes", nargs="+", choices=SIZES)
    parser.add_argument("--samples", type=int, default=6)
    args = parser.parse_args()
    args.out.mkdir(exist_ok=True, parents=True)
    sizes = args.sizes or (list(SIZES) if args.case in ("base", "E02", "E03") else ["M"])
    print(platform.system(), platform.release(), sys.version.split()[0], flush=True)
    with (args.out / (args.case + ".csv")).open("w", newline="", encoding="utf-8") as file:
        for i, size in enumerate(sizes):
            rows = measure(args.case, size, args.samples)
            if i == 0:
                writer = csv.DictWriter(file, fieldnames=rows[0].keys(), lineterminator="\n")
                writer.writeheader()
            writer.writerows(rows)
            file.flush()
            print(args.case, size, [round(r["ms"], 3) for r in rows[:3]], flush=True)
