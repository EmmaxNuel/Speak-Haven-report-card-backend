from pydantic import BaseModel

class GradeBase(BaseModel):
    student_id: int
    subject_id: int
    test_score: float
    exam_score: float
    semester: str
    academic_year: str

class GradeCreate(GradeBase):
    pass

class Grade(GradeBase):
    id: int
    class Config:
        from_attributes = True

class GradeItem(BaseModel):
    subject_id: int
    test_score: float
    exam_score: float

class GradeReplaceRequest(BaseModel):
    semester: str
    academic_year: str
    grades: list[GradeItem]
