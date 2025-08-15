from pydantic  import BaseModel
from typing import Optional

class StudentBase(BaseModel):
    name: str
    email:  str
class Student(StudentBase):
    id: Optional[str] = None