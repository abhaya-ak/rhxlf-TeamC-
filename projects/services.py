from .models import Project


def get_projects_for_student(student_id: int):
    return Project.objects.filter(student_id=student_id).order_by('-submitted_at')


def create_project(data: dict) -> Project:
    return Project.objects.create(
        student          = data['student'],
        title            = data['title'],
        description      = data.get('description', ''),
        github_url       = data.get('github_url', ''),
        status           = data.get('status', 'in_progress'),
        complexity_score = data.get('complexity_score', 0.0),
    )


def calculate_project_score(student) -> float:
    projects = Project.objects.filter(
        student=student,
        status__in=['completed', 'reviewed']
    )
    if not projects.exists():
        return 0.0

    MAX_COMPLEXITY = 10.0
    total = sum(min(p.complexity_score, MAX_COMPLEXITY) for p in projects)
    avg   = total / projects.count()
    return round((avg / MAX_COMPLEXITY) * 100, 2)