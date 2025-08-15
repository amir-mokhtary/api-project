import motor.motor_asyncio
from bson import ObjectId

MONGO_DETAILS = "mongodb://localhost:27017"

try:
    client = motor.motor_asyncio.AsyncIOMotorClient(MONGO_DETAILS)
    database = client["api"] 
    print("succses database")  
except Exception as e:
    print("erorr database")

instructors_collection = database.get_collection("instructors")
courses_collection = database.get_collection("courses")
students_collection = database.get_collection("students")
enrollments_collection = database.get_collection("enrollments")

def helper(data) -> dict:
    return {k: str(v) if isinstance(v, ObjectId) else v for k, v in data.items()}