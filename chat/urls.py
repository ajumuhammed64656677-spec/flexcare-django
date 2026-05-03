from django.urls import path
from . import views

urlpatterns = [

    path('inbox/', views.inbox_view, name='inbox'),

    path('start/<int:user_id>/',
         views.start_conversation_view,
         name='start_conversation'),

    path('room/<int:conversation_id>/',
         views.chat_room_view,
         name='chat_room'),

    path('send/<int:conversation_id>/',
         views.send_message_view,
         name='send_message'),
path('patient/doctors/', views.patient_doctor_list, name='patient_doctor_list'),
path('patient/therapists/', views.patient_therapist_list, name='patient_therapist_list'),
]