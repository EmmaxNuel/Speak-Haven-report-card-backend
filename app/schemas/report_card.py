from pydantic import BaseModel
from typing import List

class GradeDetail(BaseModel):
    subject_name: str
    subject_code: str
    test_score: float
    exam_score: float
    percentage: float
    grade: str
    remark: str

class ReportCardResponse(BaseModel):
    student_name: str
    student_no: str
    total_in_class: int
    sex: str
    school_type: str
    grade_level: str
    semester: str
    academic_year: str
    total_score: float
    average_score: float
    grade: str
    status: str
    subjects: List[GradeDetail]
