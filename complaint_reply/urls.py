from django.urls import path
from complaint_reply import views
urlpatterns = [
   path('complaint/', views.complaint),
   path('reply/<int:idd>/', views.post_reply, name='reply'),
   path('view_complaint/', views.view_complaint),
   path('reply_view/', views.view_reply),

]
