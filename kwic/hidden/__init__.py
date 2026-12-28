from .input import read_lines
from .ordering import alphabetize
from .output import format_output
from .shifts import CircularShifter
from .storage import LineStorage


def kwic(text: str, *, stop_words=frozenset()) -> str:
    storage = LineStorage(read_lines(text))
    shifts = CircularShifter(storage)
    selected = (
        i for i in range(shifts.count()) if shifts.get(i).partition(" ")[0] not in stop_words
    )
    ordered = alphabetize(shifts, selected)
    return format_output(shifts, ordered)
