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

    def get_all(self):
        return self.db.query(models.Student).all()

    def get_by_id(self, student_id: int):
        return self.db.query(models.Student).filter(models.Student.id == student_id).first()

class SubjectRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, subject_data: dict):
        subject = models.Subject(**subject_data)
        self.db.add(subject)
        self.db.commit()
        self.db.refresh(subject)
        return subject

    def get_all(self):
        return self.db.query(models.Subject).all()

    def get_by_id(self, subject_id: int):
        return self.db.query(models.Subject).filter(models.Subject.id == subject_id).first()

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
