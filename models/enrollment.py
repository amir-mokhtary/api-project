from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class EnrollmentBase(BaseModel):
    student_id: str
    course_id: str
class Enrollment(EnrollmentBase):
    id: Optional[str]= None
    timestep: str