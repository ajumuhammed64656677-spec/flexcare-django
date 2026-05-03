from django.urls import path
from health_routine_sugg import views
urlpatterns = [
path('health_routine_sugg/',views.health_routine_suggs),
    path('health_routine_suggvvhrs/',views.view_health_rou_suggs)
]