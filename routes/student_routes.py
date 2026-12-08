
# Import FastAPI tools
from fastapi import APIRouter, status, Response

# Import models
from models.student_model import Student, StudentCreate

# Import controller functions
from controllers.student_controller import (
    create_student,
    get_all_students,
    get_student_by_id,
    update_student,
    delete_student
)


# Create router
router = APIRouter()


# API 1: Create Student
@router.post(
    "/students",
    response_model=Student,
    status_code=status.HTTP_201_CREATED
)
def add_student(student: StudentCreate):
    return create_student(student)


# API 2: Read All Students
@router.get("/students", response_model=list[Student])
def read_all_students():
    return get_all_students()


# API 3: Read Student By ID
@router.get("/students/{student_id}", response_model=Student)
def read_student(student_id: int):
    return get_student_by_id(student_id)


# API 4: Update Student
@router.put("/students/{student_id}", response_model=Student)
def edit_student(student_id: int, student: StudentCreate):
    return update_student(student_id, student)


# API 5: Delete Student
@router.delete(
    "/students/{student_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def remove_student(student_id: int):
    delete_student(student_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
