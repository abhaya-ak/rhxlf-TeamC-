from .models import Student


def get_all_students():
    return Student.objects.all().order_by('enrolled_at')


def get_student_by_id(student_id: int) -> Student:
    try:
        return Student.objects.get(id=student_id)
    except Student.DoesNotExist:
        raise ValueError(f"Student with id={student_id} not found.")


def create_student(data: dict) -> Student:
    return Student.objects.create(
        full_name  = data['full_name'],
        email      = data['email'],
        cohort     = data['cohort'],
        bio        = data.get('bio', ''),
        github_url = data.get('github_url', ''),
    )