from django.db import models
from students.models import Student


class Assessment(models.Model):
    CATEGORY_CHOICES = [
        ('technical',   'Technical'),
        ('soft_skills', 'Soft Skills'),
        ('domain',      'Domain Knowledge'),
    ]

    student   = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='assessments')
    title     = models.CharField(max_length=255)
    category  = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    score     = models.FloatField()
    max_score = models.FloatField(default=100.0)
    taken_at  = models.DateTimeField(auto_now_add=True)

    def percentage(self):
        if self.max_score == 0:
            return 0.0
        return round((self.score / self.max_score) * 100, 2)

    def __str__(self):
        return f"{self.title} — {self.student.full_name} ({self.percentage()}%)"