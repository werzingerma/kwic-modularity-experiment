import argparse
import sys
from pathlib import Path

from . import designs

parser = argparse.ArgumentParser(description="Build a KWIC index")
parser.add_argument("design", choices=designs)
parser.add_argument("input", type=Path)
args = parser.parse_args()
text = args.input.read_text(encoding="utf-8")
sys.stdout.buffer.write(designs[args.design](text).encode("utf-8"))
