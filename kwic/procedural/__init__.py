from .input import read_lines
from .ordering import alphabetize
from .output import format_output
from .shifts import offsets


def kwic(text: str) -> str:
    lines = read_lines(text)
    shifts = offsets(lines)
    ordered = alphabetize(lines, shifts)
    return format_output(lines, shifts, ordered)
