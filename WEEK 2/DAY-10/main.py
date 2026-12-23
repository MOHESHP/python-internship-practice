
from fastapi import FastAPI

from routers.student import router as students_router
from exceptions import (
    StudentNotFoundException,
    student_not_found_handler
)

app = FastAPI(
    title="Student Management API",
    description="A versioned API with reusable dependencies and standardised errors.",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)


# Register custom exception handler
app.add_exception_handler(
    StudentNotFoundException,
    student_not_found_handler
)


# Register student router
app.include_router(students_router)


@app.get(
    "/",
    tags=["Home"],
    summary="Welcome page",
    description="Checks whether the Student Management API is running."
)
def home():
    return {
        "message": "Student Management API is running",
        "version": "1.0.0"
    }