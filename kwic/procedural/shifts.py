def make_pairs(lines):
    return [(row, start) for row, words in enumerate(lines) for start in range(len(words))]


def rotate(words, start):
    return " ".join(words[start:] + words[:start])
