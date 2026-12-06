# Student Management System

![Tests](https://github.com/<your-username>/student-data-app/actions/workflows/tests.yml/badge.svg)

A Python console application that helps a college manage student records and results.
Administrators manage student profiles, lecturers record grades and produce reports,
and students can view their own results.

## Features

- Secure login: passwords stored as salted PBKDF2-SHA256 hashes, 3-attempt lockout
- Role-based menus for **admin**, **lecturer** and **student**
- Average mark and **Pass / Fail** for each student (pass mark: 40)
- Students with no marks yet are shown as **Incomplete**, not counted as a fail
- Class summary: pass rate, class average, top and lowest student
- Grade recording with validation (four subjects, marks 0–100)
- Text report generation (`results_report.txt`)
- Safe data loading: invalid rows are skipped with a warning; a missing file gives a clear message

## Requirements

- Python 3.10 or later
- No third-party packages are needed to run the application
- `pytest` and `flake8` are needed only for running the tests and style checks

## Installation / setup

```bash
git clone https://github.com/<your-username>/student-data-app.git
cd student-data-app
python -m venv .venv
# Windows: .venv\Scripts\activate    macOS/Linux: source .venv/bin/activate
pip install -r requirements-dev.txt     # only needed for testing
python setup_users.py                   # first time only: creates the demo accounts
```

## How to use

```bash
python main.py
```

Log in with one of the demo accounts:

| Username  | Password     | Role     | What you can do                                   |
|-----------|--------------|----------|---------------------------------------------------|
| admin     | Admin@2026   | admin    | List, add and edit student profiles               |
| lecturer1 | Teach@2026   | lecturer | View results, record grades, summary, report      |
| s003      | Student@2026 | student  | View your own marks, average and result           |

Then choose a numbered option from the menu. For example, a lecturer records a grade
like this:

```
[Lecturer] 1. View results  2. Record grade  3. Class summary  4. Generate report  5. Logout
Choose: 2
Student ID: S004
Subject (programming, databases, networking, maths): maths
Mark (0-100): 55
Grade recorded.
```

### Data file format

`data/students.csv` has one row per student. Leave a mark blank if it has not been graded yet:

```
student_id,name,course,programming,databases,networking,maths
S001,Aisha Rahman,Computing,72,65,58,80
```

## Running the tests

```bash
pytest -v          # 18 unit tests: normal, boundary and invalid-input cases
flake8 .           # PEP 8 style check
```

The same checks run automatically on GitHub (GitHub Actions) on every push and pull request.

## Project structure

```
main.py            login and role-based menus (presentation layer)
display.py         printing students and results
auth.py            password hashing and login checks
calculations.py    averages and Pass / Fail / Incomplete
summary.py         class statistics
records.py         profiles, grade recording, saving
reports.py         results report
data_loader.py     reading and validating the CSV file
setup_users.py     creates demo accounts
tests/             pytest unit tests
.github/workflows/ continuous integration
```
