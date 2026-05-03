from django.urls import path
from appointment import views
urlpatterns = [
    path('appointment/',views.appointment),
    path('appointmentmd/',views.manage_appointment_d),
    path('appointmentmt/', views.manage_appointment_t),
    path('appointmenthd/', views.view_appointment_history_d),
    path('appointmentht/', views.view_appointment_history_t),
    path('appointmentsp/', views.view_appointment_status_p),
    path('approve_d/<int:idd>/', views.approve_d, name='approve_d'),
    path('approve_t/<int:idd>/', views.approve_t, name='approve_t'),
    path('cancel_d/<int:idd>/', views.cancel_d, name='cancel_d'),
    path('cancel_t/<int:idd>/', views.cancel_t, name='cancel_t'),
]