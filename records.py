"""Create, update and save student records (profiles and grades)."""
import csv

from data_loader import MAX_MARK, MIN_MARK, SUBJECTS


def add_student(students, student_id, name, course):
    """Add a new student with no marks yet. Rejects duplicate IDs."""
    student_id = student_id.strip().upper()
    name, course = name.strip(), course.strip()
    if not student_id or not name or not course:
        raise ValueError("Student ID, name and course are required")
    if any(s["student_id"] == student_id for s in students):
        raise ValueError(f"Student {student_id} already exists")
    student = {"student_id": student_id, "name": name, "course": course,
               "marks": {subject: None for subject in SUBJECTS}}
    students.append(student)
    return student


def update_profile(student, name=None, course=None):
    """Change a student's name and/or course; blank values are ignored."""
    if name and name.strip():
        student["name"] = name.strip()
    if course and course.strip():
        student["course"] = course.strip()


def record_grade(student, subject, mark):
    """Record a mark (0-100) for one of the four subjects."""
    subject = subject.strip().lower()
    if subject not in SUBJECTS:
        raise ValueError(f"Unknown subject '{subject}'. "
                         f"Choose from {', '.join(SUBJECTS)}")
    if isinstance(mark, bool) or not isinstance(mark, int):
        raise ValueError("Mark must be a whole number")
    if not MIN_MARK <= mark <= MAX_MARK:
        raise ValueError(f"Mark must be between {MIN_MARK} and {MAX_MARK}")
    student["marks"][subject] = mark


def save_students(students, path):
    """Write all students back to the CSV file (blank = not graded)."""
    fields = ["student_id", "name", "course"] + SUBJECTS
    with open(path, "w", newline="") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=fields,
                                lineterminator="\n")
        writer.writeheader()
        for student in students:
            marks = {subject: ("" if mark is None else mark)
                     for subject, mark in student["marks"].items()}
            writer.writerow({"student_id": student["student_id"],
                             "name": student["name"],
                             "course": student["course"], **marks})
