from pydantic import BaseModel, EmailStr, Field


class StudentCreate(BaseModel):
    name: str = Field(min_length=2, max_length=50)
    email: EmailStr
    age: int = Field(gt=0, lt=120)
    course: str = Field(min_length=2, max_length=50)


class StudentUpdate(BaseModel):
    name: str = Field(min_length=2, max_length=50)
    email: EmailStr
    age: int = Field(gt=0, lt=120)
    course: str = Field(min_length=2, max_length=50)
