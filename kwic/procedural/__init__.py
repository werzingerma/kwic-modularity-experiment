from .input import read_lines
from .ordering import alphabetize
from .output import format_output
from .shifts import make_shifts


def kwic(text: str) -> str:
    lines = read_lines(text)
    shifts = make_shifts(lines)
    ordered = alphabetize(shifts)
    return format_output(ordered)
