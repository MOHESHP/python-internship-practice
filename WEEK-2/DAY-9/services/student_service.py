
students = [
    {
        "id": 1,
        "name": "Arun",
        "email": "arun@example.com",
        "age": 20,
        "course": "Python"
    },
    {
        "id": 2,
        "name": "Rahul",
        "email": "rahul@example.com",
        "age": 21,
        "course": "Java"
    }
]


def get_all_students():
    return students


def get_student_by_id(student_id):
    for student in students:
        if student["id"] == student_id:
            return student
    return None


def create_student(student_data):
    new_id = max(
        (student["id"] for student in students),
        default=0
    ) + 1

    new_student = {"id": new_id, **student_data}
    students.append(new_student)

    return new_student


def update_student(student_id, update_data):
    student = get_student_by_id(student_id)

    if student is None:
        return None

    student.update(update_data)
    return student


def delete_student(student_id):
    student = get_student_by_id(student_id)

    if student is None:
        return False

    students.remove(student)
    return True
