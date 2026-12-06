"""Automated unit tests for the Student Management System (LO5).

Each group covers a normal case, a boundary case and an invalid-input case.
Run with:  pytest -v
"""
from pathlib import Path

import pytest

from auth import create_user, verify_login
from calculations import PASS_MARK, calculate_average, get_result
from data_loader import load_students
from records import add_student, record_grade
from summary import build_summary

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "students.csv"
HEADER = "student_id,name,course,programming,databases,networking,maths\n"


@pytest.fixture
def students():
    return load_students(DATA_FILE)


# ---------- calculate_average ----------
def test_average_normal_case():
    assert calculate_average([88, 91, 76, 94]) == 87.25


def test_average_boundary_all_zero_and_all_hundred():
    assert calculate_average([0, 0, 0, 0]) == 0
    assert calculate_average([100, 100, 100, 100]) == 100


def test_average_invalid_empty_list_raises_value_error():
    with pytest.raises(ValueError):
        calculate_average([])


def test_average_invalid_text_mark_raises_value_error():
    with pytest.raises(ValueError):
        calculate_average(["abc", 50])


# ---------- get_result (pass mark 40) ----------
def test_result_normal_pass_and_fail():
    assert get_result(68.75) == "Pass"
    assert get_result(31.25) == "Fail"


def test_result_boundary_exactly_pass_mark_passes():
    assert get_result(PASS_MARK) == "Pass"
    assert get_result(39.99) == "Fail"


# ---------- load_students ----------
def test_load_normal_file(students):
    assert len(students) == 12
    assert students[2]["name"] == "Layla Mansour"


def test_load_invalid_row_is_skipped_not_crashing(tmp_path):
    bad = tmp_path / "bad.csv"
    bad.write_text(HEADER + "S001,Good Row,Computing,50,60,70,80\n"
                            "S002,Bad Row,Computing,abc,60,70,80\n")
    loaded = load_students(bad)
    assert [s["student_id"] for s in loaded] == ["S001"]


def test_load_missing_file_raises_clear_error(tmp_path):
    with pytest.raises(FileNotFoundError, match="not found"):
        load_students(tmp_path / "missing.csv")


# ---------- record_grade ----------
def test_record_grade_normal(students):
    record_grade(students[0], "maths", 75)
    assert students[0]["marks"]["maths"] == 75


def test_record_grade_boundaries_0_and_100_accepted(students):
    record_grade(students[0], "maths", 0)
    record_grade(students[0], "maths", 100)
    assert students[0]["marks"]["maths"] == 100


@pytest.mark.parametrize("mark", [-1, 101])
def test_record_grade_invalid_mark_rejected(students, mark):
    with pytest.raises(ValueError):
        record_grade(students[0], "maths", mark)


def test_record_grade_invalid_subject_rejected(students):
    with pytest.raises(ValueError):
        record_grade(students[0], "history", 50)


# ---------- add_student / summary ----------
def test_new_student_without_marks_is_not_counted_as_fail(students):
    before = build_summary(students)
    add_student(students, "S013", "Rania Odeh", "Computing")
    after = build_summary(students)
    assert after["failed"] == before["failed"]


def test_add_duplicate_student_rejected(students):
    with pytest.raises(ValueError):
        add_student(students, "s001", "Copy", "Computing")


# ---------- authentication ----------
def test_login_correct_and_wrong_password():
    users = {}
    create_user(users, "tester", "Secret@1", "lecturer")
    assert verify_login(users, "tester", "Secret@1")["role"] == "lecturer"
    assert verify_login(users, "tester", "wrong") is None
    assert verify_login(users, "nobody", "Secret@1") is None


def test_password_is_not_stored_in_plain_text():
    users = {}
    create_user(users, "tester", "Secret@1", "student", "S001")
    assert "Secret@1" not in users["tester"].values()
