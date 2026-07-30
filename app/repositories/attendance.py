from sqlalchemy.orm import Session
from app import models
from datetime import date

class AttendanceRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, attendance_data: dict):
        attendance = models.Attendance(**attendance_data)
        self.db.add(attendance)
        self.db.commit()
        self.db.refresh(attendance)
        return attendance

    def get_by_date_and_school_type(self, attendance_date: date, school_type: str = None):
        query = self.db.query(models.Attendance).filter(models.Attendance.date == attendance_date)
        if school_type:
            query = query.join(models.Student).filter(models.Student.school_type == school_type)
        return query.all()

    def get_by_student_id(self, student_id: int):
        return self.db.query(models.Attendance).filter(models.Attendance.student_id == student_id).all()

    def get_attendance_summary(self, student_id: int):
        records = self.db.query(models.Attendance).filter(models.Attendance.student_id == student_id).all()
        total = len(records)
        present = sum(1 for r in records if r.status.value == "present")
        absent = sum(1 for r in records if r.status.value == "absent")
        late = sum(1 for r in records if r.status.value == "late")
        return {
            "total_days": total,
            "present": present,
            "absent": absent,
            "late": late,
            "attendance_percentage": round((present / total * 100) if total > 0 else 0, 2)
        }
