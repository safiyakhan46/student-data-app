"""Generates a text report of student results for lecturers."""
from datetime import datetime

from calculations import get_result, student_average
from display import format_average
from summary import build_summary


def generate_report(students, path):
    """Write a dated results report to `path` and return the path."""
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
    top_name, top_average = summary["top_student"]
    lines += ["",
              f"Students: {summary['total']}   Passed: {summary['passed']}"
              f"   Failed: {summary['failed']}"
              f"   Incomplete: {summary['incomplete']}",
              f"Pass rate: {summary['pass_rate']}%"
              f"   Class average: {summary['class_average']}",
              f"Top student: {top_name} ({top_average})"]
    with open(path, "w") as report_file:
        report_file.write("\n".join(lines) + "\n")
    return path
