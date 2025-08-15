from fastapi import APIRouter, HTTPException
from crud.course import create_course, get_course, list_course, update_course, delete_course, get_courses_by_instructor
from models.course import Course, CourseBase
from typing import List

router = APIRouter(prefix="/courses", tags=["courses"])

@router.post("/", response_model=Course)
async def create(course: CourseBase):
    course_id = await create_course(course)
    return {**course.dict(), "id": course_id}

@router.get("/", response_model=List[Course])
async def read_all():
    return await list_course()

@router.get("/{id}", response_model=Course)
async def read(id: str):
    course = await get_course(id)
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    return course

@router.put("/{id}", response_model=bool)
async def update(id: str, course: CourseBase):
    updated = await update_course(id, course)
    if not updated:
        raise HTTPException(status_code=404, detail="Course not found")
    return updated

@router.delete("/{id}", response_model=bool)
async def delete(id: str):
    deleted = await delete_course(id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Course not found")
    return deleted

instructor_router = APIRouter(prefix="/instructors/{id}/courses", tags=["courses"])

@instructor_router.get("/", response_model=List[Course])
async def read_by_instructor(id: str):
    return await get_courses_by_instructor(id)