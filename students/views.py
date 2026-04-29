from rest_framework.decorators import api_view
from rest_framework.response   import Response
from rest_framework            import status

from .services    import get_all_students, get_student_by_id, create_student
from .serializers import StudentSerializer


@api_view(['GET'])
def student_health(request):
    return Response({"app": "students", "status": "ok"})

@api_view(['GET', 'POST'])
def student_list(request):
    if request.method == 'GET':
        students   = get_all_students()
        serializer = StudentSerializer(students, many=True)
        return Response(serializer.data)

    if request.method == 'POST':
        serializer = StudentSerializer(data=request.data)
        if serializer.is_valid():
            student = create_student(serializer.validated_data)
            return Response(StudentSerializer(student).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
def student_detail(request, student_id):
    try:
        student    = get_student_by_id(student_id)
        serializer = StudentSerializer(student)
        return Response(serializer.data)
    except ValueError as e:
        return Response({'error': str(e)}, status=status.HTTP_404_NOT_FOUND)