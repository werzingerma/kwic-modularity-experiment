from .input import read_lines
from .ordering import alphabetize
from .output import format_output
from .shifts import make_pairs


def kwic(text: str, *, stop_words=frozenset()) -> str:
    lines = read_lines(text)
    shifts = make_pairs(lines)
    selected = [p for p in shifts if lines[p[0]][p[1]] not in stop_words]
    ordered = alphabetize(lines, selected)
    return format_output(lines, ordered)
