from bson import ObjectId
from models.instructor import Instructor,InstructorBase
from typing import List
from database import instructors_collection, helper 


async def Create_instructor(instructor: InstructorBase) -> str:
    try:
        result = await instructors_collection.insert_one(instructor.dict())
        return str(result.inserted_id)
    except Exception as e:
        print(f"خطای ذخیره‌سازی: {e}")
        return None

async def Get_instructor(instructor_id: str) ->dict:
    instructor= await instructors_collection.find_one({'_id':ObjectId(instructor_id)})
    if instructor:
        return helper(instructor)
    return None
async def list_instructor() -> list[dict]:
    return[helper(i) async for i in instructors_collection.find()]

async def Update_instructor(instructor_id: str, instructor: InstructorBase)-> bool:
    result=await instructors_collection.update_one({'_id':ObjectId(instructor_id)},{'$set':instructor.dict()})
    return result.modified_count>0
async def Delete_instructor(instructor_id:str) -> bool:
    result=await instructors_collection.delete_one({'_id':ObjectId(instructor_id)})
    return result.modified_count>0