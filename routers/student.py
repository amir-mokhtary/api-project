from fastapi import APIRouter, HTTPException
from crud.student import create_student, get_student, list_student, update_student, delete_student
from models.student import Student, StudentBase
from typing import List

router = APIRouter(prefix="/students", tags=["students"])

@router.post("/", response_model=Student)
async def create(student: StudentBase):
    student_id = await create_student(student)
    return {**student.dict(), "id": student_id}

@router.get("/", response_model=List[Student])
async def read_all():
    return await list_student()

@router.get("/{id}", response_model=Student)
async def read(id: str):
    student = await get_student(id)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student

@router.put("/{id}", response_model=bool)
async def update(id: str, student: StudentBase):
    updated = await update_student(id, student)
    if not updated:
        raise HTTPException(status_code=404, detail="Student not found")
    return updated

@router.delete("/{id}", response_model=bool)
async def delete(id: str):
    deleted = await delete_student(id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Student not found")
    return deleted