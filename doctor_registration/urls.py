from django.urls import path
from doctor_registration import views
urlpatterns = [
    path('doctor_registration/',views.doctor_registration),
    path('doctor_registrationvmd/',views.manage_doctor),
    path('accept_d/<int:idd>/', views.accept, name='accept_d'),
    path('reject_d/<int:idd>/', views.reject, name='reject_d'),
]