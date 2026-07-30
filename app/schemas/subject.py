from pydantic import BaseModel

class SubjectBase(BaseModel):
    name: str
    subject_code: str
    school_type: str

class SubjectCreate(SubjectBase):
    pass

class Subject(SubjectBase):
    id: int
    class Config:
        from_attributes = True
