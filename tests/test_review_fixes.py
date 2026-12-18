"""Regression tests for the peer-review findings R1-R5 (PEER_REVIEW.md).

The R1-R5 tests failed on v3.0-quality (11 failures) and pass after the
fixes; the boundary and validation tests pass on both versions.
"""
import pytest

import main
import setup_users
from auth import load_users, verify_login
from data_loader import load_students
from records import add_student, record_grade, update_profile
from reports import generate_report
from summary import build_summary, display_summary


# R1 - friendly message when a mark is typed as text
def test_r1_text_mark_gives_friendly_message(data_file, type_in, capsys):
    students = load_students(data_file)
    type_in("2", "S004", "maths", "abc", "5")
    main.lecturer_menu(students, data_file)
    output = capsys.readouterr().out
    assert "Mark must be a whole number between 0 and 100" in output
    assert "invalid literal" not in output


# R2 - only whole-number marks are accepted
@pytest.mark.parametrize("mark", [True, 55.5, "60"])
def test_r2_non_integer_mark_rejected(data_file, mark):
    student = load_students(data_file)[0]
    with pytest.raises(ValueError, match="whole number"):
        record_grade(student, "maths", mark)


def test_r2_boundary_marks_still_accepted(data_file):
    student = load_students(data_file)[0]
    record_grade(student, "maths", 0)
    record_grade(student, "databases", 100)
    assert student["marks"]["maths"] == 0
    assert student["marks"]["databases"] == 100


# R3 - '-' instead of 'None' when nobody has marks yet
def test_r3_empty_class_shows_dash_not_none(tmp_path, capsys):
    students = []
    add_student(students, "S100", "New Student", "Computing")
    display_summary(build_summary(students))
    report = generate_report(students, tmp_path / "report.txt")
    text = capsys.readouterr().out + report.read_text()
    assert "None" not in text
    assert "Top student    : -" in text


# R4 - fields trimmed, course required
def test_r4_fields_are_trimmed():
    students = []
    student = add_student(students, " s200 ", "  Huda Saeed ", " Computing ")
    assert (student["student_id"], student["name"], student["course"]) == \
        ("S200", "Huda Saeed", "Computing")


@pytest.mark.parametrize("name, course", [("Huda", ""), ("   ", "Data")])
def test_r4_blank_name_or_course_rejected(name, course):
    with pytest.raises(ValueError, match="required"):
        add_student([], "S201", name, course)


def test_r4_update_profile_ignores_blank_values():
    student = {"name": "Old", "course": "Computing"}
    update_profile(student, "  ", " Data Science ")
    assert student == {"name": "Old", "course": "Data Science"}
    update_profile(student, " New Name ", "")
    assert student == {"name": "New Name", "course": "Data Science"}


# R5 - setup_users asks before overwriting
def test_r5_setup_creates_accounts(tmp_path, capsys):
    path = tmp_path / "users.csv"
    assert setup_users.main(path) is True
    users = load_users(path)
    assert set(users) == {"admin", "lecturer1", "s003"}
    assert verify_login(users, "admin", "Admin@2026")


def test_r5_setup_keeps_existing_file_when_user_says_no(users_file,
                                                        monkeypatch):
    before = users_file.read_text()
    monkeypatch.setattr("builtins.input", lambda prompt="": "n")
    assert setup_users.main(users_file) is False
    assert users_file.read_text() == before


# Validation branches not reached by the original 18 tests
def test_invalid_role_rejected():
    from auth import create_user
    with pytest.raises(ValueError, match="Role"):
        create_user({}, "guest", "pw", "visitor")


def test_csv_mark_above_100_is_skipped(tmp_path, capsys):
    path = tmp_path / "students.csv"
    path.write_text("student_id,name,course,programming,databases,"
                    "networking,maths\nS1,A,C,101,50,50,50\n")
    assert load_students(path) == []
    assert "outside 0-100" in capsys.readouterr().out
