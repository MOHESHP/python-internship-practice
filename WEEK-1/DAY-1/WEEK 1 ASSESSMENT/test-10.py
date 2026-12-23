
import json
import os


class Student:
    def __init__(self, name, age, roll_number):
        self.name = name
        self.age = age
        self.roll_number = roll_number

    def display_details(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Roll Number:", self.roll_number)


students = []


# Load student records from JSON
def load_students():
    global students

    if os.path.exists("students.json"):
        with open("students.json", "r") as file:
            try:
                data = json.load(file)

                for item in data:
                    student = Student(
                        item["name"],
                        item["age"],
                        item["roll_number"]
                    )
                    students.append(student)

            except (json.JSONDecodeError, KeyError, TypeError):
                print("Invalid student data file. Starting with an empty list.")


# Save all student records into JSON
def save_students():
    data = []

    for student in students:
        data.append({
            "name": student.name,
            "age": student.age,
            "roll_number": student.roll_number
        })

    with open("students.json", "w") as file:
        json.dump(data, file, indent=4)


# Add a new student
def add_student():
    name = input("Enter student name: ")

    try:
        age = int(input("Enter student age: "))
        roll_number = int(input("Enter roll number: "))
    except ValueError:
        print("Please enter valid numbers for age and roll number!")
        return

    # Check duplicate roll number
    for student in students:
        if student.roll_number == roll_number:
            print("This roll number already exists!")
            return

    student = Student(name, age, roll_number)
    students.append(student)

    save_students()

    print("\nStudent added successfully!")


# View all students
def view_students():
    if len(students) == 0:
        print("\nNo students found!")
        return

    print("\n====== ALL STUDENTS ======")

    for student in students:
        student.display_details()
        print("--------------------")


# Search for a student
def search_student():
    search_roll = input("Enter roll number to search: ")

    for student in students:
        if str(student.roll_number) == search_roll:
            print("\nStudent Found!")
            student.display_details()
            return

    print("\nStudent not found!")


# Main application
load_students()

while True:
    print("\n====== STUDENT MANAGEMENT SYSTEM ======")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        print("\nExiting Student Management System. Goodbye!")
        break

    else:
        print("\nInvalid choice! Please try again.")
