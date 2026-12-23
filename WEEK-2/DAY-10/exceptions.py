from fastapi import Request
from fastapi.responses import JSONResponse


class StudentNotFoundException(Exception):
    def __init__(self, student_id: int):
        self.student_id = student_id


async def student_not_found_handler(
    request: Request,
    exc: StudentNotFoundException
):
    return JSONResponse(
        status_code=404,
        content={
            "success": False,
            "error": "Student not found",
            "student_id": exc.student_id
        }
    )