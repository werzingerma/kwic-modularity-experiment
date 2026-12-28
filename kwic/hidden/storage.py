class LineStorage:
    def __init__(self, lines):
        self._rows = [line.split() for line in lines]

    def count(self):
        return len(self._rows)

    def words(self, row):
        return self._rows[row]
