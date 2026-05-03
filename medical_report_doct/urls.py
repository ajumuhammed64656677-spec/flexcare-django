from django.urls import path
from medical_report_doct import views
urlpatterns = [
    path('medical_report_doct/',views.add_patient_med_rept_d),
    path('medical_report_doctvvpmr/',views.view_patient_med_rept)
]