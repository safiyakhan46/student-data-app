# User Guide – Student Management System

This guide is for the people who use the system day to day: **administrators**, **lecturers** and **students**. For installation and developer information, see the [README](../README.md) and the [Technical Guide](TECHNICAL.md).

## 1. Starting the program

1. Open a terminal in the `student-data-app` folder.
2. The first time only, create the demo accounts: `python setup_users.py`
3. Start the program: `python main.py`

You will see:

```
=== Student Management System ===
Username:
```

## 2. Logging in

Type your username and press **Enter**, then type your password. The password does not appear on screen as you type, which is normal.

| Demo username | Demo password | Role |
|---------------|---------------|------|
| `admin` | `Admin@2026` | Administrator |
| `lecturer1` | `Teach@2026` | Lecturer |
| `s003` | `Student@2026` | Student (Layla Mansour) |

You have **three attempts**. After three wrong passwords the program closes with *"Too many failed attempts. Access denied."* Start it again to retry.

After logging in you see the menu for your role. Type the number of an option and press **Enter**.

## 3. Administrator

```
[Admin] 1. List students  2. Add student  3. Edit profile  4. Logout
```

| Option | What it does | What you type |
|--------|--------------|---------------|
| 1 | Shows every student with their average and result | – |
| 2 | Adds a new student with no marks yet | ID (e.g. `S013`), name, course. All three are required, and the ID must be new |
| 3 | Changes a student's name and/or course | The student ID, then the new name and course. Leave a field blank to keep it |
| 4 | Logs out | – |

Changes are saved to `data/students.csv` immediately.

## 4. Lecturer

```
[Lecturer] 1. View results  2. Record grade  3. Class summary  4. Generate report  5. Logout
```

**Record a grade (option 2)**

```
Student ID: S004
Subject (programming, databases, networking, maths): maths
Mark (0-100): 55
Grade recorded.
```

- The subject must be one of the four listed (capital letters do not matter).
- The mark must be a whole number from 0 to 100.

**Class summary (option 3)** shows the number of students, passes and fails, the pass rate, the class average, and the top and lowest student. Students with no marks yet are listed as *Incomplete* and are not counted in the pass rate.

**Generate report (option 4)** saves `results_report.txt` in the program folder. You can open it in any text editor or print it.

## 5. Student

```
[Student] 1. View my results  2. Logout
```

Option 1 shows your marks in each subject, your average and your result:

```
Student: Layla Mansour (S003) - Data Science
  Programming   88
  Databases     91
  Networking    76
  Maths         94
  Average       87.25  ->  Pass
```

Students can see only their own results.

## 6. How results are worked out

- **Average** = the mean of the subjects that have a mark, to 2 decimal places.
- **Pass** = an average of **40 or more**; **Fail** = below 40.
- **Incomplete** = no marks recorded yet.

## 7. Troubleshooting

| Message | What it means | What to do |
|---------|---------------|------------|
| `No user accounts found. Run 'python setup_users.py' first.` | The accounts file does not exist yet | Run `python setup_users.py` once |
| `Invalid username or password (2 attempts left).` | The username or password is wrong | Check the spelling and Caps Lock |
| `Error: Mark must be a whole number between 0 and 100` | The mark contained letters or a decimal point | Type a whole number such as `65` |
| `Error: Mark must be between 0 and 100` | The mark is below 0 or above 100 | Type a mark in range |
| `Error: Unknown subject '…'` | The subject is misspelt | Use programming, databases, networking or maths |
| `Error: Student S001 already exists` | That ID is already in use | Choose a new ID |
| `Student not found.` | No student has that ID | Use option 1 to check the ID |
| `Warning: skipped line 5 (S004): …` | A row in the data file has an invalid mark | Correct that line in `data/students.csv`; the other students still load |
| `Error: Data file not found: data/students.csv …` | The data file was moved or deleted | Put `students.csv` back in the `data` folder |
| `Your student record could not be found.` | Your account is not linked to a student record | Ask the administrator to check your student ID |
