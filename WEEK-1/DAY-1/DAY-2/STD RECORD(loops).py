students = [
    {
        "id": 101,
        "name": "Arun",
        "score": 85
    },
    {
        "id": 102,
        "name": "Rahul",
        "score": 90
    },
    {
        "id": 103,
        "name": "Karthik",
        "score": 75
    }
]

students = []


def add_student():
    student_id = int(input("Enter Student ID: "))
    name = input("Enter Student Name: ")
    score = float(input("Enter Student Score: "))

    student = {
        "id": student_id,
        "name": name,
        "score": score
    }

    students.append(student)

    print("Student added successfully!")


def list_students():
    if len(students) == 0:
        print("No student records found.")
    else:
        for student in students:
            print("--------------------")
            print("ID:", student["id"])
            print("Name:", student["name"])
            print("Score:", student["score"])


def search_student():
    search_id = int(input("Enter Student ID to search: "))

    found = False

    for student in students:
        if student["id"] == search_id:
            print("Student Found!")
            print("Name:", student["name"])
            print("Score:", student["score"])
            found = True
            break

    if found == False:
        print("Student not found.")


def calculate_average():
    if len(students) == 0:
        print("No records available.")
    else:
        total = 0

        for student in students:
            total += student["score"]

        average = total / len(students)

        print("Average Score:", average)


while True:

    print("\n===== STUDENT RECORD SYSTEM =====")
    print("1. Add Student")
    print("2. List All Students")
    print("3. Search Student by ID")
    print("4. Calculate Average Score")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        list_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        calculate_average()

    elif choice == "5":
        print("Exiting program...")
        break

    else:
        print("Invalid choice. Try again.")
