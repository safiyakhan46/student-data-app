"""Class-level summary of student performance."""
from calculations import get_result, student_average
from display import format_average, format_named


def build_summary(students):
    """Return class statistics. Students with no marks are 'incomplete'
    and are left out of the pass rate and averages so they don't skew them.
    """
    averages = {}
    for student in students:
        average = student_average(student)
        if average is not None:
            averages[student["name"]] = average
    passed = sum(1 for avg in averages.values() if get_result(avg) == "Pass")
    graded = len(averages)
    top = max(averages, key=averages.get) if averages else None
    lowest = min(averages, key=averages.get) if averages else None
    return {
        "total": len(students),
        "graded": graded,
        "incomplete": len(students) - graded,
        "passed": passed,
        "failed": graded - passed,
        "pass_rate": round(passed / graded * 100, 1) if graded else 0.0,
        "class_average": (round(sum(averages.values()) / graded, 2)
                          if graded else None),
        "top_student": (top, averages.get(top)),
        "lowest_student": (lowest, averages.get(lowest)),
    }


def display_summary(summary):
    """Print the class summary."""
    print("\n===== Class Summary =====")
    print(f"Total students : {summary['total']}")
    print(f"Incomplete     : {summary['incomplete']} (no marks yet)")
    print(f"Passed         : {summary['passed']}")
    print(f"Failed         : {summary['failed']}")
    print(f"Pass rate      : {summary['pass_rate']}% of graded students")
    print(f"Class average  : {format_average(summary['class_average'])}")
    print(f"Top student    : {format_named(summary['top_student'])}")
    print(f"Lowest student : {format_named(summary['lowest_student'])}")
