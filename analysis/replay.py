"""Run independent snapshots without switching branches or changing your checkout."""

import argparse
import io
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

CASES = {
    "base": "baseline-v1",
    "E01": "955aa2f",
    "E02": "96d3557",
    "E03": "b374130",
    "E04": "0ffbf78",
    "E05": "bf6ed68",
    "E06": "7adb9a4",
}


def git(*args):
    return subprocess.check_output(["git", *args])


def unpack(case, folder):
    rev = CASES[case]
    archive = git(
        "archive", "--format=zip", rev, "kwic", "benchmarks", "tests", "pyproject.toml"
    )
    with zipfile.ZipFile(io.BytesIO(archive)) as files:
        files.extractall(folder)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cases", nargs="+", choices=CASES, default=list(CASES))
    parser.add_argument("--quick", action="store_true", help="Measure only the M workload")
    parser.add_argument("--test-only", action="store_true")
    parser.add_argument("--out", type=Path, default=Path(".measurements"))
    args = parser.parse_args()
    for case in args.cases:
        with tempfile.TemporaryDirectory() as folder:
            unpack(case, folder)
            subprocess.run([sys.executable, "-m", "pytest", "-q"], cwd=folder, check=True)
            if args.test_only:
                continue
            command = [
                sys.executable,
                "-m",
                "benchmarks.run",
                case,
                "--out",
                str(args.out.resolve()),
            ]
            if args.quick:
                command.extend(["--sizes", "M"])
            subprocess.run(command, cwd=folder, check=True)
