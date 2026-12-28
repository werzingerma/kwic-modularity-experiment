from .shifts import rotate


def alphabetize(lines, shifts):
    return sorted(range(shifts[-1]), key=lambda i: rotate(lines, shifts, i))
