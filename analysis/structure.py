"""Count code structure and branch differences relative to baseline-v1."""

import ast
import csv
import tempfile
from pathlib import Path

from radon.complexity import cc_visit
from radon.raw import analyze

from .replay import CASES, git, unpack

DESIGNS = {"A": "monolithic.py", "B": "procedural", "C": "hidden"}


def write_csv(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as out:
        writer = csv.DictWriter(out, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def scan(root, design):
    target = root / "kwic" / DESIGNS[design]
    files = sorted(target.rglob("*.py")) if target.is_dir() else [target]
    funcs, api = {}, {}
    loc = classes = imports = 0
    cc = []
    for file in files:
        src = file.read_text(encoding="utf-8")
        loc += analyze(src).sloc
        tree = ast.parse(src)
        classes += sum(isinstance(n, ast.ClassDef) for n in tree.body)
        imports += sum(isinstance(n, ast.ImportFrom) and n.level > 0 for n in tree.body)
        cc.extend(block.complexity for block in cc_visit(src) if hasattr(block, "is_method"))
        for n in ast.walk(tree):
            if isinstance(n, ast.FunctionDef):
                funcs[(file.name, n.name)] = ast.dump(n)
        for obj in tree.body:
            members = obj.body if isinstance(obj, ast.ClassDef) else [obj]
            for member in members:
                if isinstance(member, ast.FunctionDef) and not member.name.startswith("_"):
                    api[(file.name, member.name)] = ast.dump(member.args)
    metrics = {
        "sloc": loc,
        "classes": classes,
        "functions": len(funcs),
        "signatures": len(api),
        "relative_imports": imports,
        "max_cc": max(cc),
    }
    return metrics, funcs, api


def delta(a, b):
    return sum(a.get(key) != b.get(key) for key in a.keys() | b.keys())


def diff(ref, path):
    lines = git("diff", "--numstat", CASES["base"], ref, "--", path).decode().splitlines()
    fields = [line.split("\t") for line in lines]
    return len(lines), sum(int(f[0]) for f in fields), sum(int(f[1]) for f in fields)


def collect(out):
    structure, changes = [], []
    baseline = {}
    for case, ref in CASES.items():
        with tempfile.TemporaryDirectory() as folder:
            unpack(case, folder)
            tests, added, deleted = diff(ref, "tests")
            for design, path in DESIGNS.items():
                values, funcs, api = scan(Path(folder), design)
                structure.append({"case": case, "design": design, **values})
                if case == "base":
                    baseline[design] = (funcs, api)
                    continue
                files, plus, minus = diff(ref, "kwic/" + path)
                changes.append(
                    {
                        "case": case,
                        "design": design,
                        "files": files,
                        "added": plus,
                        "deleted": minus,
                        "changed_defs": delta(baseline[design][0], funcs),
                        "changed_signatures": delta(baseline[design][1], api),
                        "shared_test_files": tests,
                        "test_added": added,
                        "test_deleted": deleted,
                    }
                )
    write_csv(out / "structure.csv", structure)
    write_csv(out / "changes.csv", changes)


if __name__ == "__main__":
    collect(Path("results/processed"))
