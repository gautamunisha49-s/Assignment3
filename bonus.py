# Combine what you learned: write a menu-driven program for your own project that uses a while
# loop menu, at least two functions, one list or dictionary, and saves its data to a CSV or JSON file so
# the data is still there the next time you run the program. Handle at least two possible errors with try
# / except.

import json

# Function to load student records
def load_students():
    try:
        with open("students.json", "r", encoding="utf-8") as file:
            students = json.load(file)
            return students

    except FileNotFoundError:
        return []

    except json.JSONDecodeError:
        print("Error: Invalid JSON file.")
        return []


# Function to add a student
def add_student(students):
    try:
        roll = int(input("Enter roll number: "))
        name = input("Enter student name: ")
        age = int(input("Enter age: "))

        student = {
            "roll": roll,
            "name": name,
            "age": age
        }

        students.append(student)

        with open("students.json", "w", encoding="utf-8") as file:
            json.dump(students, file, indent=4)

        print("Student added successfully!")

    except ValueError:
        print("Error: Roll number and age must be numbers.")


# Function to view all students
def view_students(students):
    if len(students) == 0:
        print("No student records found.")
    else:
        print("\nStudent Records:")
        for student in students:
            print(
                f"Roll: {student['roll']}, "
                f"Name: {student['name']}, "
                f"Age: {student['age']}"
            )


# Function to search a student
def search_student(students):
    try:
        roll = int(input("Enter roll number to search: "))

        found = False

        for student in students:
            if student["roll"] == roll:
                print("Student found!")
                print(student)
                found = True
                break

        if not found:
            print("Student not found.")

    except ValueError:
        print("Error: Roll number must be a number.")


# Main program
students = load_students()

while True:
    print("\n STUDENT RECORD MANAGEMENT SYSTEM ")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student(students)

    elif choice == "2":
        view_students(students)

    elif choice == "3":
        search_student(students)

    elif choice == "4":
        print("Thank you! Program closed.")
        break

    else:
        print("Invalid choice. Please try again.")
