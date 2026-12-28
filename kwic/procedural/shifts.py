from bisect import bisect_right
from itertools import accumulate


def offsets(lines):
    return list(accumulate(map(len, lines), initial=0))


def rotate(lines, offsets, i):
    row = bisect_right(offsets, i) - 1
    start = i - offsets[row]
    words = lines[row]
    return " ".join(words[start:] + words[:start])
