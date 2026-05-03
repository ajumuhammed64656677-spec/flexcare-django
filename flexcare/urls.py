"""
URL configuration for flexcare project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include
from django.conf import settings
from django.conf.urls.static import static
from  temp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',include('login.urls')),
    path('allocation_thera/',include('allocation_thera.urls')),
    path('appointment/', include('appointment.urls')),
    path('assistant_registration/',include('assistant_registration.urls')),
    path('availability_assistant/', include('availability_assistant.urls')),
    path('availability_doctor/', include('availability_doctor.urls')),
    path('availability_therapist/', include('availability_therapist.urls')),
    path('chat/', include('chat.urls')),
    path('complaint_reply/', include('complaint_reply.urls')),
    path('doctor_registration/', include('doctor_registration.urls')),
    path('health_routine_sugg/', include('health_routine_sugg.urls')),
    path('assistant_help/', include('assistant_help.urls')),
    path('login/', include('login.urls')),
    path('medical_report_doct/', include('medical_report_doct.urls')),
    path('medical_report_thera/', include('medical_report_thera.urls')),
    path('pain_relief/', include('pain_relief.urls')),
    path('patient_registration/', include('patient_registration.urls')),
    path('reviews/', include('reviews.urls')),
    path('therapist_registration/', include('therapist_registration.urls')),
    path('tutorial_exercise/', include('tutorial_exercise.urls')),
    path('temp/',include('temp.urls')),
    path('',views.home_page)
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
