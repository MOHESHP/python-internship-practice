students: list[dict] = []


def add_student(student_id: int, name: str, score: float) -> str:
    for student in students:
        if student["id"] == student_id:
            raise ValueError("Student ID already exists.")

    student = {
        "id": student_id,
        "name": name,
        "score": score,
    }

    students.append(student)
    return "Student added successfully!"


def list_students() -> None:
    if not students:
        print("No student records found.")
        return

    for student in students:
        print("--------------------")
        print("ID:", student["id"])
        print("Name:", student["name"])
        print("Score:", student["score"])


def search_student(student_id: int) -> dict | None:
    for student in students:
        if student["id"] == student_id:
            return student

    return None


def calculate_average() -> float | None:
    if not students:
        return None

    total = 0.0
    for student in students:
        total += student["score"]

    return total / len(students)
