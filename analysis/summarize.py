"""Validate raw trials and produce the data tables used in the report."""

import argparse
import csv
from collections import defaultdict
from pathlib import Path
from statistics import median, quantiles

from .replay import CASES
from .structure import write_csv


def summarize(raw):
    groups = defaultdict(list)
    hashes = {}
    for case in CASES:
        with (raw / (case + ".csv")).open(encoding="utf-8") as file:
            for row in csv.DictReader(file):
                assert row["case"] == case
                size = row["size"]
                key = (case if case not in {"E01", "E02", "E03"} else "base", size)
                assert hashes.setdefault(key, row["sha256"]) == row["sha256"], key
                groups[case, size, row["design"]].append(row)
    result = []
    for (case, size, design), rows in groups.items():
        assert sorted(int(r["sample"]) for r in rows) == [1, 2, 3, 4, 5, 6]
        assert len({r["peak_bytes"] for r in rows}) == 1
        times = [float(r["ms"]) for r in rows]
        lo, mid, hi = quantiles(times, method="inclusive")
        row = rows[0]
        result.append(
            {
                "case": case,
                "size": size,
                "design": design,
                "median_ms": round(mid, 6),
                "q1_ms": round(lo, 6),
                "q3_ms": round(hi, 6),
                "lines_per_s": round(1000 * int(row["lines"]) / median(times)),
                "peak_mib": round(int(row["peak_bytes"]) / 2**20, 6),
                **{k: row[k] for k in ("input_ms", "shifts_ms", "sort_ms", "output_ms")},
            }
        )
    for case in CASES:
        for design in "ABC":
            assert (case, "M", design) in groups
            if case in {"base", "E02", "E03"}:
                for size in {k[1] for k in groups}:
                    assert (case, size, design) in groups
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--raw", type=Path, default=Path("results/raw"))
    parser.add_argument(
        "--output", type=Path, default=Path("results/processed/measurements.csv")
    )
    args = parser.parse_args()
    write_csv(args.output, summarize(args.raw))
