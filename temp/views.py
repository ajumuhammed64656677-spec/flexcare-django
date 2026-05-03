from django.shortcuts import render

# Create your views here.
def home_page(request):
    return render(request,'temp/home.html')
def doctor_page(request):
    return render(request, 'temp/doctor.html')
def patient_page(request):
    return render(request,'temp/patient.html')
def therapist_page(request):
    return render(request,'temp/therapist.html')
def assistant_page(request):
    return render(request, 'temp/assistant.html')
def admin_page(request):
    return render(request, 'temp/admin.html')
