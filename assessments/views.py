from rest_framework.decorators import api_view
from rest_framework.response   import Response
from rest_framework            import status

from .services    import get_assessments_for_student, create_assessment
from .serializers import AssessmentSerializer


@api_view(['GET'])
def assessment_health(request):
    return Response({"app": "assessments", "status": "ok"})


@api_view(['GET', 'POST'])
def assessment_list(request):
    if request.method == 'GET':
        student_id = request.query_params.get('student_id')
        if not student_id:
            return Response({'error': 'student_id query param required'}, status=status.HTTP_400_BAD_REQUEST)
        assessments = get_assessments_for_student(student_id)
        serializer  = AssessmentSerializer(assessments, many=True)
        return Response(serializer.data)

    if request.method == 'POST':
        serializer = AssessmentSerializer(data=request.data)
        if serializer.is_valid():
            assessment = create_assessment(serializer.validated_data)
            return Response(AssessmentSerializer(assessment).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)