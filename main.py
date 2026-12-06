"""Student Data Application - main menu (LO4 prototype)."""
from data_loader import load_students
from display import display_students, display_student, find_student

DATA_FILE = "data/students.csv"


def main():
    students = load_students(DATA_FILE)
    print(f"Loaded {len(students)} students from {DATA_FILE}")
    while True:
        print("\n1. Display all students\n2. View one student\n3. Exit")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            display_students(students)
        elif choice == "2":
            s = find_student(students, input("Enter student ID: ").strip())
            if s:
                display_student(s)
            else:
                print("Student not found.")
        elif choice == "3":
            print("Goodbye.")
            break
        else:
            print("Invalid option, please choose 1-3.")


if __name__ == "__main__":
    main()
