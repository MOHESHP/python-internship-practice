
from fastapi import FastAPI
from pydantic import BaseModel, EmailStr, Field

app = FastAPI(title="Student Validation API")


class StudentCreate(BaseModel):
    name: str = Field(min_length=2, max_length=50)
    email: EmailStr
    age: int = Field(ge=16, le=100)
    course: str | None = None


class StudentResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    age: int
    course: str


students = [
    {
        "id": 1,
        "name": "Arun",
        "email": "arun@example.com",
        "age": 20,
        "course": "Python"
    }
]


@app.get("/students", response_model=list[StudentResponse])
def get_students():
    return students


@app.post(
    "/students",
    response_model=StudentResponse,
    status_code=201
)
def create_student(student: StudentCreate):
    new_student = {
        "id": max((s["id"] for s in students), default=0) + 1,
        "name": student.name,
        "email": student.email,
        "age": student.age,
        "course": student.course or "Not assigned",
        "internal_notes": "Private information"
    }

    students.append(new_student)
    return new_student
