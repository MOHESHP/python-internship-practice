
from typing import Annotated

from dependencies import get_common_info, verify_api_key
from exceptions import StudentNotFoundException
from fastapi import APIRouter, Depends, status
from schemas.student import StudentCreate, StudentResponse, StudentUpdate
from services import student_service

router = APIRouter(
    prefix="/api/v1/students",
    tags=["Students"],
    dependencies=[Depends(verify_api_key)]
)


# API information
@router.get(
    "/info",
    summary="Get API information",
    description="Returns common information about the Student API."
)
def get_api_info(info: Annotated[dict, Depends(get_common_info)]):
    return info


# CREATE
@router.post(
    "",
    response_model=StudentResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a student",
    description="Creates a new student record.",
    responses={401: {"description": "Invalid API key"}}
)
def create_student(student: StudentCreate):
    return student_service.create_student(student.model_dump())


# READ ALL
@router.get(
    "",
    response_model=list[StudentResponse],
    summary="List all students"
)
def list_students():
    return student_service.get_all_students()


# READ BY ID
@router.get(
    "/{student_id}",
    response_model=StudentResponse,
    summary="Get student by ID",
    responses={404: {"description": "Student not found"}}
)
def get_student(student_id: int):
    student = student_service.get_student_by_id(student_id)

    if student is None:
        raise StudentNotFoundException(student_id)

    return student


# PUT
@router.put(
    "/{student_id}",
    response_model=StudentResponse,
    summary="Replace student details"
)
def replace_student(student_id: int, student: StudentCreate):
    updated_student = student_service.update_student(
        student_id,
        student.model_dump()
    )

    if updated_student is None:
        raise StudentNotFoundException(student_id)

    return updated_student


# PATCH
@router.patch(
    "/{student_id}",
    response_model=StudentResponse,
    summary="Update selected student details"
)
def patch_student(student_id: int, student: StudentUpdate):
    update_data = student.model_dump(exclude_unset=True)

    updated_student = student_service.update_student(
        student_id,
        update_data
    )

    if updated_student is None:
        raise StudentNotFoundException(student_id)

    return updated_student


# DELETE
@router.delete(
    "/{student_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete a student",
    responses={404: {"description": "Student not found"}}
)
def remove_student(student_id: int):
    deleted = student_service.delete_student(student_id)

    if not deleted:
        raise StudentNotFoundException(student_id)
