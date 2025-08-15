from fastapi import APIRouter, HTTPException
from crud.instructor import Create_instructor, Get_instructor, list_instructor, Update_instructor, Delete_instructor
from models.instructor import Instructor, InstructorBase
from typing import List

router = APIRouter(prefix="/instructors", tags=["instructors"])

@router.post("/", response_model=Instructor)
async def create(instructor: InstructorBase):
    print(f"recive data: {instructor.dict()}")  
    instructor_id = await Create_instructor(instructor)
    if not instructor_id:
        raise HTTPException(status_code=500, detail="error in storage")
    return {**instructor.dict(), "id": instructor_id}

@router.get("/", response_model=List[Instructor])
async def read_all():
    return await list_instructor()

@router.get("/{id}", response_model=Instructor)
async def read(id: str):
    instructor = await Get_instructor(id)
    if not instructor:
        raise HTTPException(status_code=404, detail="Instructor not found")
    return instructor

@router.put("/{id}", response_model=bool)
async def update(id: str, instructor: InstructorBase):
    updated = await Update_instructor(id, instructor)
    if not updated:
        raise HTTPException(status_code=404, detail="Instructor not found")
    return updated

@router.delete("/{id}", response_model=bool)
async def delete(id: str):
    deleted = await Delete_instructor(id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Instructor not found")
    return deleted