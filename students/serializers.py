from rest_framework import serializers
from .models import Student


class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model  = Student
        fields = [
            'id',
            'full_name',
            'email',
            'cohort',
            'bio',
            'github_url',
            'is_job_ready',
            'enrolled_at',
        ]
        read_only_fields = ['id', 'is_job_ready', 'enrolled_at']