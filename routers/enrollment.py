from fastapi import APIRouter, HTTPException
from crud.enrollment import create_enrollment, list_enrollments, delete_enrollment, get_student_courses, get_course_students
from models.enrollment import Enrollment, EnrollmentBase
from models.course import Course
from models.student import Student
from typing import List

router = APIRouter(prefix="/enrollments", tags=["enrollments"])

@router.post("/", response_model=Enrollment)
async def create(enrollment: EnrollmentBase):
    enrollment_id = await create_enrollment(enrollment)
    return {**enrollment.dict(), "id": enrollment_id}

@router.get("/", response_model=List[Enrollment])
async def read_all():
    return await list_enrollments()

@router.delete("/{id}", response_model=bool)
async def delete(id: str):
    deleted = await delete_enrollment(id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Enrollment not found")
    return deleted

student_courses_router = APIRouter(prefix="/students/{id}/courses", tags=["enrollments"])

@student_courses_router.get("/", response_model=List[Course])
async def read_student_courses(id: str):
    return await get_student_courses(id)

course_students_router = APIRouter(prefix="/courses/{id}/students", tags=["enrollments"])

@course_students_router.get("/", response_model=List[Student])
async def read_course_students(id: str):
    return await get_course_students(id)