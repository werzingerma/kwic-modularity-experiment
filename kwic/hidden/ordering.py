def alphabetize(shifts, ignore_case):
    return sorted(
        range(shifts.count()),
        key=(lambda i: shifts.get(i).casefold()) if ignore_case else shifts.get,
    )
