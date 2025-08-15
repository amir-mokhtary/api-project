from bson import ObjectId
from typing import List
from database import students_collection,helper
from models.student import Student,StudentBase

async def create_student(student: StudentBase) -> str:
    result=await students_collection.insert_one(student.dict())
    return str(result.inserted_id)

async def get_student(student_id: str) ->dict:
    student= await students_collection.find_one({"_id":ObjectId(student_id)})
    if student:
        return helper(student)
    return None

async  def list_student() ->list[dict]:
    return [helper(s) async for s in students_collection.find() ]

async def update_student(student_id: str, student: StudentBase) -> bool:
    resault= await students_collection.update_one({'_id': ObjectId(student_id)},{'$set': student.dict()})
    return resault.modified_count>0

async def delete_student(student_id: str) -> bool:
    resault=await students_collection.delete_one({'_id': ObjectId(student_id)})
    return resault.deleted_count>0
