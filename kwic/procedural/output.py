from .shifts import rotate


def format_output(lines, shifts, ordered):
    return "\n".join(rotate(lines, shifts, i) for i in ordered)
