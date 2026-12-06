# Code review – Student Management System (LO5)

Reviewed: v2.0-sms · Tools: manual review + `flake8` (PEP 8) · Result after fixes: `flake8 .` reports no issues

| # | Area | Finding (before) | Improvement (after) |
|---|------|------------------|---------------------|
| 1 | Formatting / PEP 8 | `flake8` reported 23 × E501 (lines longer than 79 characters) across 8 files | Long lines wrapped inside brackets; `flake8 .` now reports 0 issues |
| 2 | Naming | Single-letter names: `s`, `f`, `n`, `a`, `low` | Descriptive names: `student`, `csv_file`, `average`, `lowest` |
| 3 | Duplication | `calculate_average(list(s["marks"].values()))` repeated 4 times across display.py, summary.py and reports.py | One helper, `student_average(student)`, used everywhere |
| 4 | Readability | Most functions had no docstring | Every public function has a one-line docstring explaining what it returns or raises |
| 5 | Magic numbers | `0`, `100` and `100_000` written inline | Named constants: `MIN_MARK`, `MAX_MARK`, `HASH_ITERATIONS` |
| 6 | Wording | Message read "1 attempts left" | Singular/plural chosen correctly: "1 attempt left" |
| 7 | Simplicity | `if … return "Pass" else: return "Fail"` | Single conditional expression |
| 8 | Consistency | CSV files written with Windows line endings (`\r\n`) | `lineterminator="\n"` for clean diffs in Git |
