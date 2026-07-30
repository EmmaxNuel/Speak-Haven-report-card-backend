from app.repositories import StudentRepository, SubjectRepository, GradeRepository
from app.schemas.report_card import GradeDetail, ReportCardResponse

class ReportCardService:
    def __init__(self, db):
        self.db = db
        self.student_repo = StudentRepository(db)
        self.subject_repo = SubjectRepository(db)
        self.grade_repo = GradeRepository(db)

    def get_letter_grade(self, avg_score: float) -> str:
        if avg_score >= 80:
            return "A"
        elif avg_score >= 70:
            return "B"
        elif avg_score >= 60:
            return "C"
        elif avg_score >= 50:
            return "D"
        elif avg_score >= 40:
            return "E"
        else:
            return "F"

    def get_remark(self, grade: str) -> str:
        remarks = {
            "A": "Excellent",
            "B": "Very Good",
            "C": "Good",
            "D": "Pass",
            "E": "Pass",
            "F": "Fail",
        }
        return remarks.get(grade, "")

    def get_status(self, avg_score: float) -> str:
        return "Pass" if avg_score >= 40 else "Fail"

    def generate(self, student_id: int):
        student = self.student_repo.get_by_id(student_id)
        if not student:
            raise ValueError("Student not found")

        grades = self.grade_repo.get_by_student_id(student_id)
        if not grades:
            raise ValueError("No grades found for this student")

        grouped = {}
        for g in grades:
            key = (g.semester, g.academic_year)
            grouped.setdefault(key, []).append(g)

        sem, year = next(iter(grouped))
        term_grades = grouped[(sem, year)]

        all_grades_in_term = self.grade_repo.get_by_student_id(student_id)
        same_term = [g for g in all_grades_in_term if g.semester == sem and g.academic_year == year]
        total_in_class = len(set(g.student_id for g in same_term))

        subject_details = []
        total_score = 0
        for g in term_grades:
            subj = self.subject_repo.get_by_id(g.subject_id)
            percentage = round(((g.test_score + g.exam_score) / 2), 2)
            grade = self.get_letter_grade(percentage)
            remark = self.get_remark(grade)
            subject_details.append(GradeDetail(
                subject_name=subj.name if subj else "Unknown",
                subject_code=subj.subject_code if subj else "N/A",
                test_score=g.test_score,
                exam_score=g.exam_score,
                percentage=percentage,
                grade=grade,
                remark=remark,
            ))
            total_score += percentage

        count = len(term_grades)
        avg_score = round(total_score / count, 2) if count > 0 else 0.0

        letter_grade = self.get_letter_grade(avg_score)
        status = self.get_status(avg_score)

        return ReportCardResponse(
            student_name=f"{student.first_name} {student.last_name}",
            student_no=student.student_id,
            total_in_class=total_in_class,
            sex=student.sex,
            school_type=student.school_type,
            grade_level=student.grade_level,
            semester=sem,
            academic_year=year,
            total_score=round(total_score, 2),
            average_score=avg_score,
            grade=letter_grade,
            status=status,
            subjects=subject_details,
        )
