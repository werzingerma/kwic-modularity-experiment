from .input import read_lines
from .ordering import alphabetize
from .output import format_output
from .shifts import CircularShifter
from .storage import LineStorage


def kwic(text: str, *, source_format="text") -> str:
    storage = LineStorage(read_lines(text, source_format))
    shifts = CircularShifter(storage)
    ordered = alphabetize(shifts)
    return format_output(shifts, ordered)
