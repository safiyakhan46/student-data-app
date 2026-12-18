"""Student Management System - main program (LO4 mini-project).

Users log in, then see a menu that matches their role:
  admin    - manage student profiles
  lecturer - record grades, view results and generate reports
  student  - view their own results
"""
from getpass import getpass

from auth import MAX_ATTEMPTS, USERS_FILE, load_users, verify_login
from data_loader import SUBJECTS, load_students
from display import display_student, display_students, find_student
from records import add_student, record_grade, save_students, update_profile
from reports import generate_report
from summary import build_summary, display_summary

DATA_FILE = "data/students.csv"
REPORT_FILE = "results_report.txt"


def login(users_file=USERS_FILE):
    """Ask for a username and password, allowing MAX_ATTEMPTS tries.

    Args:
        users_file (str or Path): The users CSV file.

    Returns:
        dict or None: The logged-in user, or None after too many failed
        attempts or if no accounts exist.
    """
    try:
        users = load_users(users_file)
    except FileNotFoundError:
        print("No user accounts found. Run 'python setup_users.py' first.")
        return None
    for attempt in range(1, MAX_ATTEMPTS + 1):
        username = input("Username: ").strip()
        password = getpass("Password: ")
        user = verify_login(users, username, password)
        if user:
            print(f"\nWelcome, {username} ({user['role']}).")
            return user
        remaining = MAX_ATTEMPTS - attempt
        word = "attempt" if remaining == 1 else "attempts"
        print(f"Invalid username or password ({remaining} {word} left).")
    print("Too many failed attempts. Access denied.")
    return None


def admin_menu(students, data_file=DATA_FILE):
    """Show the administrator menu until the user logs out.

    Admins can list students, add a student and edit a profile; every
    change is saved to the data file straight away.

    Args:
        students (list[dict]): The loaded student records.
        data_file (str or Path): Where changes are saved.
    """
    while True:
        print("\n[Admin] 1. List students  2. Add student  "
              "3. Edit profile  4. Logout")
        choice = input("Choose: ").strip()
        if choice == "1":
            display_students(students)
        elif choice == "2":
            try:
                add_student(students, input("New ID: ").strip(),
                            input("Name: ").strip(), input("Course: ").strip())
                save_students(students, data_file)
                print("Student added.")
            except ValueError as error:
                print(f"Error: {error}")
        elif choice == "3":
            student = find_student(students, input("Student ID: "))
            if student:
                update_profile(student,
                               input("New name (blank to keep): ").strip(),
                               input("New course (blank to keep): ").strip())
                save_students(students, data_file)
                print("Profile updated.")
            else:
                print("Student not found.")
        elif choice == "4":
            break


def lecturer_menu(students, data_file=DATA_FILE, report_file=REPORT_FILE):
    """Show the lecturer menu until the user logs out.

    Lecturers can view results, record grades, see the class summary and
    generate the text report.

    Args:
        students (list[dict]): The loaded student records.
        data_file (str or Path): Where recorded grades are saved.
        report_file (str or Path): Where the report is written.
    """
    while True:
        print("\n[Lecturer] 1. View results  2. Record grade  "
              "3. Class summary  4. Generate report  5. Logout")
        choice = input("Choose: ").strip()
        if choice == "1":
            display_students(students)
        elif choice == "2":
            student = find_student(students, input("Student ID: "))
            if not student:
                print("Student not found.")
                continue
            subject = input(f"Subject ({', '.join(SUBJECTS)}): ")
            try:
                mark = int(input("Mark (0-100): "))
            except ValueError:
                print("Error: Mark must be a whole number between 0 and 100")
                continue
            try:
                record_grade(student, subject, mark)
                save_students(students, data_file)
                print("Grade recorded.")
            except ValueError as error:
                print(f"Error: {error}")
        elif choice == "3":
            display_summary(build_summary(students))
        elif choice == "4":
            path = generate_report(students, report_file)
            print(f"Report saved to {path}")
        elif choice == "5":
            break


def student_menu(students, user):
    """Show the student menu: a student can see only their own results.

    Args:
        students (list[dict]): The loaded student records.
        user (dict): The logged-in account, with its ``student_id``.
    """
    me = find_student(students, user["student_id"])
    if me is None:
        print("Your student record could not be found. Contact the admin.")
        return
    while True:
        print("\n[Student] 1. View my results  2. Logout")
        choice = input("Choose: ").strip()
        if choice == "1":
            display_student(me)
        elif choice == "2":
            break


def main(data_file=DATA_FILE, users_file=USERS_FILE,
         report_file=REPORT_FILE):
    """Load the data, log the user in and open the menu for their role.

    Args:
        data_file (str or Path): The students CSV file.
        users_file (str or Path): The users CSV file.
        report_file (str or Path): Where lecturer reports are written.
    """
    try:
        students = load_students(data_file)
    except FileNotFoundError as error:
        print(f"Error: {error}. Check the data folder and try again.")
        return
    print("=== Student Management System ===")
    user = login(users_file)
    if user is None:
        return
    if user["role"] == "admin":
        admin_menu(students, data_file)
    elif user["role"] == "lecturer":
        lecturer_menu(students, data_file, report_file)
    else:
        student_menu(students, user)
    print("Logged out.")


if __name__ == "__main__":
    main()
