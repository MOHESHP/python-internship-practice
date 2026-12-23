import student_manager as sm
from validators import get_integer, get_score


def main() -> None:
    while True:
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. List Students")
        print("3. Search Student")
        print("4. Calculate Average")
        print("5. Exit")

        choice = input("Enter your choice: ")

        try:
            if choice == "1":
                student_id = get_integer("Enter ID: ")
                name = input("Enter Name: ").strip()

                if not name:
                    raise ValueError("Name cannot be empty.")

                score = get_score("Enter Score: ")
                message = sm.add_student(student_id, name, score)
                print(message)

            elif choice == "2":
                sm.list_students()

            elif choice == "3":
                student_id = get_integer("Enter ID to search: ")
                student = sm.search_student(student_id)

                if student:
                    print("Student Found!")
                    print(student)
                else:
                    print("Student not found.")

            elif choice == "4":
                average = sm.calculate_average()

                if average is None:
                    print("No records available.")
                else:
                    print("Average Score:", round(average, 2))

            elif choice == "5":
                print("Exiting program...")
                break

            else:
                print("Invalid menu choice.")

        except ValueError as e:
            print("Error:", e)

        finally:
            print("Operation completed.")


if __name__ == "__main__":
    main()
