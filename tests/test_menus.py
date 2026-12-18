"""Tests for the console menus in main.py, using scripted keyboard input."""
import main
from data_loader import load_students


# ---------- login ----------
def test_login_normal_correct_password(users_file, type_in):
    type_in("lecturer1", "Teach@2026")
    assert main.login(users_file)["role"] == "lecturer"


def test_login_boundary_succeeds_on_last_attempt(users_file, type_in):
    type_in("admin", "x", "admin", "y", "admin", "Admin@2026")
    assert main.login(users_file)["username"] == "admin"


def test_login_invalid_three_failures_locks_out(users_file, type_in,
                                                capsys):
    type_in("admin", "a", "admin", "b", "admin", "c")
    assert main.login(users_file) is None
    output = capsys.readouterr().out
    assert "(1 attempt left)" in output
    assert "Access denied" in output


def test_login_missing_users_file(tmp_path, capsys):
    assert main.login(tmp_path / "none.csv") is None
    assert "setup_users.py" in capsys.readouterr().out


# ---------- admin menu ----------
def test_admin_adds_student_and_saves(data_file, type_in):
    students = load_students(data_file)
    type_in("2", "S013", "Huda Saeed", "Computing", "4")
    main.admin_menu(students, data_file)
    assert load_students(data_file)[-1]["name"] == "Huda Saeed"


def test_admin_duplicate_id_shows_error(data_file, type_in, capsys):
    students = load_students(data_file)
    type_in("2", "S001", "Copy", "Computing", "4")
    main.admin_menu(students, data_file)
    assert "already exists" in capsys.readouterr().out


def test_admin_edits_profile_and_lists(data_file, type_in, capsys):
    students = load_students(data_file)
    type_in("3", "s002", "", "Data Science", "1", "3", "S999", "4")
    main.admin_menu(students, data_file)
    assert load_students(data_file)[1]["course"] == "Data Science"
    output = capsys.readouterr().out
    assert "Profile updated." in output
    assert "Student not found." in output


# ---------- lecturer menu ----------
def test_lecturer_records_grade(data_file, type_in):
    students = load_students(data_file)
    type_in("2", "S004", "maths", "55", "5")
    main.lecturer_menu(students, data_file)
    assert load_students(data_file)[3]["marks"]["maths"] == 55


def test_lecturer_out_of_range_mark_and_unknown_student(
        data_file, type_in, capsys):
    students = load_students(data_file)
    type_in("2", "S004", "maths", "101", "2", "S999", "5")
    main.lecturer_menu(students, data_file)
    output = capsys.readouterr().out
    assert "Mark must be between 0 and 100" in output
    assert "Student not found." in output


def test_lecturer_views_summary_and_report(data_file, tmp_path, type_in,
                                           capsys):
    students = load_students(data_file)
    report = tmp_path / "report.txt"
    type_in("1", "3", "4", "5")
    main.lecturer_menu(students, data_file, report)
    output = capsys.readouterr().out
    assert "Class Summary" in output and "Fatima Zahra" in output
    assert "Pass rate: 75.0%" in report.read_text()


# ---------- student menu ----------
def test_student_sees_only_own_results(data_file, type_in, capsys):
    students = load_students(data_file)
    type_in("1", "2")
    main.student_menu(students, {"student_id": "S003"})
    output = capsys.readouterr().out
    assert "Layla Mansour" in output
    assert "Aisha Rahman" not in output


def test_student_without_record(data_file, capsys):
    main.student_menu(load_students(data_file), {"student_id": "S404"})
    assert "could not be found" in capsys.readouterr().out


# ---------- whole program ----------
def test_main_runs_each_role_end_to_end(data_file, users_file, type_in,
                                        capsys):
    for answers in (("admin", "Admin@2026", "4"),
                    ("lecturer1", "Teach@2026", "5"),
                    ("s003", "Student@2026", "2")):
        type_in(*answers)
        main.main(data_file, users_file)
    assert capsys.readouterr().out.count("Logged out.") == 3


def test_main_failed_login_does_not_open_a_menu(data_file, users_file,
                                                type_in, capsys):
    type_in("admin", "x", "admin", "y", "admin", "z")
    main.main(data_file, users_file)
    assert "Logged out." not in capsys.readouterr().out


def test_main_missing_data_file(tmp_path, capsys):
    main.main(tmp_path / "missing.csv")
    assert "Check the data folder" in capsys.readouterr().out
