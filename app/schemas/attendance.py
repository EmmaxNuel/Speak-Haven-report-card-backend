from pydantic import BaseModel
from datetime import date
from typing import Optional

class AttendanceBase(BaseModel):
    student_id: int
    date: date
    status: str
    notes: Optional[str] = None

class AttendanceCreate(AttendanceBase):
    pass

class Attendance(AttendanceBase):
    id: int
    student_name: str
    student_id_code: str
    
    class Config:
        from_attributes = True
