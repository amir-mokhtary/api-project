from bson import ObjectId
from database import courses_collection,helper
from typing import List 
from models.course import Course , CourseBase

async def create_course(course: CourseBase) -> str :
    resualt=await courses_collection.insert_one(course.dict())
    return str(resualt.inserted_id)

async def get_course(course_id: str) -> dict:
    course=await courses_collection.find_one({'_id': ObjectId(course_id)})
    if course:
        return helper(course)
    return None

async def list_course() ->list[dict]:
    return [helper(c) async for c in courses_collection.find()]


async def update_course(course_id: str,course: CourseBase) -> bool:
    resualt=await courses_collection.update_course({'_id': ObjectId(course_id)},{'$set': course.dict()})
    return resualt.modified_count>0

async def delete_course(course_id: str) -> bool:
    resalt=await courses_collection.delete_one({'_id': ObjectId(course_id)})
    return resalt.deleted_count>0

async def get_courses_by_instructor(instructor_id: str) -> List[dict]:
    return [helper(c) async for c in courses_collection.find({"instructor_id": instructor_id})]