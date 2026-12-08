
# Import BaseModel and Field from Pydantic
from pydantic import BaseModel, Field


# Student data model
class Student(BaseModel):
    id: int
    name: str = Field(min_length=2)
    email: str
    course: str
    semester: int = Field(ge=1)


# Model for creating a new student
class StudentCreate(BaseModel):
    name: str = Field(min_length=2)
    email: str
    course: str
    semester: int = Field(ge=1)
