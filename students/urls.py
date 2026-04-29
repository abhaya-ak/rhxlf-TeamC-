from django.urls import path
from . import views

urlpatterns = [
    path('health/',      views.student_health,  name='student-health'),
    path('',             views.student_list,    name='student-list'),
    path('<int:student_id>/', views.student_detail, name='student-detail'),
]