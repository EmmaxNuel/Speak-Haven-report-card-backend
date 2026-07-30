from sqlalchemy.orm import Session
from app import models

class StudentRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, student_data: dict):
        student = models.Student(**student_data)
        self.db.add(student)
        self.db.commit()
        self.db.refresh(student)
        return student

    def get_all(self, school_type: str = None):
        query = self.db.query(models.Student)
        if school_type:
            query = query.filter(models.Student.school_type == school_type)
        return query.all()

    def get_by_id(self, student_id: int):
        return self.db.query(models.Student).filter(models.Student.id == student_id).first()
