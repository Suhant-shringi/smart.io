from fastapi import APIRouter, HTTPException, status
from app.schemas.student import StudentCreate, StudentResponse

router = APIRouter(prefix="/students", tags=["Students"])

students_db = []  # demo list

@router.post("/", status_code=status.HTTP_201_CREATED)
def create_student(student: StudentCreate):
    students_db.append(student)
    return {"message": "Student created successfully"}

@router.get("/", response_model=list[StudentResponse])
def get_students():
    if not students_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No student data found"
        )
    return students_db

@router.delete("/{student_id}")
def delete_student(student_id: int):
    if student_id >= len(students_db):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found"
        )
    students_db.pop(student_id)
    return {"message": "Student deleted successfully"}
