from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship

from app.db.session import Base
from app.models.associations import student_courses


class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    age = Column(Integer, nullable=False)
    course = Column(String, nullable=False)
    phone = Column(String, nullable=True)

    courses = relationship(
        "Course", secondary=student_courses, back_populates="students"
    )
