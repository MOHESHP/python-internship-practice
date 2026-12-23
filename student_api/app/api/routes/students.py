from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.core.logging_config import logger
from app.db.session import get_db
from app.models import Course, Student
from app.schemas import StudentCreate, StudentResponse, StudentUpdate

router = APIRouter(prefix="/students", tags=["Students"])


@router.post("/", response_model=StudentResponse, status_code=status.HTTP_201_CREATED)
def create_student(student: StudentCreate, db: Session = Depends(get_db)):
    new_student = Student(
        name=student.name, email=student.email, age=student.age, course=student.course
    )

    try:
        db.add(new_student)
        db.commit()
        db.refresh(new_student)
    except IntegrityError:
        db.rollback()
        logger.warning("Duplicate student email: %s", student.email)
        raise HTTPException(
            status_code=409, detail="Student with this email already exists"
        ) from None

    logger.info("Student created successfully: ID %s", new_student.id)

    return new_student


@router.get("/", response_model=list[StudentResponse])
def get_students(db: Session = Depends(get_db)):
    students = db.query(Student).all()

    logger.info("Retrieved %s students", len(students))

    return students


@router.get("/{student_id}", response_model=StudentResponse)
def get_student(student_id: int, db: Session = Depends(get_db)):
    student = db.query(Student).filter(Student.id == student_id).first()

    if not student:
        logger.warning("Student not found: ID %s", student_id)
        raise HTTPException(status_code=404, detail="Student not found")

    logger.info("Retrieved student: ID %s", student_id)

    return student


@router.post("/{student_id}/courses/{course_id}")
def enroll_student(student_id: int, course_id: int, db: Session = Depends(get_db)):
    student = db.query(Student).filter(Student.id == student_id).first()

    if not student:
        logger.warning("Enrollment failed: Student ID %s not found", student_id)
        raise HTTPException(status_code=404, detail="Student not found")

    course = db.query(Course).filter(Course.id == course_id).first()

    if not course:
        logger.warning("Enrollment failed: Course ID %s not found", course_id)
        raise HTTPException(status_code=404, detail="Course not found")

    if course in student.courses:
        logger.warning(
            "Duplicate enrollment: Student ID %s, Course ID %s", student_id, course_id
        )
        raise HTTPException(
            status_code=409, detail="Student is already enrolled in this course"
        )

    student.courses.append(course)
    db.commit()

    logger.info("Student ID %s enrolled in Course ID %s", student_id, course_id)

    return {
        "message": "Student enrolled successfully",
        "student": student.name,
        "course": course.course_name,
    }


@router.get("/{student_id}/courses")
def get_student_courses(student_id: int, db: Session = Depends(get_db)):
    student = db.query(Student).filter(Student.id == student_id).first()

    if not student:
        logger.warning("Courses requested for missing Student ID %s", student_id)
        raise HTTPException(status_code=404, detail="Student not found")

    logger.info("Retrieved courses for Student ID %s", student_id)

    return {
        "student_id": student.id,
        "student_name": student.name,
        "courses": [
            {"id": course.id, "course_name": course.course_name}
            for course in student.courses
        ],
    }


@router.put("/{student_id}", response_model=StudentResponse)
def update_student(
    student_id: int, student_data: StudentUpdate, db: Session = Depends(get_db)
):
    student = db.query(Student).filter(Student.id == student_id).first()

    if not student:
        logger.warning("Update failed: Student ID %s not found", student_id)
        raise HTTPException(status_code=404, detail="Student not found")

    student.name = student_data.name
    student.email = student_data.email
    student.age = student_data.age
    student.course = student_data.course

    try:
        db.commit()
        db.refresh(student)
    except IntegrityError:
        db.rollback()
        logger.warning("Duplicate student email on update: %s", student_data.email)
        raise HTTPException(
            status_code=409, detail="Student with this email already exists"
        ) from None

    logger.info("Student updated successfully: ID %s", student_id)

    return student


@router.delete("/{student_id}")
def delete_student(student_id: int, db: Session = Depends(get_db)):
    student = db.query(Student).filter(Student.id == student_id).first()

    if not student:
        logger.warning("Delete failed: Student ID %s not found", student_id)
        raise HTTPException(status_code=404, detail="Student not found")

    db.delete(student)
    db.commit()

    logger.info("Student deleted successfully: ID %s", student_id)

    return {"message": "Student deleted successfully"}
