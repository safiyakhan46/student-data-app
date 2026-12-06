"""Generates a text report of student results that lecturers can save or print."""
from datetime import datetime

from calculations import calculate_average, get_result
from summary import build_summary


def generate_report(students, path):
    summary = build_summary(students)
    lines = ["STUDENT RESULTS REPORT",
             f"Generated: {datetime.now():%d %B %Y %H:%M}", "",
             f"{'ID':<6}{'Name':<18}{'Course':<14}{'Average':>8}  Result",
             "-" * 56]
    for s in students:
        avg = calculate_average(list(s["marks"].values()))
        lines.append(f"{s['student_id']:<6}{s['name']:<18}{s['course']:<14}{avg:>8.2f}  {get_result(avg)}")
    lines += ["", f"Students: {summary['total']}   Passed: {summary['passed']}   "
              f"Failed: {summary['failed']}   Pass rate: {summary['pass_rate']}%",
              f"Class average: {summary['class_average']}",
              f"Top student: {summary['top_student'][0]} ({summary['top_student'][1]})"]
    with open(path, "w") as f:
        f.write("\n".join(lines) + "\n")
    return path
