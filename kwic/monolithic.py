def kwic(text: str, *, ignore_case=False) -> str:
    lines = [line.split() for line in text.splitlines()]
    shifts = [(row, start) for row, words in enumerate(lines) for start in range(len(words))]

    def render(pair):
        row, start = pair
        words = lines[row]
        return " ".join(words[start:] + words[:start])

    ordered = sorted(
        shifts, key=(lambda pair: render(pair).casefold()) if ignore_case else render
    )
    return "\n".join(render(pair) for pair in ordered)
