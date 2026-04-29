from rest_framework import serializers
from .models import Assessment


class AssessmentSerializer(serializers.ModelSerializer):
    percentage = serializers.SerializerMethodField()

    class Meta:
        model  = Assessment
        fields = [
            'id',
            'student',
            'title',
            'category',
            'score',
            'max_score',
            'percentage',
            'taken_at',
        ]
        read_only_fields = ['id', 'percentage', 'taken_at']

    def get_percentage(self, obj):
        return obj.percentage()