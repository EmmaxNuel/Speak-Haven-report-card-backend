from sqlalchemy.orm import Session
from app import models

class GradeRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, grade_data: dict):
        grade = models.Grade(**grade_data)
        self.db.add(grade)
        self.db.commit()
        self.db.refresh(grade)
        return grade

    def get_by_student_id(self, student_id: int):
        return self.db.query(models.Grade).filter(models.Grade.student_id == student_id).all()
