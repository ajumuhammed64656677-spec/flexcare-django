from django.shortcuts import render
from medical_report_thera.models import MedicalReportThera
from patient_registration.models import PatientRegistration
# Create your views here.
def add_patient_med_rept_t(request):
    patient = PatientRegistration.objects.all()
    context = {
        'p_report':patient
    }
    if request.method == 'POST':
        obj = MedicalReportThera()
        obj.p_id= request.POST.get('patient_id')
        obj.date = request.POST.get('date')
        obj.medical_condition = request.POST.get('condition')
        obj.therapy_notes = request.POST.get('notes')

        obj.save()
    return render(request,'medical_report_thera/add_patient_med_rept_t.html',context)
def view_patient_med_rept_t(request):
    patient = request.session.get('p_id')
    obj = MedicalReportThera.objects.filter(p_id=patient)
    context = {
        't_report':obj
    }
    return render(request,'medical_report_thera/view_patient_med_rept_t.html',context)