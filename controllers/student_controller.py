
# Import Student models
from models.student_model import Student, StudentCreate

# Import HTTPException
from fastapi import HTTPException


# In-memory storage
students = {}

# Unique ID counter
next_id = 1


# Create Student
def create_student(student: StudentCreate):
    global next_id

    new_student = Student(
        id=next_id,
        **student.model_dump()
    )

    students[next_id] = new_student
    next_id += 1

    return new_student


# Read All Students
def get_all_students():
    return list(students.values())


# Read Student By ID
def get_student_by_id(student_id: int):
    if student_id not in students:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return students[student_id]


# Update Student
def update_student(student_id: int, student: StudentCreate):
    if student_id not in students:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    updated_student = Student(
        id=student_id,
        **student.model_dump()
    )

    students[student_id] = updated_student

    return updated_student


# Delete Student
def delete_student(student_id: int):
    if student_id not in students:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    del students[student_id]

    return
