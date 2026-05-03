from django.urls import path
from availability_assistant import views

urlpatterns = [
path('availability_assistant/',views.availability),
path('availability_assistantvs/',views.view_assistant)

]