from django.shortcuts import render
from complaint_reply.models import ComplaintReply
from patient_registration.models import PatientRegistration
# Create your views here.
# def add_complaint_p(request):
#     if request.method == 'POST':
#         obj = ComplaintReply()
#         obj.p_id = 1
#         obj.complaint_title = request.POST.get('ctitle')
#         obj.complaint_text = request.POST.get('ctext')
#         obj.reply_message='pending'
#         obj.save()
#     return render(request,'complaint_reply/add_complaint_p.html')
# def post_reply_a(request,idd):
#     if request.method == 'POST':
#         obj = ComplaintReply.objects.get_queryset(comp_id=idd)
#         obj.reply_message = request.POST.get('reply')
#         obj.save()
#     return view_complaints(request)
#     # return render(request,'complaint_reply/post_reply_a.html')
# def view_complaints(request):
#     obj = ComplaintReply.objects.all()
#     context ={
#         'view_comp':obj
#     }
#     return render(request,'complaint_reply/view_complaints.html',context)
# def view_reply(request):
#     obj = ComplaintReply.objects.all()
#     context = {
#         'view_reply':obj
#     }
#     return render(request,'complaint_reply/view_reply.html',context)
def complaint(request):
    if request.method=='POST':
        patient_id = request.session.get('p_id')
        patient = PatientRegistration.objects.get(p_id=patient_id)
        obj=ComplaintReply()
        obj.p = patient
        obj.complaint_text=request.POST.get("complaint_text")
        obj.complaint_title=request.POST.get("complaint_title")

        obj.reply_message='pending'
        obj.save()
    return render(request,'complaint_reply/add_complaint_p.html')

def view_complaint(request):
    obj=ComplaintReply.objects.all()
    context={
        'co':obj
    }
    return render(request,'complaint_reply/view_complaints.html',context)

def post_reply(request,idd):
    if request.method=='POST':
        obj=ComplaintReply.objects.get(comp_id=idd)
        obj.reply_message=request.POST.get("reply")
        obj.save()
    return render(request,'complaint_reply/post_reply_a.html')

def view_reply(request):
    ss=request.session.get('p_id')
    obj=ComplaintReply.objects.filter(p_id=ss)
    context={
        're':obj
    }
    return render(request,'complaint_reply/view_reply.html',context)