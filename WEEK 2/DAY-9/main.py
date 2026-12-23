
from fastapi import FastAPI
from routers.students import router as students_router

app = FastAPI(
    title="Student Management CRUD API",
    description="Student Management API using FastAPI",
    version="1.0.0"
)

app.include_router(students_router)


@app.get("/")
def home():
    return {
        "message": "Welcome to Student Management CRUD API!"
    }
