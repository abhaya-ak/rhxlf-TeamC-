from django.urls import path
from . import views

urlpatterns = [
    path('health/', views.feedback_health, name='feedback-health'),
    path('',        views.feedback_list,   name='feedback-list'),
]