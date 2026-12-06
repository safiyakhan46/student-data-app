"""Create, update and save student records (profile management and grade recording)."""
import csv

from data_loader import SUBJECTS


def add_student(students, student_id, name, course):
    student_id = student_id.upper()
    if any(s["student_id"] == student_id for s in students):
        raise ValueError(f"Student {student_id} already exists")
    student = {"student_id": student_id, "name": name, "course": course,
               "marks": {subject: 0 for subject in SUBJECTS}}
    students.append(student)
    return student


def update_profile(student, name=None, course=None):
    if name:
        student["name"] = name
    if course:
        student["course"] = course


def record_grade(student, subject, mark):
    subject = subject.lower()
    if subject not in SUBJECTS:
        raise ValueError(f"Unknown subject '{subject}'. Choose from {', '.join(SUBJECTS)}")
    if not 0 <= mark <= 100:
        raise ValueError("Mark must be between 0 and 100")
    student["marks"][subject] = mark


def save_students(students, path):
    fields = ["student_id", "name", "course"] + SUBJECTS
    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        for s in students:
            writer.writerow({"student_id": s["student_id"], "name": s["name"],
                             "course": s["course"], **s["marks"]})
