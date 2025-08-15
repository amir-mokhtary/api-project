from pydantic import BaseModel
from typing import Optional

class CourseBase(BaseModel):
    title: str
    description: str
    instructor_id: str
    price: float
class Course(CourseBase):
    id: Optional[str]=None
    