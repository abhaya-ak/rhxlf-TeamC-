from django.db import models
from students.models import Student


class ReadinessScore(models.Model):
    student          = models.OneToOneField(Student, on_delete=models.CASCADE, related_name='readiness_score')
    assessment_score = models.FloatField(default=0.0)
    project_score    = models.FloatField(default=0.0)
    feedback_score   = models.FloatField(default=0.0)
    total_score      = models.FloatField(default=0.0)
    last_calculated  = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.student.full_name} — {self.total_score:.1f}/100"