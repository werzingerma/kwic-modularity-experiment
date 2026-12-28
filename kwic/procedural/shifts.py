def make_shifts(lines):
    return [" ".join(words[i:] + words[:i]) for words in lines for i in range(len(words))]
