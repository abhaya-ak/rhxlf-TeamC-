from assessments.services import calculate_average_assessment_score
from projects.services     import calculate_project_score
from feedback.services     import calculate_feedback_score
from students.models       import Student
from .models               import ReadinessScore


# ── Scoring weights (must always sum to 1.0) ──────────────────────────────
WEIGHTS = {
    'assessment': 0.50,   # 50% — technical proof
    'project':    0.35,   # 35% — practical output
    'feedback':   0.15,   # 15% — behavioral signal
}

JOB_READY_THRESHOLD = 70.0  # score >= this → student is job-ready


def compute_readiness_score(student_id: int) -> ReadinessScore:
    """
    Master function.
    1. Pulls component scores from each app's service
    2. Applies weights
    3. Saves result to ReadinessScore table
    4. Updates student.is_job_ready flag
    5. Returns the ReadinessScore object
    """
    try:
        student = Student.objects.get(id=student_id)
    except Student.DoesNotExist:
        raise ValueError(f"Student with id={student_id} does not exist.")

    # ── Component scores ──────────────────────────────────────────────────
    assessment_score = calculate_average_assessment_score(student)
    project_score    = calculate_project_score(student)
    feedback_score   = calculate_feedback_score(student)

    # ── Weighted total ────────────────────────────────────────────────────
    total = round(
        (assessment_score * WEIGHTS['assessment']) +
        (project_score    * WEIGHTS['project'])    +
        (feedback_score   * WEIGHTS['feedback']),
        2
    )

    # ── Upsert ReadinessScore ─────────────────────────────────────────────
    readiness, _ = ReadinessScore.objects.update_or_create(
        student=student,
        defaults={
            'assessment_score': assessment_score,
            'project_score':    project_score,
            'feedback_score':   feedback_score,
            'total_score':      total,
        }
    )

    # ── Update job-ready flag on student ──────────────────────────────────
    student.is_job_ready = total >= JOB_READY_THRESHOLD
    student.save(update_fields=['is_job_ready'])

    return readiness


def get_leaderboard():
    """Returns all students ranked by total readiness score."""
    return ReadinessScore.objects.select_related('student').order_by('-total_score')