class CircularShifter:
    """Expose rotation text through dense positions 0 <= i < count()."""

    def __init__(self, storage):
        self._storage = storage
        self._pairs = [
            (row, start)
            for row in range(storage.count())
            for start in range(len(storage.words(row)))
        ]

    def count(self):
        return len(self._pairs)

    def get(self, i):
        row, start = self._pairs[i]
        words = self._storage.words(row)
        return " ".join(words[start:] + words[:start])
