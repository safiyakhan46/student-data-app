"""Functions that print student information to the console."""
from calculations import get_result, student_average


def format_average(average):
    """Format an average for display.

    Args:
        average (float or None): The value to show.

    Returns:
        str: The average to 2 decimal places, or ``-`` when it is None.
    """
    return f"{average:.2f}" if average is not None else "-"


def format_named(pair):
    """Format a (name, average) pair such as the top student.

    Args:
        pair (tuple): The student's name and average; both may be None.

    Returns:
        str: ``Name (average)``, or ``-`` when there is no such student.
    """
    name, average = pair
    return f"{name} ({average})" if name is not None else "-"


def display_students(students):
    """Print a table of every student with their average and result.

    Args:
        students (list[dict]): The student records to show.
    """
    print(f"{'ID':<6}{'Name':<18}{'Course':<14}{'Average':>8}  Result")
    print("-" * 58)
    for student in students:
        average = student_average(student)
        print(f"{student['student_id']:<6}{student['name']:<18}"
              f"{student['course']:<14}{format_average(average):>8}  "
              f"{get_result(average)}")


def display_student(student):
    """Print one student's marks, average and result.

    Args:
        student (dict): The student record to show.
    """
    print(f"\nStudent: {student['name']} ({student['student_id']})"
          f" - {student['course']}")
    for subject, mark in student["marks"].items():
        shown = mark if mark is not None else "-"
        print(f"  {subject.title():<12}{shown:>4}")
    average = student_average(student)
    print(f"  {'Average':<12}{format_average(average):>7}  ->  "
          f"{get_result(average)}")


def find_student(students, student_id):
    """Look up a student by ID (case and spaces are ignored).

    Args:
        students (list[dict]): The student records to search.
        student_id (str): The ID typed by the user, e.g. ``s003``.

    Returns:
        dict or None: The matching record, or None if there is none.
    """
    student_id = student_id.strip().upper()
    for student in students:
        if student["student_id"] == student_id:
            return student
    return None
