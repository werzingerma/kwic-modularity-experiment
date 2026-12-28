from .shifts import rotate


def alphabetize(lines, shifts):
    return sorted(shifts, key=lambda pair: rotate(lines[pair[0]], pair[1]))
