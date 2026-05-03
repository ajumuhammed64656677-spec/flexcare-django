from django.shortcuts import render
from medical_report_doct.models import DoctorMedicalReport
from patient_registration.models import PatientRegistration

# Create your views here.
def add_patient_med_rept_d(request):
    patient = PatientRegistration.objects.all()
    context = {
        'p_report':patient
    }
    if request.method == 'POST':
        obj = DoctorMedicalReport()
        obj.p_id = request.POST.get('pp')
        obj.date = request.POST.get('date')
        obj.diagnosis = request.POST.get('diagnosis')
        obj.prescription = request.POST.get('prescription')
        obj.test_suggested = request.POST.get('test_suggested')
        obj.save()
    return render(request,'medical_report_doct/add_patient_med_rept_d.html',context)
def view_patient_med_rept(request):
    patient = request.session.get('p_id')
    obj = DoctorMedicalReport.objects.filter(p_id=patient)
    context = {
        'd_report':obj
    }
    return render(request,'medical_report_doct/view_patient_med_rept.html',context)