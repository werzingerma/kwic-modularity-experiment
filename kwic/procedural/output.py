from .shifts import rotate


def format_output(lines, ordered):
    return "\n".join(rotate(lines[row], start) for row, start in ordered)
