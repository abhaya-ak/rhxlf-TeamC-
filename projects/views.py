from rest_framework.decorators import api_view
from rest_framework.response   import Response
from rest_framework            import status

from .services    import get_projects_for_student, create_project
from .serializers import ProjectSerializer


@api_view(['GET'])
def project_health(request):
    return Response({"app": "projects", "status": "ok"})


@api_view(['GET', 'POST'])
def project_list(request):
    if request.method == 'GET':
        student_id = request.query_params.get('student_id')
        if not student_id:
            return Response({'error': 'student_id query param required'}, status=status.HTTP_400_BAD_REQUEST)
        projects   = get_projects_for_student(student_id)
        serializer = ProjectSerializer(projects, many=True)
        return Response(serializer.data)

    if request.method == 'POST':
        serializer = ProjectSerializer(data=request.data)
        if serializer.is_valid():
            project = create_project(serializer.validated_data)
            return Response(ProjectSerializer(project).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['PATCH'])
def project_update(request, project_id):
    from .models import Project
    try:
        project    = Project.objects.get(id=project_id)
        serializer = ProjectSerializer(project, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    except Project.DoesNotExist:
        return Response({'error': 'Project not found'}, status=status.HTTP_404_NOT_FOUND)