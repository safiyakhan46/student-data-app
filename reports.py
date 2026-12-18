"""Generates a text report of student results for lecturers."""
from datetime import datetime

from calculations import get_result, student_average
from display import format_average, format_named
from summary import build_summary


def generate_report(students, path):
    """Write a dated text report of every student's result.

    Args:
        students (list[dict]): The records to include.
        path (str or Path): Where to save the report.

    Returns:
        str or Path: The path the report was written to.
    """
    summary = build_summary(students)
    lines = ["STUDENT RESULTS REPORT",
             f"Generated: {datetime.now():%d %B %Y %H:%M}", "",
             f"{'ID':<6}{'Name':<18}{'Course':<14}{'Average':>8}  Result",
             "-" * 58]
    for student in students:
        average = student_average(student)
        lines.append(f"{student['student_id']:<6}{student['name']:<18}"
                     f"{student['course']:<14}"
                     f"{format_average(average):>8}  {get_result(average)}")
    lines += ["",
              f"Students: {summary['total']}   Passed: {summary['passed']}"
              f"   Failed: {summary['failed']}"
              f"   Incomplete: {summary['incomplete']}",
              f"Pass rate: {summary['pass_rate']}%"
              f"   Class average: {format_average(summary['class_average'])}",
              f"Top student: {format_named(summary['top_student'])}"]
    with open(path, "w") as report_file:
        report_file.write("\n".join(lines) + "\n")
    return path
