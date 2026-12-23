from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models import Course, Student
from app.schemas import CourseCreate, CourseEnrollment, CourseResponse

router = APIRouter(prefix="/courses", tags=["Courses"])


@router.post("/", response_model=CourseResponse, status_code=status.HTTP_201_CREATED)
def create_course(course: CourseCreate, db: Session = Depends(get_db)):
    new_course = Course(course_name=course.course_name)

    try:
        db.add(new_course)
        db.commit()
        db.refresh(new_course)

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Course already exists",
        ) from None

    return new_course


@router.get("/", response_model=list[CourseResponse])
def get_courses(db: Session = Depends(get_db)):
    return db.query(Course).all()


@router.post("/enroll")
def enroll_student(
    enrollment: CourseEnrollment,
    db: Session = Depends(get_db),
):
    student = db.query(Student).filter(Student.id == enrollment.student_id).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found",
        )

    course = db.query(Course).filter(Course.id == enrollment.course_id).first()

    if not course:
        raise HTTPException(
            status_code=404,
            detail="Course not found",
        )

    if course in student.courses:
        raise HTTPException(
            status_code=409,
            detail="Student is already enrolled in this course",
        )

    student.courses.append(course)
    db.commit()

    return {
        "message": "Student enrolled successfully",
        "student_id": student.id,
        "course_id": course.id,
    }
