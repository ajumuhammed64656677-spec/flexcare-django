# from django.shortcuts import render
# from assistant_registration.models import AssistantRegistration
# # Create your views here.
# def add_registration(request):
#     if request.method == 'POST':
#         obj = AssistantRegistration()
#         obj.fullname = request.POST.get('fullname')
#         obj.email = request.POST.get('email')
#         obj.phone = request.POST.get('phone')
#         obj.address = request.POST.get('address')
#         obj.username = request.POST.get('username')
#         obj.password = request.POST.get('password')
#         obj.status='pending'
#         obj.save()
#     return render(request,'assistant_registration/add_registration.html')
# def manage_assistant(request):
#     obj = AssistantRegistration.objects.all()
#     context = {
#         'assistant_rg':obj
#     }
#     return render(request,'assistant_registration/manage_assistant.html',context)
# def accept(request,idd):
#     obj = AssistantRegistration.objects.get(a_id=idd)
#     obj.status='accepted'
#     obj.save()
#     return manage_assistant(request)
#
# def reject(request,idd):
#     obj = AssistantRegistration.objects.get(a_id=idd)
#     obj.status='rejected'
#     obj.save()
#     return manage_assistant(request)
from django.shortcuts import render, redirect
from login.models import User
from assistant_registration.models import AssistantRegistration
from django.db import IntegrityError
from django.http import HttpResponseRedirect

from django.core.mail import send_mail
from django.conf import settings

def add_registration(request):
    if request.method == 'POST':

        fullname = request.POST.get('fullname')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        address = request.POST.get('address')

        username = request.POST.get('username')
        password = request.POST.get('password')

        try:
            # 1️⃣ CREATE LOGIN USER
            user = User.objects.create_user(
                username=username,
                password=password,
                role='ASSISTANT',
                is_active=False
            )

            # 2️⃣ CREATE ASSISTANT PROFILE
            AssistantRegistration.objects.create(
                user=user,
                fullname=fullname,
                email=email,
                phone=phone,
                address=address,
                status='Pending'
            )

            return redirect('login')

        except IntegrityError:
            return render(request, 'assistant_registration/add_registration.html', {
                'error': 'Username already exists'
            })

    return render(request, 'assistant_registration/add_registration.html')
def manage_assistant(request):
    obj = AssistantRegistration.objects.all()
    context = {
        'assistant_rg': obj
    }
    return render(request, 'assistant_registration/manage_assistant.html', context)
def accept(request, idd):
    obj = AssistantRegistration.objects.get(a_id=idd)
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
    obj = AssistantRegistration.objects.get(a_id=idd)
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




