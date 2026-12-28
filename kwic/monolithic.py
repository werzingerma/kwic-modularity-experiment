def kwic(text: str) -> str:
    lines = [line.split() for line in text.splitlines()]
    shifts = [(row, start) for row, words in enumerate(lines) for start in range(len(words))]

    def render(pair):
        row, start = pair
        words = lines[row]
        return " ".join(words[start:] + words[:start])

    ordered = sorted(shifts, key=render)
    return "\n".join(render(pair) for pair in ordered)
