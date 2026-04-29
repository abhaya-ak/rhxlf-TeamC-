from django.db import models
from students.models import Student


class Project(models.Model):
    STATUS_CHOICES = [
        ('in_progress', 'In Progress'),
        ('completed',   'Completed'),
        ('reviewed',    'Reviewed'),
    ]

    student          = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='projects')
    title            = models.CharField(max_length=255)
    description      = models.TextField(blank=True)
    github_url       = models.URLField(blank=True)
    status           = models.CharField(max_length=20, choices=STATUS_CHOICES, default='in_progress')
    complexity_score = models.FloatField(default=0.0)
    submitted_at     = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} by {self.student.full_name} [{self.status}]"