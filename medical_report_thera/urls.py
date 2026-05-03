from django.urls import path
from medical_report_thera import views
urlpatterns = [
    path('medical_report_thera/',views.add_patient_med_rept_t),
    path('medical_report_theravvpmr/',views.view_patient_med_rept_t)
]