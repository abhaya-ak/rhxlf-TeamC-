from django.urls import path
from . import views

urlpatterns = [
    path('health/',               views.project_health,  name='project-health'),
    path('',                      views.project_list,    name='project-list'),
    path('<int:project_id>/',     views.project_update,  name='project-update'),
]