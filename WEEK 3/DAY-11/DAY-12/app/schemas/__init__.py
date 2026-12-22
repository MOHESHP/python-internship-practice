from app.schemas.auth import UserCreate, UserLogin, UserResponse
from app.schemas.course import CourseCreate, CourseEnrollment
from app.schemas.student import StudentCreate, StudentUpdate

__all__ = [
    "CourseCreate",
    "CourseEnrollment",
    "StudentCreate",
    "StudentUpdate",
    "UserCreate",
    "UserLogin",
    "UserResponse",
]
