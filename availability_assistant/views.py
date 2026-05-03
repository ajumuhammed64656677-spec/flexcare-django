from django.shortcuts import render
from availability_assistant.models import AvailabilityAssistant
from assistant_registration.models import AssistantRegistration
# Create your views here.
# def availability(request):
#     if request.method == 'POST':
#         assistant_id = request.session.get('a_id')
#         assistant = AssistantRegistration.objects.get(a_id=assistant_id)
#         obj = AvailabilityAssistant()
#         obj.a = assistant
#         obj.date = request.POST.get('date')
#         obj.time = request.POST.get('time')
#         obj.status = request.POST.get('status')
#         obj.save()
def availability(request):
    if request.method == 'POST':
        assistant_id = request.session.get('a_id')
        assistant = AssistantRegistration.objects.get(a_id=assistant_id)

        date = request.POST.get('date')
        time = request.POST.get('time')
        status = request.POST.get('status')

        # Convert empty to None
        if not date:
            date = None

        if not time:
            time = None

        obj = AvailabilityAssistant()
        obj.a = assistant
        obj.date = date
        obj.time = time
        obj.status = status
        obj.save()
    return render(request,'availability_assistant/availability.html')
def view_assistant(request):
    obj = AvailabilityAssistant.objects.all()
    context ={
        'avb_a':obj
    }
    return render(request,'availability_assistant/view_assistant.html',context)