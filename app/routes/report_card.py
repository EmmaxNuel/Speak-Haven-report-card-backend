from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from app.database import get_db
from app.repositories.student import StudentRepository
from app.repositories.subject import SubjectRepository
from app.repositories.grade import GradeRepository
from app.services.report_card import ReportCardService
from app.schemas.student import StudentCreate, Student
from app.schemas.subject import SubjectCreate, Subject
from app.schemas.grade import GradeCreate, Grade, GradeReplaceRequest
from app.schemas.report_card import ReportCardResponse
from app import models

router = APIRouter()

@router.post("/students/", response_model=Student)
def create_student(student: StudentCreate, db: Session = Depends(get_db)):
    repo = StudentRepository(db)
    try:
        return repo.create(student.dict())
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="Student ID already exists. Please use a different Student ID.")

@router.get("/students/", response_model=list[Student])
def read_students(school_type: str = Query(None), db: Session = Depends(get_db)):
    repo = StudentRepository(db)
    return repo.get_all(school_type)

@router.get("/students/{student_id}", response_model=Student)
def read_student(student_id: int, db: Session = Depends(get_db)):
    repo = StudentRepository(db)
    student = repo.get_by_id(student_id)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student

@router.post("/subjects/", response_model=Subject)
def create_subject(subject: SubjectCreate, db: Session = Depends(get_db)):
    repo = SubjectRepository(db)
    return repo.create(subject.dict())

@router.get("/subjects/", response_model=list[Subject])
def read_subjects(school_type: str = Query(None), db: Session = Depends(get_db)):
    repo = SubjectRepository(db)
    return repo.get_all(school_type)

@router.post("/grades/", response_model=Grade)
def create_grade(grade: GradeCreate, db: Session = Depends(get_db)):
    repo = GradeRepository(db)
    return repo.create(grade.dict())

@router.get("/grades/student/{student_id}", response_model=list[Grade])
def read_student_grades(student_id: int, db: Session = Depends(get_db)):
    repo = GradeRepository(db)
    return repo.get_by_student_id(student_id)

@router.put("/grades/replace/{student_id}")
def replace_student_grades(student_id: int, payload: GradeReplaceRequest, db: Session = Depends(get_db)):
    student_repo = StudentRepository(db)
    student = student_repo.get_by_id(student_id)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    db.query(models.Grade).filter(
        models.Grade.student_id == student_id,
        models.Grade.semester == payload.semester,
        models.Grade.academic_year == payload.academic_year,
    ).delete()

    repo = GradeRepository(db)
    saved = []
    for item in payload.grades:
        grade = repo.create({
            "student_id": student_id,
            "subject_id": item.subject_id,
            "test_score": item.test_score,
            "exam_score": item.exam_score,
            "semester": payload.semester,
            "academic_year": payload.academic_year,
        })
        saved.append(grade)

    return {"replaced": len(saved), "grades": saved}

@router.get("/report-card/{student_id}", response_model=ReportCardResponse)
def get_report_card(student_id: int, db: Session = Depends(get_db)):
    service = ReportCardService(db)
    return service.generate(student_id)
