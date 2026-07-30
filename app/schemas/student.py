from pydantic import BaseModel

class StudentBase(BaseModel):
    first_name: str
    last_name: str
    school_type: str
    grade_level: str
    student_id: str

class StudentCreate(StudentBase):
    pass

class Student(StudentBase):
    id: int
    class Config:
        from_attributes = True
