# Improvement evaluation – v3.0-quality → v4.0-delivery

All figures were measured on the code: coverage with `pytest-cov`, style with `flake8`, and documentation with a script that checks every function's docstring for Args, Returns and Raises sections.

| Dimension | Before (v3.0-quality) | After (v4.0-delivery) | Why it matters |
|-----------|----------------------|----------------------|----------------|
| Automated tests | 18 tests in one file | 53 tests in four files, plus shared fixtures | More behaviour is checked automatically on every change |
| Test coverage (app code) | 35%: `main.py`, `display.py`, `reports.py` and `setup_users.py` untested | 100%: every line of every module is run by at least one test | Changes to the menus and report can no longer break without a test failing |
| Known defects (peer review) | 5 defects (R1–R5); their 11 regression tests fail | All fixed; all 14 regression and validation tests pass | Users get clear messages, and invalid data cannot be saved |
| Code documentation | 1 of 26 functions fully documented | 29 of 29 (Args, Returns, Raises) | Developers can call a function correctly without reading its code |
| User and technical docs | README only | README, User Guide, Technical Guide, Changelog | Users can solve problems themselves; developers can understand the architecture and extend it |
| Delivery pipeline | CI on `main` only, no coverage check | CI on every branch and pull request; fails below 90% coverage; coverage report uploaded | Problems are caught on feature branches before merging, and a fall in coverage is reported straight away |
| Code style | `flake8`: 0 issues | `flake8`: 0 issues | Readability is kept as the code grows |
| Code review | Individual review (Part A) | Structured peer review using the Session 12 checklist; 9 findings, each tracked to a commit | Issues are recorded with their impact and fixed in a traceable way |

## What made the biggest difference

1. **Testing the menus.** Most of the untested code was in `main.py`. Passing the file paths in as parameters (R6), and replacing keyboard input in tests with the `type_in` fixture, made every menu option testable. This lifted coverage from 35% to 100%.
2. **Regression tests before fixes.** Every review finding got a test that failed on v3.0 before the code was changed. The tests prove the defect existed and stop it from coming back.
3. **CI on every branch.** Before, a broken feature branch was only noticed after it was merged. Now every push is checked, on two Python versions.

## Limitations and next steps

- 100% line coverage shows every line runs, not that every combination of inputs is tested; property-based testing (e.g. Hypothesis) could explore more mark values.
- The system still stores data in CSV files. With several users editing at the same time, a database (e.g. SQLite) would prevent one save overwriting another.
- On the last failed login the program prints "0 attempts left" before "Access denied"; this message could be dropped.
