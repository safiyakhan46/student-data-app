"""Average mark and pass/fail rules for the Student Management System."""

PASS_MARK = 40
INCOMPLETE = "Incomplete"


def calculate_average(marks):
    """Return the mean of a list of marks, rounded to 2 decimal places.

    Args:
        marks (list[int]): The marks to average.

    Returns:
        float: The average mark.

    Raises:
        ValueError: If the list is empty or contains a non-numeric value
            (instead of crashing with ZeroDivisionError or TypeError).
    """
    if not marks:
        raise ValueError("Cannot calculate an average of no marks")
    try:
        return round(sum(marks) / len(marks), 2)
    except TypeError as error:
        raise ValueError(f"All marks must be numbers, got {marks}") from error


def student_average(student):
    """Return the average of the marks a student has so far.

    Args:
        student (dict): A student record with a ``marks`` dictionary.

    Returns:
        float or None: The average, or None if no subject is graded yet.
    """
    graded = [mark for mark in student["marks"].values() if mark is not None]
    return calculate_average(graded) if graded else None


def get_result(average):
    """Turn an average into a result.

    Args:
        average (float or None): The student's average mark.

    Returns:
        str: ``Pass`` (average of PASS_MARK or more), ``Fail``, or
        ``Incomplete`` when there are no marks yet.
    """
    if average is None:
        return INCOMPLETE
    return "Pass" if average >= PASS_MARK else "Fail"
