"""Class-level summary of student performance."""
from calculations import calculate_average, get_result


def build_summary(students):
    averages = {s["name"]: calculate_average(list(s["marks"].values())) for s in students}
    passed = [n for n, a in averages.items() if get_result(a) == "Pass"]
    top = max(averages, key=averages.get)
    low = min(averages, key=averages.get)
    return {"total": len(students), "passed": len(passed), "failed": len(students) - len(passed),
            "pass_rate": round(len(passed) / len(students) * 100, 1),
            "class_average": round(sum(averages.values()) / len(averages), 2),
            "top_student": (top, averages[top]), "lowest_student": (low, averages[low])}


def display_summary(summary):
    print("\n===== Class Summary =====")
    print(f"Total students : {summary['total']}")
    print(f"Passed         : {summary['passed']}")
    print(f"Failed         : {summary['failed']}")
    print(f"Pass rate      : {summary['pass_rate']}%")
    print(f"Class average  : {summary['class_average']}")
    print(f"Top student    : {summary['top_student'][0]} ({summary['top_student'][1]})")
    print(f"Lowest student : {summary['lowest_student'][0]} ({summary['lowest_student'][1]})")
