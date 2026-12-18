"""Tests for console display, the class summary and the text report."""
import pytest

from data_loader import load_students
from display import (display_student, display_students, find_student,
                     format_average, format_named)
from reports import generate_report
from summary import build_summary


@pytest.fixture
def students(data_file):
    return load_students(data_file)


def test_format_helpers():
    assert format_average(87.256) == "87.26"
    assert format_average(None) == "-"
    assert format_named(("Layla", 87.25)) == "Layla (87.25)"
    assert format_named((None, None)) == "-"


def test_display_students_table(students, capsys):
    display_students(students)
    lines = capsys.readouterr().out.splitlines()
    assert len(lines) == 2 + len(students)          # header + rule + rows
    assert "S011  Fatima Zahra" in lines[-2]


def test_display_student_with_missing_mark(students, capsys):
    student = students[0]
    student["marks"]["maths"] = None
    display_student(student)
    output = capsys.readouterr().out
    assert "Maths          -" in output
    assert "Pass" in output


def test_find_student_is_case_insensitive(students):
    assert find_student(students, " s005 ")["name"] == "Mariam Saleh"
    assert find_student(students, "S999") is None


def test_summary_statistics(students):
    summary = build_summary(students)
    assert (summary["total"], summary["passed"], summary["failed"]) == \
        (12, 9, 3)
    assert summary["top_student"] == ("Fatima Zahra", 89.5)
    assert summary["lowest_student"] == ("Zayd Farouk", 31.25)


def test_report_contents(students, tmp_path):
    path = generate_report(students, tmp_path / "report.txt")
    text = path.read_text()
    assert text.startswith("STUDENT RESULTS REPORT")
    assert "Pass rate: 75.0%" in text
    assert "Top student: Fatima Zahra (89.5)" in text
