# Code review notes – Student Management System v3.0-quality

| | |
|---|---|
| **Version reviewed** | `v3.0-quality` (end of LO5 Part A) |
| **Author** | Safiya Salman Khan |
| **Method** | Session 12 checklist: readability, coding standards, functionality, maintainability, error handling |
| **Feedback format** | Identify the issue → explain the impact → suggest a fix (Session 12, slide 13) |

## Strengths (keep these)

- Clear layered design: input/output stays in `main.py` and `display.py`; the rules live in small modules (`calculations.py`, `records.py`, `summary.py`).
- Passwords are stored only as salted PBKDF2 hashes, and logins are compared with `hmac.compare_digest`.
- Invalid CSV rows are skipped with a warning instead of stopping the program.
- `flake8` reports no PEP 8 issues, and the 18 existing tests all pass.

## Findings

| # | Area | Issue | Impact | Suggested fix |
|---|------|-------|--------|---------------|
| R1 | Error handling | Typing text for a mark (e.g. `abc`) prints Python's own message: `invalid literal for int() with base 10: 'abc'` | Lecturers see a technical message and do not know what to type | Catch the conversion separately and print "Mark must be a whole number between 0 and 100" |
| R2 | Functionality | `record_grade()` accepts `True` (stored as 1) and `55.5`, because it only checks the range | A wrong or fractional mark can be saved to the data file | Accept only whole numbers (`int`, not `bool`) |
| R3 | Error handling | With no graded students, the summary and report print `None (None)` for the top/lowest student and `None` for the class average | Confusing output for a new class or an empty data file | Show `-` when there is no value |
| R4 | Functionality | `add_student()` accepts a blank course, and the name and course are not trimmed | Records with missing or untidy data are saved | Trim all fields; require a course |
| R5 | Maintainability | `setup_users.py` runs its code when imported and silently overwrites `users.csv` | Accidental re-runs delete real accounts; the file cannot be tested | Move the code into `main()` behind `if __name__ == "__main__":` and ask before overwriting |
| R6 | Maintainability / testing | `main.py`, `display.py` and `reports.py` have no tests (35% of the code is covered by tests) | Changes to the menus or the report can break without any warning | Make the data file a parameter and add tests that simulate user input |
| R7 | Readability | Docstrings are one line, with no description of parameters, return values or errors (0 of 26 functions) | New developers must read the code to learn how to call each function | Use Google-style docstrings with `Args`, `Returns` and `Raises` sections (Session 12, slide 9) |
| R8 | Delivery | CI runs only on `main` and does not measure test coverage | Problems on feature branches are found only after merging; falling coverage goes unnoticed | Run CI on every push to every branch, and fail the build if coverage drops below 90% |
| R9 | Documentation | The README explains installation, but there is no user guide or technical documentation | Users have no troubleshooting help, and developers have no architecture overview | Add `docs/USER_GUIDE.md` and `docs/TECHNICAL.md` (Session 12, slide 8) |

## Outcome

| Finding | Fixed in commit (branch) |
|---------|--------------------------|
| R1, R6 | `fix/review-findings`: friendly mark message; files passed as parameters |
| R2, R4 | `fix/review-findings`: whole-number marks; trimmed and required fields |
| R3 | `fix/review-findings`: `-` instead of `None` |
| R5 | `fix/review-findings`: `setup_users.main()` with overwrite check |
| R6 (tests) | `test/coverage`: 35 new tests, coverage 35% → 100% |
| R7, R9 | `docs/user-and-technical`: docstrings, User Guide, Technical Guide |
| R8 | `ci/coverage-all-branches`: CI on every branch with a 90% coverage gate |

Every finding has a regression test or a measurable result; see `EVALUATION.md`.
