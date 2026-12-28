def format_output(shifts, ordered):
    return "\n".join(shifts.get(i) for i in ordered)
