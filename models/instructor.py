from pydantic import BaseModel
from typing import Optional

class InstructorBase(BaseModel):
    name:str
    email:str
    bio: Optional[str] = None
class Instructor(InstructorBase):
    id: str