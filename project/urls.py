from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/students/',    include('students.urls')),
    path('api/assessments/', include('assessments.urls')),
    path('api/projects/',    include('projects.urls')),
    path('api/feedback/',    include('feedback.urls')),
    path('api/readiness/',   include('readiness.urls')),
]