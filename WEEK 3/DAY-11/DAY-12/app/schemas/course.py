from pydantic import BaseModel, Field


class CourseCreate(BaseModel):
    course_name: str = Field(min_length=2, max_length=50)


class CourseEnrollment(BaseModel):
    student_id: int = Field(gt=0)
    course_id: int = Field(gt=0)
