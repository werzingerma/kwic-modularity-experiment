def kwic(text: str, *, stop_words=frozenset()) -> str:
    lines = [line.split() for line in text.splitlines()]
    shifts = [(row, start) for row, words in enumerate(lines) for start in range(len(words))]

    def render(pair):
        row, start = pair
        words = lines[row]
        return " ".join(words[start:] + words[:start])

    ordered = sorted((p for p in shifts if lines[p[0]][p[1]] not in stop_words), key=render)
    return "\n".join(render(pair) for pair in ordered)
