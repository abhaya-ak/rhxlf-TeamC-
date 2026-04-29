from .models import Feedback


def get_feedback_for_student(student_id: int):
    return Feedback.objects.filter(student_id=student_id).order_by('-created_at')


def create_feedback(data: dict) -> Feedback:
    return Feedback.objects.create(
        student   = data['student'],
        given_by  = data['given_by'],
        content   = data['content'],
        sentiment = data['sentiment'],
    )


def calculate_feedback_score(student) -> float:
    SENTIMENT_MAP = {
        'positive':          100,
        'neutral':           60,
        'needs_improvement': 20,
    }
    feedbacks = Feedback.objects.filter(student=student)
    if not feedbacks.exists():
        return 0.0

    total = sum(SENTIMENT_MAP.get(f.sentiment, 0) for f in feedbacks)
    return round(total / feedbacks.count(), 2)