from django.urls import path
from availability_therapist import views

urlpatterns = [
path('availability_therapist/',views.availability_t),
path('availability_therapistvt/',views.view_therapist)
]