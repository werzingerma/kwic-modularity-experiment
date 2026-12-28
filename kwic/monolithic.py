def kwic(text: str) -> str:
    lines = [line.split() for line in text.splitlines()]
    shifts = [
        " ".join(words[start:] + words[:start])
        for words in lines
        for start in range(len(words))
    ]
    ordered = sorted(shifts)
    return "\n".join(ordered)
