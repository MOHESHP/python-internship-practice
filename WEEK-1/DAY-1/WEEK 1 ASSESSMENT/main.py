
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


# Load previously saved students
if os.path.exists("students.json"):
    with open("students.json", "r") as file:
        data = json.load(file)

        for item in data:
            student = Student(
                item["name"],
                item["age"],
                item["roll_number"]
            )
            students.append(student)


# Save students into JSON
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


while True:
    print("\n====== STUDENT MANAGEMENT SYSTEM ======")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter student name: ")
        age = int(input("Enter student age: "))
        roll_number = int(input("Enter roll number: "))

        student = Student(name, age, roll_number)
        students.append(student)

        save_students()

        print("\nStudent added successfully!")

    elif choice == "2":
        if len(students) == 0:
            print("\nNo students found!")

        else:
            print("\n====== ALL STUDENTS ======")

            for student in students:
                student.display_details()
                print("--------------------")

    elif choice == "3":
        search_roll = input("Enter roll number to search: ")

        found = False

        for student in students:
            if str(student.roll_number) == search_roll:
                print("\nStudent Found!")
                student.display_details()
                found = True
                break

        if not found:
            print("\nStudent not found!")

    elif choice == "4":
        print("\nExiting Student Management System. Goodbye!")
        break

    else:
        print("\nInvalid choice! Please try again.")
