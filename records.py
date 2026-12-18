"""Create, update and save student records (profiles and grades)."""
import csv

from data_loader import MAX_MARK, MIN_MARK, SUBJECTS


def add_student(students, student_id, name, course):
    """Add a new student with no marks yet.

    Args:
        students (list[dict]): The student list to add to.
        student_id (str): The new ID; it is trimmed and upper-cased.
        name (str): The student's full name.
        course (str): The course name.

    Returns:
        dict: The new student record.

    Raises:
        ValueError: If a field is blank or the ID already exists.
    """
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
    """Change a student's name and/or course.

    Args:
        student (dict): The record to change.
        name (str, optional): New name; blank keeps the current one.
        course (str, optional): New course; blank keeps the current one.
    """
    if name and name.strip():
        student["name"] = name.strip()
    if course and course.strip():
        student["course"] = course.strip()


def record_grade(student, subject, mark):
    """Record a mark for one of the four subjects.

    Args:
        student (dict): The record to update.
        subject (str): ``programming``, ``databases``, ``networking`` or
            ``maths`` (case and spaces are ignored).
        mark (int): A whole number from 0 to 100.

    Raises:
        ValueError: If the subject is unknown, the mark is not a whole
            number, or it is outside 0-100.
    """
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
    """Write all students back to the CSV file.

    Args:
        students (list[dict]): The records to save; a mark of None is
            written as a blank cell.
        path (str or Path): The file to write.
    """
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
