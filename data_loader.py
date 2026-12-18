"""Loads student records from a CSV file, skipping invalid rows safely."""
import csv
from pathlib import Path

SUBJECTS = ["programming", "databases", "networking", "maths"]
MIN_MARK, MAX_MARK = 0, 100


def parse_mark(value):
    """Convert one CSV cell into a mark.

    Args:
        value (str): The cell text; blank means "not graded yet".

    Returns:
        int or None: The mark, or None for a blank cell.

    Raises:
        ValueError: If the text is not a whole number or is outside 0-100.
    """
    value = (value or "").strip()
    if value == "":
        return None
    mark = int(value)  # raises ValueError for text such as 'abc'
    if not MIN_MARK <= mark <= MAX_MARK:
        raise ValueError(f"mark {mark} is outside {MIN_MARK}-{MAX_MARK}")
    return mark


def load_students(path):
    """Read students from a CSV file.

    Rows with an invalid mark are skipped with a warning naming the line,
    instead of stopping the program.

    Args:
        path (str or Path): The students CSV file.

    Returns:
        list[dict]: One record per valid row, with ``student_id``,
        ``name``, ``course`` and a ``marks`` dictionary.

    Raises:
        FileNotFoundError: If the file does not exist.
    """
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"Data file not found: {path}")
    students = []
    with path.open(newline="") as csv_file:
        for line_no, row in enumerate(csv.DictReader(csv_file), start=2):
            try:
                marks = {subject: parse_mark(row[subject])
                         for subject in SUBJECTS}
            except (ValueError, KeyError) as error:
                print(f"Warning: skipped line {line_no} "
                      f"({row.get('student_id', '?')}): {error}")
                continue
            students.append({"student_id": row["student_id"],
                             "name": row["name"],
                             "course": row["course"],
                             "marks": marks})
    return students
