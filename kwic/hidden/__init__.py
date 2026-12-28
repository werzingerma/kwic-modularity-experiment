from .input import read_lines
from .ordering import alphabetize
from .output import format_output
from .shifts import CircularShifter
from .storage import LineStorage


def kwic(text: str, *, ignore_case=False) -> str:
    storage = LineStorage(read_lines(text))
    shifts = CircularShifter(storage)
    ordered = alphabetize(shifts, ignore_case)
    return format_output(shifts, ordered)
