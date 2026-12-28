from .input import read_lines
from .shifts import make_pairs
from .ordering import alphabetize
from .output import format_output


def kwic(text: str) -> str:
    lines = read_lines(text)
    shifts = make_pairs(lines)
    ordered = alphabetize(lines, shifts)
    return format_output(lines, ordered)
