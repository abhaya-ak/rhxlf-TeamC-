from rest_framework import serializers
from .models import Project


class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model  = Project
        fields = [
            'id',
            'student',
            'title',
            'description',
            'github_url',
            'status',
            'complexity_score',
            'submitted_at',
        ]
        read_only_fields = ['id', 'submitted_at']