import csv
import json
from pathlib import Path

CSV_FILE = Path("students.csv")
JSON_FILE = Path("students.json")


def validate_student(student_id, name, age, course, marks):
    """Validate student data before saving."""
    if not str(student_id).strip():
        raise ValueError("Student ID cannot be empty.")
    if not str(name).strip():
        raise ValueError("Name cannot be empty.")

    try:
        age = int(age)
    except ValueError:
        raise ValueError("Age must be an integer.")

    try:
        marks = float(marks)
    except ValueError:
        raise ValueError("Marks must be a number.")

    if age <= 0:
        raise ValueError("Age must be greater than 0.")
    if not 0 <= marks <= 100:
        raise ValueError("Marks must be between 0 and 100.")

    return {
        "id": str(student_id).strip(),
        "name": str(name).strip(),
        "age": age,
        "course": str(course).strip(),
        "marks": marks,
    }


def load_students():
    """Load records from JSON if available, otherwise from CSV."""
    try:
        if JSON_FILE.exists():
            with JSON_FILE.open("r", encoding="utf-8") as file:
                data = json.load(file)
                return data if isinstance(data, list) else []
        if CSV_FILE.exists():
            with CSV_FILE.open("r", newline="", encoding="utf-8") as file:
                return list(csv.DictReader(file))
    except (OSError, json.JSONDecodeError, csv.Error) as error:
        print(f"File read error: {error}")
    return []


def save_students(students):
    """Save records to both JSON and CSV files."""
    try:
        with JSON_FILE.open("w", encoding="utf-8") as file:
            json.dump(students, file, indent=4)

        with CSV_FILE.open("w", newline="", encoding="utf-8") as file:
            fieldnames = ["id", "name", "age", "course", "marks"]
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(students)

    except OSError as error:
        print(f"File write error: {error}")


def add_student(students):
    student_id = input("Enter Student ID: ").strip()

    if any(student["id"] == student_id for student in students):
        raise ValueError("Student ID already exists.")

    name = input("Enter Name: ")
    age = input("Enter Age: ")
    course = input("Enter Course: ")
    marks = input("Enter Marks: ")

    student = validate_student(student_id, name, age, course, marks)
    students.append(student)
    save_students(students)
    print("Student added successfully.")


def view_students(students):
    if not students:
        print("No student records found.")
        return

    print("\n--- Student Records ---")
    for student in students:
        print(
            f"ID: {student['id']} | "
            f"Name: {student['name']} | "
            f"Age: {student['age']} | "
            f"Course: {student['course']} | "
            f"Marks: {student['marks']}"
        )


def search_student(students):
    student_id = input("Enter Student ID to search: ").strip()
    matches = [student for student in students if student["id"] == student_id]

    if matches:
        view_students(matches)
    else:
        print("Student not found.")


def update_student(students):
    student_id = input("Enter Student ID to update: ").strip()

    for student in students:
        if student["id"] == student_id:
            print("Press Enter to keep the current value.")

            name = input(f"Name [{student['name']}]: ").strip() or student["name"]
            age = input(f"Age [{student['age']}]: ").strip() or student["age"]
            course = input(f"Course [{student['course']}]: ").strip() or student["course"]
            marks = input(f"Marks [{student['marks']}]: ").strip() or student["marks"]

            updated = validate_student(student_id, name, age, course, marks)
            student.update(updated)
            save_students(students)
            print("Student updated successfully.")
            return

    print("Student not found.")


def delete_student(students):
    student_id = input("Enter Student ID to delete: ").strip()

    original_count = len(students)
    students[:] = [student for student in students if student["id"] != student_id]

    if len(students) == original_count:
        print("Student not found.")
    else:
        save_students(students)
        print("Student deleted successfully.")


def show_statistics(students):
    if not students:
        print("No records available.")
        return

    marks = [float(student["marks"]) for student in students]
    average = sum(marks) / len(marks)
    top_student = max(students, key=lambda student: float(student["marks"]))

    print("\n--- Statistics ---")
    print(f"Total students: {len(students)}")
    print(f"Average marks: {average:.2f}")
    print(f"Top student: {top_student['name']} ({top_student['marks']})")


def menu():
    students = load_students()

    while True:
        print("\n===== STUDENT RECORD MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Show Statistics")
        print("7. Exit")

        choice = input("Enter your choice: ").strip()

        try:
            if choice == "1":
                add_student(students)
            elif choice == "2":
                view_students(students)
            elif choice == "3":
                search_student(students)
            elif choice == "4":
                update_student(students)
            elif choice == "5":
                delete_student(students)
            elif choice == "6":
                show_statistics(students)
            elif choice == "7":
                print("Thank you for using the Student Record Management System.")
                break
            else:
                print("Invalid choice. Please enter 1-7.")
        except (ValueError, TypeError) as error:
            print(f"Error: {error}")
        except Exception as error:
            print(f"Unexpected error: {error}")


if __name__ == "__main__":
    menu()
