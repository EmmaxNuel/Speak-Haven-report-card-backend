from sqlalchemy import Column, Integer, String, Float, ForeignKey, Date, Enum as SQLEnum
from sqlalchemy.orm import relationship
from app.database import Base
import enum

class AttendanceStatus(str, enum.Enum):
    PRESENT = "present"
    ABSENT = "absent"
    LATE = "late"

class Student(Base):
    __tablename__ = "students"
    id = Column(Integer, primary_key=True, index=True)
    first_name = Column(String, index=True)
    last_name = Column(String, index=True)
    sex = Column(String)
    date_of_birth = Column(Date)
    school_type = Column(String)
    grade_level = Column(String)
    student_id = Column(String, unique=True, index=True)
    grades = relationship("Grade", back_populates="student")
    attendance_records = relationship("Attendance", back_populates="student")

class Subject(Base):
    __tablename__ = "subjects"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True)
    subject_code = Column(String, unique=True, index=True)
    school_type = Column(String)
    grades = relationship("Grade", back_populates="subject")

class Grade(Base):
    __tablename__ = "grades"
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"))
    subject_id = Column(Integer, ForeignKey("subjects.id"))
    test_score = Column(Float)
    exam_score = Column(Float)
    semester = Column(String)
    academic_year = Column(String)
    student = relationship("Student", back_populates="grades")
    subject = relationship("Subject", back_populates="grades")

class Attendance(Base):
    __tablename__ = "attendance"
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"))
    date = Column(Date, index=True)
    status = Column(SQLEnum(AttendanceStatus), default=AttendanceStatus.PRESENT)
    notes = Column(String, nullable=True)
    student = relationship("Student", back_populates="attendance_records")
