from bisect import bisect_right
from itertools import accumulate


def kwic(text: str) -> str:
    lines = [line.split() for line in text.splitlines()]
    shifts = list(accumulate(map(len, lines), initial=0))

    def render(i):
        row = bisect_right(shifts, i) - 1
        start = i - shifts[row]
        words = lines[row]
        return " ".join(words[start:] + words[:start])

    ordered = sorted(range(shifts[-1]), key=render)
    return "\n".join(render(i) for i in ordered)
