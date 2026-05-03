from django.urls import path
from availability_doctor import views

urlpatterns = [
path('availability_doctor/',views.availability_d),
path('availability_doctorvd/',views.view_doctor)
]
