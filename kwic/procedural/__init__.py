from .input import read_lines
from .ordering import alphabetize
from .output import format_output
from .shifts import make_pairs


def kwic(text: str, *, output_format="text") -> str:
    lines = read_lines(text)
    shifts = make_pairs(lines)
    ordered = alphabetize(lines, shifts)
    return format_output(lines, ordered, output_format)
