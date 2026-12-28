from bisect import bisect_right
from itertools import accumulate


class CircularShifter:
    """Expose rotation text through dense positions 0 <= i < count()."""

    def __init__(self, storage):
        self._storage = storage
        lengths = (len(storage.words(row)) for row in range(storage.count()))
        self._offsets = list(accumulate(lengths, initial=0))

    def count(self):
        return self._offsets[-1]

    def get(self, i):
        row = bisect_right(self._offsets, i) - 1
        start = i - self._offsets[row]
        words = self._storage.words(row)
        return " ".join(words[start:] + words[:start])
