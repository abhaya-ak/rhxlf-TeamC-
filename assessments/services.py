from .models import Assessment
from students.models import Student


def get_assessments_for_student(student_id: int):
    return Assessment.objects.filter(student_id=student_id).order_by('-taken_at')


def create_assessment(data: dict) -> Assessment:
    # validated_data gives us the Student instance directly
    return Assessment.objects.create(
        student   = data['student'],
        title     = data['title'],
        category  = data['category'],
        score     = data['score'],
        max_score = data.get('max_score', 100.0),
    )


def calculate_average_assessment_score(student) -> float:
    assessments = Assessment.objects.filter(student=student)
    if not assessments.exists():
        return 0.0
    total = sum(a.percentage() for a in assessments)
    return round(total / assessments.count(), 2)