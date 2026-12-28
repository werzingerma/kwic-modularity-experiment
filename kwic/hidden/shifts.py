class CircularShifter:
    """Expose rotation text through dense positions 0 <= i < count()."""

    def __init__(self, storage):
        self._texts = []
        for row in range(storage.count()):
            words = storage.words(row)
            for start in range(len(words)):
                self._texts.append(" ".join(words[start:] + words[:start]))

    def count(self):
        return len(self._texts)

    def get(self, i):
        return self._texts[i]
