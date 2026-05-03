# from django.shortcuts import render
# from doctor_registration.models import DoctorRegistration
# # Create your views here.
# def doctor_registration(request):
#     if request.method == 'POST':
#         obj = DoctorRegistration()
#         obj.d_id = 1
#         obj.fullname = request.POST.get('fullname')
#         obj.email = request.POST.get('email')
#         obj.phone = request.POST.get('phone')
#         obj.qualification = request.POST.get('qualification')
#         obj.specialization = request.POST.get('specialization')
#         obj.id_proof = request.POST.get('id_proof')
#         obj.username = request.POST.get('username')
#         obj.password = request.POST.get('password')
#         obj.status = 'Pending'
#         obj.save()
#     return render(request,'doctor_registration/doctor_registration.html')


from django.shortcuts import render, redirect
from login.models import User
from doctor_registration.models import DoctorRegistration
from django.db import IntegrityError
from django.core.files.storage import FileSystemStorage
from django.http import HttpResponseRedirect
from django.core.mail import send_mail
from django.conf import settings

def doctor_registration(request):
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
            # 1️⃣ Create LOGIN USER
            user = User.objects.create_user(
                username=username,
                password=password,
                role='DOCTOR',
                is_active=False  # admin approval
            )

            # 2️⃣ Create DOCTOR PROFILE
            DoctorRegistration.objects.create(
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
            return render(request, 'doctor_registration/doctor_registration.html', {
                'error': 'Username already exists'
            })

    return render(request, 'doctor_registration/doctor_registration.html')



def manage_doctor(request):
    obj = DoctorRegistration.objects.all()
    context = {
        'doc_reg':obj
    }
    return render(request,'doctor_registration/manage_doctor.html',context)
def accept(request,idd):
    obj = DoctorRegistration.objects.get(d_id=idd)
    obj.status='Accepted'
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

def reject(request,idd):
    obj = DoctorRegistration.objects.get(d_id=idd)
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
