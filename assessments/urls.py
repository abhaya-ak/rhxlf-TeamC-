from django.urls import path
from . import views

urlpatterns = [
    path('health/', views.assessment_health, name='assessment-health'),
    path('',        views.assessment_list,   name='assessment-list'),
]