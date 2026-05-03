# from django.shortcuts import render
# from patient_registration.models import PatientRegistration
# # Create your views here.
# def patient_reg(request):
#     if request.method == 'POST':
#         obj = PatientRegistration()
#         obj.fullname = request.POST.get('fullname')
#         obj.email = request.POST.get('email')
#         obj.phone = request.POST.get('phone')
#         obj.age = request.POST.get('age')
#         obj.gender = request.POST.get('gender')
#         obj.address = request.POST.get('address')
#         obj.username = request.POST.get('username')
#         obj.password = request.POST.get('password')
#         obj.save()
#     return render(request,'patient_registration/patient_registration.html')

from django.shortcuts import render, redirect
from login.models import User
from patient_registration.models import PatientRegistration
from django.db import IntegrityError

def patient_reg(request):
    if request.method == 'POST':

        fullname = request.POST.get('fullname')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        age = request.POST.get('age')
        gender = request.POST.get('gender')
        address = request.POST.get('address')

        username = request.POST.get('username')
        password = request.POST.get('password')

        try:
            # 1️⃣ CREATE LOGIN USER
            user = User.objects.create_user(
                username=username,
                password=password,
                role='PATIENT',
                is_active=True
            )

            # 2️⃣ CREATE PATIENT PROFILE
            PatientRegistration.objects.create(
                user=user,
                fullname=fullname,
                email=email,
                phone=phone,
                age=age,
                gender=gender,
                address=address
            )

            return redirect('login')

        except IntegrityError:
            return render(request, 'patient_registration/patient_registration.html', {
                'error': 'Username already exists'
            })

    return render(request, 'patient_registration/patient_registration.html')
