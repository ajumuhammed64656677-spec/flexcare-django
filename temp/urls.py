from django.urls import path
from temp import views
urlpatterns=[
    path('home/',views.home_page,name='home'),
    path('doctor/',views.doctor_page),
    path('patient/',views.patient_page),
    path('therapist/',views.therapist_page),
    path('assistant/',views.assistant_page),
    path('admin/',views.admin_page)
]