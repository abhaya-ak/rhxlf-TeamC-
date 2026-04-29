from rest_framework import serializers
from .models import ReadinessScore


class ReadinessScoreSerializer(serializers.ModelSerializer):
    student_name  = serializers.CharField(source='student.full_name',    read_only=True)
    student_email = serializers.CharField(source='student.email',        read_only=True)
    cohort        = serializers.CharField(source='student.cohort',       read_only=True)
    is_job_ready  = serializers.BooleanField(source='student.is_job_ready', read_only=True)

    class Meta:
        model  = ReadinessScore
        fields = [
            'student_id',
            'student_name',
            'student_email',
            'cohort',
            'assessment_score',
            'project_score',
            'feedback_score',
            'total_score',
            'is_job_ready',
            'last_calculated',
        ]