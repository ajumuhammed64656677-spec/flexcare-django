
from patient_registration.models import PatientRegistration
from appointment.models import Appointment
from therapist_registration.models import TherapistRegistration
from doctor_registration.models import DoctorRegistration
from django.shortcuts import render, redirect, get_object_or_404

def appointment(request):
    therapist = TherapistRegistration.objects.all()
    doctor = DoctorRegistration.objects.all()

    if request.method == 'POST':
        patient_id = request.session.get('p_id')
        patient = PatientRegistration.objects.get(p_id=patient_id)

        app_type = request.POST.get('appointment')

        obj = Appointment()
        obj.p = patient
        obj.type = app_type
        obj.date = request.POST.get('date')
        obj.time = request.POST.get('time')
        obj.status = 'pending'

        if app_type == 'Doctor':
            doctor_id = request.POST.get('doctor_id')
            obj.doctor = DoctorRegistration.objects.get(d_id=doctor_id)
            obj.therapist = None

        elif app_type == 'Therapist':
            therapist_id = request.POST.get('therapist_id')
            obj.therapist = TherapistRegistration.objects.get(t_id=therapist_id)
            obj.doctor = None

        obj.save()
        return redirect('patient_dashboard')

    return render(request, 'appointment/appointment(p).html', {
        'doctor': doctor,
        'therapist': therapist
    })

def manage_appointment_d(request):
    doctor = request.user.doctor_profile
    obj = Appointment.objects.filter(doctor=doctor)
    return render(request, 'appointment/manage_appointment(d).html', {
        'appointment': obj
    })

def approve_d(request,idd):
    obj = Appointment.objects.get(apptmt_id=idd)
    obj.status = "Approved"
    obj.save()
    return manage_appointment_d(request)

def cancel_d(request,idd):
    obj = Appointment.objects.get(apptmt_id=idd)
    obj.status = "Cancelled"
    obj.save()
    return manage_appointment_d(request)

def manage_appointment_t(request):
    therapist = request.user.therapist_profile
    obj = Appointment.objects.filter(therapist=therapist)
    return render(request, 'appointment/manage_appointment(t).html', {
        'appointment': obj
    })

def approve_t(request,idd):
    obj = Appointment.objects.get(apptmt_id=idd)
    obj.status = "Approved"
    obj.save()
    return manage_appointment_t(request)

def cancel_t(request,idd):
    obj = Appointment.objects.get(apptmt_id=idd)
    obj.status = "Cancelled"
    obj.save()
    return manage_appointment_t(request)

def view_appointment_history_d(request):
    doctor = request.user.doctor_profile
    obj = Appointment.objects.filter(doctor=doctor)
    context = {
        'appointment': obj
    }
    return render(request, 'appointment/view_appointment_history(d).html',context)

def view_appointment_history_t(request):
    therapist = request.user.therapist_profile
    obj = Appointment.objects.filter(therapist=therapist)
    context = {
        'appointment': obj
    }
    return render(request, 'appointment/view_appointment_history(t).html',context)


def view_appointment_status_p(request):
    patient_id = request.session.get('p_id')
    patient = PatientRegistration.objects.get(p_id=patient_id)
    obj = Appointment.objects.filter(p=patient)

    return render(request, 'appointment/view_appointment_status(p).html', {
        'appointment': obj
    })



