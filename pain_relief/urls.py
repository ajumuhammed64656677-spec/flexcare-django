from django.urls import path
from pain_relief import views
urlpatterns = [
path('pain_relief/',views.pain_relief_tips),
    path('pain_reliefvvprt/',views.view_pain_relief_tips)
]