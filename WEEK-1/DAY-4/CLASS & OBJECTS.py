
class Student:

    def __init__(self, student_id: int, name: str, department: str):
        self.student_id = student_id
        self.name = name
        self.department = department

    def display_details(self) -> None:
        print("Student ID:", self.student_id)
        print("Name:", self.name)
        print("Department:", self.department)


class Course:

    def __init__(self, course_name: str, course_code: str):
        self.course_name = course_name
        self.course_code = course_code
        self.students: list[Student] = []

    def enroll_student(self, student: Student) -> None:

        for existing_student in self.students:
            if existing_student.student_id == student.student_id:
                raise ValueError("Student already enrolled.")

        self.students.append(student)
        print(student.name, "enrolled successfully!")

    def display_course_details(self) -> None:

        print("\n===== COURSE DETAILS =====")
        print("Course Name:", self.course_name)
        print("Course Code:", self.course_code)

        print("\nEnrolled Students:")

        if not self.students:
            print("No students enrolled.")
            return

        for student in self.students:
            print("--------------------")
            student.display_details()


def main() -> None:

    course = Course("Python Programming", "PY101")

    student1 = Student(101, "Mohesh", "CSE")
    student2 = Student(102, "Arun", "CSE")
    student3 = Student(103, "Rahul", "ECE")

    try:
        course.enroll_student(student1)
        course.enroll_student(student2)
        course.enroll_student(student3)

    except ValueError as e:
        print("Error:", e)

    course.display_course_details()


if __name__ == "__main__":
    main()
