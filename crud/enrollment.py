from bson import ObjectId
from database import enrollments_collection, helper
from models.enrollment import Enrollment, EnrollmentBase
from crud.course import get_course
from crud.student import get_student
from typing import List
from datetime import datetime

async def create_enrollment(enrollment: EnrollmentBase) -> str:
    enrollment_dict = enrollment.dict()
    enrollment_dict["timestamp"] = datetime.utcnow()
    result = await enrollments_collection.insert_one(enrollment_dict)
    return str(result.inserted_id)

async def get_enrollment(enrollment_id: str) -> dict:
    enrollment = await enrollments_collection.find_one({"_id": ObjectId(enrollment_id)})
    if enrollment:
        return helper(enrollment)
    return None

async def list_enrollments() -> List[dict]:
    return [helper(e) async for e in enrollments_collection.find()]

async def delete_enrollment(enrollment_id: str) -> bool:
    result = await enrollments_collection.delete_one({"_id": ObjectId(enrollment_id)})
    return result.deleted_count > 0

async def get_student_courses(student_id: str) -> List[dict]:
    enrollments = [helper(e) async for e in enrollments_collection.find({"student_id": student_id})]
    course_ids = [e["course_id"] for e in enrollments]
    courses = [await get_course(cid) for cid in course_ids]
    return [c for c in courses if c]

async def get_course_students(course_id: str) -> List[dict]:
    enrollments = [helper(e) async for e in enrollments_collection.find({"course_id": course_id})]
    student_ids = [e["student_id"] for e in enrollments]
    students = [await get_student(sid) for sid in student_ids]
    return [s for s in students if s]