from sqlalchemy.orm import Session
from app import models

class SubjectRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, subject_data: dict):
        subject = models.Subject(**subject_data)
        self.db.add(subject)
        self.db.commit()
        self.db.refresh(subject)
        return subject

    def get_all(self, school_type: str = None):
        query = self.db.query(models.Subject)
        if school_type:
            query = query.filter(models.Subject.school_type == school_type)
        return query.all()

    def get_by_id(self, subject_id: int):
        return self.db.query(models.Subject).filter(models.Subject.id == subject_id).first()
