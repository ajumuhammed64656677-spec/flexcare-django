from django.urls import path
from reviews import views
urlpatterns = [
path('reviews/',views.add_reviews),
    path('reviewsvvr/',views.view_reviews)
]