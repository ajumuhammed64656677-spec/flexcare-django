from django.urls import path
from patient_registration import views
urlpatterns = [
path('patient_regitsration/',views.patient_reg)
]