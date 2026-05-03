from django.shortcuts import render,redirect
from allocation_thera.models import AllocationThera
from therapist_registration.models import TherapistRegistration
from patient_registration.models import PatientRegistration
# Create your views here.
def allocation_thera(request):
     ob=TherapistRegistration.objects.all()
     o=PatientRegistration.objects.all()
     context={
          'oo':ob,
          'rr':o
     }
     if request.method=='POST':
          obj=AllocationThera()
          obj.notes=request.POST.get('notes')
          obj.p_id=request.POST.get('patient_id')
          obj.t_id=request.POST.get('therapist_id')
          obj.time=request.POST.get('time')
          obj.date=request.POST.get('date')
          obj.status="pending"
          obj.save()
     return render(request,'allocation_thera/allocation_thera.html',context)

def manage_allocation(request):
     obj=AllocationThera.objects.all()
     context={
          'th':obj
     }
     return render(request,'allocation_thera/manage_allocation.html',context)

def accept_allo(request,idd):
     obj=AllocationThera.objects.get(allct_id=idd)
     obj.status="accepted"
     obj.save()
     return manage_allocation(request)
def view_allocation(request):
     obj = AllocationThera.objects.all()
     context = {
          'th': obj
     }
     return render(request,'allocation_thera/view_allocation.html',context)

def update(request,idd):
     obj=AllocationThera.objects.get(allct_id=idd)
     therapist = TherapistRegistration.objects.all()
     patient = PatientRegistration.objects.all()

     if request.method=='POST':

          obj.p_id=request.POST.get('patient_id')
          obj.date=request.POST.get('date')
          obj.time=request.POST.get('time')
          obj.t_id=request.POST.get('therapist_id')
          obj.notes=request.POST.get('notes')
          obj.save()

     context = {
         'ff': obj,
         'tt': therapist,
         't': patient
     }
     accept_allo(request,idd)
     return render(request,'allocation_thera/update_allo_thera.html',context)

# def update(request, idd):
#     ob = AllocationThera.objects.get(allct_id=idd)
#     patients = PatientRegistration.objects.all()
#     therapists = TherapistRegistration.objects.all()
#
#     if request.method == 'POST':
#         ob.p_id_id = request.POST.get('patient_id')
#         ob.t_id_id = request.POST.get('therapist_id')
#         ob.date = request.POST.get('date')
#         ob.time = request.POST.get('time')
#         ob.notes = request.POST.get('notes')
#         ob.save()
#
#
#     context = {
#         'ff': ob,
#         't': patients,
#         'tt': therapists
#     }
#     return render(request, 'allocation_thera/manage_allocation.html', context)
