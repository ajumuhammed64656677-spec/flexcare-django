from django.shortcuts import render
from availability_therapist.models import AvailabilityTherapist
from therapist_registration.models import TherapistRegistration
# Create your views here.
# def availability_t(request):
#     if request.method == 'POST':
#         therapist_id = request.session.get('t_id')
#         therapist = TherapistRegistration.objects.get(t_id=therapist_id)
#         obj = AvailabilityTherapist()
#         obj.t = therapist
#         obj.date = request.POST.get('date')
#         obj.time = request.POST.get('time')
#         obj.status = request.POST.get('status')
#         obj.save()
def availability_t(request):
    if request.method == 'POST':
        therapist_id = request.session.get('t_id')
        therapist = TherapistRegistration.objects.get(t_id=therapist_id)

        date = request.POST.get('date')
        time = request.POST.get('time')
        status = request.POST.get('status')

        # Convert empty to None
        if not date:
            date = None

        if not time:
            time = None

        obj = AvailabilityTherapist()
        obj.t = therapist
        obj.date = date
        obj.time = time
        obj.status = status
        obj.save()
    return render(request,'availability_therapist/availability(t).html')
def view_therapist(request):
    obj = AvailabilityTherapist.objects.all()
    context = {
        'avb_thera':obj
    }
    return render(request,'availability_therapist/view_therapist.html',context)