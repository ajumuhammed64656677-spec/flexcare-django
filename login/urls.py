from django.urls import path
from login import views
urlpatterns = [
path('login/', views.login_view, name='login'),
path('logout/', views.logout_view, name='logout'),
path('home/', views.home_redirect, name='home_redirect'),
path('admin/dashboard/',views.admin_dashbaord,name='admin_dashboard'),
path('doctor/dashboard/',views.doctor_dashbaord,name='doctor_dashboard'),
path('therapist/dashboard/',views.therapist_dashbaord,name='therapist_dashboard'),
path('patient/dashboard/',views.patient_dashbaord,name='patient_dashboard'),
path('assistant/dashboard/',views.assistant_dashbaord,name='assistant_dashboard')

]