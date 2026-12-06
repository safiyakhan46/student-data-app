"""Functions that print student information to the console."""
from calculations import calculate_average, get_result


def display_students(students):
    print(f"{'ID':<6}{'Name':<18}{'Course':<14}{'Average':>8}  Result")
    print("-" * 56)
    for s in students:
        avg = calculate_average(list(s["marks"].values()))
        print(f"{s['student_id']:<6}{s['name']:<18}{s['course']:<14}{avg:>8.2f}  {get_result(avg)}")


def display_student(s):
    print(f"\nStudent: {s['name']} ({s['student_id']}) - {s['course']}")
    for subject, mark in s["marks"].items():
        print(f"  {subject.title():<12}{mark:>4}")
    avg = calculate_average(list(s["marks"].values()))
    print(f"  {'Average':<12}{avg:>7.2f}  ->  {get_result(avg)}")


def find_student(students, student_id):
    for s in students:
        if s["student_id"] == student_id.upper():
            return s
    return None
