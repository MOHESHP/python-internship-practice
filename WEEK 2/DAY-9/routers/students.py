
from fastapi import APIRouter, HTTPException, status

from schemas.student import (
    StudentCreate,
    StudentUpdate,
    StudentResponse
)

from services import student_service


router = APIRouter(
    prefix="/students",
    tags=["Students"]
)


# CREATE
@router.post(
    "",
    response_model=StudentResponse,
    status_code=status.HTTP_201_CREATED
)
def create_student(student: StudentCreate):
    return student_service.create_student(
        student.model_dump()
    )


# READ ALL
@router.get("", response_model=list[StudentResponse])
def list_students():
    return student_service.get_all_students()


# READ BY ID
@router.get("/{student_id}", response_model=StudentResponse)
def get_student(student_id: int):
    student = student_service.get_student_by_id(student_id)

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return student


# PUT - Replace all details
@router.put("/{student_id}", response_model=StudentResponse)
def replace_student(student_id: int, student: StudentCreate):
    updated_student = student_service.update_student(
        student_id,
        student.model_dump()
    )

    if updated_student is None:
        raise HTTPException(status_code=404, detail="Student not found")

    return updated_student


# PATCH - Update selected details
@router.patch("/{student_id}", response_model=StudentResponse)
def patch_student(student_id: int, student: StudentUpdate):
    update_data = student.model_dump(exclude_unset=True)

    updated_student = student_service.update_student(
        student_id,
        update_data
    )

    if updated_student is None:
        raise HTTPException(status_code=404, detail="Student not found")

    return updated_student


# DELETE
@router.delete(
    "/{student_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def remove_student(student_id: int):
    deleted = student_service.delete_student(student_id)

    if not deleted:
        raise HTTPException(status_code=404, detail="Student not found")

    return None
