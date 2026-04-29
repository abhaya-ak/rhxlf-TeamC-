from rest_framework.decorators import api_view
from rest_framework.response   import Response
from rest_framework            import status

from .services    import compute_readiness_score, get_leaderboard
from .serializers import ReadinessScoreSerializer


@api_view(['GET'])
def readiness_health(request):
    return Response({"app": "readiness", "status": "ok"})


@api_view(['GET'])
def readiness_score(request, student_id):
    try:
        readiness  = compute_readiness_score(student_id)
        serializer = ReadinessScoreSerializer(readiness)
        return Response(serializer.data)
    except ValueError as e:
        return Response({'error': str(e)}, status=status.HTTP_404_NOT_FOUND)


@api_view(['GET'])
def leaderboard(request):
    scores     = get_leaderboard()
    serializer = ReadinessScoreSerializer(scores, many=True)
    return Response(serializer.data)