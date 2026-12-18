# Technical Guide – Student Management System

For developers who maintain or extend the system. For day-to-day use, see the [User Guide](USER_GUIDE.md).

## 1. Overview

A console application in standard-library Python (3.10+). It stores data in two CSV files and has no third-party runtime dependencies. `pytest`, `pytest-cov` and `flake8` are used only for development.

## 2. Architecture

The code is split into three layers, so the business rules can be tested without a keyboard or screen:

```
Presentation   main.py (login, role menus)     display.py (console output)
                         │
Business       calculations.py   summary.py   records.py   reports.py   auth.py
                         │
Data           data_loader.py (read + validate CSV)   records.save_students / auth.save_users (write)
                         │
Files          data/students.csv      data/users.csv      results_report.txt
```

| Module | Responsibility | Key functions |
|--------|----------------|---------------|
| `main.py` | Program entry point, login with a 3-attempt lockout, one menu per role | `main`, `login`, `admin_menu`, `lecturer_menu`, `student_menu` |
| `display.py` | Formatting and printing; no business rules | `display_students`, `display_student`, `find_student`, `format_average`, `format_named` |
| `calculations.py` | Average and Pass / Fail / Incomplete rules (`PASS_MARK = 40`) | `calculate_average`, `student_average`, `get_result` |
| `summary.py` | Class statistics | `build_summary`, `display_summary` |
| `records.py` | Add and edit students, record grades, save the CSV | `add_student`, `update_profile`, `record_grade`, `save_students` |
| `reports.py` | Dated text report | `generate_report` |
| `auth.py` | Accounts, PBKDF2 hashing and login check | `create_user`, `verify_login`, `load_users`, `save_users` |
| `data_loader.py` | Reading and validating `students.csv` | `load_students`, `parse_mark` |
| `setup_users.py` | Creates the demo accounts (asks before overwriting) | `main`, `build_demo_users` |

Every function has a Google-style docstring describing its arguments, return value and exceptions; run `python -c "import records; help(records)"` to read them.

## 3. Data files

**`data/students.csv`**: one row per student. A blank mark means "not graded yet".

| Column | Type | Rule |
|--------|------|------|
| `student_id` | text | Unique, stored in upper case (e.g. `S001`) |
| `name`, `course` | text | Required |
| `programming`, `databases`, `networking`, `maths` | whole number or blank | 0–100 |

Rows that break a rule are skipped with a warning naming the line number. The rest of the file still loads.

**`data/users.csv`**: `username, salt, password_hash, role, student_id`. Plain-text passwords are never stored.

## 4. Security

- Passwords are hashed with **PBKDF2-HMAC-SHA256**, 100,000 iterations and a random 16-byte salt per user (`auth.hash_password`).
- Passwords are compared with `hmac.compare_digest`, which resists timing attacks.
- `getpass` hides the password while it is typed, and the login locks after `MAX_ATTEMPTS = 3`.
- Role-based menus: a student account can only reach its own record.

## 5. Error handling

| Situation | Handled in | Behaviour |
|-----------|-----------|-----------|
| Missing `students.csv` | `data_loader.load_students` → `main.main` | Clear message; the program exits cleanly |
| Missing `users.csv` | `main.login` | Tells the user to run `setup_users.py` |
| Invalid mark in the CSV | `data_loader.load_students` | The row is skipped with a warning |
| Text typed as a mark | `main.lecturer_menu` | "Mark must be a whole number between 0 and 100" |
| Mark out of range, unknown subject, duplicate ID | `records` raises `ValueError` → menus print it | The menu continues |
| Empty or non-numeric list of marks | `calculations.calculate_average` | `ValueError` instead of `ZeroDivisionError` or `TypeError` |

## 6. Testing

```bash
pip install -r requirements-dev.txt
pytest -v --cov=. --cov-report=term-missing
```

| Test file | What it covers |
|-----------|----------------|
| `tests/test_app.py` | Core rules: averages, results, CSV loading, grades, students, login (18 tests) |
| `tests/test_review_fixes.py` | Regression tests for peer-review findings R1–R5 |
| `tests/test_menus.py` | Every menu option, simulated with scripted keyboard input |
| `tests/test_output.py` | Console display, class summary and the text report |
| `tests/conftest.py` | Fixtures: temporary copies of the data files, and the `type_in` helper that replaces `input()` / `getpass()` |

Tests always work on temporary copies, so the real data files are never changed. Each function is tested with normal, boundary and invalid inputs.

## 7. Continuous integration

`.github/workflows/tests.yml` runs on every push to any branch and on every pull request, using Python 3.11 and 3.12:

1. `flake8 .`: PEP 8 style check (79-character lines).
2. `pytest --cov=. --cov-fail-under=90`: all tests, with the build failing if coverage drops below 90%.
3. The coverage report is uploaded as a build artifact.

A red cross on a commit in GitHub means that commit must be fixed before it is merged.

## 8. Extending the system

- **New subject**: add it to `SUBJECTS` in `data_loader.py`, add the column to `students.csv`, and update the tests that count subjects.
- **New pass mark**: change `PASS_MARK` in `calculations.py`; the boundary tests use the constant, so they still apply.
- **New menu option**: add it to the relevant menu in `main.py`, and add a test in `tests/test_menus.py` using `type_in`.
- Before opening a pull request, run `flake8 .` and `pytest`. CI runs the same checks.
