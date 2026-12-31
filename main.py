
import csv
import os

FILE_NAME = "students.csv"

SUBJECTS = ["Python", "Mathematics", "Physics"]

FIELDNAMES = ["id", "name", "python", "mathematics", "physics"]


# --------------------------------
# 1. Load previously saved students
# --------------------------------

def load_students():
    students = []

    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
                reader = csv.DictReader(file)

                for row in reader:
                    try:
                        students.append({
                            "id": int(row["id"]),
                            "name": row["name"],
                            "python": float(row["python"]),
                            "mathematics": float(row["mathematics"]),
                            "physics": float(row["physics"])
                        })
                    except (ValueError, KeyError, TypeError):
                        print("Warning: Skipping an invalid record.")

        except OSError:
            print("Could not read the student database.")

    return students


# --------------------------------
# 2. Save student to CSV
# --------------------------------

def save_student(student):
    file_exists = os.path.exists(FILE_NAME)
    file_has_data = file_exists and os.path.getsize(FILE_NAME) > 0

    try:
        with open(FILE_NAME, "a", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDNAMES)

            if not file_has_data:
                writer.writeheader()

            writer.writerow(student)

        return True

    except OSError:
        print("Error: Could not save student record.")
        return False


# --------------------------------
# 3. Get valid student marks
# --------------------------------

def get_marks(subject):
    while True:
        try:
            marks = float(input(f"Enter {subject} marks (0-100): "))

            if 0 <= marks <= 100:
                return marks

            print("Invalid marks! Enter a value between 0 and 100.")

        except ValueError:
            print("Invalid input! Please enter a number.")


# --------------------------------
# 4. Calculate grade
# --------------------------------

def calculate_grade(average):
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 40:
        return "D"
    else:
        return "F"


# --------------------------------
# 5. Calculate pass or fail
# --------------------------------

def calculate_result(student):
    marks = [
        student["python"],
        student["mathematics"],
        student["physics"]
    ]

    if all(mark >= 40 for mark in marks):
        return "PASS"

    return "FAIL"


# --------------------------------
# 6. Calculate student statistics
# --------------------------------

def get_statistics(student):
    marks = [
        student["python"],
        student["mathematics"],
        student["physics"]
    ]

    total = sum(marks)
    average = total / len(marks)
    grade = calculate_grade(average)
    result = calculate_result(student)

    return total, average, grade, result


# --------------------------------
# 7. Display one student
# --------------------------------

def display_student(student):
    total, average, grade, result = get_statistics(student)

    print("\n" + "=" * 40)
    print("           STUDENT RESULT")
    print("=" * 40)

    print("Student ID:", student["id"])
    print("Name:", student["name"])

    print("-" * 40)

    print("Python:", student["python"])
    print("Mathematics:", student["mathematics"])
    print("Physics:", student["physics"])

    print("-" * 40)

    print("Total:", total, "/ 300")
    print("Average:", round(average, 2), "%")
    print("Grade:", grade)
    print("Final Result:", result)

    print("=" * 40)


# --------------------------------
# 8. Add a new student
# --------------------------------

def add_student(students):
    print("\n--- ADD NEW STUDENT ---")

    name = input("Enter student name: ").strip()

    if not name:
        print("Student name cannot be empty.")
        return

    student = {
        "id": max((s["id"] for s in students), default=0) + 1,
        "name": name,
        "python": get_marks("Python"),
        "mathematics": get_marks("Mathematics"),
        "physics": get_marks("Physics")
    }

    if save_student(student):
        students.append(student)
        print("\nStudent added successfully!")
        display_student(student)


# --------------------------------
# 9. View all students
# --------------------------------

def view_students(students):
    print("\n--- ALL STUDENTS ---")

    if not students:
        print("No student records found.")
        return

    print("-" * 75)
    print(f"{'ID':<6}{'NAME':<20}{'TOTAL':<12}{'AVERAGE':<12}{'GRADE':<10}{'RESULT'}")
    print("-" * 75)

    for student in students:
        total, average, grade, result = get_statistics(student)

        print(
            f"{student['id']:<6}"
            f"{student['name']:<20}"
            f"{total:<12.2f}"
            f"{average:<12.2f}"
            f"{grade:<10}"
            f"{result}"
        )

    print("-" * 75)


# --------------------------------
# 10. Search student
# --------------------------------

def search_student(students):
    print("\n--- SEARCH STUDENT ---")

    query = input("Enter student ID or name: ").strip()

    if not query:
        print("Please enter a search value.")
        return

    matches = [
        student for student in students
        if student["name"].lower() == query.lower()
        or str(student["id"]) == query
    ]

    if matches:
        for student in matches:
            display_student(student)
    else:
        print("Student not found.")


# --------------------------------
# 11. Class statistics
# --------------------------------

def class_statistics(students):
    print("\n--- CLASS STATISTICS ---")

    if not students:
        print("No student records available.")
        return

    averages = [
        get_statistics(student)[1]
        for student in students
    ]

    passed = sum(
        calculate_result(student) == "PASS"
        for student in students
    )

    failed = len(students) - passed

    highest = max(averages)
    lowest = min(averages)
    class_average = sum(averages) / len(averages)

    print("Total Students:", len(students))
    print("Passed Students:", passed)
    print("Failed Students:", failed)
    print("Class Average:", round(class_average, 2), "%")
    print("Highest Average:", round(highest, 2), "%")
    print("Lowest Average:", round(lowest, 2), "%")


# --------------------------------
# 12. Main application
# --------------------------------

def main():
    students = load_students()

    while True:
        print("\n" + "=" * 45)
        print("       STUDENT RESULT MANAGEMENT SYSTEM")
        print("=" * 45)

        print("1. Add New Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Class Statistics")
        print("5. Exit")

        print("=" * 45)

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            add_student(students)

        elif choice == "2":
            view_students(students)

        elif choice == "3":
            search_student(students)

        elif choice == "4":
            class_statistics(students)

        elif choice == "5":
            print("\nThank you for using the system!")
            print("Your student records are saved.")
            break

        else:
            print("Invalid choice! Please select between 1 and 5.")


# --------------------------------
# 13. Start application
# --------------------------------

if __name__ == "__main__":
    main()
