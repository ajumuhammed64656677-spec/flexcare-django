from django.urls import path
from assistant_help import views
urlpatterns = [
    path('assistant_helpr/',views.request_assistant,name='view_request_status'),
    path('assistant_manage/',views.manage_request),
    path('assistant_helpv/',views.view_request_status),
    path('accept/<int:idd>/', views.accept, name='accept_req'),
    path('reject/<int:idd>/', views.reject, name='reject_req'),
]