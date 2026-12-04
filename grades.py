def average(grades):
    """Return the arithmetic mean of a list of numbers."""
    if not grades:
        return 0
    return sum(grades) / len(grades)