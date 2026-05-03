from django.urls import path
from assistant_registration import views

urlpatterns = [
    path('assistant_registration/',views.add_registration),
    path('assistant_registrationms/',views.manage_assistant),
    path("accept/<int:idd>/", views.accept, name='accept_a'),
    path("reject/<int:idd>/", views.reject, name='reject_a')
]