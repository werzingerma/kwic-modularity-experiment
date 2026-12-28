from .shifts import rotate


def alphabetize(lines, shifts, ignore_case):
    def key(pair):
        text = rotate(lines[pair[0]], pair[1])
        return text.casefold() if ignore_case else text

    return sorted(shifts, key=key)
