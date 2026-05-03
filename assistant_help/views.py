from django.shortcuts import render
from assistant_help.models import HelpAssistant
from assistant_registration.models import AssistantRegistration
from patient_registration.models import PatientRegistration
import requests
# Create your views here.
# def request_assistant ( request ) :
#     patient = PatientRegistration.objects.all()
#     assistant = AssistantRegistration.objects.all()
#     context ={
#         'pa':patient,
#         'asst':assistant
#     }
#     if request.method == 'POST':
#         obj = HelpAssistant()
#         patient = PatientRegistration.objects.get(p_id=request.session.get('p_id'))
#         assistant = AssistantRegistration.objects.get(a_id=request.POST.get('assistant_id'))
#
#         obj.p = patient
#         obj.a = assistant
#         obj.req_type = request.POST.get('request')
#         obj.date = request.POST.get('date')
#         obj.time = request.POST.get('time')
#         obj.location = request.POST.get('location')
#         obj.latitude=request.POST.get('latitude')
#         obj.longitude=request.POST.get('longitude')
#         obj.notes = request.POST.get('notes')
#         obj.status="pending"
#         obj.save()
#     return render(request,'assistant_help/request_assistant.html',context)
import requests
from django.shortcuts import render, redirect

def request_assistant(request):
    patient = PatientRegistration.objects.all()
    assistant = AssistantRegistration.objects.all()

    context = {
        'pa': patient,
        'asst': assistant
    }

    if request.method == 'POST':

        obj = HelpAssistant()

        patient_obj = PatientRegistration.objects.get(
            p_id=request.session.get('p_id')
        )

        assistant_obj = AssistantRegistration.objects.get(
            a_id=request.POST.get('assistant_id')
        )

        obj.p = patient_obj
        obj.a = assistant_obj
        obj.req_type = request.POST.get('request')
        obj.date = request.POST.get('date')
        obj.time = request.POST.get('time')
        obj.notes = request.POST.get('notes')
        obj.status = "pending"

        # 🌍 Convert location name to coordinates
        location_name = request.POST.get('location')
        obj.location = location_name

        try:
            url = "https://nominatim.openstreetmap.org/search"
            params = {
                'q': location_name,
                'format': 'json',
                'limit': 1
            }

            headers = {
                "User-Agent": "flexcare-therapy-app-1.0"
            }

            response = requests.get(url, params=params, headers=headers, timeout=5)

            if response.status_code == 200:
                data = response.json()

                if data:
                    obj.latitude = float(data[0]['lat'])
                    obj.longitude = float(data[0]['lon'])
                else:
                    obj.latitude = None
                    obj.longitude = None
            else:
                obj.latitude = None
                obj.longitude = None

        except Exception as e:
            print("Location Error:", e)
            obj.latitude = None
            obj.longitude = None

        obj.save()

        return redirect('view_request_status')   # very important

    return render(request, 'assistant_help/request_assistant.html', context)
def manage_request(request):
    obj = HelpAssistant.objects.all()
    context = {
        'help': obj
    }
    return render(request,'assistant_help/manage_request.html',context)
def accept(request,idd):
    obj = HelpAssistant.objects.get(req_id=idd)
    obj.status = "Accepted"
    obj.save()
    return manage_request(request)
def reject(request,idd):
    obj = HelpAssistant.objects.get(req_id=idd)
    obj.status = "Rejected"
    obj.save()
    return manage_request(request)
def view_request_status(request):
    patient = PatientRegistration.objects.get(
        p_id=request.session.get('p_id')
    )

    obj = HelpAssistant.objects.filter(p=patient)

    context = {
        'help': obj
    }

    return render(request, 'assistant_help/view_request_status.html', context)