from django.shortcuts import render
from reviews.models import Reviews
from patient_registration.models import PatientRegistration
# Create your views here.
def add_reviews(request):
    if request.method == 'POST':
        patient_id = request.session.get('p_id')
        patient = PatientRegistration.objects.get(p_id=patient_id)
        obj = Reviews()
        obj.p = patient
        obj.type = request.POST.get('type')
        obj.rating = request.POST.get('rating')
        obj.review_txt = request.POST.get('review')
        obj.save()
    return render(request,'reviews/add_reviews.html')
def view_reviews(request):
    obj = Reviews.objects.all()
    context = {
        'reviews':obj
    }
    return render(request,'reviews/view_reviews.html',context)