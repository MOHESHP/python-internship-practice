
from fastapi import FastAPI

app = FastAPI(title="My First FastAPI Application")


@app.get("/")
def home():
    return {"message": "Welcome to FastAPI!"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.get("/students")
def get_students(course: str | None = None):
    students = [
        {"id": 1, "name": "Arun", "course": "Python"},
        {"id": 2, "name": "Rahul", "course": "Java"},
        {"id": 3, "name": "Priya", "course": "Python"}
    ]

    if course is not None:
        return [s for s in students if s["course"].lower() == course.lower()]

    return students


@app.get("/students/{student_id}")
def get_student(student_id: int):
    students = [
        {"id": 1, "name": "Arun", "course": "Python"},
        {"id": 2, "name": "Rahul", "course": "Java"},
        {"id": 3, "name": "Priya", "course": "Python"}
    ]

    for student in students:
        if student["id"] == student_id:
            return student

    return {"message": "Student not found"}
