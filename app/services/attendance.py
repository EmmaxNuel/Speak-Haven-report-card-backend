from datetime import date
from app.repositories.attendance import AttendanceRepository
from app.repositories.student import StudentRepository
from app.schemas.attendance import Attendance as AttendanceSchema

class AttendanceService:
    def __init__(self, db):
        self.db = db
        self.attendance_repo = AttendanceRepository(db)
        self.student_repo = StudentRepository(db)

    def mark_attendance(self, student_id: int, attendance_date: date, status: str, notes: str = None):
        attendance_data = {
            "student_id": student_id,
            "date": attendance_date,
            "status": status,
            "notes": notes
        }
        attendance = self.attendance_repo.create(attendance_data)
        student = self.student_repo.get_by_id(student_id)
        return AttendanceSchema(
            id=attendance.id,
            student_id=attendance.student_id,
            date=attendance.date,
            status=attendance.status.value,
            notes=attendance.notes,
            student_name=f"{student.first_name} {student.last_name}" if student else "Unknown",
            student_id_code=student.student_id if student else "N/A"
        )

    def get_daily_attendance(self, attendance_date: date, school_type: str = None):
        records = self.attendance_repo.get_by_date_and_school_type(attendance_date, school_type)
        result = []
        for record in records:
            student = self.student_repo.get_by_id(record.student_id)
            result.append(AttendanceSchema(
                id=record.id,
                student_id=record.student_id,
                date=record.date,
                status=record.status.value,
                notes=record.notes,
                student_name=f"{student.first_name} {student.last_name}" if student else "Unknown",
                student_id_code=student.student_id if student else "N/A"
            ))
        return result

    def get_student_attendance(self, student_id: int):
        return self.attendance_repo.get_by_student_id(student_id)

    def get_student_attendance_summary(self, student_id: int):
        return self.attendance_repo.get_attendance_summary(student_id)
