from django.urls import path
from allocation_thera import views
urlpatterns=[
    path('allocation_thera/', views.allocation_thera),
    path('manage/', views.manage_allocation, name='manage_allocation'),
    path('view/',views.view_allocation),
    path('accept/<int:idd>/', views.accept_allo, name='accept_allo'),
    path('update/<int:idd>/', views.update, name='update_allo')
]