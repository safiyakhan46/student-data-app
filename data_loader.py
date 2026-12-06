"""Loads student records from a CSV file."""
import csv

SUBJECTS = ["programming", "databases", "networking", "maths"]


def load_students(path):
    students = []
    with open(path, newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            marks = [int(row[s]) for s in SUBJECTS]
            students.append({"student_id": row["student_id"], "name": row["name"],
                             "course": row["course"], "marks": dict(zip(SUBJECTS, marks))})
    return students
