from django.urls import path
from . import views

urlpatterns = [
    path('health/',                   views.readiness_health, name='readiness-health'),
    path('<int:student_id>/',         views.readiness_score,  name='readiness-score'),
    path('leaderboard/',              views.leaderboard,      name='leaderboard'),
]