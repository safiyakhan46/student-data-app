# Changelog

## v4.0-delivery (LO5 mini-project)

**Fixed** (from the peer review, see `PEER_REVIEW.md`)
- R1: typing text as a mark now gives a plain-English message.
- R2: only whole-number marks are accepted (`True` and `55.5` used to be saved).
- R3: the summary and report show `-` instead of `None` when nobody has marks.
- R4: new student fields are trimmed, and a course is required.
- R5: `setup_users.py` asks before overwriting existing accounts and no longer runs on import.

**Added**
- 35 new tests (53 in total): menus, display, report and regression tests for R1–R5. Coverage rose from 35% to 100%.
- `docs/USER_GUIDE.md` and `docs/TECHNICAL.md`.
- Google-style docstrings (Args / Returns / Raises) for all 29 functions.
- CI now runs on every branch, measures coverage, fails below 90%, and uploads the coverage report.

**Changed**
- `main()`, `login()` and the menus take the data, users and report files as parameters, so they can be tested.

## v3.0-quality (LO5 Part A)
- 18 pytest tests; four defects fixed with try-except handling; PEP 8 review (`CODE_REVIEW.md`); README rewritten; GitHub Actions workflow.

## v2.0-sms (LO4 Part B)
- Login with hashed passwords, role-based menus, grade recording, reports.

## v1.0-prototype (LO4 Part A)
- CSV loading, averages, pass/fail, class summary, search.
