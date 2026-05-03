# from django.shortcuts import render
# from therapist_registration.models import TherapistRegistration
# # Create your views here.
# def therapist_reg(request):
#     if request.method == 'POST':
#         obj = TherapistRegistration()
#         obj.fullname = request.POST.get('fullname')
#         obj.email = request.POST.get('email')
#         obj.phone = request.POST.get('phone')
#         obj.qualification = request.POST.get('qualification')
#         obj.specializaion = request.POST.get('specializaion')
#         obj.id_proof = request.POST.get('id_proof')
#         obj.username = request.POST.get('username')
#         obj.password = request.POST.get('password')
#         obj.status = 'Pending'
#         obj.save()
#     return render(request,'therapist_registration/therapist_registration.html')
# def manage_thera(request):
#     obj = TherapistRegistration.objects.all()
#     context= {
#         'thera':obj
#     }
#     return render(request,'therapist_registration/manage_therapist.html',context)
# def accept(request,idd):
#     obj = TherapistRegistration.objects.get(t_id=idd)
#     obj.status = "Accepted"
#     obj.save()
#     return manage_thera(request)
# def reject(request,idd):
#     obj = TherapistRegistration.objects.get(t_id=idd)
#     obj.status = 'Rejected'
#     obj.save()
#     return manage_thera(request)

from django.shortcuts import render, redirect
from login.models import User
from therapist_registration.models import TherapistRegistration
from django.db import IntegrityError
from django.core.files.storage import FileSystemStorage
from django.http import HttpResponseRedirect

from django.core.mail import send_mail
from django.conf import settings

def therapist_reg(request):
    if request.method == 'POST':

        fullname = request.POST.get('fullname')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        qualification = request.POST.get('qualification')
        specialization = request.POST.get('specialization')
        my_file = request.FILES['id_proof']
        fs = FileSystemStorage()
        fs.save(my_file.name, my_file)
        id_proof = my_file.name

        username = request.POST.get('username')
        password = request.POST.get('password')

        try:
            # 1️⃣ CREATE LOGIN USER
            user = User.objects.create_user(
                username=username,
                password=password,
                role='THERAPIST',
                is_active=False  # admin approval required
            )

            # 2️⃣ CREATE THERAPIST PROFILE
            TherapistRegistration.objects.create(
                user=user,
                fullname=fullname,
                email=email,
                phone=phone,
                qualification=qualification,
                specialization=specialization,
                id_proof=id_proof,
                status='Pending'
            )

            return redirect('login')

        except IntegrityError:
            return render(request, 'therapist_registration/therapist_registration.html', {
                'error': 'Username already exists'
            })

    return render(request, 'therapist_registration/therapist_registration.html')
def manage_thera(request):
    obj = TherapistRegistration.objects.all()
    context = {
            'thera':obj
       }
    return render(request,'therapist_registration/manage_therapist.html',context)

def accept(request, idd):
    obj = TherapistRegistration.objects.get(t_id=idd)
    obj.status = 'Accepted'
    obj.save()
    # Send Email
    send_mail(
        subject="Registration Approved",
        message="Your registration has been approved successfully.",
        from_email=settings.EMAIL_HOST_USER,
        recipient_list=[obj.email],
        fail_silently=False,
    )
    user = obj.user
    user.is_active = True
    user.save()

    return redirect('admin_dashboard')

def reject(request, idd):
    obj = TherapistRegistration.objects.get(t_id=idd)
    obj.status = 'Rejected'
    obj.save()
    # Send Email
    send_mail(
        subject="Registration Rejected",
        message="Your registration attempt was unsuccessful.",
        from_email=settings.EMAIL_HOST_USER,
        recipient_list=[obj.email],
        fail_silently=False,

    )
    user = obj.user
    user.is_active = False
    user.save()

    return redirect('admin_dashboard')




