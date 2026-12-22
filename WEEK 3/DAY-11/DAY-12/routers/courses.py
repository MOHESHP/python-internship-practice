from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from database import get_db
from models import Course
from schemas import CourseCreate

router = APIRouter(
    prefix="/courses",
    tags=["Courses"]
)


@router.post("/")
def create_course(
    course: CourseCreate,
    db: Session = Depends(get_db)
):
    new_course = Course(
        course_name=course.course_name
    )

    try:
        db.add(new_course)
        db.commit()
        db.refresh(new_course)

    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=409,
            detail="Course already exists"
        )

    return new_course