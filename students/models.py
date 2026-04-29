from django.db import models

class Student(models.Model):
    full_name    = models.CharField(max_length=255)
    email        = models.EmailField(unique=True)
    cohort       = models.CharField(max_length=100)
    bio          = models.TextField(blank=True)
    github_url   = models.URLField(blank=True)
    is_job_ready = models.BooleanField(default=False)
    enrolled_at  = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.full_name} ({self.cohort})"