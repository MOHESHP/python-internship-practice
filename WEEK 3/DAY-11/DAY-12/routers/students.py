
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from logging_config import logger
from database import get_db
from models import Student, Course
from schemas import StudentCreate, StudentUpdate


router = APIRouter(
    prefix="/students",
    tags=["Students"]
)


# CREATE STUDENT
@router.post("/")
def create_student(
    student: StudentCreate,
    db: Session = Depends(get_db)
):
    new_student = Student(
        name=student.name,
        email=student.email,
        age=student.age,
        course=student.course
    )

    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    logger.info(
        "Student created successfully: ID %s",
        new_student.id
    )

    return new_student


# GET ALL STUDENTS
@router.get("/")
def get_students(db: Session = Depends(get_db)):
    students = db.query(Student).all()

    logger.info("Retrieved %s students", len(students))

    return students


# GET STUDENT BY ID
@router.get("/{student_id}")
def get_student(
    student_id: int,
    db: Session = Depends(get_db)
):
    student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    if not student:
        logger.warning("Student not found: ID %s", student_id)

        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    logger.info("Retrieved student: ID %s", student_id)

    return student


# ENROLL STUDENT IN A COURSE
@router.post("/{student_id}/courses/{course_id}")
def enroll_student(
    student_id: int,
    course_id: int,
    db: Session = Depends(get_db)
):
    student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    if not student:
        logger.warning("Enrollment failed: Student ID %s not found", student_id)

        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    course = db.query(Course).filter(
        Course.id == course_id
    ).first()

    if not course:
        logger.warning("Enrollment failed: Course ID %s not found", course_id)

        raise HTTPException(
            status_code=404,
            detail="Course not found"
        )

    if course in student.courses:
        logger.warning(
            "Duplicate enrollment: Student ID %s, Course ID %s",
            student_id,
            course_id
        )

        raise HTTPException(
            status_code=409,
            detail="Student is already enrolled in this course"
        )

    student.courses.append(course)
    db.commit()

    logger.info(
        "Student ID %s enrolled in Course ID %s",
        student_id,
        course_id
    )

    return {
        "message": "Student enrolled successfully",
        "student": student.name,
        "course": course.course_name
    }


# GET COURSES FOR A STUDENT
@router.get("/{student_id}/courses")
def get_student_courses(
    student_id: int,
    db: Session = Depends(get_db)
):
    student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    if not student:
        logger.warning("Courses requested for missing Student ID %s", student_id)

        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    logger.info("Retrieved courses for Student ID %s", student_id)

    return {
        "student_id": student.id,
        "student_name": student.name,
        "courses": [
            {
                "id": course.id,
                "course_name": course.course_name
            }
            for course in student.courses
        ]
    }


# UPDATE STUDENT
@router.put("/{student_id}")
def update_student(
    student_id: int,
    student_data: StudentUpdate,
    db: Session = Depends(get_db)
):
    student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    if not student:
        logger.warning("Update failed: Student ID %s not found", student_id)

        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    student.name = student_data.name
    student.email = student_data.email
    student.age = student_data.age
    student.course = student_data.course

    db.commit()
    db.refresh(student)

    logger.info("Student updated successfully: ID %s", student_id)

    return student


# DELETE STUDENT
@router.delete("/{student_id}")
def delete_student(
    student_id: int,
    db: Session = Depends(get_db)
):
    student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    if not student:
        logger.warning("Delete failed: Student ID %s not found", student_id)

        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    db.delete(student)
    db.commit()

    logger.info("Student deleted successfully: ID %s", student_id)

    return {
        "message": "Student deleted successfully"
    }
