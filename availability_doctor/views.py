from django.shortcuts import render
from availability_doctor.models import AvailabilityDoctor
from doctor_registration.models import DoctorRegistration
# Create your views here.
# def availability_d(request):
#     if request.method == 'POST':
#         doctor_id = request.session.get('d_id')
#         doctor = DoctorRegistration.objects.get(d_id=doctor_id)
#         obj = AvailabilityDoctor()
#         obj.d = doctor
#         obj.date = request.POST.get('date')
#         obj.time = request.POST.get('time')
#         obj.status = request.POST.get('status')
#         obj.save()
def availability_d(request):
    if request.method == 'POST':
        doctor_id = request.session.get('d_id')
        doctor = DoctorRegistration.objects.get(d_id=doctor_id)

        date = request.POST.get('date')
        time = request.POST.get('time')
        status = request.POST.get('status')

        # Convert empty to None
        if not date:
            date = None

        if not time:
            time = None

        obj = AvailabilityDoctor()
        obj.d = doctor
        obj.date = date
        obj.time = time
        obj.status = status
        obj.save()
    return render(request,'availability_doctor/availability(d).html')
def view_doctor(request):
    obj = AvailabilityDoctor.objects.all()
    context = {
        'doctor_av':obj
    }
    return render(request,'availability_doctor/view_doctor.html',context)