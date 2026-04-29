from django.db import models
from students.models import Student


class Feedback(models.Model):
    SENTIMENT_CHOICES = [
        ('positive',          'Positive'),
        ('neutral',           'Neutral'),
        ('needs_improvement', 'Needs Improvement'),
    ]

    student    = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='feedbacks')
    given_by   = models.CharField(max_length=255)
    content    = models.TextField()
    sentiment  = models.CharField(max_length=20, choices=SENTIMENT_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Feedback for {self.student.full_name} by {self.given_by} ({self.sentiment})"