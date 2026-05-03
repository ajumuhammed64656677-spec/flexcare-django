from django.contrib.auth.decorators import login_required
from doctor_registration.models import DoctorRegistration
from patient_registration.models import PatientRegistration
from therapist_registration.models import TherapistRegistration
from assistant_registration.models import AssistantRegistration
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login,logout
from login.models import User
# Create your views here.
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)

            # PATIENT
            if user.role == 'PATIENT':
                patient = PatientRegistration.objects.get(user=user)
                request.session['p_id'] = patient.p_id
                return redirect('patient_dashboard')

            # DOCTOR
            elif user.role == 'DOCTOR':
                doctor = DoctorRegistration.objects.get(user=user)
                request.session['d_id'] = doctor.d_id
                return redirect('doctor_dashboard')

            # THERAPIST
            elif user.role == 'THERAPIST':
                therapist = TherapistRegistration.objects.get(user=user)
                request.session['t_id'] = therapist.t_id
                return redirect('therapist_dashboard')

            # ADMIN
            elif user.role == 'ADMIN':
                return redirect('admin_dashboard')

            # ASSISTANT
            elif user.role == 'ASSISTANT':
                assistant = AssistantRegistration.objects.get(user=user)
                request.session['a_id'] = assistant.a_id
                return redirect('assistant_dashboard')

            else:
                return redirect('login')

        else:
            return render(
                request,
                'login/login.html',
                {'error': 'Invalid username or password'}
            )

    return render(request, 'login/login.html')

def logout_view(request):
    logout(request)
    return redirect('login')

# ================= HOME REDIRECT =================
@login_required
def home_redirect(request):

    if request.user.role == 'DOCTOR':
        return redirect('doctor_dashboard')

    elif request.user.role == 'THERAPIST':
        return redirect('therapist_dashboard')

    elif request.user.role == 'PATIENT':
        return redirect('patient_dashboard')

    elif request.user.role == 'ADMIN':
        return redirect('admin_dashboard')

    elif request.user.role == 'ASSISTANT':
        return redirect('assistant_dashboard')

    return redirect('login')

@login_required
def admin_dashbaord(request):
    if request.user.role != 'ADMIN':
        return redirect('login')
    return render(request,'login/admin.html',{'user':request.user})

@login_required
def doctor_dashbaord(request):
    if request.user.role != 'DOCTOR':
        return redirect('login')
    return render(request,'login/doctor.html',{'user':request.user})
@login_required
def therapist_dashbaord(request):
    if request.user.role != 'THERAPIST':
        return redirect('login')
    return render(request,'login/therapist.html',{'user':request.user})
@login_required
def patient_dashbaord(request):
    if request.user.role != 'PATIENT':
        return redirect('login')

    doctor = DoctorRegistration.objects.first()      # or your logic
    therapist = TherapistRegistration.objects.first()

    context = {
        'user': request.user,
        'doctor': doctor,
        'therapist': therapist
    }

    return render(request, 'login/patient.html', context)
@login_required
def assistant_dashbaord(request):
    if request.user.role != 'ASSISTANT':
        return redirect('login')
    return render(request,'login/assistant.html',{'user':request.user})