from rest_framework.decorators import api_view
from rest_framework.response   import Response
from rest_framework            import status

from .services    import get_feedback_for_student, create_feedback
from .serializers import FeedbackSerializer


@api_view(['GET'])
def feedback_health(request):
    return Response({"app": "feedback", "status": "ok"})


@api_view(['GET', 'POST'])
def feedback_list(request):
    if request.method == 'GET':
        student_id = request.query_params.get('student_id')
        if not student_id:
            return Response({'error': 'student_id query param required'}, status=status.HTTP_400_BAD_REQUEST)
        feedbacks  = get_feedback_for_student(student_id)
        serializer = FeedbackSerializer(feedbacks, many=True)
        return Response(serializer.data)

    if request.method == 'POST':
        serializer = FeedbackSerializer(data=request.data)
        if serializer.is_valid():
            feedback = create_feedback(serializer.validated_data)
            return Response(FeedbackSerializer(feedback).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)