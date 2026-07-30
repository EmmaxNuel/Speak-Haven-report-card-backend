from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from datetime import date
from app.database import get_db
from app.repositories.student import StudentRepository
from app.repositories.attendance import AttendanceRepository
from app.services.attendance import AttendanceService
from app.schemas.attendance import AttendanceCreate, Attendance

router = APIRouter()

@router.post("/attendance/", response_model=Attendance)
def mark_attendance(attendance: AttendanceCreate, db: Session = Depends(get_db)):
    service = AttendanceService(db)
    try:
        return service.mark_attendance(
            attendance.student_id,
            attendance.date,
            attendance.status,
            attendance.notes
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/attendance/date/{attendance_date}", response_model=list[Attendance])
def get_daily_attendance(attendance_date: date, school_type: str = Query(None), db: Session = Depends(get_db)):
    service = AttendanceService(db)
    return service.get_daily_attendance(attendance_date, school_type)

@router.get("/attendance/student/{student_id}", response_model=list[Attendance])
def get_student_attendance(student_id: int, db: Session = Depends(get_db)):
    service = AttendanceService(db)
    return service.get_student_attendance(student_id)

@router.get("/attendance/summary/{student_id}")
def get_attendance_summary(student_id: int, db: Session = Depends(get_db)):
    service = AttendanceService(db)
    return service.get_student_attendance_summary(student_id)
