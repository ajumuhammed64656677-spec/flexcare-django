from django.urls import path
from tutorial_exercise import views
urlpatterns = [
path('tutorial_exercise/',views.add_tutorial),
    path('tutorial_exercisevvt/',views.view_tutorial)
]