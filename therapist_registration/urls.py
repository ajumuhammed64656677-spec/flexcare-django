from django.urls import path
from therapist_registration import views
urlpatterns = [
path('therapist_manage/',views.manage_thera),
    path('therapist_add/',views.therapist_reg),
    path("accept_t/<int:idd>/", views.accept,name='accept_t'),
    path("reject_t/<int:idd>/", views.reject,name='reject_t')
]